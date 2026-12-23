"""실습: 퓨샷으로 금융 뉴스를 정해진 형식(종목 | 사건 | 방향)으로 바꾼다."""
import anthropic
from dotenv import load_dotenv

# .env의 키를 읽고 클라이언트를 만든다
load_dotenv()
client = anthropic.Anthropic()

# 형식을 정하는 시스템 프롬프트
SYSTEM = "주식 뉴스를 '종목 | 사건 | 방향' 한 줄로 요약한다. 방향은 상승·하락·중립 중 하나."

# 퓨샷 예시 두 쌍: 이 모양 그대로 답하라는 견본
EXAMPLES = [
    {"role": "user", "content": "A전자가 신형 메모리 양산을 시작해 하반기 실적 개선이 기대된다."},
    {"role": "assistant", "content": "A전자 | 신형 메모리 양산 | 상승"},
    {"role": "user", "content": "B건설이 해외 현장 손실로 분기 적자 전환했다."},
    {"role": "assistant", "content": "B건설 | 해외 현장 손실·적자 전환 | 하락"},
]

# 새로 바꿀 뉴스(예제용으로 만든 문장)
NEWS = [
    "C제약의 신약이 임상 3상에서 목표를 달성했다고 회사가 밝혔다.",
    "D은행은 다음 달부터 배당 정책을 유지하기로 이사회에서 결정했다.",
    "E자동차가 리콜 대상 차량을 20만 대로 늘린다고 발표했다.",
]


# messages를 보내고 답(text 블록)만 돌려준다
def ask(messages: list) -> str:
    r = client.messages.create(
        model="claude-opus-5-5", max_tokens=1024,
        output_config={"effort": "low"},
        system=SYSTEM, messages=messages,
    )
    return "".join(b.text for b in r.content if b.type == "text").strip()


# 뉴스마다 제로샷과 퓨샷의 답을 나란히 출력
for news in NEWS:
    question = {"role": "user", "content": news}
    # 제로샷: 시스템 프롬프트만 / 퓨샷: 예시 뒤에 질문을 붙인다
    print("제로샷:", ask([question]))
    print("퓨샷  :", ask(EXAMPLES + [question]))
    print()