import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Cấu hình trang web
st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")

# Tiêu đề giao diện
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# Khởi tạo dữ liệu
data = {
    'Ho_ten': ['An', 'Bình', 'Chi', 'Dũng', 'Hà', 'Lan', 'Minh', 'Nam', 'Phúc', 'Trang'],
    'Chuyen_can': [8.5, 9.0, 7.0, 9.5, 8.0, 6.0, 9.0, 7.5, 8.0, 10.0],
    'Giua_ky': [7.5, 8.0, 6.5, 9.0, 7.0, 5.5, 8.5, 7.0, 7.0, 9.0],
    'Cuoi_ky': [7.5, 8.0, 6.5, 9.0, 7.0, 6.0, 8.5, 6.5, 7.5, 9.0]
}

df = pd.DataFrame(data)

# Tính điểm tổng kết và xếp loại
df['Tong_ket'] = (0.2 * df['Chuyen_can'] + 0.3 * df['Giua_ky'] + 0.5 * df['Cuoi_ky']).round(2)

def xep_loai(diem):
    if diem >= 8.5:
        return 'Giỏi'
    elif diem >= 7.0:
        return 'Khá'
    elif diem >= 5.0:
        return 'Trung bình'
    else:
        return 'Yếu'

df['Xep_loai'] = df['Tong_ket'].apply(xep_loai)

# Hiển thị Bảng điểm đầy đủ
st.subheader("📋 Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True)

# Hiển thị các chỉ số thống kê
st.subheader("📊 Thống kê chung")
col1, col2, col3, col4 = st.columns(4)

dtb_lop = df['Tong_ket'].mean()
sv_max = df.loc[df['Tong_ket'].idxmax()]
sv_min = df.loc[df['Tong_ket'].idxmin()]
so_sv_dat = (df['Tong_ket'] >= 5).sum()

col1.metric("Điểm TB cả lớp", f"{dtb_lop:.2f}")
col2.metric("Điểm cao nhất", f"{sv_max['Ho_ten']} ({sv_max['Tong_ket']})")
col3.metric("Điểm thấp nhất", f"{sv_min['Ho_ten']} ({sv_min['Tong_ket']})")
col4.metric("Số SV đạt (≥ 5)", f"{so_sv_dat}/10")

# Tra cứu thông tin từng sinh viên (Selectbox)
st.subheader("🔍 Tra cứu sinh viên")
selected_student = st.selectbox("Chọn sinh viên để xem chi tiết:", df['Ho_ten'])

student_info = df[df['Ho_ten'] == selected_student].iloc [0] 

c1, c2, c3, c4, c5 = st.columns(5)
c1.write(f"**Chuyên cần:** {student_info['Chuyen_can']}")
c2.write(f"**Giữa kỳ:** {student_info['Giua_ky']}")
c3.write(f"**Cuối kỳ:** {student_info['Cuoi_ky']}")
c4.write(f"**Tổng kết:** {student_info['Tong_ket']}")
c5.write(f"**Xếp loại:** {student_info['Xep_loai']}")

# Biểu đồ điểm tổng kết
st.subheader("📈 Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(8, 4))
ax.bar(df['Ho_ten'], df['Tong_ket'], color='#4a90e2')
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)
ax.grid(axis='y', linestyle='--', alpha=0.7)
st.pyplot(fig)

# Thông tin người tạo ứng dụng ở cuối trang (chữ nhỏ)
st.markdown("---")
st.markdown(
    "<p style='text-align: center; font-size: 12px; color: gray;'>"
    "Ứng dụng được tạo bởi: <b>Thái Nguyễn Kim Quyên </b> - MSSV: <b>082308006268</b>"
    "</p>", 
    unsafe_allow_html=True
)
