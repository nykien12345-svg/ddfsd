import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("QUẢN LÝ ĐIỂM SINH VIÊN-")

data = {
    'Họ tên': ['An', 'Bình', 'Chi', 'Dũng', 'Hà', 'Lan', 'Minh', 'Nam', 'Phúc', 'Trang'],
    'Chuyên cần': [8.0, 9.0, 7.0, 9.5, 8.0, 6.5, 9.0, 7.5, 8.0, 9.5],
    'Giữa kỳ': [7.5, 8.0, 6.5, 8.5, 7.0, 6.0, 8.5, 7.0, 7.5, 9.0],
    'Cuối kỳ': [8.0, 8.2, 6.5, 9.2, 7.2, 5.5, 8.5, 6.8, 7.5, 9.5]
}
df = pd.DataFrame(data)
df['Tổng kết'] = (df['Chuyên cần'] * 0.1 + df['Giữa kỳ'] * 0.3 + df['Cuối kỳ'] * 0.6).round(2)

def xep_loai(diem):
    if diem >= 8.5: return 'Giỏi'
    elif diem >= 7.0: return 'Khá'
    elif diem >= 5.0: return 'Trung bình'
    else: return 'Yếu'

df['Xếp loại'] = df['Tổng kết'].apply(xep_loai)

# Bảng điểm 10 sinh viên
st.dataframe(df, use_container_width=True)

# Thống kê lớp
diem_tb = df['Tổng kết'].mean()
sv_max = df.loc[df['Tổng kết'].idxmax()]
sv_min = df.loc[df['Tổng kết'].idxmin()]
so_dat = df[df['Tổng kết'] >= 5.0].shape[0]

st.write(f"**Điểm trung bình của lớp:** {diem_tb:.2f}")
st.write(f"**Sinh viên điểm cao nhất:** {sv_max['Họ tên']} ({sv_max['Tổng kết']})")
st.write(f"**Sinh viên điểm thấp nhất:** {sv_min['Họ tên']} ({sv_min['Tổng kết']})")
st.write(f"**Số sinh viên đạt:** {so_dat}/{len(df)}")

# Selectbox chọn sinh viên
ten_sv = st.selectbox("Chọn sinh viên:", df['Họ tên'])
sv = df[df['Họ tên'] == ten_sv].iloc[0]
st.write(f"Chuyên cần: **{sv['Chuyên cần']}** | Giữa kỳ: **{sv['Giữa kỳ']}** | Cuối kỳ: **{sv['Cuối kỳ']}** | Tổng kết: **{sv['Tổng kết']}** | Xếp loại: **{sv['Xếp loại']}**")

# Biểu đồ cột điểm tổng kết
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.barh(df['Họ tên'], df['Tổng kết'], color='#4A89DC')
ax.set_title('ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN')
ax.set_xlabel('Điểm')
ax.set_xlim(0, 10)
ax.invert_yaxis()
ax.grid(axis='x', linestyle='--', alpha=0.5)
st.pyplot(fig)

# Họ tên và MSSV cỡ chữ nhỏ ở cuối trang
st.caption("Họ tên: Nguyễn Văn A - MSSV: 12345678")
