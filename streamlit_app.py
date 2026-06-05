import streamlit as st

# 페이지 제목에 '이서준' 추가
st.title("🍿 이서준의 CGV 매점 메뉴판")

popcorn_options = ["기본", "카라멜", "어니언"]
drink_options = ["생수", "탄산음료"]

st.subheader("📋 추천 세트 메뉴 구성")
st.write("담당자: 이서준 사원")
st.markdown("---")

# 이중 for문을 활용한 스트림릿 화면 출력
for popcorn in popcorn_options:
    for drink in drink_options:
        # st.success나 st.info를 쓰면 박스 형태로 예쁘게 출력됩니다.
        st.info(f"✨ **세트메뉴:** {popcorn} 팝콘 + {drink}")

st.markdown("---")
st.caption("이서준이 추천하는 오늘의 팝콘 조합이었습니다. 감사합니다!")