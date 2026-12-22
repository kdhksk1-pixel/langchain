"""실습: Ollama 서버에 HTTP로 직접 물어보며 API 원리를 확인한다."""
# os: 환경 변수, time: 걸린 시간 측정
import os
import time

# httpx: HTTP 요청을 보내는 라이브러리
import httpx

# 서버 주소: 환경 변수 OLLAMA_HOST가 없으면 내 PC의 11434 포트
HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")
MODEL = "gemma4:e4b"

# 1) 서버 버전: GET /api/version
print("서버 버전:", httpx.get(f"{HOST}/api/version").json()["version"])

# 2) 내려받은 모델 목록: GET /api/tags (크기는 GB로 바꿔 출력)
for m in httpx.get(f"{HOST}/api/tags").json()["models"]:
    print(f"모델: {m['name']:<20} {m['size'] / 1e9:.1f} GB")

# 3) 대화 요청: POST /api/chat, 보낼 내용은 JSON 문서
body = {
    "model": MODEL,
    "messages": [{"role": "user", "content": "PER을 한 문장으로 설명해 줘."}],
    # stream=False: 답이 다 만들어진 뒤 한 번에 받는다
    "stream": False,
    # think=False: 생각 출력을 끈다(gemma4는 기본이 켜짐)
    "think": False,
}
start = time.perf_counter()
# 처음 부를 때는 모델을 메모리에 올리느라 오래 걸리므로 넉넉히 기다린다
r = httpx.post(f"{HOST}/api/chat", json=body, timeout=300)
sec = time.perf_counter() - start
data = r.json()
# 서버가 오류(메모리 부족 등)를 돌려주면 원인을 보여 주고 끝낸다
if "error" in data:
    raise SystemExit(f"Ollama 오류: {data['error']}")

print("\n답변:", data["message"]["content"])
# 시간 값의 단위는 나노초(10억분의 1초)
print(f"걸린 시간 {sec:.1f}초 (모델 적재 {data['load_duration'] / 1e9:.1f}초)")
print("입력 토큰:", data["prompt_eval_count"], "/ 출력 토큰:", data["eval_count"])
