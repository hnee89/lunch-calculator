import streamlit as st

# 웹 화면에 제목을 넣는 코드입니다.
st.title("나의 첫 코딩 앱")

# 사용자에게 이름을 입력받는 입력창입니다.
name = st.text_input("성함을 입력해 주세요:")

# 이름이 입력되면 환영 인사를 보여줍니다.
if name:
    st.write(f"안녕하세요, {name}님! 코딩의 세계에 오신 걸 환영합니다.")