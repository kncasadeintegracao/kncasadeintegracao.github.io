import json, traceback
try:
    from faster_whisper import WhisperModel
    m = WhisperModel("small", device="cpu", compute_type="int8")
    segs, _ = m.transcribe("_tmp/a.ogg", language="pt", word_timestamps=True, vad_filter=True)
    out = [{"s": s.start, "e": s.end, "t": s.text, "w": [[w.start, w.end, w.word] for w in s.words]} for s in segs]
    json.dump(out, open("_tmp/tr.json", "w"), ensure_ascii=False, indent=0)
except Exception:
    open("_tmp/tr.json", "w").write("ERRO\n" + traceback.format_exc())
