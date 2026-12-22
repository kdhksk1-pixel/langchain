"""실습: 금융 뉴스 제목의 호재·악재 분류를 로컬 모델과 Claude로 비교한다."""
# time: 걸린 시간 측정
import time

# 두 회사(로컬·Claude) 라이브러리와 .env 읽기 함수
import anthropic
import ollama
from dotenv import load_dotenv

# 과정 맨 위 폴더의 .env에서 ANTHROPIC_API_KEY를 읽는다
load_dotenv()
claude = anthropic.Anthropic()

# 분류할 뉴스 제목(예제용으로 만든 문장)
HEADLINES = [
    "반도체 수출 3개월 연속 증가, 메모리 가격 반등",
    "대형 건설사 유동성 위기설에 회사채 금리 급등",
    "중앙은행 기준금리 동결, 시장 예상과 일치",
    "2차전지 업체, 유럽 공장 증설 계획 철회",
    "게임사 신작 흥행에 분기 영업이익 사상 최대",
]
# 허용하는 답 세 가지와, 모든 제목 앞에 붙일 지시문
LABELS = {"호재", "악재", "중립"}
PROMPT = "다음 주식 뉴스 제목을 호재, 악재, 중립 가운데 하나로 분류해. 다른 말 없이 그 단어 하나만 답해.\n제목: "


# 답에서 세 단어 중 하나를 찾아 돌려준다(못 찾으면 '형식오류')
def to_label(text: str) -> str:
    # 답 안에 들어 있는 분류 단어를 모두 찾는다(정확히 하나여야 정상)
    found = [w for w in LABELS if w in text]
    return found[0] if len(found) == 1 else "형식오류"


# 로컬 모델(gemma4:e4b)로 분류
def ask_local(title: str) -> str:
    # 서버 주소를 따로 주지 않으면 localhost:11434(또는 OLLAMA_HOST)
    r = ollama.chat(model="gemma4:e4b", think=False,
                    messages=[{"role": "user", "content": PROMPT + title}])
    return to_label(r.message.content)


# Claude로 분류: 간단한 일이므로 effort를 low로 낮춘다
def ask_claude(title: str) -> str:
    r = claude.messages.create(
        model="claude-opus-5-5", max_tokens=1024,
        output_config={"effort": "low"},
        messages=[{"role": "user", "content": PROMPT + title}],
    )
    # text 블록만 모아 답으로 쓴다(첫 블록은 생각 블록)
    text = "".join(b.text for b in r.content if b.type == "text")
    return to_label(text)


# 두 모델에 같은 제목을 보내고 결과와 시간을 모은다
times = {"local": 0.0, "claude": 0.0}
same = 0
for title in HEADLINES:
    # 로컬 → Claude 순서로 부르고 각각의 시간을 잰다
    t0 = time.perf_counter()
    a = ask_local(title)
    t1 = time.perf_counter()
    b = ask_claude(title)
    t2 = time.perf_counter()
    times["local"] += t1 - t0
    times["claude"] += t2 - t1
    # 두 답이 같으면 True(=1)가 더해진다
    same += a == b
    print(f"{a:<4} | {b:<4} | {title}")

# 일치 개수와 모델별 총 시간
print(f"\n두 모델 일치: {same}/{len(HEADLINES)}")
print(f"총 시간 - 로컬 {times['local']:.1f}초, Claude {times['claude']:.1f}초")
