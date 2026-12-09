import random
import streamlit as st

st.set_page_config(page_title="吃什麼抽籤", page_icon="🍽️", layout="centered")

# 餐點選項列表
FOOD_LIST = [
    "台南正",
    "台南蔡",
    "王氏魚皮",
    "大湖肉燥飯",
    "土魠魚羹",
    "火雞肉飯",
    "億品鍋",
    "鍋燒意麵",
    "阿偉牛肉麵",
    "極鮮火鍋",
    "燒肉",
    "麥當勞",
    "肯德基",
    "自己煮粥",
    "在家吃火鍋",
    "自己煮一餐",
    "義大利麵",
    "7/11",
    "義大利麵pasta",
    "大陸牛肉麵",
    "路竹外省麵",
    "披薩",
    "路竹九湯屋拉麵",
    "貴族世家",
    "成功牛排",
]

# 初始化狀態
if "chosen_food" not in st.session_state:
    st.session_state.chosen_food = "按下方按鈕抽籤"


def pick_food():
    st.session_state.chosen_food = random.choice(FOOD_LIST)


# 網頁標題
st.title("🍽️ 吃什麼")
st.write("")

# 顯示抽籤結果卡片
st.info(f"### 今天吃：{st.session_state.chosen_food}")
st.write("")

# 隨機選出大按鈕
st.button(
    "🎲 隨機選出",
    type="primary",
    use_container_width=True,
    on_click=pick_food,
)
