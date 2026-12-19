# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["numpy==2.3.5", "scipy==1.17.0"]
# ///
"""Render the matched route, clip kit and two transition checks."""

import argparse
import csv
import json
from pathlib import Path
import shutil

import numpy as np
from scipy import signal
from scipy.io import wavfile

import verify

ROOT = Path(__file__).resolve().parent
MIX = json.loads((ROOT / "mix.json").read_text(encoding="utf-8"))
ROUTES = json.loads((ROOT / "routes.json").read_text(encoding="utf-8"))
RATE = MIX["sample_rate_hz"]

A_STEMS = ("yard", "footsteps", "landmark")
B_STEMS = ("yard", "corridor", "footsteps", "landmark", "door", "reflections")


def frames(seconds):
    return round(seconds * RATE)


def gain(db):
    return 10 ** (db / 20)


def peak_at(audio, db):
    return audio * (gain(db) / np.max(np.abs(audio)))


def rms_at(audio, db):
    return audio * (gain(db) / np.sqrt(np.mean(audio ** 2)))


def band(audio, frequencies, kind="bandpass"):
    sos = signal.butter(2, frequencies, btype=kind, fs=RATE, output="sos")
    return signal.sosfilt(sos, audio, axis=0)


def raised_cosine(size):
    return np.sin(np.linspace(0, np.pi / 2, size)) ** 2


def fade_edges(audio, attack, release):
    for length, start in [(frames(attack), True), (frames(release), False)]:
        shape = (length,) + (1,) * (audio.ndim - 1)
        envelope = raised_cosine(length).reshape(shape)
        if start:
            audio[:length] *= envelope
        else:
            audio[-length:] *= envelope[::-1]


def pan_mono(audio, side):
    angle = (side + 1) * np.pi / 4
    return audio[:, None] * np.array([np.cos(angle), np.sin(angle)])


def stereo_width(audio, side_gain):
    mid = audio.mean(axis=1)
    side = (audio[:, 0] - audio[:, 1]) * (0.5 * side_gain)
    return np.column_stack((mid + side, mid - side))


def splice_loop(audio, period, overlap):
    # The final sample is followed by its original neighbour at phase zero.
    size, blend = frames(period), frames(overlap)
    if len(audio) < size + blend:
        raise ValueError("Loop input is shorter than the period plus the overlap.")
    weight = raised_cosine(blend)[:, None]
    crossfade = audio[size:size + blend] * (1 - weight) + audio[:blend] * weight
    return np.concatenate((crossfade, audio[blend:size]))


def place(track, clip, seconds):
    start = frames(seconds)
    stop = min(len(track), start + len(clip))
    track[start:stop] += clip[:stop - start]


def load_sources():
    manifest = json.loads((ROOT / "sources/manifest.json").read_text(encoding="utf-8"))
    sources = {}
    for name, source in manifest.items():
        path = ROOT / "sources" / source["file"]
        if verify.sha256(path) != source["sha256"]:
            raise ValueError(f"Source checksum mismatch: {path}")
        rate, pcm = wavfile.read(path)
        if rate != RATE or pcm.dtype != np.int16:
            raise ValueError(f"Unexpected source format: {path}")
        sources[name] = pcm.astype(np.float64) / 32768
    return sources


def yard_loop(sources):
    settings = MIX["yard"]
    leaves = stereo_width(band(sources["leaves"], settings["leaves_band_hz"]),
                          settings["leaves_side_gain"])
    loop = rms_at(splice_loop(leaves, settings["period_s"], settings["splice_s"]),
                  settings["leaves_rms_dbfs"])
    road = band(sources["road"], settings["distant_road_band_hz"])
    road = rms_at(road, settings["distant_road_rms_dbfs"])
    fade_edges(road, .08, .14)
    for seconds, panning, db in settings["distant_road_events"]:
        place(loop, gain(db) * pan_mono(road, panning), seconds)
    return loop


def corridor_loop(rng):
    settings = MIX["corridor"]
    size = frames(settings["period_s"] + settings["splice_s"])
    t = np.arange(size) / RATE
    base = rms_at(band(rng.normal(size=size), settings["band_hz"]), -10)
    low_air = rms_at(band(rng.normal(size=size), (98, 360)), -13)
    hum = .034 * np.sin(2 * np.pi * 100 * t) + .014 * np.sin(2 * np.pi * 200 * t + .8)
    mid = (base + low_air) * (.91 + .09 * np.sin(2 * np.pi * .17 * t)) + hum
    side = band(rng.normal(size=size), (190, 1700))
    side = rms_at(side, -12) * settings["side_fraction"]
    stereo = np.column_stack((mid + side, mid - side))
    loop = splice_loop(stereo, settings["period_s"], settings["splice_s"])
    return rms_at(loop, settings["rms_dbfs"])


def corridor_ir(rng):
    settings = MIX["corridor"]
    size = frames(settings["ir_length_s"])
    early = np.zeros((size, 2))
    for delay, left, right in settings["early_taps_ms_l_r"]:
        early[frames(delay / 1000)] = [left, right]
    early = band(early, settings["reflection_cutoff_hz"], kind="lowpass")
    late_start = frames(settings["diffuse_start_s"])
    t = np.arange(size - late_start) / RATE
    late = np.zeros_like(early)
    noise = band(rng.normal(size=(len(t), 2)), (170, settings["reflection_cutoff_hz"]))
    decay = 10 ** (-3 * t / settings["decay_s"])
    decay[:frames(.018)] *= raised_cosine(frames(.018))
    late[late_start:] = noise * decay[:, None]
    fade_edges(late, .02, .04)
    return early + late * (np.linalg.norm(early) / np.linalg.norm(late)
                           * settings["diffuse_energy_relative"])


def resonant_hit(t, frequency, decay):
    return np.sin(2 * np.pi * frequency * t) * np.exp(-t / decay)


def shoe_clip(rng, surface, take):
    if surface == "tile":
        t = np.arange(frames(.24)) / RATE
        heel = resonant_hit(t, 148 + 7 * take, .027) * .62
        click = band(rng.normal(size=len(t)), (1050, 5900)) * np.exp(-t / .016)
        toe_delay = frames(.022 + .004 * take)
        toe = band(rng.normal(size=len(t) - toe_delay), (490, 3250))
        toe_t = t[:-toe_delay]
        toe *= .38 * (1 - np.exp(-toe_t / .006)) * np.exp(-toe_t / .034)
        audio = heel + .49 * click
        audio[toe_delay:] += toe
    elif surface == "threshold":
        t = np.arange(frames(.245)) / RATE
        plate = (
            .54 * resonant_hit(t, 207 + 19 * take, .036)
            + .19 * resonant_hit(t, 668 + 11 * take, .028)
            + .09 * resonant_hit(t, 1397 - 41 * take, .017)
        )
        grit = band(rng.normal(size=len(t)), (540, 4300)) * np.exp(-t / .030)
        audio = plate + .55 * grit
    else:
        t = np.arange(frames(.26)) / RATE
        brush = band(rng.normal(size=len(t)), (540, 4600))
        pressure = np.sin(np.pi * np.minimum(t / .20, 1)) ** 1.5
        grain = .72 + .28 * np.sin(2 * np.pi * 37 * t + .40 * np.sin(2 * np.pi * 5 * t))
        audio = brush * pressure * grain + .18 * resonant_hit(t, 142, .018)
    fade_edges(audio, .003, .030)
    return audio


def prepare_clips():
    sources = load_sources()
    rng = np.random.default_rng(MIX["seed"])
    clips = {
        "yard_loop": yard_loop(sources),
        "corridor_loop": corridor_loop(rng),
        "corridor_ir": corridor_ir(rng),
    }
    for name, audio in sources.items():
        if name.startswith("paving_"):
            gravel = gain(-15) * np.pad(sources["gravel"], (frames(.015), 0))
            layered = np.zeros(max(len(audio), len(gravel)))
            layered[:len(audio)] = audio
            layered[:len(gravel)] += gravel
            clips[name] = peak_at(layered, -3)
        if name.startswith("door_") or name == "landmark":
            clips[name] = peak_at(audio, -3)
    for surface, count in [("tile", 4), ("threshold", 2), ("pivot", 1)]:
        for take in range(1, count + 1):
            clips[f"{surface}_{take}"] = peak_at(shoe_clip(rng, surface, take), -3)
    return clips


def smooth(audio, tau):
    alpha = -np.expm1(-1 / (RATE * tau))
    return signal.lfilter([alpha], [1, alpha - 1], audio,
                          zi=[(1 - alpha) * audio[0]])[0]


def zone_state(route, t):
    settings = MIX["portal"]
    knots, distances = np.asarray(route["position_m"]).T
    distance = np.interp(t, knots, distances)
    u = np.clip(.5 + distance / (2 * settings["half_width_m"]), 0, 1)
    indoor = smooth(u ** 2 * (3 - 2 * u), settings["zone_smoothing_tau_s"])
    aperture = np.zeros_like(indoor)
    previous_target = 0
    for start, stop, target in route["door"]:
        phase = np.clip((t - start) / (stop - start), 0, 1)
        # Match the smooth progression of the reference DoorLeaf.
        motion = phase ** 3 * (phase * (6 * phase - 15) + 10)
        aperture += (target - previous_target) * motion
        previous_target = target
    aperture = smooth(aperture, settings["door_smoothing_tau_s"])
    return np.clip(indoor, 0, 1), np.clip(aperture, 0, 1)


def events(route):
    result = [(t, "footsteps", f"{surface}_{take}", pan, db, surface)
              for t, surface, take, pan, db in route["steps"]]
    result.extend((t, "landmark", "landmark", pan, db, "landmark")
                  for t, pan, db in route["landmark"])
    for start, stop, target in route["door"]:
        position = np.interp(start, *np.asarray(route["position_m"]).T)
        panning = .23 if position < 0 else -.23
        if target:
            result.append((start, "door", "door_open", panning, 0, "door_open"))
        else:
            result.append((start, "door", "door_move", panning, 0, "door_move"))
            result.append((stop, "door", "door_latch", panning, 0, "door_latch"))
    return sorted(result)


def render_route(route, clips):
    count = frames(route["seconds"])
    t = np.arange(count) / RATE
    indoor, aperture = zone_state(route, t)
    outdoor_weight, indoor_weight = np.sqrt(1 - indoor), np.sqrt(indoor)
    yard = clips["yard_loop"][np.arange(count) % len(clips["yard_loop"])]
    room = clips["corridor_loop"][np.arange(count) % len(clips["corridor_loop"])]
    settings = MIX["portal"]
    closed = band(yard, settings["closed_cutoff_hz"], kind="lowpass")
    opened = band(yard, settings["open_cutoff_hz"], kind="lowpass")
    closed = stereo_width(closed, settings["closed_leak_side_gain"]) * gain(settings["closed_leak_db"])
    opened = stereo_width(opened, settings["open_leak_side_gain"]) * gain(settings["open_leak_db"])
    leak = (1 - aperture[:, None]) * closed + aperture[:, None] * opened

    base = {name: np.zeros((count, 2)) for name in ("footsteps", "landmark", "door")}
    send = np.zeros(count)
    acoustic = MIX["corridor"]
    for seconds, track, name, panning, db, group in events(route):
        audio = peak_at(clips[name], MIX["events_peak_dbfs"][group] + db)
        place(base[track], pan_mono(audio, panning), seconds)
        if track != "landmark":
            amount = acoustic["door_send_db"] if track == "door" else acoustic["step_send_db"]
            place(send, audio * gain(amount), seconds)

    # Apply the zone before the impulse response. Reflections already launched can decay.
    reflections = signal.fftconvolve((send * indoor_weight)[:, None],
                                     clips["corridor_ir"], axes=0)[:count]
    a = {"yard": yard, **{key: base[key] for key in A_STEMS[1:]}}
    b = {**base, "yard": yard * outdoor_weight[:, None] + leak * indoor_weight[:, None],
         "corridor": room * indoor_weight[:, None], "reflections": reflections}

    finish = MIX["master"]
    envelope = np.ones(count)
    fade_edges(envelope, finish["fade_in_s"], finish["fade_out_s"])
    a = {name: a[name] * envelope[:, None] for name in A_STEMS}
    b = {name: b[name] * envelope[:, None] for name in B_STEMS}
    return a, b, indoor, aperture


def write_events(output):
    header = ["route", "seconds", "sample_48k", "event", "clip", "pan", "event_trim_db"]
    with (output / "events.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(header)
        for name, route in ROUTES.items():
            for seconds, track, clip, pan, db, _ in events(route):
                writer.writerow([name, f"{seconds:.3f}", frames(seconds), track, clip, pan, db])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "renders")
    args = parser.parse_args()
    output = args.out.resolve()
    if not shutil.which("ffmpeg"):
        parser.error("FFmpeg is required on PATH for EBU R128 measurement and WAV/FLAC export.")
    output.mkdir(parents=True, exist_ok=True)
    notice = (ROOT.parents[1] / "credits/courtyard-interior-NOTICE.txt").read_text(encoding="utf-8")
    clips = prepare_clips()
    for name, audio in clips.items():
        verify.write_audio(output / "clips" / f"{name}.wav", audio, RATE, title=name, notice=notice)

    a, b, indoor, aperture = render_route(ROUTES["route"], clips)
    report = {"masters": {}, "loops": {}, "transition": {}, "space": {}, "sha256": {}}
    for name, stems in [("A", a), ("B", b)]:
        mix = sum(stems.values())
        untrimmed = verify.measure(mix, RATE)
        trim = MIX["master"]["integrated_lufs"] - untrimmed["integrated_lufs"]
        scale = gain(trim)
        master = output / f"{name}.wav"
        verify.write_audio(master, mix * scale, RATE, title=f"Kvartal 01 — {name}", notice=notice)
        stem_paths = []
        for stem, audio in stems.items():
            path = output / "stems" / name / f"{stem}.flac"
            verify.write_audio(path, audio * scale, RATE, title=f"{name} — {stem}", notice=notice)
            stem_paths.append(path)
        report["masters"][name] = verify.master_stats(master, stem_paths, RATE, trim, MIX["master"])
        for path in [master, *stem_paths]:
            report["sha256"][path.relative_to(output).as_posix()] = verify.sha256(path)

    for name in ("yard", "corridor"):
        data = verify.read_audio(output / "clips" / f"{name}_loop.wav")
        report["loops"][name] = verify.loop_stats(data, RATE)

    report["space"] = verify.space_stats(a, b, indoor, aperture, RATE)
    for name in ("hold", "quick_turn"):
        _, zoned, z, door = render_route(ROUTES[name], clips)
        waveform = sum(zoned.values()) * gain(report["masters"]["B"]["trim_db"])
        path = output / "checks" / f"{name}.wav"
        verify.write_audio(path, waveform, RATE, title=name, notice=notice)
        report["transition"][name] = verify.transition_stats(
            name, ROUTES[name], zoned, z, door, verify.read_audio(path), RATE, MIX["master"]
        )

    verify.compare_levels(report["masters"], MIX["master"])
    write_events(output)
    (output / "checks.json").write_text(json.dumps(report, indent=2, allow_nan=False) + "\n",
                                        encoding="utf-8")
    print(f'Rendered A.wav and B.wav to {output} ({ROUTES["route"]["seconds"]} s)')
    for name, stats in report["masters"].items():
        print(f'{name}: {stats["integrated_lufs"]:.2f} LUFS, {stats["true_peak_dbtp"]:.2f} dBTP')


if __name__ == "__main__":
    main()
