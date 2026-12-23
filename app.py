import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
data = {
    "Họ_tên": [
        "Nguyễn Văn An",
        "Trần Thị Bình",
        "Lê Thị Chi",
        "Phạm Quốc Dũng",
        "Hoàng Thị Hà",
        "Vũ Thị Lan",
        "Đặng Quang Minh",
        "Bùi Hải Nam",
        "Đỗ Gia Phúc",
        "Ngô Thùy Trang",
    ],
    "Chuyên_cần": [8.0, 9.0, 7.0, 10.0, 8.0, 6.0, 9.0, 7.0, 8.0, 10.0],
    "Giữa_kỳ": [7.0, 8.0, 8.0, 9.0, 7.0, 6.0, 9.0, 8.0, 7.0, 9.0],
    "Cuối_kỳ": [8.0, 9.0, 7.0, 9.0, 8.0, 7.0, 9.0, 8.0, 8.0, 10.0],
}
df = pd.DataFrame(data)
df["Tổng_kết"] = (
    0.2 * df["Chuyên_cần"] + 0.3 * df["Giữa_kỳ"] + 0.5 * df["Cuối_kỳ"]
).round(2)
def xep_loai(diem):
  if diem >= 8.5:
    return "Giỏi"
  elif diem >= 7.0:
    return "Khá"
  elif diem >= 5.0:
    return "Trung bình"
  else:
    return "Yếu"
df["Xếp_loại"] = df["Tổng_kết"].apply(xep_loai)
st.subheader("1. Bảng điểm tổng hợp")
st.dataframe(df, use_container_width=True)
st.subheader("2. Thống kê lớp học")
diem_tb = df["Tổng_kết"].mean()
sv_cao_nhat = df.loc[df["Tổng_kết"].idxmax()]
sv_thap_nhat = df.loc[df["Tổng_kết"].idxmin()]
so_sv_dat = (df["Tổng_kết"] >= 5.0).sum()
col1, col2, col3, col4 = st.columns(4)
col1.metric("Điểm TB lớp", f"{diem_tb:.2f}")
col2.metric("Cao nhất", f"{sv_cao_nhat['Họ_tên']} ({sv_cao_nhat['Tổng_kết']})")
col3.metric(
    "Thấp nhất", f"{sv_thap_nhat['Họ_tên']} ({sv_thap_nhat['Tổng_kết']})"
)
col4.metric("Số SV đạt", f"{so_sv_dat}/10")
st.subheader("3. Tra cứu điểm cá nhân")
ten_sv = st.selectbox("Chọn sinh viên để xem chi tiết:", df["Họ_tên"])
sv_info = df[df["Họ_tên"] == ten_sv].iloc[0]

st.write(f"**Họ tên:** {sv_info['Họ_tên']}")
st.write(
    f"**Chuyên cần:** {sv_info['Chuyên_cần']} | **Giữa kỳ:**"
    f" {sv_info['Giữa_kỳ']} | **Cuối kỳ:** {sv_info['Cuối_kỳ']}"
)
st.write(
    f"**Điểm tổng kết:** {sv_info['Tổng_kết']} — **Xếp loại:**"
    f" {sv_info['Xếp_loại']}"
)
st.subheader("4. Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(8, 5))
ax.barh(df["Họ_tên"], df["Tổng_kết"], color="#5a9df5")
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ và tên")
ax.set_xlim(0, 10)
ax.invert_yaxis()
ax.grid(axis="x", linestyle="--", alpha=0.5)
st.pyplot(fig)
st.markdown("---")
st.caption("Người thực hiện: Nguyễn Thị Thùy Duyên - MSSV: 044308002662")
