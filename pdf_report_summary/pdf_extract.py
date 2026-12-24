"""실습 1: PyMuPDF로 PDF 정보와 텍스트 꺼내기"""
# sys: 명령줄 인수 / Path: 파일 경로 다루기
import sys
from pathlib import Path

# PyMuPDF는 pymupdf라는 이름으로 불러온다
import pymupdf


# PDF 한 개의 기본 정보와 쪽별 글자 수를 출력한다
def show_info(doc: pymupdf.Document) -> None:
    # 쪽 수와 문서 속성(제목, 작성자 등)
    print(f"쪽 수: {doc.page_count}")
    print(f"제목: {doc.metadata.get('title') or '(없음)'}")
    # 쪽마다 텍스트를 꺼내 글자 수만 확인한다
    for page in doc:
        print(f"  {page.number + 1}쪽: {len(page.get_text()):,}자")


# 같은 쪽을 네 가지 단위(text, blocks, words, dict)로 꺼내 비교한다
def show_options(page: pymupdf.Page) -> None:
    # text: 쪽 전체가 문자열 하나
    text = page.get_text("text")
    # blocks: 글 덩어리(문단)마다 (x0, y0, x1, y1, 글, 번호, 종류)
    blocks = page.get_text("blocks")
    # words: 단어마다 (x0, y0, x1, y1, 단어, 덩어리 번호, 줄 번호, 단어 번호)
    words = page.get_text("words")
    # dict: 덩어리 → 줄 → 조각(span) 계층, 조각마다 글꼴 이름과 크기가 있다
    spans = [s for b in page.get_text("dict")["blocks"] if b["type"] == 0
             for line in b["lines"] for s in line["spans"]]
    print(f"text {len(text):,}자 / blocks {len(blocks)}개 / words {len(words)}개 "
          f"/ spans {len(spans)}개")
    # 첫 덩어리의 좌표와 글, 가장 큰 글씨 조각(보통 제목)을 보여 준다
    x0, y0, x1, y1, first, *_ = blocks[0]
    print(f"첫 덩어리 ({x0:.0f}, {y0:.0f})~({x1:.0f}, {y1:.0f}): {first.strip()[:30]}")
    big = max(s["size"] for s in spans)
    title = "".join(s["text"] for s in spans if s["size"] == big)
    print(f"가장 큰 글씨 {big:.1f}pt: {title[:40]}")


# 모든 쪽의 텍스트를 이어 붙여 .txt 파일로 저장한다
def save_text(doc: pymupdf.Document, path: str) -> Path:
    # 쪽 사이에 구분선을 넣어 어느 쪽인지 알 수 있게 한다
    pages = [f"=== {p.number + 1}쪽 ===\n{p.get_text()}" for p in doc]
    # 같은 이름에 확장자만 .txt로 바꿔 저장한다
    out = Path(path).with_suffix(".txt")
    out.write_text("\n".join(pages), encoding="utf-8")
    return out


if __name__ == "__main__":
    # 인수가 없으면 기본 예제 파일을 쓴다
    pdf = sys.argv[1] if len(sys.argv) > 1 else "data/paper.pdf"
    # with 문을 쓰면 끝날 때 파일이 자동으로 닫힌다
    with pymupdf.open(pdf) as doc:
        show_info(doc)
        show_options(doc[0])
        print("저장:", save_text(doc, pdf))