"""실습 2: 머리말·꼬리말·쪽 번호를 지우고 2단 본문을 읽는 순서대로 잇기"""
import re
import sys

import pymupdf

# 쪽 위아래에서 이 비율 안에 있는 글 덩어리는 머리말·꼬리말로 본다
MARGIN = 0.07
# 쪽 폭의 이 비율보다 넓은 덩어리는 단을 가로지르는 '전체 폭' 덩어리(제목, 요약)로 본다
FULL_WIDTH = 0.6
# 이 제목이 나오면 그 뒤(참고문헌)는 요약에 쓰지 않는다
STOP_TITLES = ("참고문헌", "References", "REFERENCES", "Bibliography")


# 2단 문서의 덩어리를 사람이 읽는 순서로 다시 줄 세운다
def reading_order(blocks: list, width: float) -> list:
    mid = width / 2
    ordered, band = [], []

    # 모아 둔 띠(band) 안에서 왼쪽 단을 먼저, 같은 단에서는 위에서 아래로
    def flush() -> None:
        ordered.extend(sorted(band, key=lambda b: (b[0] >= mid, b[1])))
        band.clear()

    # 위에서 아래로 훑으며 전체 폭 덩어리를 만날 때마다 띠를 끊는다
    for b in sorted(blocks, key=lambda b: b[1]):
        if b[2] - b[0] > width * FULL_WIDTH:
            flush()
            ordered.append(b)
        else:
            band.append(b)
    flush()
    return ordered


# 한 쪽에서 본문 글 덩어리만 골라 읽는 순서대로 이은 문자열을 돌려준다
def page_body(page: pymupdf.Page) -> str:
    # 쪽 높이로 위쪽 경계선과 아래쪽 경계선을 계산한다
    height = page.rect.height
    top, bottom = height * MARGIN, height * (1 - MARGIN)
    kept = []
    # blocks: (x0, y0, x1, y1, 글, 번호, 종류) 튜플의 목록
    for x0, y0, x1, y1, text, _no, kind in page.get_text("blocks"):
        # 종류 1은 그림 덩어리이므로 건너뛴다
        if kind != 0:
            continue
        # 덩어리 전체가 위쪽 여백이나 아래쪽 여백 안이면 버린다
        if y1 < top or y0 > bottom:
            continue
        # 숫자만 있는 덩어리는 쪽 번호로 보고 버린다
        if re.fullmatch(r"\s*\d{1,4}\s*", text):
            continue
        kept.append((x0, y0, x1, y1, text.strip()))
    return "\n".join(b[4] for b in reading_order(kept, page.rect.width))


# 줄 끝 하이픈과 불필요한 줄바꿈·공백을 정리한다
def tidy(text: str) -> str:
    # 영어 "summari-\nzation" → "summarization"
    text = re.sub(r"(\w)-\n(\w)", r"\1\2", text)
    # 문장 중간의 줄바꿈 하나는 공백으로 바꾼다(빈 줄은 문단 경계로 남김)
    text = re.sub(r"(?<!\n)\n(?!\n)", " ", text)
    # 공백 여러 개는 하나로 줄인다
    text = re.sub(r"[ \t]{2,}", " ", text)
    return text.strip()


# PDF 전체를 정리된 본문 문자열 하나로 만든다
def clean_pdf_text(path: str) -> str:
    bodies = []
    with pymupdf.open(path) as doc:
        for page in doc:
            body = page_body(page)
            # 참고문헌 제목이 줄 하나로 나오면 그 앞까지만 남기고 멈춘다
            hit = next((t for t in STOP_TITLES if f"\n{t}\n" in f"\n{body}\n"), None)
            if hit:
                bodies.append(body.split(hit)[0])
                break
            bodies.append(body)
    # 쪽과 쪽 사이는 빈 줄로 구분한다
    return tidy("\n\n".join(bodies))


if __name__ == "__main__":
    pdf = sys.argv[1] if len(sys.argv) > 1 else "data/paper.pdf"
    # 정리 전 글자 수와 정리 후 글자 수를 비교한다
    with pymupdf.open(pdf) as doc:
        raw = "".join(p.get_text() for p in doc)
    clean = clean_pdf_text(pdf)
    print(f"정리 전 {len(raw):,}자 → 정리 후 {len(clean):,}자")
    print(clean[:300], "...")
    print("...", clean[-200:])