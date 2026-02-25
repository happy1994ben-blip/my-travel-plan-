import streamlit as st

# 網頁標題與小圖示
st.set_page_config(page_title="我們的旅遊計畫", page_icon="✈️")

st.title("🌍 專屬旅遊規劃小幫手")
st.write("這是一個可以分享給朋友看的旅遊頁面！")

# 第一部分：基本資訊
with st.expander("📅 出發資訊", expanded=True):
    destination = st.text_input("要去哪裡玩？", "日本東京")
    travel_date = st.date_input("預計出發日期")
    days = st.number_input("旅遊天數", min_value=1, value=5)

# 第二部分：預算計算
st.subheader("💰 預算試算")
budget = st.number_input("總預算上限 (TWD)", value=50000)

col1, col2 = st.columns(2)
with col1:
    flight = st.number_input("機票預估", value=15000)
    hotel = st.number_input("住宿預估", value=15000)
with col2:
    food = st.number_input("餐飲預估", value=10000)
    shopping = st.number_input("購物/門票", value=5000)

total = flight + hotel + food + shopping
remaining = budget - total

# 顯示結果
if remaining >= 0:
    st.success(f"目前總花費：${total:,.0f} 元 (剩餘：${remaining:,.0f} 元)")
else:
    st.error(f"警告：已超支 ${abs(remaining):,.0f} 元！")

# 第三部分：行程清單
st.subheader("📍 必去清單")
todo_input = st.text_area("請輸入想去的地方 (每一行一個)", "淺草寺\n晴空塔\n築地市場")
items = todo_input.split("\n")
for item in items:
    if item.strip():
        st.checkbox(item, key=item)
