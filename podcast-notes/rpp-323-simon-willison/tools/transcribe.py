"""Transcribe an MP3 with faster-whisper, writing timestamped lines as it goes."""
import sys, time
import numpy as np
from faster_whisper import WhisperModel

audio, out_path = sys.argv[1], sys.argv[2]
model = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=4)
prompt = ("Real Python Podcast with Christopher Bailey and Simon Willison. "
          "Python Software Foundation, PSF, PyPI, PyCon, Datasette, Datasette Lite, "
          "Pyodide, WebAssembly, WASM, shot-scraper, LLM CLI, cookiecutter, "
          "Claude Code, Codex, GPT, Anthropic, OpenAI, NICAR, Stack Overflow, Laravel Cloud.")
audio_arr = np.fromfile(audio, dtype=np.int16).astype(np.float32) / 32768.0
segs, info = model.transcribe(audio_arr, beam_size=1, vad_filter=True, initial_prompt=prompt)
t0 = time.time()
with open(out_path, "w") as f:
    for s in segs:
        m, sec = divmod(int(s.start), 60); h, m = divmod(m, 60)
        f.write(f"[{h:02d}:{m:02d}:{sec:02d}] {s.text.strip()}\n"); f.flush()
print(f"done in {time.time()-t0:.0f}s, audio {info.duration:.0f}s")
