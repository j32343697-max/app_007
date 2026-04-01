import streamlit as st

# 페이지 설정
st.set_page_config(page_title="모임 회비 관리 계산기", layout="wide")

# CSS: 원본 사진과 100% 일치하도록 스타일 조정
st.markdown("""
    <style>
    /* 1. 기본 배경 및 폰트 설정 */
    .main {
        background-color: #ffffff;
    }
    
    /* 2. 입력 박스 스타일링 */
    .stNumberInput input {
        background-color: #ffffff !important;
        border: 1px solid #eeeeee !important;
    }

    /* 3. 결과창 박스 디자인 (원본의 흰색 배경 + 얇은 회색 테두리) */
    .result-card {
        background-color: #ffffff;
        padding: 20px;
        border: 1px solid #f0f0f0;
        border-radius: 5px;
        margin-top: 10px;
    }
    .result-field-label {
        color: #888888;
        font-size: 14px;
        margin-bottom: 5px;
    }
    .result-field-value {
        border: 1px solid #eeeeee;
        padding: 10px;
        border-radius: 5px;
        background-color: #ffffff;
        font-size: 16px;
        color: #333333;
        margin-bottom: 20px;
    }

    /* 4. 버튼 스타일링: Clear(연회색), Submit(주황색) */
    .stButton > button {
        width: 100%;
        height: 50px;
        border-radius: 8px;
        font-size: 18px !important;
        font-weight: bold !important;
        border: none !important;
    }
    
    /* Clear 버튼 스타일 */
    div[data-testid="stHorizontalBlock"] > div:nth-child(1) button {
        background-color: #e9ecef !important;
        color: #333333 !important;
    }
    
    /* Submit 버튼 스타일 (원본 주황색 #ff8a00 계열) */
    div[data-testid="stHorizontalBlock"] > div:nth-child(2) button {
        background-color: #ff8a22 !important;
        color: white !important;
    }

    /* 5. 슬라이더 바를 다시 얇게 (기본값 복구) */
    .stSlider {
        padding-top: 20px;
    }
    </style>
""", unsafe_allow_html=True)

# 상단 제목
st.title("모임 회비 관리 계산기")
st.write("총 금액, 인원 수, 팁 비율을 입력하여 1인당 부담할 금액을 계산합니다.")

# 레이아웃 분할
col1, col2 = st.columns(2)

with col1:
    total_amount = st.number_input("총 금액 (원)", value=100000, step=1000)
    people_count = st.number_input("인원 수 (명)", value=4, min_value=1)
    # 슬라이더는 건드리지 않아도 기본적으로 얇게 나옵니다.
    tip_percent = st.slider("팁/서비스 비율 (%)", 0, 20, 10)

# 계산 로직
total_with_tip = total_amount * (1 + tip_percent / 100)
per_person = total_with_tip / people_count if people_count > 0 else 0

with col2:
    # 원본 우측 레이아웃 그대로 HTML 구성
    st.markdown(f"""
    <div class="result-card">
        <div class="result-field-label">1인당 금액 (원)</div>
        <div class="result-field-value">{int(per_person):,}</div>
        
        <div class="result-field-label" style="margin-top:10px;">팁 포함 총 금액 (원)</div>
        <div class="result-field-value">{int(total_with_tip):,}</div>
    </div>
    """, unsafe_allow_html=True)

# 하단 버튼 배치
st.write("") 
btn_col1, btn_col2 = st.columns(2)
with btn_col1:
    if st.button("Clear"):
        st.rerun()
with btn_col2:
    st.button("Submit")