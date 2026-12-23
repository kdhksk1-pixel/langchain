import anthropic
from dotenv import load_dotenv

# 1. 키 등록, 환경 변수
load_dotenv()

# Anthropic object 생성
client=anthropic.Anthropic()

# 세 실험에 공통으로 쓰는 시스템 프롬프트 설정
SYSTEM = "너는 유치원 학생이야. 유치원생처럼 답변해줘."
# SYSTEM = "너는 자퇴하고싶은 대학생이야. 대학생처럼 답변해줘"

# 함수 선언: 반복 사용
def ask(messages:list) -> str:
    response=client.messages.create(        # response: user(마지막 질문)에 대한 답변
        model='claude-sonnet-5-5'
        , max_tokens=1024
        # effort low
        , output_config={'effort':'low'}
        , system=SYSTEM
        , messages=messages     # 앞 대화 + user(마지막 질문)
    )
    return ''.join(b.text for b in response.content if b.type=='text')

# 1) 제로샷
# zero=[{'role':'user', 'content':'오리'}]
#       역할: 유저,     질문 내용: 질문 문자열
zero=[{'role':'user', 'content':'오리'}]

# 2) 원샷: 예시를 한 개
one=[
    {'role':'user', 'content':'참새'},          # 질문
    {'role':'assistant', 'content':'짹짹'},     # 답변 여기까지 한 쌍으로 예시 부여
    {'role':'user', 'content':'오리'}           # 질문
]

# 3) 퓨샷: 예시 세 쌍으로 규칙을 확실히 보여 준다
few = [
    {"role": "user", "content": "참새"},
    {"role": "assistant", "content": "짹짹"},
    {"role": "user", "content": "말"},
    {"role": "assistant", "content": "히이잉"},
    {"role": "user", "content": "개구리"},
    {"role": "assistant", "content": "개굴개굴"},
    {"role": "user", "content": "뱀"},
]


# 세 방식의 답을 차례로 출력한다
for name, msgs in [("제로샷", zero), ("원샷", one), ("퓨샷", few)]:
    print(f"[{name}] {ask(msgs)}")