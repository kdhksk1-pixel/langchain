"""Windows에서 FFmpeg·CUDA DLL을 파이썬이 찾을 수 있게 등록한다"""
import os
import shutil
import sys
from pathlib import Path


# FFmpeg 공유(shared) 빌드의 bin 폴더를 찾는다.
def find_ffmpeg_bin() -> Path | None:
    # 1순위: .env나 환경 변수에 직접 적어 둔 경로
    if os.getenv("FFMPEG_BIN"):
        return Path(os.environ["FFMPEG_BIN"])
    # 2순위: PATH에서 찾은 ffmpeg.exe의 실제 위치
    exe = shutil.which("ffmpeg")
    if exe is None:
        return None
    # winget이 바로가기(링크)를 둔 경우에도 resolve()로 원본 폴더를 따라간다.
    return Path(exe).resolve().parent


# torch·torchcodec·faster-whisper를 import하기 전에 한 번 호출한다.
def setup_dlls(verbose: bool = True) -> None:
    # Windows가 아니면(리눅스, Docker) 할 일이 없다
    if sys.platform != "win32":
        return
    ffmpeg_bin = find_ffmpeg_bin()
    # 공유 빌드면 bin 폴더에 avcodec-*.dll 같은 DLL이 함께 있다.
    if ffmpeg_bin and any(ffmpeg_bin.glob("avcodec-*.dll")):
        # 파이썬 3.8부터는 PATH가 아니라 이 함수로 등록한 폴더에서 DLL을 찾는다.
        os.add_dll_directory(str(ffmpeg_bin))
        if verbose:
            print(f"FFmpeg DLL 등록: {ffmpeg_bin}")
    elif verbose:
        print("경고: FFmpeg 공유 빌드 DLL을 찾지 못했습니다(화자 분리의 음성 읽기가 실패합니다).")
    # torch 폴더의 CUDA 12 DLL(cuBLAS, cuDNN)을 faster-whisper도 쓰게 한다.
    import torch
    torch_lib = Path(torch.__file__).parent / "lib"
    os.add_dll_directory(str(torch_lib))
