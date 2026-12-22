"""실습: 같은 뜻의 글이 언어와 모양에 따라 토큰 몇 개가 되는지 센다."""
import anthropic
from dotenv import load_dotenv

# .env의 키를 읽고 클라이언트를 만든다
load_dotenv()
client = anthropic.Anthropic()
MODEL = "claude-opus-5-5"

# 뜻은 같고 모양이 다른 글 네 개
TEXTS = {
    "한국어": "금리가 오르면 은행의 이자 수익이 늘어 은행주에 유리하다.",
    "영어": "When interest rates rise, banks earn more interest income, which favors bank stocks.",
    "숫자": "2026-12-18 종가 71,200원, 거래량 12,345,678주, 등락률 +1.85%",
    "공백·기호": "금리↑ → 은행 이자수익↑ → 은행주 ✔",
}

# 빈 질문 하나의 토큰 수(대화 틀이 차지하는 몫)를 먼저 잰다
base = client.messages.count_tokens(
    model=MODEL, messages=[{"role": "user", "content": "."}]
).input_tokens

for name, text in TEXTS.items():
    # count_tokens는 답을 만들지 않고 입력 토큰 수만 센다(무료)
    n = client.messages.count_tokens(
        model=MODEL, messages=[{"role": "user", "content": text}]
    ).input_tokens - base
    # 글자 수와 토큰 수, 토큰 하나가 평균 몇 글자인지
    print(f"{name:<6} 글자 {len(text):>3}  토큰 {n:>3}  토큰당 {len(text) / n:.2f}글자")