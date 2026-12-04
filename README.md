# Terra Brain System (프로토타입 v0)

[日本語 → README.ja.md](README.ja.md) · [English → README.en.md](README.en.md)

질문을 알맞은 **담당**에게 보내고, 그 담당의 **문서만 보고 출처와 함께** 답하는 RAG(검색 증강 생성) 시스템입니다.
프레임워크 없이 **직접 구현**해서 원리를 이해하고, 만든 것마다 **측정**하는 것을 목표로 한 학습·포트폴리오 프로젝트입니다.

![구조도](terra_brain_map_2026-12-04.png)

> **상태: 프로토타입(v0).** 직접 구현한 RAG의 원리와 측정 결과를 보여 주는 버전입니다.
> 다음 단계(정식 버전)에서는 LangChain·LlamaIndex·Haystack 같은 프레임워크로 교체하고, 같은 문서·질문으로 직접 구현과 비교할 계획입니다.

## 무엇을 하나요

```
질문 → 라우터(어느 담당?) → 검색(그 담당 문서 조각) → 로컬 LLM(조각만 보고 답) → 답변 + 출처
```

| 구성 | 내용 |
|---|---|
| **라우터** | 질문과 담당별 대표 벡터(문서 조각 임베딩의 평균)의 코사인 유사도로 담당을 고름. 키워드 방식과 같은 질문으로 비교한 뒤 채택 |
| **검색** | 담당 안에서 먼저 찾고, 담당 1등이 전체 1등보다 0.05 넘게 약하면 전체에서 다시 찾음(폴백). 상위 3조각 선택 |
| **답변 생성** | 로컬 LLM(Gemma-4-12B-it, 4비트). 담당별 말투 + 공통 규칙. 자료에 없으면 "자료에 없어서 답변 불가" |
| **지식 창고** | 담당 10명(network, security, system, ai, quantum, database, programming, algorithm, cloud, devops), 문서 62개, 조각 425개 |
| **운영 로그** | 질문 1건마다 JSONL 1줄 + MySQL `call_logs` 1행. 질문 원문은 저장하지 않고 글자 수만 기록 |
| **집계·이상 탐지** | 로그 집계(파이썬·SQL), Isolation Forest 이상 탐지(**시연용 프로토타입**) |

## 기술 스택

Python 3.14 · sentence-transformers (**bge-m3** 임베딩) · NumPy · scikit-learn · PyTorch / Transformers (Gemma-4-12B-it, bitsandbytes 4비트) · FastAPI + Uvicorn (LLM 서버) · MySQL 8 · Docker / Docker Compose · WSL2

실행 환경: Windows 11, RTX 5080(16GB). LLM은 4비트로 약 7GB의 VRAM을 씁니다. 검색·라우터는 CPU로 충분합니다(검색 약 0.1~0.3초).

## 실행 방법

### 0. 준비
- Python 3.14, (LLM 서버용) WSL2 + NVIDIA GPU, (선택) Docker Desktop
- 비밀 값은 `.env`에만 둡니다. `.env.example`을 복사해서 채우세요. **`.env`는 저장소에 올리지 않습니다.**
- 모델은 처음 실행할 때 Hugging Face에서 내려받습니다(bge-m3 약 2GB). Gemma 등 모델의 이용 조건(라이선스)은 각자 확인하세요.

### 1. 내 PC에서 실행 (PowerShell)
```powershell
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
.venv\Scripts\python embed_chunks.py     # docs/ → 조각과 임베딩을 data/ 에 만듦 (저장소에는 임베딩이 없음)
```
LLM 서버(WSL 안에서, `127.0.0.1:8765`):
```bash
# requirements-llm.txt는 WSL용 (CUDA 12.8용 torch 포함)
python llm_server.py
```
대화 시작:
```powershell
.venv\Scripts\python chat.py
```
DB가 없어도 동작합니다(로그는 파일에만 남고 `[DB 기록 실패]`가 출력됨). DB 저장을 끄려면 `logger.py`의 `DB_ENABLED = False`.

### 2. Docker (검색·라우터·로그는 컨테이너, LLM 서버는 컨테이너 밖 WSL)
```powershell
docker network create terra-net
docker run --name terra-mysql --env-file .env -p 127.0.0.1:3306:3306 -v terra-mysql-data:/var/lib/mysql -d mysql:8
docker network connect terra-net terra-mysql
# 아래 "DB 만들기" SQL 실행 후
$env:HF_HUB_OFFLINE = "0"; docker compose run --rm app python chat.py   # 처음 한 번만: 모델 내려받기
docker compose run --rm app python chat.py                             # 이후
```
(`HF_HUB_OFFLINE=1`이 기본값입니다. 모델을 받은 뒤 백그라운드 스레드가 종료를 막는 문제를 피하기 위해서입니다.)

### DB 만들기 (MySQL에 root로 접속해서 실행)
```sql
CREATE DATABASE terra_brain CHARACTER SET utf8mb4;
USE terra_brain;
CREATE TABLE call_logs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    logged_at DATETIME,
    department VARCHAR(20),
    router_score FLOAT,
    retrieval_sec FLOAT,
    answer_sec FLOAT,
    fallback_used BOOLEAN,
    top1_score FLOAT,
    error BOOLEAN,
    question_len INT,
    source VARCHAR(60)
);
-- 프로그램용 계정: 읽기와 추가만 가능 (삭제·수정·표 변경 불가)
CREATE USER 'terra'@'%' IDENTIFIED BY '<다른 비밀번호>';
GRANT SELECT, INSERT ON terra_brain.* TO 'terra'@'%';
```

### 평가·운영 도구
```powershell
.venv\Scripts\python run_baseline.py logs\이름.jsonl [질문파일]   # 질문 세트를 돌려 로그 쌓기 (LLM 서버 필요)
.venv\Scripts\python summarize_logs.py logs\a.jsonl logs\b.jsonl  # 로그 비교표
.venv\Scripts\python detect_anomaly.py logs\a.jsonl logs\b.jsonl  # 이상 탐지 (시연용)
.venv\Scripts\python import_logs_to_mysql.py logs\a.jsonl         # 로그 파일을 DB에 넣기
```

## 측정 결과

> 질문은 모두 개발 중에 직접 만든 **연습용**이고 수가 적습니다(22~32개). 경향을 보는 용도이며 통계적 결론이 아닙니다.
> 자세한 표: [EVAL_STAGE4.md](EVAL_STAGE4.md), [EVAL_STAGE5.md](EVAL_STAGE5.md)

| 항목 | 결과 |
|---|---|
| 라우터 담당 정답 (문서 22개, 담당 5명, 24문항) | 키워드 방식 **7/24 (29%)** → 임베딩 방식 **22/24 (92%)** |
| 문서를 22 → 57개, 담당을 5 → 10명으로 늘림 | 담당 정답 22/24 → **20/24** (문서가 늘면 정확도가 떨어지는 것을 확인) |
| 검색 범위 정책 (22문항) | 담당 안에서만 20/22, 폴백(0.05) 22/22. 폴백 기준값은 연습 질문에 맞춘 값이라 과적합 위험이 있어 재점검함: 0.02~0.08 구간에서 결과가 같아 **평평한 구간 안**이라고 판단 |
| 응답 시간 (RTX 5080) | 검색 평균 0.1~0.26초, 답 생성 평균 6~10초 (긴 답일수록 느림) |
| 문서 보강 전후 (v2 질문 10개) | 문서가 없던 주제는 "답변 불가"로 정직하게 거절 → 문서 추가 후 근거를 들어 답함. 복합 질문은 일부만 답하는 한계가 남음 |

## 알려진 한계 (정직하게)

- **복합 질문**: 질문 하나에 자료로 넘기는 조각이 3개뿐이라, 여러 내용을 묻는 질문은 일부만 답합니다.
- **조각 단위 검색 실패**: 문서는 찾아도 정답이 있는 문단이 아닌 문단이 올라오는 경우가 있습니다(예: 힌트 없는 TCP 질문). 키워드와 의미 검색을 섞는 방법이 후보입니다.
- **문서**: 62개 중 **일부는 AI가 쓴 초안을 개발자가 검수한 것**입니다. 담당당 4~9개라 규모가 작습니다.
- **평가**: 질문이 적고 개발용이라 새로 만든 시험용 세트가 필요합니다. 일부 질문은 문서를 보강하는 데 쓰여서 더는 시험용이 아닙니다.
- **범위 밖 질문**: 라우터는 항상 어떤 담당이든 고르며, 걸러내는 일은 모델의 "답변 불가"에 의존합니다.
- **이상 탐지**: 로그 60줄로 만든 시연용입니다. 정답 라벨이 없어 정밀도는 계산하지 못했습니다.
- **보안**: 위협 지도([SECURITY.md](SECURITY.md))는 작성했지만 공격 질문 시험은 아직 하지 않았습니다. 지금은 모든 것을 로컬(127.0.0.1)에서만 실행하며, 인증·요청 제한은 없습니다.
- **테스트 코드**: 1단계 검색 엔진용 테스트(`test_engine.py`, 14개, 통과)만 있습니다. 라우터·RAG 흐름의 자동 테스트는 아직 없습니다.

## 로드맵

**프로토타입 (이 저장소)**: 1 검색 엔진 · 2 벡터 검색 · 3 RAG 답변 · 4 담당 라우팅 · 5 운영·감시 ✅ · 6 배포(Docker ✅, AWS 예정)

**정식 Terra Brain (예정)**
- LangChain / LlamaIndex / Haystack로 교체하고 같은 문서·질문으로 비교(코드량, 정확도, 속도)
- 하이브리드 검색, 리랭킹, 질문 분해
- 분야(섹터) 층 + 금융 분야, FastAPI·웹 화면, AWS 배포

자세한 내용: [ROADMAP.md](ROADMAP.md)

## 보안·개인정보 원칙

- 모델 서버는 `127.0.0.1`에서만 엽니다. 비밀 값은 `.env`에만 두고 이미지·저장소에 넣지 않습니다.
- 로그에는 질문 원문을 저장하지 않습니다(글자 수만).
- DB 계정은 읽기·추가 권한만 가집니다(최소 권한).

## AI 도구 사용 공개

개발 과정에서 AI 도우미(Claude)를 설명, 힌트, 코드 검토, 일부 배관 코드와 문서 초안 작성에 사용했습니다. 라우터·검색·답변 흐름 같은 핵심 로직은 제가 설계하고 주요 부분을 직접 작성했으며, 일부 구현은 AI의 도움을 받았습니다. `docs/`의 문서 일부는 AI가 초안을 쓰고 제가 검수했습니다.

## 폴더 구조

| 경로 | 내용 |
|---|---|
| `terra_brain.py` | 담당 선택 → 검색 → 답변 흐름과 로그 기록 |
| `router.py`, `departments.py` | 라우터, 담당별 역할 지시문·공통 규칙 |
| `embed_chunks.py`, `chunker.py`, `loader.py` | 문서 읽기·쪼개기·임베딩 |
| `rag.py`, `llm_server.py` | LLM 호출, LLM 서버(FastAPI) |
| `chat.py` | 대화 진입점 |
| `logger.py`, `db.py`, `import_logs_to_mysql.py` | 운영 로그, MySQL 연결 |
| `summarize_logs.py`, `detect_anomaly.py`, `run_baseline.py` | 집계, 이상 탐지, 평가 실행 |
| `docs/` | 지식 창고(담당별 문서) |
| `eval_questions*.json` | 평가 질문 |
| `Dockerfile`, `docker-compose.yml` | 컨테이너 설정 |
| `ROADMAP.md`, `SECURITY.md`, `EVAL_*.md`, `DOCS_PLAN.md` | 계획, 위협 지도, 평가 기록, 문서 계획 |
| `test_engine.py`, `test_docs/` | 1단계 검색 엔진 테스트와, 그 테스트용 문서 5개 |
| `searcher.py`, `engine.py` 등 | 1~2단계에서 만든 검색 엔진 기초(키워드 검색, 벡터 검색 연습) |

---

© 2026 StellarResident. All rights reserved.
이 저장소의 코드, 문서, 그림은 작성자의 허락 없이 복제·재배포·재게시할 수 없습니다. (라이선스는 현재 지정하지 않았습니다.)
