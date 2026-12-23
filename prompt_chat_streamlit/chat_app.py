"""실습: Claude와 대화하는 Streamlit 채팅 앱(대화 기억 + 스트리밍)."""
import anthropic
import streamlit as st
from dotenv import load_dotenv

# .env 읽기(과정 맨 위 폴더에서 찾는다)
load_dotenv()

# 고를 수 있는 역할(시스템 프롬프트)
PERSONAS = {
    "금융 용어 선생님": "너는 주식 초보자에게 금융 용어를 쉽게 설명하는 선생님이다. 예를 들어 설명한다.",
    "깐깐한 애널리스트": "너는 증권사 애널리스트다. 근거와 위험 요인을 함께 말하고 투자 권유는 하지 않는다.",
}


# 클라이언트는 앱 전체에서 한 번만 만든다(재실행마다 새로 만들지 않게)
@st.cache_resource
def get_client():
    return anthropic.Anthropic()


st.title("금융 공부 채팅")

# 사이드바: 역할 고르기와 대화 지우기
with st.sidebar:
    persona = st.selectbox("답하는 사람", list(PERSONAS))
    if st.button("대화 지우기"):
        st.session_state.messages = []

# 대화 기록은 session_state에 둔다(재실행해도 남는다)
if "messages" not in st.session_state:
    st.session_state.messages = []

# 재실행될 때마다 지금까지의 대화를 화면에 다시 그린다
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

# 입력창에 글을 넣고 Enter를 누르면 prompt에 그 글이 들어온다
if prompt := st.chat_input("궁금한 금융 용어를 물어보세요"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)

    # 답을 조각 단위로 받아 화면에 바로 흘려 쓴다
    with st.chat_message("assistant"):
        with get_client().messages.stream(
            model="claude-opus-5-5", max_tokens=2048,
            output_config={"effort": "low"},
            system=PERSONAS[persona],
            messages=st.session_state.messages,
        ) as stream:
            # write_stream은 다 쓴 뒤 전체 글을 돌려준다
            answer = st.write_stream(stream.text_stream)

    # AI 답도 기록에 남긴다
    st.session_state.messages.append({"role": "assistant", "content": answer})
