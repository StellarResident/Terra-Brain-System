import time

from rag import build_context, ask_llm, LLM_DOWN_MESSAGE
from logger import log_event
from departments import get_department, build_system_prompt
from embed_chunks import load_embeddings
from router import build_centroids, route_by_embedding
from similarity import cosine_similarity
from vector_search import model


# ==================================================
# 역할 0 — 설정
# ==================================================
TOP_COUNT = 3  # 질문 하나에 자료로 넘길 조각 개수 (rag.py와 같은 값)


# ==================================================
# 역할 1 — 조각, 숫자 묶음, 담당별 대표 벡터를 한 번에 준비하는 함수
# ==================================================
def load_brain():
    chunks, embeddings = load_embeddings()
    centroids = build_centroids(chunks, embeddings)
    return chunks, embeddings, centroids


# ==================================================
# 역할 2 — 질문에 가장 알맞은 담당 한 명을 고르는 함수
# ==================================================
def choose_department(question, centroids):
    # 라우터가 돌려준 점수표에서 1등 담당을 고름. 점수표 전체도 같이 돌려줘서
    # 나중에 "점수 차가 작으면 담당 둘을 부르기"(8번)를 붙일 수 있게 함.
    scores = route_by_embedding(question, model, centroids)
    best = max(scores, key=scores.get)
    return best, scores


# ==================================================
# 역할 3 — 한 담당의 문서 조각들 안에서만 상위 몇 개를 찾는 함수
# ==================================================
def search_in_department(question, department, chunks, embeddings, count=TOP_COUNT):
    question_vector = model.encode(question)
    # 그 담당 소속 조각의 번호만 모음 (파일 이름 앞부분이 담당 이름).
    indexes = [i for i, chunk in enumerate(chunks) if get_department(chunk["source"]) == department]
    scored = [(cosine_similarity(question_vector, embeddings[i]), i) for i in indexes]
    scored.sort(reverse=True)
    return [chunks[i] for _, i in scored[:count]]


# ==================================================
# 역할 3-2 — 검색 범위 정책(P3, P4)에 따라 조각을 찾는 함수
# ==================================================
# "global"   (P3): 전체 조각에서 찾음. 담당은 말투(역할 프롬프트)에만 씀. 기준값이 없어 과적합 걱정이 없음.
# "fallback" (P4): 담당 안에서 찾되, 담당 최고 조각이 전체 최고 조각보다 FALLBACK_MARGIN 넘게 약하면
#                  라우터가 틀렸다고 보고 전체에서 찾음. 기준값은 22문항에 맞춘 값이라 새 질문으로 다시 확인할 것.
# "department"(P1): 라우터가 고른 담당 조각 안에서만 찾음. 역할 프롬프트와 자료의 담당이 항상 같음.
#                  대신 라우터가 틀리면 정답 문서를 아예 못 찾음(22문항 중 20개 적중, 놓친 건 A4·A15).
SEARCH_MODE = "fallback"  # 결정 (2026-12-01): P4 (처음 P3·P4 → P1 → 15문항 비교 후 P4로 최종 변경)
FALLBACK_MARGIN = 0.05


def search(question, department, chunks, embeddings, mode=SEARCH_MODE, count=TOP_COUNT):
    question_vector = model.encode(question)
    # 모든 조각의 (점수, 번호)를 높은 순으로 정리해 둠. 두 정책이 같은 표를 씀.
    scored = sorted(
        [(cosine_similarity(question_vector, e), i) for i, e in enumerate(embeddings)], reverse=True
    )
    # 돌려주는 값: (조각 목록, 로그용 정보). 정보 = 담당 밖으로 넘어갔나 / 검색 1등 점수
    if mode == "global":
        return [chunks[i] for _, i in scored[:count]], {"fallback_used": False, "top1_score": float(scored[0][0])}
    own = [(s, i) for s, i in scored if get_department(chunks[i]["source"]) == department]
    if mode == "department":
        top1 = float(own[0][0]) if own else 0.0
        return [chunks[i] for _, i in own[:count]], {"fallback_used": False, "top1_score": top1}
    # 담당 조각이 없거나, 전체 1등이 담당 1등보다 훨씬 점수가 높으면 → 전체에서 찾음.
    if not own or scored[0][0] - own[0][0] > FALLBACK_MARGIN:
        return [chunks[i] for _, i in scored[:count]], {"fallback_used": True, "top1_score": float(scored[0][0])}
    return [chunks[i] for _, i in own[:count]], {"fallback_used": False, "top1_score": float(own[0][0])}


# ==================================================
# 역할 4 — 담당 고르기부터 모델에게 보낼 대화 목록까지 준비하는 함수 (모델 서버는 아직 안 부름)
# ==================================================
def prepare(question, brain, mode=SEARCH_MODE):
    chunks, embeddings, centroids = brain
    start = time.perf_counter()  # 담당 고르기 + 검색에 걸린 시간을 잼 (로그용)
    department, scores = choose_department(question, centroids)
    top_chunks, search_info = search(question, department, chunks, embeddings, mode)
    retrieval_sec = time.perf_counter() - start
    context = build_context(top_chunks)
    messages = [
        {"role": "system", "content": build_system_prompt(department)},
        {"role": "user", "content": f"[자료]\n{context}\n\n질문: {question}"},
    ]
    return {
        "department": department, "scores": scores, "chunks": top_chunks, "messages": messages,
        # 아래 4개는 5단계 로그용 (기존 키는 그대로)
        "router_score": float(scores[department]), "retrieval_sec": retrieval_sec,
        "fallback_used": search_info["fallback_used"], "top1_score": search_info["top1_score"],
    }


# ==================================================
# 역할 4-2 — 질문 1건의 기록을 로그 파일에 남기는 함수 (5단계)
# ==================================================
def write_log(question, result, answer_sec, error):
    # result가 None이면 prepare 단계에서 이미 실패한 것 → 모르는 값은 기본값으로 채움.
    info = result or {}
    try:
        log_event(
            department=info.get("department", "unknown"),
            router_score=info.get("router_score", 0.0),
            retrieval_sec=info.get("retrieval_sec", 0.0),
            answer_sec=answer_sec,
            fallback_used=info.get("fallback_used", False),
            top1_score=info.get("top1_score", 0.0),
            error=error,
            question_len=len(question),  # 원문은 저장하지 않고 글자 수만
        )
    except Exception as e:
        # 로그를 못 써도 답변 기능은 멈추지 않게 함.
        print(f"[로그 기록 실패] {e}")


# ==================================================
# 역할 5 — 질문 하나를 받아 담당 고르기부터 모델의 답까지 만들어 주는 함수
# ==================================================
def answer(question, brain, mode=SEARCH_MODE):
    result, answer_sec, error = None, 0.0, True
    try:
        result = prepare(question, brain, mode)
        start = time.perf_counter()
        reply = ask_llm(result["messages"])
        answer_sec = time.perf_counter() - start
        # ask_llm은 서버가 꺼져 있어도 에러를 던지지 않고 안내 문장을 돌려주므로, 그 문장도 실패로 침.
        error = (reply == LLM_DOWN_MESSAGE)
        return result["department"], reply
    finally:
        # 성공이든 에러든 한 줄을 남김. 에러는 삼키지 않고 그대로 위로 올라감.
        write_log(question, result, answer_sec, error)


if __name__ == "__main__":
    brain = load_brain()
    for question in ["XSS로 쿠키를 훔칠 수 있어?", "파일 권한이 rwxr-xr--이면 그룹은 뭘 할 수 있어?", "큐비트를 측정하면 어떻게 돼?"]:
        result = prepare(question, brain)
        print(f"\n질문: {question}")
        print(f"담당: {result['department']}")
        for chunk in result["chunks"]:
            print(f"  - {chunk['source']} 조각 {chunk['index']}")
