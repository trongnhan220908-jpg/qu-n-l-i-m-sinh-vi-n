import matplotlib.pyplot as plt
import streamlit as st

import pandas as pd

# Dữ liệu mẫu 10 sinh viên (thay bằng dữ liệu thật nếu có)
data = {
    "Ho_ten": ["Nguyễn Văn An", "Trần Thị Bình", "Lê Hoàng Cường", "Phạm Thu Dung",
               "Hoàng Minh Đức", "Vũ Thị Hà", "Đặng Quốc Huy", "Bùi Ngọc Lan",
               "Đỗ Thành Nam", "Ngô Phương Thảo"],
    "Chuyen_can": [9, 10, 7, 8, 5, 9, 6, 10, 4, 8],
    "Giua_ky":    [8, 9, 6, 7, 4, 8, 5, 9, 3, 7],
    "Cuoi_ky":    [8.5, 9.5, 6.5, 7.5, 4.5, 7.0, 5.5, 9.0, 3.5, 8.0],
}
df = pd.DataFrame(data)

# Điểm tổng kết = 20% chuyên cần + 30% giữa kỳ + 50% cuối kỳ
df["Tong_ket"] = (0.2 * df["Chuyen_can"]
                  + 0.3 * df["Giua_ky"]
                  + 0.5 * df["Cuoi_ky"]).round(2)

def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# Thông tin người tạo - SỬA 2 DÒNG NÀY
HO_TEN_TAC_GIA = "Họ tên của bạn"
MSSV = "MSSV của bạn"

st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# Bảng điểm
st.subheader("Bảng điểm")
ten_cot = {"Ho_ten": "Họ tên", "Chuyen_can": "Chuyên cần", "Giua_ky": "Giữa kỳ",
           "Cuoi_ky": "Cuối kỳ", "Tong_ket": "Tổng kết", "Xep_loai": "Xếp loại"}
st.dataframe(df.rename(columns=ten_cot), hide_index=True)

# Thống kê
st.subheader("Thống kê")
cao_nhat = df.loc[df["Tong_ket"].idxmax()]
thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_dat = (df["Tong_ket"] >= 5).sum()

c1, c2 = st.columns(2)
c1.metric("Điểm trung bình của lớp", f"{df['Tong_ket'].mean():.2f}")
c2.metric("Số sinh viên đạt", f"{so_dat}/{len(df)}")
st.success(f"Cao nhất: {cao_nhat['Ho_ten']} - {cao_nhat['Tong_ket']:.2f} điểm")
st.warning(f"Thấp nhất: {thap_nhat['Ho_ten']} - {thap_nhat['Tong_ket']:.2f} điểm")

# Chọn sinh viên
st.subheader("Tra cứu sinh viên")
ten = st.selectbox("Chọn sinh viên", df["Ho_ten"])
sv = df[df["Ho_ten"] == ten].iloc[0]
st.write(f"**Chuyên cần:** {sv['Chuyen_can']}")
st.write(f"**Giữa kỳ:** {sv['Giua_ky']}")
st.write(f"**Cuối kỳ:** {sv['Cuoi_ky']}")
st.write(f"**Điểm tổng kết:** {sv['Tong_ket']:.2f}")
st.write(f"**Xếp loại:** {sv['Xep_loai']}")

# Biểu đồ
st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(12, 6))
cot = ax.bar(df["Ho_ten"], df["Tong_ket"], color="steelblue")
ax.bar_label(cot)
ax.set_title("ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10.5)
plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
fig.tight_layout()
st.pyplot(fig)

# Người tạo (chữ nhỏ ở cuối trang)
st.divider()
st.caption(f"Người tạo: {HO_TEN_TAC_GIA} - MSSV: {MSSV}")
