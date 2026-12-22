"""실습: ollama 라이브러리로 로컬 모델과 대화하고, 답을 글자 단위로 받아 본다."""
# ollama: Ollama 서버를 부르는 공식 파이썬 라이브러리
import ollama

MODEL = "gemma4:e4b"

# 역할 지시(시스템)와 질문: Claude 첫 호출 때와 같은 내용
messages = [
    {"role": "system",
     "content": "너는 주식 초보자에게 금융 용어를 쉽게 설명하는 선생님이다. 세 문장 이내로 답한다."},
    {"role": "user", "content": "PER이 뭐야? 예를 들어 설명해 줘."},
]

# stream=True: 답을 조각(chunk) 단위로 받는다
# think=False: 생각 단계를 건너뛰고 바로 답한다
stream = ollama.chat(model=MODEL, messages=messages, stream=True, think=False)

for chunk in stream:
    # 조각마다 새로 생긴 글자만 들어 있다 → 줄바꿈 없이 이어 출력
    print(chunk.message.content, end="", flush=True)
    # 마지막 조각(done=True)에 토큰 수와 시간이 담겨 온다
    if chunk.done:
        last = chunk

# 출력 속도 = 출력 토큰 수 / 출력에 걸린 시간(나노초 → 초)
speed = last.eval_count / (last.eval_duration / 1e9)
print(f"\n\n출력 토큰 {last.eval_count}개, 초당 {speed:.1f}토큰")
