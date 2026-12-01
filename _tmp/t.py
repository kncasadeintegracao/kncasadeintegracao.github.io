import json, traceback
try:
    from faster_whisper import WhisperModel
    import subprocess, numpy as np
    raw = subprocess.run(["ffmpeg","-v","error","-i","_tmp/a.ogg","-f","s16le","-ac","1","-ar","16000","-"],capture_output=True,check=True).stdout
    audio = np.frombuffer(raw, np.int16).astype(np.float32)/32768
    m = WhisperModel("medium", device="cpu", compute_type="int8")
    segs, _ = m.transcribe(audio, language="pt", word_timestamps=True, vad_filter=True)
    out = [{"s": s.start, "e": s.end, "t": s.text, "w": [[w.start, w.end, w.word] for w in s.words]} for s in segs]
    json.dump(out, open("_tmp/tr.json", "w"), ensure_ascii=False, indent=0)
except Exception:
    open("_tmp/tr.json", "w").write("ERRO\n" + traceback.format_exc())
