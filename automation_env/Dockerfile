# CUDA 12.8 + cuDNN 9 실행 환경(PyTorch cu128, faster-whisper와 같은 CUDA 12)
FROM nvidia/cuda:12.8.1-cudnn-runtime-ubuntu24.04

# uv 실행 파일만 공식 이미지에서 복사해 온다
COPY --from=ghcr.io/astral-sh/uv:0.14.0 /uv /uvx /bin/

# 음성 파일을 읽을 FFmpeg(리눅스는 공유 라이브러리가 기본)
RUN apt-get update \
    && apt-get install -y --no-install-recommends ffmpeg ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# 컨테이너 안에서는 하드링크 대신 복사, 파이썬은 /opt/python에 설치
ENV UV_LINK_MODE=copy UV_PYTHON_INSTALL_DIR=/opt/python
WORKDIR /app

# 패키지 목록이 바뀔 때만 설치 단계를 다시 실행하도록 먼저 복사한다
COPY pyproject.toml uv.lock .python-version ./
RUN uv sync --frozen --no-install-project

# 나머지 예제 코드 복사, 가상환경을 기본 파이썬으로 지정
COPY . .
ENV PATH="/app/.venv/bin:$PATH"
CMD ["python", "check_gpu.py"]
