"""A short MP3 from a score (MusicXML, MIDI) or a sound file. usage: audio.py <file> <out.mp3> [max seconds]"""
import sys, subprocess, pathlib, tempfile, base64, shutil
src, out = map(pathlib.Path, sys.argv[1:3]); cap = sys.argv[3] if len(sys.argv) > 3 else '150'; sf = '/usr/share/sounds/sf2/FluidR3_GM.sf2'
with tempfile.TemporaryDirectory() as t:
    t = pathlib.Path(t); mid = src; ext = src.suffix.lower(); wav = src
    if ext in ('.musicxml', '.mxl', '.mid', '.midi', '.krn', '.mei'):
        if ext not in ('.mid', '.midi'):
            import verovio
            tk = verovio.toolkit(); tk.loadFile(str(src)); mid = t / 'a.mid'; mid.write_bytes(base64.b64decode(tk.renderToMIDI()))
        wav = t / 'a.wav'; subprocess.run(['fluidsynth', '-ni', '-g', '0.7', '-F', str(wav), '-r', '44100', sf, str(mid)], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=200)
    d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(wav)], stdout=subprocess.PIPE, timeout=60).stdout or 0); fade = max(0, min(d, int(cap)) - 3)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(wav), '-t', cap, '-vn', '-af', f'loudnorm=I=-18,afade=t=out:st={fade}:d=3', '-ac', '1', '-ar', '44100', '-b:a', '56k', str(out)], check=True, timeout=200)
    v = subprocess.run(['ffmpeg', '-hide_banner', '-i', str(out), '-af', 'volumedetect', '-f', 'null', '-'], stderr=subprocess.PIPE, timeout=100).stderr.decode(); import re; m = re.search(r'mean_volume: (-?[\d.]+)', v)
    if not m or float(m.group(1)) < -50: out.unlink(); sys.exit('silent')
    print(round(d), 's, mean volume', m.group(1))
