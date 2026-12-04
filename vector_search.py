from embed_chunks import load_embeddings
from sentence_transformers import SentenceTransformer
from similarity import cosine_similarity
import numpy as np


# ==================================================
# 역할 1 — 질문을 숫자로 바꿔주는 모델 불러오기
# ==================================================
# 조각을 숫자로 바꿀 때 쓴 모델과 "반드시 같은 모델"이어야 점수 비교가 의미가 있음.
model = SentenceTransformer("BAAI/bge-m3")


# ==================================================
# 역할 2 — 질문과 조각 전부의 코사인 유사도 점수를 구하는 함수
# ==================================================
def score_chunks(question, embeddings):
    question_vec = model.encode(question)
    scores = []
    for i in range(len(embeddings)):
        score = cosine_similarity(question_vec, embeddings[i])
        scores.append(score)
    # i번째 점수는 i번째 조각의 점수 — 저장할 때 맞춰 둔 순서 짝이 여기서 쓰임.
    return scores


# ==================================================
# 역할 3 — 점수가 높은 순으로 상위 몇 개의 번호를 뽑는 함수
# ==================================================
def pick_top(scores, count=3):
    # argsort는 "작은 점수부터 원래 몇 번째였는지" 번호를 알려줌 → 뒤집어서 큰 점수부터 가져옴.
    order = np.argsort(scores)
    return order[::-1][:count]


# ==================================================
# 역할 4 — 뽑힌 조각을 출처와 점수와 함께 보여주는 함수
# ==================================================
def show_results(chunks, scores, top):
    for i in top:
        print(f"출처: {chunks[i]['source']}, 조각: {chunks[i]['index']}, 점수: {round(float(scores[i]), 3)}")
        print(f"내용: {chunks[i]['text'][:60]}...\n")


# ==================================================
# 역할 5 — 질문을 계속 받아서 검색하는 메인 반복문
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
        scores = score_chunks(question, embeddings)
        top = pick_top(scores)
        show_results(chunks, scores, top)


if __name__ == "__main__":
    main()
