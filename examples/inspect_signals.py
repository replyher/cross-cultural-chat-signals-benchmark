#!/usr/bin/env python3
"""Zero-dependency helper to filter and inspect ReplyHer's Cross-Cultural Messaging Signals Benchmark (v1.0)."""
import json
import pathlib
import sys

DATA_FILE = pathlib.Path(__file__).resolve().parent.parent / "data" / "cross-cultural-chat-signals-v1.json"


def main() -> None:
    payload = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    signals = payload.get("pragmaticSignals", [])
    query = sys.argv[1].lower() if len(sys.argv) > 1 else ""
    matches = [
        s for s in signals
        if not query
        or query in s.get("locale", "").lower()
        or query in s.get("regions", "").lower()
        or query in s.get("read_receipt_term", "").lower()
    ]
    print(f"Dataset: {payload.get('name')} | Profiles matched: {len(matches)}/{len(signals)}")
    for s in matches:
        print(f"- [{s['locale']}] {s['regions']} ({s['platforms']}): {s['read_receipt_term']} | {s['short_reply_cue']}")


if __name__ == "__main__":
    main()
