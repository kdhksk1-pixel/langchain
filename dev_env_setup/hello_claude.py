import anthropic
from dotenv import load_dotenv

load_dotenv()

# Claude 첫 번째 호출: 금융 용어(질문) -> 설명(답변)
# 클라이언트 생성(질문과 답변을 받는 놈)
client=anthropic.Anthropic()        # Anthropic() 오브젝트 생성

# 질문 한번 보내기
response=client.messages.create(
    # 사용할 모델 설정
    model='claude-opus-5-5',
    # 답변 길이 상한(토큰 길이)
    max_tokens=1024,
    # 시스템 프롬프트: 답하는 모델의 역할과 말투
    system='너는 주식 초보자에게 금융 용어를 쉽게 설명하는 선생님이다. 세 문장 이내로 답변해라',
    # 대화 내용: 지금은 사용자 질문
    messages=[{'role':'user', 'content':'PER이 뭐야? 예를 들어 설명해줘'}]
)

# print('---------응답---------')
# print(response)

# 멈춘 이유 확인: end_turn이 정상, refusal은 답변 거절
if response.stop_reason == 'refusal':
    print('Claude가 이 요청에 답하지 않았습니다.')
else:
    answer=''.join(b.text for b in response.content if b.type=='text')
    print('--------------------------답변--------------------------')
    print(answer)

# 토큰 사용량: 요금 계산의 기준
print(f'\n 입력 토큰: {response.usage.input_tokens}')
print(f'출력토큰: {response.usage.output_tokens}')