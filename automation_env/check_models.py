"""점검 3: 로컬 음성 인식(faster-whisper)과 화자 분리(pyannote) 모델 실행"""
import os
import time

from dotenv import load_dotenv

from win_dll import setup_dlls

import warnings
warnings.filterwarnings('ignore')

# 모든 무거운 import보다 먼저 DLL 경로를 등록한다.
setup_dlls()
import torch
from faster_whisper import WhisperModel
from pyannote.audio import Pipeline

load_dotenv()
AUDIO = "data/jfk.flac"
# GPU가 있으면 GPU와 반정밀도(float16), 없으면 CPU와 8비트 정수(int8)
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
COMPUTE = "float16" if DEVICE == "cuda" else "int8"


# faster-whisper로 음성을 글로 바꾸고 걸린 시간을 잰다.
def run_whisper(model_size: str = "small") -> None:
    start = time.perf_counter()
    # 처음 실행하면 Hugging Face에서 모델을 내려받아 캐시에 둔다.
    model = WhisperModel(model_size, device=DEVICE, compute_type=COMPUTE)
    segments, info = model.transcribe(AUDIO, language="en")
    # segments는 지연 실행되므로 list로 바꿀 때 실제 인식이 일어난다.
    text = " ".join(s.text.strip() for s in list(segments))
    print(f"[whisper {model_size}/{DEVICE}] {time.perf_counter() - start:.1f}초")
    print("  ", text)


# pyannote 화자 분리 파이프라인을 불러와 같은 파일에 실행한다.
def run_diarization() -> None:
    start = time.perf_counter()
    # 모델 이용 동의를 한 계정의 토큰이어야 내려받을 수 있다.
    pipeline = Pipeline.from_pretrained(
        "pyannote/speaker-diarization-community-1", token=os.getenv("HF_TOKEN"))
    pipeline.to(torch.device(DEVICE))
    output = pipeline(AUDIO)
    # 화자별 발화 구간(시작, 끝, 화자 이름)을 출력한다.
    for turn, speaker in output.speaker_diarization:
        print(f"   {turn.start:5.1f}s ~ {turn.end:5.1f}s  {speaker}")
    print(f"[pyannote/{DEVICE}] {time.perf_counter() - start:.1f}초")


if __name__ == "__main__":
    run_whisper()
    run_diarization()