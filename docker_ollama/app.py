"""실습: 컨테이너 안에서 로컬 모델과 Claude를 차례로 부르는 작은 앱."""
# os: 환경 변수 읽기
import os

# 두 모델의 파이썬 라이브러리
import anthropic
import ollama

# Compose가 넣어 준 환경 변수를 읽는다(키 값은 화면에 쓰지 않는다)
host = os.getenv("OLLAMA_HOST", "http://localhost:11434")
print("Ollama 주소:", host)
print("Claude 키:", "있음" if os.getenv("ANTHROPIC_API_KEY") else "없음")

question = "ETF를 한 문장으로 설명해 줘."

# 1) 같은 Compose 안의 ollama 서비스에 묻는다(주소의 호스트 이름이 서비스 이름)
local = ollama.Client(host=host).chat(
    model="gemma4:e4b", think=False,
    messages=[{"role": "user", "content": question}])
print("\n[gemma4:e4b]", local.message.content)

# 2) 인터넷 너머의 Claude에 같은 질문을 한다(키는 환경 변수에서 자동으로 읽음)
r = anthropic.Anthropic().messages.create(
    model="claude-opus-5-5", max_tokens=1024,
    output_config={"effort": "low"},
    messages=[{"role": "user", "content": question}],
)
# text 블록만 모아 출력
print("\n[claude-opus-5-5]", "".join(b.text for b in r.content if b.type == "text"))
