import streamlit as st

#ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="CAFE & BAKERY ONLINE",
    page_icon="☕"
)

#กำหนดราคาเมนู
prices = {
    "อเมริกาโน่เย็น":55,
    "มัจฉะลาเต้":75,
    "ครัวซองต์เนยสด":65
}

#แสดงหัวข้อเว็บไซต์
st.title("☕ CAFE & BAKERY ONLINE")
st.write("ระบบสั่งเครื่องดื่มและเบเกอรี่ออนไลน์")

st.divider()

#แสดงประเภทตั๋ว
st.subheader("เมนูเครื่องดื่มและเบเกอรี่")
col1, col2, col3 = st.columns(3)
with col1:
  st.info("อเมริกาโน่เย็น")
  st.write("55 บาท")

with col2:
  st.info("มัจฉะลาเต้")
  st.write("75 บาท")

with col3:
  st.info("ครัวซองต์เนยสด")
  st.write("65บาท")

st.divider()

#แบบฟอร์มสั่งซื้อ
st.subheader("แบบฟอร์มสั่งซื้อ")
name = st.text_input("ชื่อผู้ซื้อ")
ticket = st.selectbox(
    "เลือกเมนู",
    ["อเมริกาโน่เย็น","มัจฉะลาเต้","ครัวซองต์เนยสด"]
)
quantity = st.number_input(
    "จำนวนที่สั่ง",
    min_value =1,
    max_value =10,
    value =1
)

#คำนวณราคาตั๋ว
price = prices[ticket]
total = price * quantity

st.write("ราคาต่อชิ้น: ",price,"บาท")
st.write("จำนวน: ",quantity,"รายการ")
st.subheader(f"ยอดรวม{total:,}บาท")
st.divider()
#การยืนยันคำสั่งซื้อ
if st.button("ยืนยันการสั่งซื้อ"):
  if name == " ":
    st.error("กรุณากรอกชื่อผู้สั่ง")
  else:
    st.success("สั่งซื้อเครื่องดื่มและเบเกอรี่เรียบร้อยแล้ว!")

    st.subheader("สรุปคำสั่งซื้อ")

    st.write("ชื่อผู้ซื้อ:",name)
    st.write("เมนูที่เลือก:",ticket)
    st.write("จำนวน:",quantity,"แก้ว")
    st.write("ราคาต่อชิ้น:",price,"บาท")

    st.success(f"ยอดชำระ{total:,}บาท")
st.caption("CAFE & BAKERY ONLINE")
