"""호출 한 번의 비용을 토큰 사용량으로 계산한다(계산은 코드가 한다)."""
import anthropic
from dotenv import load_dotenv

# 1백만 토큰당 가격(달러). 작성 시점 공식 가격표 기준, 바뀌면 여기만 고친다
PRICE = {"claude-opus-5-5": {"input": 4.00, "output": 20.00}}
# 환율(원/달러). 실제 서비스라면 환율 API에서 받아 온다
KRW_PER_USD = 1400

load_dotenv()
client = anthropic.Anthropic()
MODEL = "claude-opus-5-5"

def cost_of(usage, model=MODEL):
    """usage(토큰 수)와 가격표로 달러 비용을 계산한다."""
    p = PRICE[model]
    # 토큰 수 ÷ 1,000,000 × 백만 토큰당 가격
    return usage.input_tokens / 1e6 * p["input"] + usage.output_tokens / 1e6 * p["output"]

# 길이가 다른 세 질문으로 비용 차이를 본다
questions = [
    "PER을 한 문장으로 설명해 줘.",
    "PER, PBR, ROE를 표로 비교해 줘.",
    "삼성전자 같은 대형주를 분석할 때 보는 지표 10가지를 각각 3문장씩 설명해 줘.",
]

total = 0.0
for q in questions:
    r = client.messages.create(model=MODEL, max_tokens=4096,
                               messages=[{"role": "user", "content": q}])
    usd = cost_of(r.usage)
    total += usd
    # 질문 앞 20글자, 입력·출력 토큰, 달러·원화 비용
    print(f"{q[:20]:<22} 입력 {r.usage.input_tokens:>5} 출력 {r.usage.output_tokens:>5}"
          f"  ${usd:.5f}  약 {usd * KRW_PER_USD:,.1f}원")

print(f"합계 ${total:.5f} (약 {total * KRW_PER_USD:,.0f}원)")