"""Local score converter. Run without arguments for file selection and clipboard."""
import argparse
from collections import Counter
from pathlib import Path
import subprocess


def melody(path):
    import mido
    midi = mido.MidiFile(path)
    active = Counter()
    seconds = 0.0
    frames = []
    for msg in midi:
        seconds += msg.time
        end = min(1500, round(seconds * 25))
        if end > len(frames):
            top = max((key[1] for key in active), default=None)
            hz = 0 if top is None else round(440 * 2 ** ((top - 69) / 12))
            while hz and hz < 100:
                hz *= 2
            while hz > 3000:
                hz //= 2
            frames.extend([hz] * (end - len(frames)))
        if end >= 1500:
            break
        if msg.type in ("note_on", "note_off") and msg.channel != 9:
            key = msg.channel, msg.note
            if msg.type == "note_on" and msg.velocity:
                active[key] += 1
            else:
                active[key] -= 1
                if active[key] <= 0:
                    del active[key]
    if not any(frames):
        raise ValueError("No pitched notes in the first minute.")
    from itertools import groupby
    return "M1 " + " ".join(f"{hz}:{40 * len(list(g))}" for hz, g in groupby(frames))


def samples(path):
    try:
        pcm = subprocess.run([
            "ffmpeg", "-nostdin", "-v", "error", "-i", str(path.resolve()),
            "-vn", "-t", "15", "-ac", "1", "-af", "highpass=f=150,lowpass=f=1050",
            "-ar", "2400", "-f", "s8", "pipe:1"
        ], capture_output=True, check=True, timeout=30).stdout
    except FileNotFoundError as e:
        raise ValueError("MP3/WAV requires FFmpeg on PATH.") from e
    if not pcm:
        raise ValueError("Empty clip")
    return "P1 " + " ".join(pcm[i:i+96].ljust(96, b"\0").hex() for i in range(0, len(pcm), 96))


def convert(path):
    ext = path.suffix.lower()
    if ext in (".mid", ".midi"):
        return melody(path)
    if ext in (".wav", ".mp3"):
        return samples(path)
    raise ValueError("Choose MIDI, WAV or MP3.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, nargs="?")
    args = parser.parse_args()
    if args.file:
        print(convert(args.file))
    else:
        import tkinter as tk
        from tkinter import filedialog, messagebox
        window = tk.Tk()
        window.withdraw()
        name = filedialog.askopenfilename(title="Motor music", filetypes=[("Music", "*.mid *.midi *.mp3 *.wav")])
        if name:
            try:
                score = convert(Path(name))
                window.clipboard_clear()
                window.clipboard_append(score)
                window.update()
                messagebox.showinfo("Copied", "In VESC Tool open Music and press Paste. Keep this window open until pasted.")
            except Exception as err:
                messagebox.showerror("Conversion failed", str(err))
        window.destroy()
