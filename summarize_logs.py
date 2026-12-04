"""
summarize_logs.py — 운영 로그를 읽어서 요약 표를 보여 주는 스크립트 (5단계 5-2)

사용법:
  .venv\\Scripts\\python.exe summarize_logs.py logs\\baseline_docs22.jsonl
  .venv\\Scripts\\python.exe summarize_logs.py logs\\baseline_docs22.jsonl logs\\baseline_docs57_d10.jsonl
  (로그 파일을 두 개 주면 나란히 비교해서 보여 준다)
"""

import json
import statistics
import sys


# ====================================================================
# 역할 1 — 로그 파일 읽기: 한 줄 = JSON 하나 → 딕셔너리 리스트로 바꾼다
# ====================================================================
def load_log(path):
    rows = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


# ====================================================================
# 역할 2 — 평균: rows에서 key 칸의 값을 모아 평균을 낸다
# ====================================================================
def mean_of(rows, key):
    values = [r[key] for r in rows]  
    return statistics.mean(values)


# ====================================================================
# 역할 3 — 95번째 백분위(p95): "느린 쪽 5%의 경계선" 값 (평균에 안 보이는 느린 기록을 본다)
# ====================================================================
def p95_of(rows, key):
    values = sorted(r[key] for r in rows)
    index = int(len(values) * 0.95)
    return values[min(index, len(values) - 1)]  

# ====================================================================
# 역할 4 — 비율: key 칸이 True인 줄이 전체의 몇 %인가 (폴백 비율, 에러 비율에 씀)
# ====================================================================
def rate_of(rows, key):
    count = sum(r[key] for r in rows)
    return count / len(rows)


# ====================================================================
# 역할 5 — 담당별 호출 수: {"network": 5, "security": 3, ...}
# ====================================================================
def count_by_department(rows):
    counts = {}
    for r in rows:
        d = r["department"]
        counts[d] = counts.get(d, 0) + 1
    return counts


# ====================================================================
# 역할 6 — 출력: 위 함수들이 비어 있으면 "미구현"이라고 보여 준다
# ====================================================================
def fmt(value, digits=3, percent=False):
    if value is None:
        return "미구현"
    if percent:
        return f"{value * 100:.1f}%"
    return f"{value:.{digits}f}"


def build_table(rows):
    return {
        "줄 수": len(rows),
        "검색 시간 평균(초)": fmt(mean_of(rows, "retrieval_sec")),
        "검색 시간 p95(초)": fmt(p95_of(rows, "retrieval_sec")),
        "답 생성 평균(초)": fmt(mean_of(rows, "answer_sec"), 2),
        "답 생성 p95(초)": fmt(p95_of(rows, "answer_sec"), 2),
        "라우터 점수 평균": fmt(mean_of(rows, "router_score")),
        "검색 1등 점수 평균": fmt(mean_of(rows, "top1_score")),
        "폴백 비율": fmt(rate_of(rows, "fallback_used"), percent=True),
        "에러 비율": fmt(rate_of(rows, "error"), percent=True),
        "담당별 호출 수": count_by_department(rows) or "미구현",
    }


def main(paths):
    tables = [(p, build_table(load_log(p))) for p in paths]
    names = [p.split("\\")[-1].split("/")[-1] for p, _ in tables]
    keys = list(tables[0][1].keys())
    print(f"{'항목':<20}" + "".join(f"{n:>34}" for n in names))
    for k in keys:
        cells = "".join(f"{str(t[k]):>34}" for _, t in tables)
        print(f"{k:<20}{cells}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("사용법: python summarize_logs.py 로그파일 [비교할 로그파일]")
        sys.exit(1)
    main(sys.argv[1:])
