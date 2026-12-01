"""words.csv -> quiz.html

단어를 추가하려면 words.csv에 행을 넣고 다시 실행하세요:
    python3 vocab/build.py
열: word, meaning, pos(품사), chapter(범위 이름, 예: Ch.1 또는 기출보카 Day1)
"""
import csv
import json
from pathlib import Path

here = Path(__file__).parent
with open(here / "words.csv", newline="", encoding="utf-8") as f:
    rows = [r for r in csv.DictReader(f) if r["word"].strip()]

seen = set()
words = []
for r in rows:
    w = r["word"].strip()
    if w in seen:
        raise SystemExit(f"중복 단어: {w}")
    seen.add(w)
    words.append({"w": w, "m": r["meaning"].strip(), "p": r["pos"].strip(), "c": r["chapter"].strip()})

data = json.dumps(words, ensure_ascii=False).replace("<", "\\u003c")
template = (here / "quiz.template.html").read_text(encoding="utf-8")
(here / "quiz.html").write_text(template.replace("__WORDS__", data), encoding="utf-8")
print(f"quiz.html: {len(words)}개 단어")
