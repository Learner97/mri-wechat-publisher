"""Read-only style summary. History supplies writing examples only, never scientific facts."""
import argparse
import json
from pathlib import Path


def scan(path, history=False):
    article = json.loads(path.read_text(encoding="utf-8-sig"))
    summary = {"title": article["title"], "digest": article["digest"]}
    for section in article["sections"]:
        blocks = section["blocks"]
        paragraphs = [(i, b["text"]) for i, b in enumerate(blocks) if b["type"] == "paragraph"]
        if section["id"] == "results":
            heads = [b["text"] for b in blocks if b["type"] == "subheading"]
            summary["结果小标题"] = heads[:2] if history else heads
        if history:
            continue
        if section["id"] in ("overview", "closing"):
            summary[section["heading"]] = [len(t) for _, t in paragraphs]
        for i, text in paragraphs:
            if len(text) >= 160:
                summary.setdefault("较长段落_节及块下标", []).append([section["id"], i, len(text)])
    return summary


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("article", type=Path)
    parser.add_argument("--history", type=Path, nargs="*", default=[])
    args = parser.parse_args()
    history = dict.fromkeys(p.resolve() for p in args.history if p.is_file() and p.resolve() != args.article.resolve())
    print(json.dumps({"本稿": scan(args.article), "仅对照句式": [scan(p, True) for p in list(history)[:5]]},
                     ensure_ascii=False))
