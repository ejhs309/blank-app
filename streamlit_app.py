# 필요한 라이브러리를 불러옵니다.
import streamlit as st
import random

# --- 페이지 설정 ---
st.set_page_config(
    page_title="교사용 응원 카드",
    page_icon="💌",
    layout="centered"
)


# --- 앱의 상태를 관리하는 세션 상태 초기화 ---
# 'st.session_state'는 앱이 재실행되어도 유지되는 변수들의 저장소입니다.
# 'current_message'와 'previous_message'가 없으면 초기화합니다.
if 'current_message' not in st.session_state:
    st.session_state.current_message = "버튼을 눌러주세요."
if 'previous_message' not in st.session_state:
    st.session_state.previous_message = "표시할 이전 메시지가 없습니다."


# --- 응원 문구 리스트 ---
# 선생님들께서 직접 원하시는 문구를 추가, 수정, 삭제하실 수 있습니다.
QUOTES = [
    "선생님의 열정이 아이들의 미래를 밝힙니다.",
    "오늘도 아이들의 성장을 위해 애쓰시는 선생님, 정말 멋지십니다!",
    "작은 씨앗을 위대한 나무로 키우는 선생님의 노고에 감사드립니다.",
    "선생님의 따뜻한 한마디가 아이에게는 큰 힘이 됩니다.",
    "흔들리지 않고 피는 꽃이 어디 있으랴. 선생님, 지금도 충분히 잘하고 계세요.",
    "아이들의 웃음 속에서 행복을 찾는 선생님을 응원합니다.",
    "가르침은 두 번 배우는 것입니다. 오늘도 성장하는 하루 되세요!",
    "선생님의 존재만으로도 아이들에게는 든든한 버팀목입니다.",
    "지치고 힘들 때, 아이들의 빛나는 눈을 떠올려보세요. 선생님은 최고의 길잡이입니다.",
    "오늘 하루도 수고 많으셨습니다. 편안한 저녁 되세요."
]

# --- 앱 제목 ---
st.title("💌 교사용 응원 카드")
st.write("") # 여백 추가

# --- 현재 응원 문구를 표시하는 공간 ---
# st.session_state에 저장된 현재 메시지를 화면에 크게 표시합니다.
st.markdown(f"## {st.session_state.current_message}")
st.write("---") # 구분선 추가

# --- 버튼 레이아웃 ---
# 버튼들을 가로로 나란히 배치하기 위해 컬럼을 사용합니다.
col1, col2 = st.columns(2)

# '오늘의 응원 받기' 버튼
with col1:
    if st.button("오늘의 응원 받기", use_container_width=True, type="primary"):
        # 기존 메시지를 'previous_message'에 저장합니다.
        st.session_state.previous_message = st.session_state.current_message
        
        # QUOTES 리스트에서 새로운 응원 문구를 무작위로 선택합니다.
        new_quote = random.choice(QUOTES)
        
        # 선택된 문구가 현재 문구와 같으면 다시 선택합니다 (중복 방지).
        while new_quote == st.session_state.current_message:
            new_quote = random.choice(QUOTES)
            
        # 새로운 문구를 'current_message'에 저장합니다.
        st.session_state.current_message = new_quote
        
        # 화면을 새로고침하여 변경된 메시지를 즉시 표시합니다.
        st.rerun()

# '최근 응원 다시보기' 버튼
with col2:
    if st.button("최근 응원 다시보기", use_container_width=True):
        # 현재 메시지와 이전 메시지의 값을 서로 바꿉니다.
        # 이 트릭으로 이전 메시지를 현재 메시지로 만들어 화면에 표시할 수 있습니다.
        st.session_state.current_message, st.session_state.previous_message = \
            st.session_state.previous_message, st.session_state.current_message
        
        # 화면을 새로고침합니다.
        st.rerun()