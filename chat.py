"""
chat.py — Terra Brain 대화 진입점 (터미널에서 질문하고 답 받기)

사용법
  내 PC에서:     .venv\\Scripts\\python.exe chat.py
  컨테이너에서:  docker compose run --rm app python chat.py
  (두 경우 모두 모델 서버(WSL의 llm_server.py)가 켜져 있어야 답이 나온다.)

끝내려면 exit 또는 q 를 입력한다.
"""
from terra_brain import load_brain, answer

# ====================================================================
# 역할 0 — 설정
# ====================================================================
MAX_QUESTION_LEN = 500  # 너무 긴 질문은 받지 않는다 (서버가 느려지는 공격 A4를 조금 막음)
EXIT_WORDS = ("exit", "q")


# ====================================================================
# 역할 1 — 질문 반복문
# ====================================================================
def run_chat(brain):
    while True:
        question = input("\n질문> ").strip()
        if question.lower() in EXIT_WORDS:
            break
        if question == "":
            continue
        if len(question) > MAX_QUESTION_LEN:
            print(f"질문이 너무 길어요. {MAX_QUESTION_LEN}자 이하로 줄여 주세요. (지금 {len(question)}자)")
            continue
        department, reply = answer(question, brain)
        print(f"\n[담당: {department}]\n{reply}")


# ====================================================================
# 역할 2 — 시작과 마무리
# ====================================================================
def main():
    print("Terra Brain을 준비하는 중... (처음엔 모델을 불러와서 조금 걸려요)")
    brain = load_brain()
    print("준비 완료! 질문을 입력하세요. (종료: exit 또는 q)")
    try:
        run_chat(brain)
    except (KeyboardInterrupt, EOFError):
        # Ctrl+C 또는 입력이 끊겼을 때 에러 대신 조용히 끝냄
        pass
    print("\n안녕히 가세요.")


if __name__ == "__main__":
    main()
