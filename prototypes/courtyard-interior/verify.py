"""Tools for audio export and checks on the files actually delivered."""

import hashlib
import json
import subprocess

import numpy as np
from scipy.io import wavfile


def sha256(path):
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def run_ffmpeg(arguments, raw=None, loglevel="error"):
    return subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-v", loglevel, *arguments],
                          input=raw, capture_output=True, check=True)


def float_input(audio, rate):
    channels = 1 if audio.ndim == 1 else audio.shape[1]
    return ["-f", "f32le", "-ar", str(rate), "-ac", str(channels), "-i", "pipe:0"]


def samples(audio):
    return np.ascontiguousarray(audio, dtype="<f4").tobytes()


def write_audio(path, audio, rate, title, notice):
    if not np.all(np.isfinite(audio)) or np.max(np.abs(audio)) >= 1:
        raise ValueError(f"Invalid or clipped signal for {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    codec = ["-c:a", "pcm_s24le"]
    if path.suffix == ".flac":
        codec = ["-c:a", "flac", "-sample_fmt", "s32", "-bits_per_raw_sample", "24",
                 "-compression_level", "8"]
    run_ffmpeg(["-y", *float_input(audio, rate), *codec, "-fflags", "+bitexact",
                "-flags:a", "+bitexact", "-metadata", f"title={title}",
                "-metadata", f"comment={notice}", str(path)], samples(audio))


def read_audio(path):
    _, pcm = wavfile.read(path)
    if pcm.dtype != np.int32:
        raise ValueError(f"Expected 24-bit PCM: {path}")
    # SciPy left-aligns the 24-bit words in signed int32.
    return pcm.astype(np.float64) / 2 ** 31


def as_db(level):
    return float(20 * np.log10(max(float(level), 1e-12)))


def rms(audio):
    return np.sqrt(np.mean(audio ** 2))


def peak_db(audio):
    return as_db(np.max(np.abs(audio)))


def measure(audio, rate):
    args = [*float_input(audio, rate), "-af", "loudnorm=I=-23:TP=-2:LRA=11:print_format=json",
            "-f", "null", "-"]
    stderr = run_ffmpeg(args, samples(audio), loglevel="info").stderr.decode()
    stats = json.loads(stderr[stderr.rindex("{"):stderr.rindex("}") + 1])
    return {"integrated_lufs": float(stats["input_i"]),
            "true_peak_dbtp": float(stats["input_tp"]),
            "loudness_range_lu": float(stats["input_lra"])}


def require(condition, description):
    if not condition:
        raise ValueError(description)


def verify_peak(data, rate, settings):
    stats = measure(data, rate)
    require(stats["true_peak_dbtp"] <= settings["max_true_peak_dbtp"],
            f'Headroom check failed (true peak {stats["true_peak_dbtp"]:.2f} dBTP)')
    return stats


def master_stats(path, stem_paths, rate, trim, settings):
    observed_rate, pcm = wavfile.read(path)
    require(observed_rate == rate and pcm.ndim == 2 and pcm.shape[1] == 2,
            f"Bad master format: {path}")
    data = read_audio(path)
    reconstructed = np.zeros_like(data)
    for stem in stem_paths:
        raw = run_ffmpeg(["-i", str(stem), "-f", "f32le", "pipe:1"]).stdout
        reconstructed += np.frombuffer(raw, dtype="<f4").reshape(data.shape)
    error = float(np.max(np.abs(reconstructed - data)))
    require(error <= (1 + len(stem_paths)) / 2 ** 23,
            f"Stem summation differs from master: {path} ({error})")
    require(np.all(data[[0, -1]] == 0), f"Master cuts mid-sample: {path}")
    return {"frames": len(data), "seconds": len(data) / rate, "trim_db": round(trim, 4),
            **verify_peak(data, rate, settings), "sample_peak_dbfs": round(peak_db(data), 2),
            "stem_sum_max_error_fs": error}


def compare_levels(masters, settings):
    a, b = masters["A"], masters["B"]
    require(a["frames"] == b["frames"] and 30 <= a["seconds"] <= 45,
            "A and B differ in duration or are outside the brief.")
    require(abs(a["integrated_lufs"] - b["integrated_lufs"]) <= settings["max_ab_delta_lu"],
            "A and B are not loudness-matched.")
    for stats in (a, b):
        require(abs(stats["integrated_lufs"] - settings["integrated_lufs"]) <= .15,
                "The output missed its LUFS target.")


def loop_stats(data, rate):
    jump = np.max(np.abs(data[0] - data[-1]))
    derivative = np.max(np.abs(np.diff(data, axis=0)), axis=1)
    reference = float(np.quantile(derivative, .999))
    window = round(.10 * rate)
    level_change = as_db(rms(data[:window]) / rms(data[-window:]))
    require(jump <= 1.5 * reference, f"Loop seam step exceeds programme material ({jump}).")
    require(abs(level_change) <= 3, f"Loop seam level changes by {level_change:.2f} dB.")
    return {"seconds": len(data) / rate, "seam_delta_dbfs": round(as_db(jump), 2),
            "p999_adjacent_delta_dbfs": round(as_db(reference), 2),
            "seam_rms_change_db_100ms": round(level_change, 2)}


def window(audio, start, end, rate):
    return audio[round(start * rate):round(end * rate)]


def side_to_mid(audio):
    return as_db(rms((audio[:, 0] - audio[:, 1]) / 2) / rms(audio.mean(axis=1)))


def space_stats(a, b, indoor, aperture, rate):
    for stem in ("footsteps", "landmark"):
        require(np.array_equal(a[stem], b[stem]), f"Shared cue changed before master trim ({stem}).")
    stats = {}
    sections = [("yard", 3, 7), ("threshold", 12.90, 14.90),
                ("corridor_closed", 19, 22), ("return", 33, 36)]
    for name, start, end in sections:
        source = window(a["yard"], start, end, rate)
        yard = window(b["yard"], start, end, rate)
        ambience = yard + window(b["corridor"], start, end, rate)
        stats[name] = {
            "seconds": [start, end],
            "a_bed_side_mid_db": round(side_to_mid(source), 2),
            "b_bed_side_mid_db": round(side_to_mid(ambience), 2),
            "b_yard_relative_to_a_db": round(as_db(rms(yard) / rms(source)), 2),
            "b_indoor_weight": round(float(window(indoor, start, end, rate).mean()), 4),
            "b_door_open_fraction": round(float(window(aperture, start, end, rate).mean()), 4),
        }
    inside, outside = stats["corridor_closed"], stats["yard"]
    require(inside["b_bed_side_mid_db"] <= outside["b_bed_side_mid_db"] - 8,
            "Expected a narrower bed in the corridor.")
    require(inside["b_yard_relative_to_a_db"] <= -20, "Closed door did not attenuate the yard.")
    require(abs(stats["return"]["b_yard_relative_to_a_db"]) <= .1, "The yard did not come back.")
    return stats


def transition_stats(name, route, tracks, indoor, aperture, output, rate, settings):
    stats = verify_peak(output, rate, settings)
    z_jump = float(np.max(np.abs(np.diff(indoor))))
    door_jump = float(np.max(np.abs(np.diff(aperture))))
    peak_step = np.max(np.abs(np.diff(tracks["yard"] + tracks["corridor"], axis=0)))
    require(max(z_jump, door_jump) < .001 and peak_step < .047,
            f"Discontinuity in the transition {name}.")
    stats.update({"seconds": len(output) / rate, "max_zone_step_per_sample": z_jump,
                  "max_aperture_step_per_sample": door_jump,
                  "max_ambience_sample_step_dbfs": round(as_db(peak_step), 2)})
    if name == "hold":
        standing = window(indoor, 4, 8, rate)
        require(np.max(np.abs(standing - .5)) < .0001, "Threshold hold drifts.")
        require(np.min(window(aperture, 4, 8, rate)) > .999, "Door drift on the threshold.")
        for stem in ("footsteps", "door"):
            require(not np.any(window(tracks[stem], 4, 8, rate)), f"Repeated cue during hold: {stem}")
        stats["stationary_4_to_8_s"] = {"zone_min": round(float(np.min(standing)), 6),
                                        "zone_max": round(float(np.max(standing)), 6),
                                        "retriggered_cues": 0}
    else:
        peak, end = float(np.max(indoor)), float(indoor[-1])
        require(.50 < peak < .93 and end < .0001, "Fast reversal reached or remained fully inside.")
        require(len(route["door"]) == 2 and not np.any(window(tracks["door"], 1.57, 3.5, rate)),
                "Turning triggered a door cue.")
        stats["maximum_indoor_weight"] = round(peak, 6)
        stats["indoor_weight_at_end"] = round(end, 6)
    return stats
