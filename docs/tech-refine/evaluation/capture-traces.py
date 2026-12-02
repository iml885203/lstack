"""Capture settled Orca worker transcript projections, including all pages.

Orca clips oversized individual blocks; interviews and execution logs preserve
actual question/response text separately. This is evidence capture, not a replay
that pretends to regenerate the same nondeterministic agent output.
"""
import json
from pathlib import Path
import subprocess

ORCA = "/Applications/Orca.app/Contents/Resources/bin/orca"
BASE = Path(__file__).resolve().parent
WORKERS = {
    "creator-part2": "ctx_1abbc7efbc03",
    "creator-firmware": "ctx_0473529e112f",
    "run-A": "ctx_927c78f53ab1",
    "run-B": "ctx_81a50b301d03",
    "run-C": "ctx_3ba533c85849",
    "run-D": "ctx_0239c4af9d98",
    "run-E": "ctx_411e423bac2c",
    "negative-trigger": "ctx_db70e6e6c896",
}

for name, dispatch in WORKERS.items():
    pages = []
    cursor = None
    seen = set()
    for _ in range(100):
        command = [ORCA, "orchestration", "worker-read", "--dispatch", dispatch,
                   "--source", "transcript", "--limit", "200", "--json", "--full"]
        if cursor:
            command += ["--cursor", cursor]
        page = json.loads(subprocess.check_output(command, text=True))
        assert page["ok"], page
        pages.append(page)
        trace = page["result"]["transcript"]
        next_cursor = trace.get("nextCursor")
        if not trace["messages"] or not next_cursor or next_cursor in seen:
            break
        seen.add(next_cursor)
        cursor = next_cursor
    else:
        raise RuntimeError(f"Unexpectedly long transcript for {dispatch}")
    (BASE / "traces" / f"{name}.json").write_text(json.dumps(pages, indent=2) + "\n")
    print(name, sum(len(p["result"]["transcript"]["messages"]) for p in pages), "messages",
          len(pages), "pages")
