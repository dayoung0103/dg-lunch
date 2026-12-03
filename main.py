
import streamlit as st

# ==========================================
# 1. 페이지 기본 설정
# ==========================================
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="💗",
    layout="centered"
)

# ==========================================
# 2. 앱 제목과 안내 문구
# ==========================================
st.title("💗 두근두근 급식실")
st.subheader("📅 12월 3일(목) 점심 메뉴")
st.write("오늘의 급식 메뉴에 좋아요 또는 싫어요를 눌러 주세요!")
st.divider()

# ==========================================
# 3. 오늘의 급식 메뉴 목록
# ==========================================
menus = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치"
]

# ==========================================
# 4. 메뉴별 좋아요와 싫어요 개수 초기화
# session_state를 사용하면 버튼을 눌러도
# 현재 브라우저 세션에서 숫자가 유지됩니다.
# ==========================================
if "likes" not in st.session_state:
    st.session_state.likes = {
        menu: 0 for menu in menus
    }

if "dislikes" not in st.session_state:
    st.session_state.dislikes = {
        menu: 0 for menu in menus
    }

# ==========================================
# 5. 메뉴 이름과 좋아요/싫어요 버튼 표시
# ==========================================
for i, menu in enumerate(menus):

    # 메뉴 이름과 두 버튼을 나란히 배치
    col1, col2, col3 = st.columns(
        [4, 1, 1],
        vertical_alignment="center"
    )

    # 첫 번째 칸: 메뉴 이름
    with col1:
        st.markdown(f"### 🍽️ {menu}")

    # 두 번째 칸: 좋아요 버튼
    with col2:
        if st.button(
            f"❤️ {st.session_state.likes[menu]}",
            key=f"like_{i}",
            use_container_width=True
        ):
            # 좋아요를 누르면 해당 메뉴의 숫자 1 증가
            st.session_state.likes[menu] += 1
            st.rerun()

    # 세 번째 칸: 싫어요 버튼
    with col3:
        if st.button(
            f"💔 {st.session_state.dislikes[menu]}",
            key=f"dislike_{i}",
            use_container_width=True
        ):
            # 싫어요를 누르면 해당 메뉴의 숫자 1 증가
            st.session_state.dislikes[menu] += 1
            st.rerun()

# ==========================================
# 6. 가장 선호하는 급식 메뉴
# ==========================================
st.divider()

st.subheader("❤️ 가장 선호하는 급식 메뉴")

# 좋아요를 가장 많이 받은 개수 확인
max_likes = max(st.session_state.likes.values())

if max_likes == 0:
    st.info("아직 좋아요를 받은 메뉴가 없습니다. 💕")
else:
    # 가장 많은 좋아요를 받은 메뉴 찾기
    popular_menus = [
        menu
        for menu, count in st.session_state.likes.items()
        if count == max_likes
    ]

    # 인기 메뉴와 좋아요 개수 출력
    for menu in popular_menus:
        st.success(f"🏆 {menu} - ❤️ 좋아요 {max_likes}개")

# ==========================================
# 7. 가장 선호하지 않는 급식 메뉴
# ==========================================
st.divider()

st.subheader("💔 가장 선호하지 않는 급식 메뉴")

# 싫어요를 가장 많이 받은 개수 확인
max_dislikes = max(st.session_state.dislikes.values())

if max_dislikes == 0:
    st.info("아직 싫어요를 받은 메뉴가 없습니다.")
else:
    # 가장 많은 싫어요를 받은 메뉴 찾기
    unpopular_menus = [
        menu
        for menu, count in st.session_state.dislikes.items()
        if count == max_dislikes
    ]

    # 비선호 메뉴와 싫어요 개수 출력
    for menu in unpopular_menus:
        st.warning(f"💔 {menu} - 싫어요 {max_dislikes}개")

# ==========================================
# 8. 전체 투표 현황
# ==========================================
st.divider()

st.subheader("📊 전체 투표 현황")

# 모든 메뉴의 좋아요와 싫어요 합계 계산
total_likes = sum(st.session_state.likes.values())
total_dislikes = sum(st.session_state.dislikes.values())

col1, col2 = st.columns(2)

with col1:
    st.metric("❤️ 전체 좋아요", f"{total_likes}개")

with col2:
    st.metric("💔 전체 싫어요", f"{total_dislikes}개")

# ==========================================
# 9. 하단 안내 문구
# ==========================================
st.divider()

st.caption("💗 두근두근 급식실 | 오늘도 맛있는 점심!")
