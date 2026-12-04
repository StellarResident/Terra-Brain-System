"""
run_baseline.py — 같은 연습 질문 25개를 돌려서 운영 로그를 쌓는 스크립트 (5단계)

사용법:  .venv\\Scripts\\python.exe run_baseline.py logs\\baseline_docs22.jsonl
  - 로그 파일 이름을 직접 정한다. (자료가 늘기 전/후를 섞지 않으려고 이름에 상태를 적는다)
  - 이미 있는 파일 이름이면 멈춘다. (실수로 기록을 섞거나 덮어쓰지 않게)
  - 모델 서버(WSL의 llm_server.py)가 켜져 있어야 한다.
"""

import json
import os
import sys

import logger
from terra_brain import load_brain, answer

# ====================================================================
# 역할 1 — 설정: 질문 25개가 들어 있는 파일
# ====================================================================
QUESTIONS_PATH = "eval_questions.json"


# ====================================================================
# 역할 2 — 질문을 하나씩 돌린다 (로그는 answer()가 알아서 남김)
# ====================================================================
def main(log_path, questions_path=QUESTIONS_PATH):
    if os.path.exists(log_path):
        print(f"이미 있는 파일이에요: {log_path}\n다른 이름을 쓰거나, 지워도 되면 직접 지운 뒤 다시 실행하세요.")
        sys.exit(1)

    logger.LOG_PATH = log_path  # 이 실행의 로그를 지정한 파일에 쌓음
    brain = load_brain()
    questions = json.load(open(questions_path, encoding="utf-8"))

    results = []  # 사람이 답을 읽고 맞는지 판정할 수 있게 답 내용도 따로 모아 둠
    for item in questions:
        department, reply = answer(item["q"], brain)
        print(f"{item['no']:>4} | 정답 담당 {str(item['gold']):<9} | 고른 담당 {department:<9} | 답 {len(reply)}자")
        results.append({"no": item["no"], "q": item["q"], "gold": item["gold"], "department": department, "reply": reply})

    # 답 내용은 로그(질문 원문을 남기지 않는 원칙)와 달리 평가용 질문의 답이라 따로 저장함. logs/는 GitHub에 안 올라감.
    answers_path = log_path.replace(".jsonl", "") + "_answers.json"
    with open(answers_path, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=1)

    print(f"\n끝. 기록: {log_path}\n답 내용: {answers_path}")


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        print("사용법: python run_baseline.py 로그파일 [질문파일]\n예: python run_baseline.py logs\\v2_docs57_d10.jsonl eval_questions_v2.json")
        sys.exit(1)
    main(*sys.argv[1:])
