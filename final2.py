import streamlit as st
import random
import math
from datetime import datetime, timedelta

# ==========================================
# 1. Algorithm (ไม่มี AI แล้ว)
# ==========================================
def partition(arr, low, high):
    rand_pivot = random.randint(low, high)
    arr[rand_pivot], arr[high] = arr[high], arr[rand_pivot]
    pivot_value = arr[high]['price']
    i = low - 1
    for j in range(low, high):
        if arr[j]['price'] <= pivot_value:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

def random_quick_sort(arr, low, high):
    if low < high:
        pi = partition(arr, low, high)
        random_quick_sort(arr, low, pi - 1)
        random_quick_sort(arr, pi + 1, high)

def jump_search(arr, target_price):
    n = len(arr)
    if n == 0: return None
    step = int(math.sqrt(n))
    prev = 0
    while arr[min(step, n) - 1]['price'] < target_price:
        prev = step
        step += int(math.sqrt(n))
        if prev >= n: return None 
    while prev < n and arr[prev]['price'] < target_price:
        prev += 1
        if prev == min(step, n): return None 
    if prev < n and arr[prev]['price'] == target_price:
        return arr[prev]
    return None

def generate_mock_data(days=30):
    base_date = datetime.today()
    mock_data = []
    current_price = random.randint(1000000, 2000000)
    for i in range(days):
        date_str = (base_date - timedelta(days=i)).strftime("%d/%m/%Y")
        current_price += random.randint(-50000, 50000)
        current_price = round(current_price, -3) 
        mock_data.append({"date": date_str, "price": current_price})
    return mock_data

# ==========================================
# 2. ส่วนหน้าตา Web App (UI)
# ==========================================
st.set_page_config(page_title="Crypto Price Tracker", page_icon="🚀")

st.title("🚀 Crypto Price Tracker")
st.write("โปรแกรมจัดเรียง ค้นหา และแจ้งเตือนราคาคริปโต (เวอร์ชันระบบอัตโนมัติ)")
st.markdown("---")

if 'crypto_data' not in st.session_state:
    st.session_state.crypto_data = []

if st.button("🔄 1. สร้างข้อมูลจำลอง (30 วัน)"):
    st.session_state.crypto_data = generate_mock_data(30)
    st.success("✅ สร้างข้อมูลจำลองสำเร็จ!")

if len(st.session_state.crypto_data) > 0:
    st.write("### 📊 ข้อมูลปัจจุบัน")
    st.dataframe(st.session_state.crypto_data)

    if st.button("📈 2. เรียงลำดับข้อมูล (Random Quick Sort)"):
        random_quick_sort(st.session_state.crypto_data, 0, len(st.session_state.crypto_data) - 1)
        st.success("✅ เรียงลำดับจากน้อยไปมากสำเร็จ!")
        st.dataframe(st.session_state.crypto_data)

    st.markdown("---")
    st.subheader("💬 3. ตั้งค่าการแจ้งเตือนราคา")
    
    # เปลี่ยนจากการให้พิมพ์ประโยคยาวๆ มาเป็นพิมพ์แค่ตัวเลขเท่านั้น
    target_input = st.text_input("กรุณาป้อนราคาที่ต้องการค้นหา (ตัวเลขเท่านั้น เช่น 1500000)")
    
    if st.button("🔍 ค้นหาข้อมูล"):
        if not target_input.isdigit():
            st.warning("⚠️ กรุณาพิมพ์เฉพาะตัวเลข โดยไม่ต้องใส่ลูกน้ำ (,) หรือตัวอักษรครับ")
        else:
            target_price = int(target_input)
            result = jump_search(st.session_state.crypto_data, target_price)
            
            # แจ้งเตือนด้วยโค้ดธรรมดา (ไม่ใช้ AI)
            if result:
                st.success(f"🔔 **System Alert:** พบราคาเป้าหมาย {target_price:,} บาท ในวันที่ {result['date']} เตรียมตัวพิจารณาการลงทุนได้เลย!")
            else:
                st.error(f"🔔 **System Alert:** ในรอบ 30 วันที่ผ่านมา ยังไม่มีวันไหนที่ราคาแตะ {target_price:,} บาท กรุณารอต่อไป")