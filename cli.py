import argparse
from pathlib import Path
import pandas as pd
from .engine import compare_frames
from .report import write_report

def main():
    parser = argparse.ArgumentParser(description="Compare CSV snapshots and report data quality.")
    sub = parser.add_subparsers(dest="command", required=True)
    cmd = sub.add_parser("compare")
    cmd.add_argument("--old", required=True)
    cmd.add_argument("--new", required=True)
    cmd.add_argument("--key", required=True)
    cmd.add_argument("--out", default="reports")
    args = parser.parse_args()
    for path in (args.old, args.new):
        if not Path(path).is_file():
            parser.error(f"Input file not found: {path}")
    try:
        result = compare_frames(pd.read_csv(args.old), pd.read_csv(args.new), args.key)
        html_path, json_path = write_report(result, args.out)
    except (ValueError, pd.errors.ParserError) as exc:
        parser.error(str(exc))
    print(f"Added {len(result.added)} | Removed {len(result.removed)} | "
          f"Changed {len(result.changed)} | Unchanged {result.unchanged_count}")
    print(f"HTML report: {html_path}")
    print(f"JSON summary: {json_path}")

if __name__ == "__main__":
    main()
