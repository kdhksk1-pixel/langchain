"""실습: 대화 기록(messages)을 쌓아 보내 앞의 대화를 기억하게 한다."""
import anthropic
from dotenv import load_dotenv

# .env의 키를 읽고 클라이언트를 만든다
load_dotenv()
client = anthropic.Anthropic()

# 대화 기록을 담는 리스트(시스템 프롬프트는 따로 보낸다)
messages = []

# exit를 입력할 때까지 대화를 이어 간다
while True:
    user_input = input("사용자: ")
    if user_input == "exit":
        break
    # 1) 사용자 질문을 기록에 추가
    messages.append({"role": "user", "content": user_input})
    # 2) 지금까지의 기록 전체를 보낸다
    r = client.messages.create(
        model="claude-opus-5-5", max_tokens=1024,
        output_config={"effort": "low"},
        system="너는 사용자를 도와주는 상담사야. 두 문장 이내로 답한다.",
        messages=messages,
    )
    answer = "".join(b.text for b in r.content if b.type == "text")
    # 3) AI 답도 기록에 추가해야 다음 질문 때 함께 보내진다
    messages.append({"role": "assistant", "content": answer})
    print("AI:", answer)
    # 기록이 쌓일수록 입력 토큰(=비용)이 늘어나는 것을 확인
    print(f"   (보낸 메시지 {len(messages) - 1}개, 입력 토큰 {r.usage.input_tokens})")