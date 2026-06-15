import streamlit as st
import streamlit.components.v1 as components

# 페이지 기본 설정 (넓은 화면 사용)
st.set_page_config(page_title="메모리 반도체 프레젠테이션", layout="wide")

# index.html 파일을 읽어서 스트림릿 화면에 렌더링
try:
    with open("index.html", "r", encoding="utf-8") as f:
        html_data = f.read()
    
    # HTML 컴포넌트를 통해 프레젠테이션 표시
    components.html(html_data, height=800, scrolling=False)
except FileNotFoundError:
    st.error("index.html 파일을 찾을 수 없습니다. 같은 폴더에 파일이 있는지 확인해주세요.")
