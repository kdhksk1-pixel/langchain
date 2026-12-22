"""실습: 모델이 모르는 최신 정보를 물을 때와 자료를 함께 줄 때를 비교한다."""
import anthropic
import ollama
from dotenv import load_dotenv

# .env의 키를 읽고 Claude 클라이언트를 만든다
load_dotenv()
claude = anthropic.Anthropic()

# 예제용 가상 자료(실제 기업·시세가 아니다)
DATA = """[가상 시세 자료, 2026-12-18 장 마감]
A전자 종가 71,200원(+1.85%), 거래량 12,345,678주
B건설 종가 18,450원(-3.10%), 거래량 2,104,300주"""

QUESTION = "A전자의 2026년 12월 18일 종가는 얼마야? 모르면 모른다고 답해."
# 자료를 붙인 질문: 자료 안에서만 답하도록 지시한다
WITH_DATA = f"아래 자료만 근거로 답해. 자료에 없으면 '자료에 없음'이라고 답해.\n\n{DATA}\n\n질문: {QUESTION}"

# Claude에 묻고 글 블록만 돌려준다
def ask_claude(text: str) -> str:
    r = claude.messages.create(
        model="claude-opus-5-5", max_tokens=1024,
        output_config={"effort": "low"},
        messages=[{"role": "user", "content": text}],
    )
    return "".join(b.text for b in r.content if b.type == "text").strip()

# 로컬 모델(gemma4:e4b)에 묻는다. 생각 단계는 끈다
def ask_local(text: str) -> str:
    r = ollama.chat(model="gemma4:e4b", think=False,
                    messages=[{"role": "user", "content": text}])
    return r.message.content.strip()

# 두 모델 × (자료 없이, 자료와 함께)
for label, ask in [("Claude", ask_claude), ("gemma4", ask_local)]:
    print(f"[{label}] 자료 없이  :", ask(QUESTION))
    print(f"[{label}] 자료와 함께:", ask(WITH_DATA))
    print()