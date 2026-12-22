"""실습: 모델의 문맥 길이, 최대 출력, 지원 기능을 API로 확인한다."""
import anthropic
from dotenv import load_dotenv

# .env의 키를 읽고 클라이언트를 만든다
load_dotenv()
client = anthropic.Anthropic()

# 모델 한 개의 정보를 받아 온다(요금이 들지 않는 조회)
info = client.models.retrieve("claude-opus-5-5")

print("이름          :", info.display_name)
print("계열 / 상태    :", info.line, "/", info.lifecycle)
# 한 번에 넣을 수 있는 입력 토큰 수(문맥 길이)
print("최대 입력 토큰 :", f"{info.max_input_tokens:,}")
# 한 번에 받을 수 있는 출력 토큰 수
print("최대 출력 토큰 :", f"{info.max_tokens:,}")

# 지원 기능: 각 항목의 supported가 True/False
caps = info.capabilities
for name in ["image_input", "pdf_input", "structured_outputs", "citations", "batch"]:
    print(f"  {name:<20}", getattr(caps, name).supported)
# effort 단계별 지원 여부
print("  effort low/medium/high:",
      caps.effort.low.supported, caps.effort.medium.supported, caps.effort.high.supported)