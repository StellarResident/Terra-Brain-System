import os
import threading
from contextlib import asynccontextmanager

import torch
import uvicorn
from fastapi import FastAPI
from pydantic import BaseModel
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig


# ==================================================
# 역할 0 — 설정 (모델 이름, 주소, 포트)
# ==================================================
# 이 파일은 WSL 안의 ~/terra-brain/.venv 로 실행함. (Windows 쪽 .venv에는 torch GPU 버전이 없음)
# 모델은 환경변수로 바꿀 수 있어서, 12B가 무거우면 E4B로 갈아끼워 비교할 수 있음.
MODEL_ID = os.environ.get("LLM_MODEL_ID", "google/gemma-4-12B-it")
# 127.0.0.1 = "이 컴퓨터 안에서만" 접속 허용. WSL의 127.0.0.1은 Windows에서도 같은 주소로 닿음.
# 0.0.0.0으로 열면 같은 와이파이의 다른 기기도 접속할 수 있어서 일부러 안 씀.
HOST = "127.0.0.1"
PORT = 8765


# ==================================================
# 역할 1 — 모델을 4비트로 줄여서 GPU에 올리기 (서버가 켜질 때 한 번만)
# ==================================================
# 원본 12B는 약 24GB라 16GB 그래픽카드에 안 들어감 → 4비트로 줄이면 7GB 안팎.
# 설정값은 Rainy/arin_app.py에서 이미 이 PC에서 잘 돌아간 것과 똑같이 맞춤.
state = {}
gpu_lock = threading.Lock()  # 요청이 동시에 오면 GPU가 꼬이니까 한 번에 하나씩만 처리


@asynccontextmanager
async def lifespan(app):
    bnb_config = BitsAndBytesConfig(
        load_in_4bit=True,
        bnb_4bit_quant_type="nf4",
        bnb_4bit_compute_dtype=torch.bfloat16,
        bnb_4bit_use_double_quant=True,
    )
    print(f"모델 불러오는 중: {MODEL_ID} (처음엔 몇 분 걸릴 수 있어요)")
    state["tokenizer"] = AutoTokenizer.from_pretrained(MODEL_ID)
    state["model"] = AutoModelForCausalLM.from_pretrained(
        MODEL_ID, quantization_config=bnb_config, device_map="auto"
    )
    state["model"].eval()
    print("준비 완료!")
    yield
    state.clear()


app = FastAPI(lifespan=lifespan)


# ==================================================
# 역할 2 — 주고받는 편지 양식 (요청 모양과 응답 모양)
# ==================================================
# messages는 [{"role": "system"/"user"/"assistant", "content": "..."}] 형태의 대화 목록.
# Terra Brain이 "규칙 + 근거 조각 + 질문"을 이 모양으로 만들어서 보내면 됨.
class GenerateRequest(BaseModel):
    messages: list[dict]
    max_new_tokens: int = 300


class GenerateResponse(BaseModel):
    reply: str


# ==================================================
# 역할 3 — 서버가 살아 있는지, GPU를 얼마나 쓰는지 알려주는 창구
# ==================================================
@app.get("/health")
def health():
    used_gb = round(torch.cuda.memory_allocated() / 1024**3, 2)
    return {"model": MODEL_ID, "loaded": "model" in state, "gpu_memory_gb": used_gb}


# ==================================================
# 역할 4 — 대화 목록을 받아서 모델의 답을 돌려주는 창구
# ==================================================
@app.post("/generate", response_model=GenerateResponse)
def generate(request: GenerateRequest):
    tokenizer = state["tokenizer"]
    model = state["model"]
    # 모델마다 대화를 글자로 바꾸는 규칙(템플릿)이 달라서, 토크나이저가 알아서 맞춰줌.
    text = tokenizer.apply_chat_template(
        request.messages, add_generation_prompt=True, tokenize=False
    )
    inputs = tokenizer(text, return_tensors="pt").to(model.device)
    with gpu_lock, torch.no_grad():
        # do_sample=False → 매번 가장 가능성 높은 말만 고름. 같은 질문엔 같은 답이 나와서
        # "근거에 맞게 답하는지" 시험할 때 결과가 흔들리지 않음.
        out = model.generate(**inputs, max_new_tokens=request.max_new_tokens, do_sample=False)
    # 모델은 입력 글자까지 이어서 출력하므로, 입력 길이만큼 잘라내고 "새로 쓴 답"만 꺼냄.
    new_ids = out[0][inputs["input_ids"].shape[1]:].tolist()
    # 가끔 모델이 답 앞에 "thought\n<channel|>"(빈 생각 칸)을 한 번 더 씀. <channel|>만 특수문자라
    # 지워지고 "thought"라는 글자가 답에 남는 문제가 있었음 → 마지막 <channel|> 뒤부터만 답으로 씀.
    channel_end = tokenizer.convert_tokens_to_ids("<channel|>")
    if channel_end in new_ids:
        new_ids = new_ids[len(new_ids) - new_ids[::-1].index(channel_end):]
    reply = tokenizer.decode(new_ids, skip_special_tokens=True)
    return GenerateResponse(reply=reply.strip())


if __name__ == "__main__":
    uvicorn.run(app, host=HOST, port=PORT)
