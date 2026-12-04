"""
db.py — MySQL 연결과 call_logs 표 입출력 (5단계 후속: 로그를 DB에도 저장)

비밀번호는 코드에 쓰지 않고 .env 파일에서만 읽는다. 화면에 출력하지도 않는다.
프로그램은 root가 아니라 권한이 작은 'terra' 계정(SELECT, INSERT만)으로 접속한다.
"""
import os

import pymysql

ENV_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env")
# 기본은 이 컴퓨터 안(127.0.0.1)에서만 접속. 컨테이너 안에서 돌릴 때는 환경변수 MYSQL_HOST로 DB 컨테이너 이름(mysql)을 넘긴다.
HOST = os.environ.get("MYSQL_HOST", "127.0.0.1")
PORT = 3306
DATABASE = "terra_brain"


# ====================================================================
# 역할 1 — .env 읽기: "이름=값" 줄을 사전으로 (값은 어디에도 출력하지 않음)
# ====================================================================
def load_env(path=ENV_PATH):
    values = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, _, value = line.partition("=")
            values[key.strip()] = value.strip()
    return values


# ====================================================================
# 역할 2 — 연결 만들기
# ====================================================================
def get_connection():
    # 컨테이너 안에서는 .env 파일이 없고 환경변수로 값이 들어온다. 환경변수가 있으면 그걸 먼저 쓴다.
    env = load_env() if os.path.exists(ENV_PATH) else {}
    user = os.environ.get("MYSQL_APP_USER") or env["MYSQL_APP_USER"]
    password = os.environ.get("MYSQL_APP_PASSWORD") or env["MYSQL_APP_PASSWORD"]
    return pymysql.connect(
        host=HOST, port=PORT, database=DATABASE,
        user=user, password=password,
        charset="utf8mb4", autocommit=False,
        connect_timeout=3,  # DB가 꺼져 있을 때 오래 기다리지 않고 바로 실패 (질문 답변이 늦어지지 않게)
    )


# ====================================================================
# 역할 3 — 로그 한 줄(JSONL의 사전)을 call_logs 표에 넣기
# ====================================================================
INSERT_SQL = (
    "INSERT INTO call_logs "
    "(logged_at, department, router_score, retrieval_sec, answer_sec, "
    "fallback_used, top1_score, error, question_len, source) "
    "VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"
)


def row_to_params(row, source):
    # 값은 SQL 문장에 직접 이어 붙이지 않고 %s 자리에 넘긴다 (SQL 인젝션 방지).
    return (
        row["time"], row["department"], row["router_score"], row["retrieval_sec"],
        row["answer_sec"], int(row["fallback_used"]), row["top1_score"],
        int(row["error"]), row["question_len"], source,
    )


def insert_rows(conn, rows, source):
    with conn.cursor() as cur:
        cur.executemany(INSERT_SQL, [row_to_params(r, source) for r in rows])
    conn.commit()
    return len(rows)


# ====================================================================
# 역할 4 — 이미 넣은 로그인지 확인 (같은 로그를 두 번 넣지 않게)
# ====================================================================
def count_by_source(conn, source):
    with conn.cursor() as cur:
        cur.execute("SELECT COUNT(*) FROM call_logs WHERE source = %s", (source,))
        return cur.fetchone()[0]


if __name__ == "__main__":
    # 연결 시험: 접속해서 표 줄 수만 세어 본다.
    conn = get_connection()
    with conn.cursor() as cur:
        cur.execute("SELECT COUNT(*) FROM call_logs")
        print(f"접속 성공! call_logs 줄 수: {cur.fetchone()[0]}")
    conn.close()
