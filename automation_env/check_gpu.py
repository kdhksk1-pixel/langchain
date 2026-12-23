"""점검 1: PyTorch가 GPU를 쓰는지 확인하고 CPU와 속도를 비교한다"""
import time

import torch


# 행렬 곱을 여러 번 해서 걸린 시간을 잰다.
def bench(device: str, n: int = 4096, repeat: int = 10) -> float:
    a = torch.rand(n, n, device=device)
    b = torch.rand(n, n, device=device)
    # 첫 실행은 준비 시간이 섞이므로 한 번 미리 돌린다.
    a @ b
    start = time.perf_counter()
    for _ in range(repeat):
        a @ b
    # GPU는 비동기로 일하므로 끝날 때까지 기다린 뒤 시간을 잰다.
    if device == "cuda":
        torch.cuda.synchronize()
    return time.perf_counter() - start


if __name__ == "__main__":
    # 버전 정보: +cu128이 붙어 있어야 GPU용 빌드다.
    print(f"PyTorch {torch.__version__}, 빌드 CUDA {torch.version.cuda}")
    print(f"cuDNN {torch.backends.cudnn.version()}")
    if torch.cuda.is_available():
        # 장치 이름과 메모리(VRAM) 크기
        props = torch.cuda.get_device_properties(0)
        print(f"GPU: {props.name}, 메모리 {props.total_memory / 1024**3:.1f} GB")
        cpu, gpu = bench("cpu"), bench("cuda")
        print(f"행렬 곱 10회: CPU {cpu:.2f}초, GPU {gpu:.2f}초 → {cpu / gpu:.0f}배")
    else:
        print("GPU를 쓸 수 없습니다. CPU로 실습합니다(음성 모델은 작은 크기를 씁니다).")
        print(f"행렬 곱 10회: CPU {bench('cpu', n=2048):.2f}초")