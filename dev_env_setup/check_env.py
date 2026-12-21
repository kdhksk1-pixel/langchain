import sys
import os
from importlib.metadata import version, PackageNotFoundError

# .env 파일을 찾아 환경 변수에 등록.
from dotenv import load_dotenv, find_dotenv

# 현재 가상횐경의 파이썬 버전, 위치
print(f'파이썬 버전: {sys.version.split()[0]}')
print(f'실행 위치: {sys.prefix}')

# 설치된 패키지 버전 확인
for pkg in ['anthropic', 'openai', 'python-dotenv']:
    try:
        print(f'{pkg:<14}:{version(pkg)}')
    except PackageNotFoundError:
        print(f'{pkg:<14}: 없음')

# .env 파일 위치 확인
path=find_dotenv(usecwd=False)
print(f'.env 위치:{path or "찾지 못함"}')

# 운영체제의 환경변수에 등록
load_dotenv(path)

# 키 값 7자만 출력
for name in ['ANTHROPIC_API_KEY', 'OPENAI_API_KEY']:
    key=os.getenv(name)
    print(f'{name:<18}: 있음 ({key[:7]}.....)' if key else '없음')