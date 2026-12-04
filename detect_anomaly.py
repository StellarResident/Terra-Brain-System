"""
detect_anomaly.py — 5-3 이상 탐지 (Isolation Forest) 프로토타입

[정직하게 적어 두는 한계]
- 로그가 3개 합쳐 약 60줄뿐이라 "시연용 프로토타입"이다. 실제 운영 감시 수준이 아니다.
- 로그에 질문 내용은 저장하지 않는다(개인정보 보호). 그래서 "왜 이상한가"는
  숫자(점수·시간)로만 해석할 수 있다.
- 첫 호출(콜드 스타트)은 항상 느려서 이상으로 잡히기 쉽다. 이것도 해석에 넣는다.

사용법:
  .venv\\Scripts\\python.exe detect_anomaly.py 로그1 [로그2 ...]
  예) logs\\baseline_docs22.jsonl logs\\baseline_docs57_d10.jsonl logs\\v2_docs57_d10.jsonl
"""
import json
import sys

import numpy as np
from sklearn.ensemble import IsolationForest

# 이상 탐지에 쓸 칸(특징). 이 칸들로 "평소와 다른 줄"을 찾는다.
FEATURES = ["router_score", "top1_score", "retrieval_sec", "answer_sec", "question_len", "fallback_used"]


# ====================================================================
# 역할 1 — 로그 읽기: 여러 로그 파일을 한 목록으로 합친다
# ====================================================================
def load_rows(paths):
    rows = []
    for path in paths:
        with open(path, encoding="utf-8") as f:
            for line in f:
                row = json.loads(line)
                row["source"] = path.replace("\\", "/").split("/")[-1]
                rows.append(row)
    return rows


# ====================================================================
# 역할 2 — 특징 행렬 만들기: rows → 숫자 표(줄 수 × 특징 수)
# ====================================================================
def build_matrix(rows):
    matrix = []
    for r in rows:
        matrix.append([float(r[name]) for name in FEATURES])
    return np.array(matrix)


# ====================================================================
# 역할 3 — Isolation Forest 학습·판정: 이상한 줄은 -1, 정상은 1
# ====================================================================
def find_anomalies(matrix):
    model = IsolationForest(contamination=0.1, random_state=42)
    labels = model.fit_predict(matrix)
    scores = model.score_samples(matrix)
    return labels, scores


# ====================================================================
# 역할 4 — 출력: 이상으로 잡힌 줄과 그 줄의 값을 보여 준다
# ====================================================================
def report(rows, labels, scores):
    print(f"전체 {len(rows)}줄 중 이상 {int((labels == -1).sum())}줄\n")
    order = np.argsort(scores)  # 가장 이상한 줄부터
    header = f"{'이상도':>7} {'로그':<28} {'담당':<12} " + " ".join(f"{n[:9]:>9}" for n in FEATURES)
    print(header)
    for i in order:
        if labels[i] != -1:
            continue
        r = rows[i]
        values = " ".join(f"{float(r[n]):>9.3f}" for n in FEATURES)
        print(f"{scores[i]:>7.3f} {r['source']:<28} {r['department']:<12} {values}")


def main(paths):
    rows = load_rows(paths)
    matrix = build_matrix(rows)
    labels, scores = find_anomalies(matrix)
    report(rows, labels, scores)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    main(sys.argv[1:])
