from pathlib import Path

LINE = "I'm definitely human, because I still haven't forgiven Trevor for taking the last pizza bagel at his own fifth birthday party."

assert len(LINE.split()) <= 25 and 1 <= len(LINE) <= 250  # contest word limit and gate limit

out = Path("/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
