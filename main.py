# main.py
# '두근두근 급식실' 스트림릿 앱
# 실행 방법(내 컴퓨터): streamlit run main.py

import streamlit as st

# ------------------------------------------------------------
# 1. 페이지 기본 설정 (브라우저 탭 제목과 아이콘)
# ------------------------------------------------------------
st.set_page_config(page_title="두근두근 급식실", page_icon="🍱")

# ------------------------------------------------------------
# 2. 제목과 날짜 보여주기
# ------------------------------------------------------------
st.title("두근두근 급식실 🍱")
st.subheader("12월 3일(목) 점심 메뉴")

# ------------------------------------------------------------
# 3. 메뉴 목록 (딕셔너리: 메뉴 이름 -> 그림 주소)
# ------------------------------------------------------------
menu_images = {
    "친환경잡곡밥": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp",
    "꿀호떡": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp",
    "설렁탕": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp",
    "고등어무조림": "https://greatsong.github.io/screens/meal/d/99642e7234.webp",
    "시금치나물": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp",
    "미트볼데리야끼볶음": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp",
    "배추김치": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp",
}

# ------------------------------------------------------------
# 4. 값 저장하기 (st.session_state)
# 스트림릿은 버튼을 누를 때마다 코드를 처음부터 다시 실행해요.
# 그래서 값이 사라지지 않도록 st.session_state에 저장합니다.
# - hearts    : 메뉴별 하트 수
# - show_snow : 눈을 내려야 하는지 기억하는 표시(True/False)
# ------------------------------------------------------------
if "hearts" not in st.session_state:
    st.session_state["hearts"] = {menu: 0 for menu in menu_images}

if "show_snow" not in st.session_state:
    st.session_state["show_snow"] = False


# ------------------------------------------------------------
# 5. 하트 수를 1 올리는 함수
# 버튼을 누르면 이 함수가 먼저 실행되고, 그 다음 화면이 다시 그려져요.
# 눈을 내리라는 표시(show_snow)도 여기서 켜 둬요.
# ------------------------------------------------------------
def add_heart(menu_name):
    st.session_state["hearts"][menu_name] += 1
    st.session_state["show_snow"] = True


# ------------------------------------------------------------
# 6. 가장 많은 / 가장 적은 하트 수 구하기
# max(), min()은 값 모음에서 가장 큰/작은 값을 찾아 줘요.
# ------------------------------------------------------------
hearts = st.session_state["hearts"]
max_hearts = max(hearts.values())
min_hearts = min(hearts.values())

# 모든 메뉴의 하트 수가 같으면(처음 시작할 때 등) 왕관과 눈물 이모지를 달지 않아요.
all_same = (max_hearts == min_hearts)

# ------------------------------------------------------------
# 7. 그림 + 메뉴 이름 + 하트 버튼을 한 줄씩 보여주기
# ------------------------------------------------------------
st.write("마음에 드는 메뉴에 하트를 눌러 주세요! 💖")
st.caption("👑 = 하트 가장 많음 / 😢 = 하트 가장 적음")

for menu, image_url in menu_images.items():
    # 메뉴 이름 앞에 붙일 장식(왕관 또는 눈물 이모지)을 정해요.
    decoration = ""
    if not all_same:
        if hearts[menu] == max_hearts:
            decoration = "👑 "   # 하트가 가장 많은 메뉴
        elif hearts[menu] == min_hearts:
            decoration = "😢 "   # 하트가 가장 적은 메뉴

    # 화면을 세 칸으로 나눠요 (왼쪽: 그림, 가운데: 메뉴 이름, 오른쪽: 버튼)
    col1, col2, col3 = st.columns([2, 3, 2])

    # 왼쪽 칸: 메뉴 그림
    with col1:
        st.image(image_url, use_container_width=True)

    # 가운데 칸: 장식 + 메뉴 이름
    with col2:
        st.markdown(f"### {decoration}{menu}")

    # 오른쪽 칸: 하트 버튼 (버튼 글자에 하트 수 표시)
    with col3:
        st.button(
            f"❤️ {hearts[menu]}",
            key=f"heart_{menu}",      # 버튼마다 서로 다른 이름표(key)가 필요해요
            on_click=add_heart,       # 눌렀을 때 실행할 함수
            args=(menu,),             # 함수에 넘겨줄 값(메뉴 이름)
        )

# ------------------------------------------------------------
# 8. 눈 내리기
# 하트 버튼을 눌러서 show_snow가 True가 되었다면 눈을 내리고,
# 다음 번을 위해 다시 False로 돌려놔요.
# ------------------------------------------------------------
if st.session_state["show_snow"]:
    st.snow()
    st.session_state["show_snow"] = False
