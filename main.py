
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
# 3. 메뉴 이름과 음식 사진 주소
# ==========================================
menus = [
    {
        "name": "친환경잡곡밥",
        "image": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp"
    },
    {
        "name": "꿀호떡",
        "image": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp"
    },
    {
        "name": "설렁탕",
        "image": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp"
    },
    {
        "name": "고등어무조림",
        "image": "https://greatsong.github.io/screens/meal/d/99642e7234.webp"
    },
    {
        "name": "시금치나물",
        "image": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp"
    },
    {
        "name": "미트볼데리야끼볶음",
        "image": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp"
    },
    {
        "name": "배추김치",
        "image": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp"
    }
]

# 메뉴 이름만 따로 저장
menu_names = [menu["name"] for menu in menus]

# ==========================================
# 4. 좋아요와 싫어요 개수 초기화
# ==========================================
if "likes" not in st.session_state:
    st.session_state.likes = {
        menu: 0 for menu in menu_names
    }

if "dislikes" not in st.session_state:
    st.session_state.dislikes = {
        menu: 0 for menu in menu_names
    }

# ==========================================
# 5. 메뉴 사진, 이름, 하트 버튼 표시
# ==========================================
for i, menu in enumerate(menus):

    menu_name = menu["name"]
    image_url = menu["image"]

    # 메뉴 사진, 메뉴 이름, 좋아요, 싫어요 칸 만들기
    col1, col2, col3, col4 = st.columns(
        [1, 3, 1, 1],
        vertical_alignment="center"
    )

    # 첫 번째 칸: 음식 사진
    with col1:
        st.image(
            image_url,
            width=75
        )

    # 두 번째 칸: 메뉴 이름
    with col2:
        st.markdown(f"**{menu_name}**")

    # 세 번째 칸: 좋아요 버튼
    with col3:
        if st.button(
            f"❤️ {st.session_state.likes[menu_name]}",
            key=f"like_{i}",
            use_container_width=True
        ):
            # 좋아요를 누르면 1 증가
            st.session_state.likes[menu_name] += 1
            st.rerun()

    # 네 번째 칸: 싫어요 버튼
    with col4:
        if st.button(
            f"💔 {st.session_state.dislikes[menu_name]}",
            key=f"dislike_{i}",
            use_container_width=True
        ):
            # 싫어요를 누르면 1 증가
            st.session_state.dislikes[menu_name] += 1
            st.rerun()

    # 메뉴 사이에 여백 추가
    st.write("")

# ==========================================
# 6. 가장 선호하는 급식 메뉴
# ==========================================
st.divider()
st.subheader("❤️ 가장 선호하는 급식 메뉴")

# 좋아요 최댓값 확인
max_likes = max(st.session_state.likes.values())

if max_likes == 0:
    st.info("아직 좋아요를 받은 메뉴가 없습니다. 💕")
else:
    # 좋아요를 가장 많이 받은 메뉴 찾기
    popular_menus = [
        menu for menu, count in st.session_state.likes.items()
        if count == max_likes
    ]

    # 인기 메뉴 모두 출력 (동점 포함)
    for menu in popular_menus:
        st.success(f"🏆 {menu} - ❤️ 좋아요 {max_likes}개")

# ==========================================
# 7. 가장 선호하지 않는 급식 메뉴
# ==========================================
st.divider()
st.subheader("💔 가장 선호하지 않는 급식 메뉴")

# 싫어요 최댓값 확인
max_dislikes = max(st.session_state.dislikes.values())

if max_dislikes == 0:
    st.info("아직 싫어요를 받은 메뉴가 없습니다.")
else:
    # 싫어요를 가장 많이 받은 메뉴 찾기
    unpopular_menus = [
        menu for menu, count in st.session_state.dislikes.items()
        if count == max_dislikes
    ]

    # 비선호 메뉴 모두 출력 (동점 포함)
    for menu in unpopular_menus:
        st.warning(f"💔 {menu} - 싫어요 {max_dislikes}개")

# ==========================================
# 8. 전체 투표 현황
# ==========================================
st.divider()
st.subheader("📊 전체 투표 현황")

# 모든 메뉴의 좋아요와 싫어요 합계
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
