import streamlit as st

st.set_page_config(
    page_title="Streamlit 요소 데모",
    page_icon="🎯",
    layout="wide",
)

st.title("🧩 Streamlit 요소 데모 페이지")
st.caption("여기에는 Streamlit에서 사용할 수 있는 기본 UI 요소를 모두 모아두었습니다.")

st.header("1. 텍스트 & 마크다운")
st.write("`st.write`, `st.markdown`, `st.header`, `st.subheader`, `st.caption`를 사용한 텍스트 표시")
st.markdown("\n- **볼드 텍스트**\n- *이탤릭 텍스트*\n- [Streamlit docs](https://docs.streamlit.io) 링크\n")
st.latex(r"E = mc^2")

st.header("2. 입력 위젯")
col1, col2 = st.columns(2)
with col1:
    name = st.text_input("이름", value="홍길동")
    age = st.number_input("나이", min_value=0, max_value=120, value=30)
    agree = st.checkbox("이 항목을 읽었습니다")
with col2:
    color = st.color_picker("좋아하는 색", value="#00f900")
    start_date = st.date_input("시작일")
    option = st.selectbox("과일 선택", ["사과", "바나나", "체리"])

st.write("입력값:", name, age, agree, color, start_date, option)

st.header("3. 버튼, 라디오, 슬라이더")
if st.button("버튼을 눌러주세요"):
    st.success("버튼이 눌렸습니다!")

side = st.radio("방향", ["왼쪽", "중앙", "오른쪽"])
st.write("선택된 방향:", side)

slider_val = st.slider("값 선택", 0, 100, 50)
st.progress(slider_val / 100)

st.header("4. 멀티미디어 & 차트")
st.image("https://streamlit.io/images/brand/streamlit-logo-secondary-colormark-darktext.png", width=180)
st.video("https://www.youtube.com/watch?v=BbGKO3w3E6Q")

import pandas as pd
import numpy as np

chart_data = pd.DataFrame(np.random.randn(20, 3), columns=["A", "B", "C"])
st.line_chart(chart_data)
st.bar_chart(chart_data)

st.header("5. 데이터 표시")
df = pd.DataFrame(
    {
        "이름": ["가", "나", "다"],
        "점수": [80, 90, 75],
        "통과": [True, True, False],
    }
)
st.dataframe(df)
st.table(df)

st.header("6. 사이드바")
with st.sidebar:
    st.header("사이드바 메뉴")
    sidebar_choice = st.selectbox("테마", ["라이트", "다크"])
    st.write("선택된 사이드바 테마:", sidebar_choice)

st.write("사이드바에서 선택한 테마:", sidebar_choice)

st.header("7. 레이아웃 구성")
expander = st.expander("확장 가능한 섹션")
with expander:
    st.write("여기는 확장된 내용입니다.")

with st.container():
    st.write("컨테이너 안에 있는 임의의 요소")

st.info("이 데모 페이지는 주요 스트림릿 컴포넌트를 한눈에 보여줍니다.")
