def main():
    import mido
    import tempfile
    from pathlib import Path
    import subprocess
    from music import convert

    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / 'test.mid'
        mid = mido.MidiFile()
        t = mid.add_track()
        t.append(mido.Message('note_on', note=69))
        t.append(mido.Message('note_on', note=72, channel=1, time=480))
        t.append(mido.Message('note_off', note=72, channel=1, time=480))
        t.append(mido.Message('note_off', note=69, time=480))
        mid.save(p)
        assert convert(p) == 'M1 440:480 523:520 440:520', convert(p)
        print('MIDI OK')
        for ext in ('.wav', '.mp3'):
            f = p.with_suffix(ext)
            subprocess.run(['ffmpeg','-v','error','-f','lavfi','-i','sine=frequency=440:duration=1',str(f)],check=True)
            kind,*frames=convert(f).split()
            assert kind=='P1' and len(frames)==25
            assert all(len(bytes.fromhex(frame))==96 and any(bytes.fromhex(frame)) for frame in frames)
            print(ext, 'OK')


if __name__ == "__main__":
    main()
