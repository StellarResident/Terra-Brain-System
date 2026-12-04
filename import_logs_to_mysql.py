"""
import_logs_to_mysql.py — logs/*.jsonl 파일을 MySQL call_logs 표에 넣는다.

사용법:
  .venv\\Scripts\\python.exe import_logs_to_mysql.py logs\\baseline_docs22.jsonl [로그2 ...]
같은 로그 파일을 두 번 넣지 않는다(이미 있으면 건너뜀).
"""
import json
import os
import sys

from db import count_by_source, get_connection, insert_rows


def load_log(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def main(paths):
    conn = get_connection()
    try:
        for path in paths:
            source = os.path.basename(path)
            if count_by_source(conn, source) > 0:
                print(f"건너뜀: {source} (이미 DB에 있음)")
                continue
            rows = load_log(path)
            print(f"{source}: {insert_rows(conn, rows, source)}줄 저장")
    finally:
        conn.close()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    main(sys.argv[1:])
