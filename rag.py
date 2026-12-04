# 참고: 이 파일에서 지금 실제로 쓰이는 것은 build_context, ask_llm, LLM_DOWN_MESSAGE (terra_brain.py가 가져다 씀).
# SYSTEM_PROMPT, retrieve, build_messages, answer, main 은 3단계 때 만든 단독 실행용 옛 흐름이고,
# 현재 질문 흐름(담당 선택 → 담당별 지시문)은 terra_brain.py 와 departments.py 에 있다. 학습 기록으로 남겨 둠.

import json
import os
import urllib.error
import urllib.request

from embed_chunks import load_embeddings
from vector_search import score_chunks, pick_top


# ==================================================
# 역할 0 — 설정 (AI에게 주는 규칙, 서버 주소)
# ==================================================
# 이 지시문은 직접 쓴 것. 4단계에서 담당자(네트워크/보안/시스템)가 늘어나면
# 이 한 줄만 담당마다 바꿔 끼우면 되므로 함수 안에 박지 않고 맨 위에 둠.
SYSTEM_PROMPT = (
    "너는 테라브레인의 시스템을 지원하는 도우미야. "
    "아래 [자료]에 있는 내용만 사용해서 답해. "
    "자료에 없으면 자료에 없어서 답변 불가라고 답해. "
    "답 끝에는 인용 형식으로 출처를 적어. "
    "답변 불가면 출처는 적지마."
)

# WSL에서 켜둔 llm_server.py의 주소. 127.0.0.1 = 이 컴퓨터 안.
# 컨테이너 안에서 돌릴 때는 환경변수 LLM_URL로 서버 주소를 바꿔 끼울 수 있다 (기본값은 그대로).
LLM_URL = os.environ.get("LLM_URL", "http://127.0.0.1:8765/generate")
TOP_COUNT = 3  # 질문 하나에 자료로 넘길 조각 개수


# ==================================================
# 역할 1 — 질문과 가장 비슷한 조각 상위 몇 개를 찾는 함수
# ==================================================
def retrieve(question, chunks, embeddings, count=TOP_COUNT):
    # 2단계에서 만든 벡터 검색을 그대로 가져다 씀: 점수 매기기 → 높은 순 번호 뽑기.
    scores = score_chunks(question, embeddings)
    top = pick_top(scores, count)
    # 번호(i)로 조각 딕셔너리를 꺼냄. 저장할 때 맞춘 순서 짝이 여기서 쓰임.
    return [chunks[i] for i in top]


# ==================================================
# 역할 2 — 뽑힌 조각을 "[출처: 파일 조각 N] 내용" 글로 이어 붙이는 함수
# ==================================================
def build_context(top_chunks):
    lines = []
    for chunk in top_chunks:
        # 출처 꼬리표를 조각 앞에 붙여둬야 AI가 답 끝에 그대로 베껴서 인용할 수 있음.
        lines.append(f"[출처: {chunk['source']} 조각 {chunk['index']}] {chunk['text']}")
    return "\n".join(lines)


# ==================================================
# 역할 3 — 지시문 + 자료 + 질문을 서버가 받는 대화 목록으로 묶는 함수
# ==================================================
def build_messages(question, context):
    # system = AI가 지킬 규칙, user = 이번에 처리할 일(자료와 질문).
    # 규칙과 자료를 칸으로 나눠 두면 자료에 섞인 문장이 규칙을 덮어쓰기 어려워짐.
    user_text = f"[자료]\n{context}\n\n질문: {question}"
    return [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_text},
    ]


# ==================================================
# 역할 4 — 서버에 대화 목록을 보내고 답을 받아오는 함수
# ==================================================
# 서버 연결 실패 때 답 대신 돌려주는 문장. terra_brain.py가 "이 답은 실패"라고 알아보는 데도 씀.
LLM_DOWN_MESSAGE = "(모델 서버에 연결할 수 없어요. WSL에서 llm_server.py가 켜져 있는지 확인해 주세요.)"


def ask_llm(messages, max_new_tokens=500):  # 300에서 늘림(2026-12-04): 긴 설명 답이 출처 줄 앞에서 잘리던 문제
    body = json.dumps({"messages": messages, "max_new_tokens": max_new_tokens}).encode("utf-8")
    request = urllib.request.Request(
        LLM_URL, data=body, headers={"Content-Type": "application/json; charset=utf-8"}
    )
    try:
        with urllib.request.urlopen(request, timeout=180) as response:
            return json.load(response)["reply"]
    except urllib.error.URLError:
        # 서버가 안 켜져 있을 때 어려운 에러 대신 할 일을 알려줌.
        return LLM_DOWN_MESSAGE


# ==================================================
# 역할 5 — 질문 하나를 받아서 답까지 만들어주는 총괄 함수
# ==================================================
def answer(question, chunks, embeddings):
    top_chunks = retrieve(question, chunks, embeddings)
    context = build_context(top_chunks)
    messages = build_messages(question, context)
    return ask_llm(messages)


# ==================================================
# 메인 — 질문을 계속 받아서 답을 보여주는 반복문
# ==================================================
def main():
    chunks, embeddings = load_embeddings()
    while True:
        question = input("질문을 입력하세요 (종료하려면 'exit' 또는 'q' 입력): ").strip()
        if question.lower() == "exit" or question.lower() == "q":
            break
        if question == "":
            print("질문을 입력해주세요.\n")
            continue
        print(answer(question, chunks, embeddings), "\n")


if __name__ == "__main__":
    main()
