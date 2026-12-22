# 1) 바탕 이미지: 파이썬 3.12가 들어 있는 가벼운 Debian(trixie)
FROM python:3.12-slim-trixie

# 2) uv 실행 파일만 공식 uv 이미지에서 복사해 온다
COPY --from=ghcr.io/astral-sh/uv:0.14.0 /uv /uvx /bin/

# 3) 이후 명령의 작업 폴더
WORKDIR /app

# 4) 패키지 목록과 잠금 파일을 먼저 복사하고 의존 패키지를 설치한다
#    (코드만 바뀌면 이 단계는 캐시를 재사용해 빨라진다)
COPY pyproject.toml uv.lock .python-version ./
RUN uv sync --locked --no-install-project

# 5) 코드 복사(.env는 복사하지 않는다: .dockerignore 참고)
COPY *.py ./

# 6) 컨테이너가 시작될 때 실행할 명령
CMD ["uv", "run", "--no-sync", "python", "app.py"]
