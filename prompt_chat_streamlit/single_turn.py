"""실습: 대화 기록 없이 매번 질문 하나만 보내면 어떻게 되는지 본다."""
import anthropic
from dotenv import load_dotenv

# .env의 키를 읽고 클라이언트를 만든다
load_dotenv()
client = anthropic.Anthropic()

# exit를 입력할 때까지 질문을 받는다
while True:
    user_input = input("사용자: ")
    if user_input == "exit":
        break
    # 매번 '지금 질문 하나'만 보낸다 → 앞의 대화를 모른다
    r = client.messages.create(
        model="claude-opus-5-5", max_tokens=1024,
        output_config={"effort": "low"},
        system="너는 사용자를 도와주는 상담사야. 두 문장 이내로 답한다.",
        messages=[{"role": "user", "content": user_input}],
    )
    print("AI:", "".join(b.text for b in r.content if b.type == "text"))