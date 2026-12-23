import time

import streamlit as st

# streamlit 브라우저 화면에 출력
st.title('Streamlit 재실행 실험')

# session_state 밖에 count 변수 선언
count=0

# session_state 안에 count 변수 선언
# 처음 실행 시에는 count 없다. => 생성해서 초기화
# rerun 되었을 때는 초기화 하면 안됨. =>
if "count" not in st.session_state:
    st.session_state.count=0

if st.button('1 더하기'):
    count+=1
    st.session_state.count+=1

# 두 값을 나란히 보여 준다
col1, col2 = st.columns(2)
col1.metric("보통 변수", count)
col2.metric("session_state", st.session_state.count)

# 3) cache_data: 같은 인자로 다시 부르면 함수를 실행하지 않고 저장해 둔 결과를 쓴다
@st.cache_data
def load_prices(ticker: str) -> list:
    # 느린 데이터 불러오기를 흉내 낸다(2초)
    time.sleep(2)
    return [100, 102, 101, 105, 107]

start = time.perf_counter()
prices = load_prices("005930.KS")
st.line_chart(prices)
st.caption(f"데이터 준비 {time.perf_counter() - start:.2f}초 (가상의 시세)")
