"""
logger.py — Terra Brain 운영 로그 (5단계 5-1)

질문 하나를 처리할 때마다 logs/terra_brain.jsonl 에 "한 줄"을 덧붙여 쓴다.
(JSONL = 한 줄에 JSON 하나. 나중에 MySQL에 넣거나 이상 탐지에 쓴다.)

원칙: 질문 원문은 저장하지 않는다. 글자 수(question_len)만 남긴다.
      (질문에 비밀번호·개인정보가 섞여도 로그에 남지 않게 하려고)
"""

import json
import os
import time

# ====================================================================
# 역할 1 — 설정: 로그를 어디에 쓸지
# ====================================================================
LOG_PATH = "logs/terra_brain.jsonl"


# ====================================================================
# 역할 2 — 한 줄 쓰기: 질문 1건의 기록을 파일 맨 끝에 덧붙인다
# ====================================================================
def log_event(department, router_score, retrieval_sec, answer_sec,
              fallback_used, top1_score, error, question_len):
    record = {
        "time": time.strftime("%Y-%m-%d %H:%M:%S"),
        "department": department,
        # float()로 감싸는 이유: numpy 숫자는 JSON으로 바로 못 써서 에러가 남
        "router_score": round(float(router_score), 4),   # 라우터 확신도 (낮으면 애매한 질문)
        "retrieval_sec": round(float(retrieval_sec), 2),
        "answer_sec": round(float(answer_sec), 2),
        "fallback_used": bool(fallback_used),            # P4: 담당 밖(전체)으로 넘어갔나
        "top1_score": round(float(top1_score), 4),       # 검색 1등 점수 (낮으면 자료에 없는 질문)
        "error": error,
        "question_len": question_len,             # 원문 대신 글자 수만
    }

    # logs/ 폴더가 없으면 만든다 (이미 있어도 에러 안 남)
    os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)

    # "a" = 덧붙이기. 한 줄에 JSON 하나. 한글이 깨지지 않게 ensure_ascii=False
    with open(LOG_PATH, "a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")

    # 파일에 먼저 남긴 뒤 DB에도 남긴다 (DB가 꺼져 있어도 파일 기록은 안전함)
    write_to_db(record)


# ====================================================================
# 역할 3 — DB에도 한 줄 쓰기: MySQL call_logs 표에 같은 기록을 넣는다
# ====================================================================
DB_ENABLED = True  # False로 바꾸면 DB에는 쓰지 않고 파일에만 남긴다


def write_to_db(record):
    if not DB_ENABLED:
        return
    try:
        import db  # 여기서 불러오는 이유: DB 패키지가 없어도 로그 파일 기능은 돌아가게
        conn = db.get_connection()
        try:
            # source = 로그 파일 이름. 실제 질문은 "terra_brain.jsonl", 평가 실행은 지정한 로그 이름
            db.insert_rows(conn, [record], os.path.basename(LOG_PATH))
        finally:
            conn.close()
    except Exception as e:
        # DB가 꺼져 있거나 접속이 안 돼도 답변 기능은 멈추지 않게 함. (비밀번호는 출력되지 않음)
        print(f"[DB 기록 실패] {type(e).__name__}: {e}")
