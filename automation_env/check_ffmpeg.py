"""점검 2: FFmpeg 설치와 파이썬의 음성 파일 읽기(torchcodec)를 확인한다"""
import subprocess
import sys

# torch·torchcodec보다 먼저 DLL 경로를 등록해야 한다.
from win_dll import find_ffmpeg_bin, setup_dlls

setup_dlls()
from torchcodec.decoders import AudioDecoder

AUDIO = "data/jfk.flac"

if __name__ == "__main__":
    # 1) 명령줄 ffmpeg: 버전 첫 줄만 보여 준다.
    bin_dir = find_ffmpeg_bin()
    if bin_dir is None:
        sys.exit("ffmpeg 명령을 찾을 수 없습니다. 설치 후 터미널을 다시 여세요.")
    version = subprocess.run(["ffmpeg", "-version"], capture_output=True, text=True)
    print(version.stdout.splitlines()[0])
    # 2) 공유 빌드 여부: DLL 개수로 판단한다(리눅스는 해당 없음)
    dlls = list(bin_dir.glob("*.dll"))
    print(f"bin 폴더: {bin_dir} (DLL {len(dlls)}개)")
    # 3) torchcodec으로 음성 파일을 읽어 길이와 샘플링 주파수를 확인한다.
    decoder = AudioDecoder(AUDIO)
    samples = decoder.get_all_samples()
    print(f"{AUDIO}: {samples.data.shape[-1] / samples.sample_rate:.1f}초, "
          f"{samples.sample_rate} Hz, 채널 {samples.data.shape[0]}개")
