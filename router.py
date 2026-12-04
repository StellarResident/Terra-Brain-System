from departments import DEPARTMENTS, get_department
from embed_chunks import load_embeddings
from similarity import cosine_similarity


# ==================================================
# 역할 1 — 질문에 담당 키워드가 몇 개 들어 있는지 세는 함수
# ==================================================
def keyword_scores(question):
    scores = {}
    # 질문에 담당 키워드가 몇 개 들어 있는지 세서
    # {"network": 0, "security": 1, "system": 0, "ai": 0, "quantum": 0} 모양으로 돌려주기
    for department, info in DEPARTMENTS.items():
        score = 0
        for word in info["keywords"]:
            if word.lower() in question.lower():
                score += 1
        scores[department] = score
    return scores


# ==================================================
# 역할 2 — 점수표에서 1등 담당들을 전부 고르는 함수
# ==================================================
def pick_departments(scores):
    # 점수가 가장 높은 담당의 이름을 리스트로 돌려주기 (동점이면 전부)
    # 전부 0점이면 빈 리스트 []
    top = max(scores.values())
    # 전부 0점이면 0점 담당 5명이 전부 "1등"이 되어버리므로, 먼저 걸러서 빈 리스트를 돌려줌.
    if top == 0:
        return []
    winners = []
    for department, score in scores.items():
        if score == top:
            winners.append(department)
    return winners


# ==================================================
# 역할 3 — 담당별 대표 벡터(조각 벡터의 평균)를 만드는 함수
# ==================================================
def build_centroids(chunks, embeddings):
    # chunks: 조각 목록 (각각 "source" 파일 이름이 있음)
    # embeddings: (조각 개수, 1024) 숫자 묶음. i번째 줄이 i번째 조각
    # 돌려줄 것: {"network": 1024개 숫자, "security": ..., ...}
    # 1단계: 담당별로 "몇 번째 조각들이 그 담당 소속인지" 줄 번호를 모음
    rows = {}
    for index, chunk in enumerate(chunks):
        department = get_department(chunk["source"])
        rows.setdefault(department, []).append(index)
    # 2단계: 그 줄들의 숫자를 뽑아서 평균(axis=0: 줄들을 세로로 합쳐 평균) → 담당당 1024개 숫자
    centroids = {}
    for department, indexes in rows.items():
        centroids[department] = embeddings[indexes].mean(axis=0)
    return centroids


# ==================================================
# 역할 4 — 질문과 담당별 대표 벡터의 코사인 유사도를 재는 함수
# ==================================================
def embedding_scores(question_vector, centroids):
    scores = {}
    # question_vector: 질문을 숫자로 바꾼 1024개 숫자
    # centroids: build_centroids가 돌려준 {"network": ..., ...}
    # 돌려줄 것: {"network": 0.61, "security": 0.48, ...}  (담당별 코사인 유사도)
    for department, centroid in centroids.items():
        scores[department] = cosine_similarity(question_vector, centroid)
    return scores


# ==================================================
# 역할 5 — 질문 글을 받아 임베딩 점수표를 돌려주는 함수
# ==================================================
def route_by_embedding(question, model, centroids):
    # question: 질문 글
    # model: 질문을 숫자로 바꿀 모델 (밖에서 한 번만 불러서 넘겨줌)
    # 돌려줄 것: embedding_scores의 결과 (담당별 점수표)
    question_vector = model.encode(question)
    return embedding_scores(question_vector, centroids)


if __name__ == "__main__":
    tests = [
        {"network": 0, "security": 0, "system": 1, "ai": 0, "quantum": 0},
        {"network": 0, "security": 0, "system": 0, "ai": 0, "quantum": 0},
        {"network": 2, "security": 1, "system": 0, "ai": 0, "quantum": 0},
        {"network": 0, "security": 1, "system": 1, "ai": 0, "quantum": 0},
    ]
    for t in tests:
        print(pick_departments(t))
    print(pick_departments(keyword_scores("리눅스에서 방화벽 규칙은 어떻게 써?")))