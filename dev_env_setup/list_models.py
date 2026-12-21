import os
import anthropic
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

# Claude 모델 목록
print('[Claude]')
for model in anthropic.Anthropic().models.list(limit=20):
    print(f'{model.id} - {model.display_name}')

print('[OpenAI]')
if not os.getenv('OPENAI_API_KEY'):
    print('OPENAI_API_KEY가 없어 건너뛴다')
else:
    ids=sorted(model.id for model in OpenAI().models.list() if model.id.startswith('gpt'))
    for id in ids:
        print(' ', id)