from similarity import cosine_similarity
from sentence_transformers import SentenceTransformer


# ==================================================
#   
# ==================================================
model = SentenceTransformer("BAAI/bge-m3")


# ==================================================
#   
# ==================================================
sentences = ["DNS는 도메인 이름을 IP 주소로 바꿔준다", "웹사이트 주소를 컴퓨터가 읽는 숫자로 변환하는 시스템", "비밀번호는 길고 복잡하게 만들어야 안전하다"]


embeddings = model.encode(sentences)
A = embeddings[0]
B = embeddings[1]
C = embeddings[2]



if __name__ == "__main__":
    print(cosine_similarity(A, B))
    print(cosine_similarity(A, C))