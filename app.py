import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

HO_TEN = "Võ Thành Lâm"
MSSV = "052208003014"

st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 1. Tạo DataFrame
data = {
    "Ho_ten": ["Phạm Thùy An", "Trần Thị Bình", "Lương Hà Chi", "Nguyễn Chí Dũng", "Hoàng Thị Hà",
               "Võ Ngọc Lan", "Đặng Quang Minh", "Vũ Hoàng Nam", "Trịnh Anh Phúc", "Đàm Thu Trang"],
    "Chuyen_can": [8, 9, 7, 10, 8, 5, 9, 4, 8, 10],
    "Giua_ky": [7.5, 8, 6, 9, 7, 5.5, 8.5, 4.5, 7, 9.5],
    "Cuoi_ky": [8, 8.5, 6.5, 9, 7.5, 6, 9, 4, 8, 9.5],
}
df = pd.DataFrame(data)

# 2. Tính điểm tổng kết
df["Tong_ket"] = (0.2 * df["Chuyen_can"] + 0.3 * df["Giua_ky"] + 0.5 * df["Cuoi_ky"]).round(2)

# 3. Xếp loại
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

st.subheader("Bảng điểm")
ten_cot = {"Ho_ten": "Họ tên", "Chuyen_can": "Chuyên cần", "Giua_ky": "Giữa kỳ",
           "Cuoi_ky": "Cuối kỳ", "Tong_ket": "Tổng kết", "Xep_loai": "Xếp loại"}
st.dataframe(df.rename(columns=ten_cot), hide_index=True)

# 4. Thống kê
diem_tb = df["Tong_ket"].mean()
cao_nhat = df.loc[df["Tong_ket"].idxmax()]
thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_dat = (df["Tong_ket"] >= 5).sum()

st.subheader("Thống kê")
st.write(f"Điểm trung bình của lớp: **{diem_tb:.2f}**")
st.write(f"Điểm cao nhất: **{cao_nhat['Ho_ten']}** ({cao_nhat['Tong_ket']})")
st.write(f"Điểm thấp nhất: **{thap_nhat['Ho_ten']}** ({thap_nhat['Tong_ket']})")
st.write(f"Số sinh viên đạt: **{so_dat}/{len(df)}**")

# 5. Chọn sinh viên
st.subheader("Tra cứu sinh viên")
ten = st.selectbox("Chọn sinh viên", df["Ho_ten"])
sv = df[df["Ho_ten"] == ten].iloc[0]
st.write(f"Chuyên cần: {sv['Chuyen_can']}")
st.write(f"Giữa kỳ: {sv['Giua_ky']}")
st.write(f"Cuối kỳ: {sv['Cuoi_ky']}")
st.write(f"Điểm tổng kết: {sv['Tong_ket']}")
st.write(f"Xếp loại: {sv['Xep_loai']}")

# 6. Biểu đồ cột ngang
st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(10, 6))
ax.barh(df["Ho_ten"], df["Tong_ket"])
ax.invert_yaxis()
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Điểm")
ax.set_ylabel("Sinh viên")
ax.set_xlim(0, 10)
plt.tight_layout()
st.pyplot(fig)

st.divider()
st.caption(f"Người tạo: {HO_TEN} - MSSV: {MSSV}")
