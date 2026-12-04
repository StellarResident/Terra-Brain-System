import json
import os

import numpy as np
from sentence_transformers import SentenceTransformer

from chunker import build_chunks


# ==================================================
# 역할 0 — 경로와 모델 이름을 한곳에 모아둔 설정
# ==================================================
# 이 파일이 있는 폴더를 기준으로 삼아서, 어느 위치에서 실행해도 같은 곳을 가리키게 함.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOCS_FOLDER = os.path.join(BASE_DIR, "docs")
DATA_FOLDER = os.path.join(BASE_DIR, "data")

# 조각 목록과 숫자 묶음은 "같은 순서"로 짝을 이루므로 항상 한 쌍으로 저장함.
EMBEDDINGS_PATH = os.path.join(DATA_FOLDER, "chunk_embeddings.npy")
CHUNKS_PATH = os.path.join(DATA_FOLDER, "chunks.json")

MODEL_NAME = "BAAI/bge-m3"

# 문서 파일 이름 → 사람이 읽는 제목. 새 문서를 추가하면 여기에도 한 줄 추가할 것.
# (빠뜨려도 동작은 함: 그땐 파일 이름이 제목으로 쓰임)
TITLES = {
    "network_dns.txt": "네트워크 DNS",
    "network_tcp.txt": "네트워크 TCP와 UDP",
    "network_dhcp.txt": "네트워크 DHCP",
    "network_nat.txt": "네트워크 NAT",
    "network_firewall.txt": "네트워크 방화벽",
    "network_subnet.txt": "네트워크 서브넷",
    "security_https.txt": "보안 HTTPS",
    "security_password.txt": "보안 비밀번호 저장",
    "security_encryption.txt": "보안 암호화",
    "security_sql_injection.txt": "보안 SQL 인젝션",
    "security_xss.txt": "보안 XSS",
    "system_linux_permission.txt": "시스템 리눅스 파일 권한",
    "system_linux_process.txt": "시스템 리눅스 프로세스",
    "system_cron.txt": "시스템 cron 예약 작업",
    "system_log.txt": "시스템 로그",
    "ai_embedding.txt": "AI 임베딩",
    "ai_rag.txt": "AI RAG",
    "ai_hallucination.txt": "AI 환각",
    "ai_quantization.txt": "AI 모델 양자화",
    "quantum_qubit.txt": "양자 컴퓨팅 큐비트",
    "quantum_computer.txt": "양자 컴퓨팅 양자 컴퓨터",
    "quantum_crypto.txt": "양자 컴퓨팅 양자내성암호",
    # ---- 2026-12-02 추가 (AI 초안, 개발자 검수 완료) ----
    # 제목은 조각 앞에 붙어서 임베딩에 들어감 → 기존 문서처럼 "한글 담당 이름 + 주제" 규칙을 지킬 것.
    "network_http.txt": "네트워크 HTTP",
    "network_osi.txt": "네트워크 OSI 7계층",
    "network_routing.txt": "네트워크 라우팅",
    "security_csrf.txt": "보안 CSRF",
    "security_authentication.txt": "보안 인증과 인가",
    "security_phishing.txt": "보안 피싱과 사회공학",
    "ai_transformer.txt": "AI 트랜스포머",
    "ai_overfitting.txt": "AI 과적합",
    "ai_prompt.txt": "AI 프롬프트",
    "ai_machine_learning.txt": "AI 머신러닝",
    "ai_deep_learning.txt": "AI 딥러닝",
    "system_filesystem.txt": "시스템 리눅스 디렉터리 구조",
    "system_ssh.txt": "시스템 SSH",
    "system_package.txt": "시스템 패키지 관리",
    "quantum_algorithm.txt": "양자 컴퓨팅 양자 알고리즘",
    "quantum_error.txt": "양자 컴퓨팅 오류 정정",
    "quantum_application.txt": "양자 컴퓨팅 응용",
    "database_db_basics.txt": "데이터베이스 개념",
    "database_sql_basics.txt": "데이터베이스 SQL 기초",
    "database_join.txt": "데이터베이스 JOIN",
    "database_index.txt": "데이터베이스 인덱스",
    "programming_list_tuple.txt": "프로그래밍 파이썬 리스트와 튜플",
    "programming_dict_set.txt": "프로그래밍 파이썬 딕셔너리와 집합",
    "programming_functions.txt": "프로그래밍 파이썬 함수",
    "programming_exceptions.txt": "프로그래밍 파이썬 예외 처리",
    "programming_thread_process.txt": "프로그래밍 프로세스와 스레드",
    "algorithm_time_complexity.txt": "알고리즘 시간 복잡도",
    "algorithm_hash_table.txt": "알고리즘 해시 테이블",
    "algorithm_binary_search.txt": "알고리즘 이진 탐색",
    "algorithm_bfs.txt": "알고리즘 BFS 너비 우선 탐색",
    "cloud_cloud_basics.txt": "클라우드 개념",
    "cloud_ec2.txt": "클라우드 AWS EC2",
    "cloud_s3.txt": "클라우드 AWS S3",
    "cloud_iam_basics.txt": "클라우드 AWS IAM",
    "cloud_scaling.txt": "클라우드 확장과 오토 스케일링",
    "devops_git_basics.txt": "데브옵스 Git 기초",
    "devops_docker_basics.txt": "데브옵스 Docker 기초",
    "devops_docker_image_container.txt": "데브옵스 Docker 이미지와 컨테이너",
    "devops_ci_cd.txt": "데브옵스 CI/CD",
    "devops_deploy_strategies.txt": "데브옵스 무중단 배포 전략",
}


# ==================================================
# 역할 1 — 조각 앞에 붙일 문서 제목을 알려주는 함수
# ==================================================
def get_title(source):
    # 제목 목록에 없으면 파일 이름(.txt 뺀 것)으로 대신함.
    return TITLES.get(source, source.replace(".txt", ""))


# ==================================================
# 역할 2 — 조각 전부를 숫자 묶음으로 바꾸는 함수
# ==================================================
def embed_chunks(chunks, model):
    # 조각 글 앞에 "[문서 제목]"을 붙여서 숫자로 바꿈. 문단만 떼어 놓으면 "이게 무슨 문서의
    # 이야기인지"를 잃어서 검색이 흔들렸기 때문. 제목은 숫자 계산에만 쓰고 저장하는 글(text)은
    # 그대로 둠 → AI에게 보여주는 자료에는 제목이 섞이지 않음. 순서는 chunks와 똑같이 유지됨.
    texts = [f"[{get_title(chunk['source'])}] {chunk['text']}" for chunk in chunks]
    # 한 번에 여러 문장을 넘기면 하나씩 넘기는 것보다 빠름.
    # 결과 모양: (조각 개수, 1024) — i번째 줄이 i번째 조각의 숫자.
    return model.encode(texts, show_progress_bar=True)


# ==================================================
# 역할 3 — 숫자 묶음과 조각 목록을 파일로 저장하는 함수
# ==================================================
def save_embeddings(chunks, embeddings):
    os.makedirs(DATA_FOLDER, exist_ok=True)
    # 숫자는 numpy 전용 파일(.npy)로 저장하면 소수점 손실 없이 빠르게 불러올 수 있음.
    np.save(EMBEDDINGS_PATH, embeddings)
    # 조각 목록은 사람이 열어볼 수 있게 json으로 저장. ensure_ascii=False여야 한글이 안 깨짐.
    with open(CHUNKS_PATH, "w", encoding="utf-8") as file:
        json.dump(chunks, file, ensure_ascii=False, indent=2)


# ==================================================
# 역할 4 — 저장해 둔 숫자 묶음과 조각 목록을 다시 불러오는 함수
# ==================================================
def load_embeddings():
    embeddings = np.load(EMBEDDINGS_PATH)
    with open(CHUNKS_PATH, "r", encoding="utf-8") as file:
        chunks = json.load(file)
    # 개수가 다르면 순서 짝이 어긋난 것이므로 엉뚱한 검색이 나오기 전에 멈춤.
    if len(chunks) != len(embeddings):
        raise ValueError(
            f"조각 {len(chunks)}개와 숫자 묶음 {len(embeddings)}개가 맞지 않아요. "
            "embed_chunks.py를 다시 실행해서 새로 만들어주세요."
        )
    return chunks, embeddings


# ==================================================
# 메인 — 문서를 읽고 쪼개서 숫자로 바꾼 뒤 저장 (문서가 바뀔 때만 다시 실행)
# ==================================================
def main():
    chunks = build_chunks(DOCS_FOLDER)
    print(f"조각 {len(chunks)}개를 만들었어요. 모델을 불러오는 중...")
    model = SentenceTransformer(MODEL_NAME)
    embeddings = embed_chunks(chunks, model)
    save_embeddings(chunks, embeddings)
    print(f"저장 완료: 숫자 묶음 모양 {embeddings.shape} -> {DATA_FOLDER}")


if __name__ == "__main__":
    main()
