
import streamlit as st
import random

data = {'양순음 (입술소리: ㅁ, ㅂ, ㅍ)': ['모자', '바지', '파도', '비누', '마음'], '치조음 (잇몸소리: ㄴ, ㄷ, ㄹ, ㅅ, ㅌ)': ['나무', '다리', '소리', '타조', '나라'], '경구개음 (혓바닥소리: ㅈ, ㅊ)': ['자전거', '차차차', '주스', '치즈', '조개'], '연구개음 (여린입천장소리: ㄱ, ㅋ, ㅇ)': ['가방', '코끼리', '아기', '공구', '기차'], '후음 (목청소리: ㅎ)': ['하늘', '호수', '휴지', '해바라기', '휘파람']}

st.set_page_config(page_title="조음 연습 앱", page_icon="👅")
st.title("👅 조음 위치별 단어 연습")
st.markdown("---")

category = st.selectbox("연습할 조음 위치를 선택하세요", list(data.keys()))

if st.button("새 단어 가져오기"):
    word = random.choice(data[category])
    st.balloons()
    st.subheader(f"오늘의 연습 단어:")
    st.code(word, language="")
    
st.info("조음 위치를 생각하며 천천히 발음해보세요!")
    