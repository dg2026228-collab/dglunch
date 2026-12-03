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
# 딕셔너리는 '이름표(키)'와 '값'을 짝지어 저장하는 방법이에요.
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
# 4. 하트 수 저장하기
# 스트림릿은 버튼을 누를 때마다 코드를 처음부터 다시 실행해요.
# 그래서 값이 사라지지 않도록 st.session_state에 저장합니다.
# 'hearts'가 아직 없을 때만(처음 접속했을 때만) 0으로 만들어 줘요.
# ------------------------------------------------------------
if "hearts" not in st.session_state:
    st.session_state["hearts"] = {menu: 0 for menu in menu_images}


# ------------------------------------------------------------
# 5. 하트 수를 1 올리는 함수
# 버튼을 누르면 이 함수가 실행돼요.
# ------------------------------------------------------------
def add_heart(menu_name):
    st.session_state["hearts"][menu_name] += 1


# ------------------------------------------------------------
# 6. 그림 + 메뉴 이름 + 하트 버튼을 한 줄씩 보여주기
# ------------------------------------------------------------
st.write("마음에 드는 메뉴에 하트를 눌러 주세요! 💖")

# 딕셔너리의 이름과 그림 주소를 하나씩 꺼내며 반복해요.
for menu, image_url in menu_images.items():
    # 화면을 세 칸으로 나눠요 (왼쪽: 그림, 가운데: 메뉴 이름, 오른쪽: 버튼)
    col1, col2, col3 = st.columns([2, 3, 2])

    # 왼쪽 칸: 메뉴 그림
    with col1:
        st.image(image_url, use_container_width=True)

    # 가운데 칸: 메뉴 이름 글자
    with col2:
        st.markdown(f"### {menu}")

    # 오른쪽 칸: 하트 버튼 (버튼 글자에 하트 수 표시)
    with col3:
        st.button(
            f"❤️ {st.session_state['hearts'][menu]}",
            key=f"heart_{menu}",          # 버튼마다 서로 다른 이름표(key)가 필요해요
            on_click=add_heart,           # 눌렀을 때 실행할 함수
            args=(menu,),                 # 함수에 넘겨줄 값(메뉴 이름)
        )
