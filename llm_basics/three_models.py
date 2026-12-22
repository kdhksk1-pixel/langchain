"""실습: 같은 질문을 Claude, OpenAI, 로컬 모델에 보내 속도·토큰·답을 비교한다."""
import time

import anthropic
import ollama
from dotenv import load_dotenv
from openai import OpenAI

# 두 회사의 키를 .env에서 읽는다
load_dotenv()
# 세 모델에 똑같이 보낼 역할 지시와 질문
SYSTEM = "너는 주식 초보자에게 금융 용어를 쉽게 설명하는 선생님이다. 두 문장으로 답한다."
QUESTION = "PER과 PBR은 무엇이 다른가요?"

# 세 함수 모두 (답, 입력 토큰, 출력 토큰)을 돌려준다
def ask_claude():
    r = anthropic.Anthropic().messages.create(
        model="claude-opus-5-5", max_tokens=1024, output_config={"effort": "low"},
        system=SYSTEM, messages=[{"role": "user", "content": QUESTION}],
    )
    text = "".join(b.text for b in r.content if b.type == "text")
    return text, r.usage.input_tokens, r.usage.output_tokens

# OpenAI: 역할 지시는 instructions, 질문은 input
# def ask_openai():
#     r = OpenAI().responses.create(model="gpt-6.2-sol", instructions=SYSTEM, input=QUESTION)
#     return r.output_text, r.usage.input_tokens, r.usage.output_tokens

# 로컬: 토큰 수 이름이 prompt_eval_count, eval_count
def ask_local():
    r = ollama.chat(model="gemma4:e4b", think=False, messages=[
        {"role": "system", "content": SYSTEM}, {"role": "user", "content": QUESTION}])
    return r.message.content, r.prompt_eval_count, r.eval_count

# 걸린 시간을 재며 차례로 부른다
for name, ask in [("Claude opus-5-5", ask_claude),
                  ("로컬 gemma4:e4b", ask_local)]:
    start = time.perf_counter()
    text, n_in, n_out = ask()
    sec = time.perf_counter() - start
    print(f"[{name}] {sec:.1f}초, 입력 {n_in} / 출력 {n_out} 토큰")
    print(" ", text.strip().replace("\n", " "))