"""실습: 로컬 모델이 다음 토큰 후보를 어떤 확률로 고르는지 들여다본다."""
import math

import ollama

MODEL = "gemma4:e4b"
# 이어 쓸 문장(질문이 아니라 글의 앞부분)
TEXT = "금리가 오르면 은행주는"

# 1) 다음 토큰 후보 보기: raw=True로 대화 틀 없이 글을 그대로 이어 쓰게 한다
r = ollama.generate(
    model=MODEL, prompt=TEXT, raw=True,
    # 토큰마다 확률 상위 5개 후보를 함께 받는다
    logprobs=True, top_logprobs=5,
    # 앞의 몇 토큰만 보면 되므로 6토큰까지만 만든다
    options={"num_predict": 6, "temperature": 0},
)
for i, tok in enumerate(r.logprobs[:3], start=1):
    # 로그 확률을 exp로 되돌려 0~100% 확률로 바꾼다
    cands = ", ".join(f"{c.token!r} {math.exp(c.logprob) * 100:.1f}%"
                      for c in tok.top_logprobs)
    print(f"{i}번째 토큰 → 고른 것 {tok.token!r} | 후보: {cands}")

# 2) temperature 비교: 같은 글을 세 번씩 이어 쓰게 한다
for temp in [0, 1.5]:
    print(f"\n[temperature={temp}]")
    for _ in range(3):
        r = ollama.generate(model=MODEL, prompt=TEXT, raw=True,
                            options={"temperature": temp, "num_predict": 25})
        # 줄바꿈 뒤는 버리고 첫 줄만 본다
        print(" -", TEXT + r.response.split("\n")[0])