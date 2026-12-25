
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. CAU HINH TRANG WEB
st.set_page_config(
    page_title="Quan ly diem sinh vien",
    page_icon="📚",
    layout="wide"
)

st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 2. TAO DU LIEU
data = {
    "Ho_ten": [
        "An", "Binh", "Chi", "Dung", "Ha",
        "Lan", "Minh", "Nam", "Phuc", "Trang"
    ],
    "Chuyen_can": [9, 8, 10, 7, 8, 6, 9, 7, 8, 10],
    "Giua_ky": [8, 7, 9, 8, 7, 6, 8, 9, 7, 9],
    "Cuoi_ky": [9, 8, 8, 9, 8, 7, 9, 8, 8, 10]
}

df = pd.DataFrame(data)

# 3. TINH DIEM TONG KET
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
)

# 4. XEP LOAI
def xep_loai(diem):
    if diem >= 8.5:
        return "Gioi"
    elif diem >= 7:
        return "Kha"
    elif diem >= 5:
        return "Trung binh"
    else:
        return "Yeu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# 5. HIEN THI BANG DIEM
st.subheader("Bang diem sinh vien")

st.dataframe(
    df.rename(columns={
        "Ho_ten": "Ho ten",
        "Chuyen_can": "Chuyen can",
        "Giua_ky": "Giua ky",
        "Cuoi_ky": "Cuoi ky",
        "Tong_ket": "Tong ket",
        "Xep_loai": "Xep loai"
    }),
    use_container_width=True,
    hide_index=True
)

# 6. THONG KE
st.subheader("Thong ke ket qua hoc tap")

diem_tb = df["Tong_ket"].mean()
sv_cao_nhat = df.loc[df["Tong_ket"].idxmax()]
sv_thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_sv_dat = (df["Tong_ket"] >= 5).sum()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Diem trung binh", round(diem_tb, 2))
col2.metric("So sinh vien dat", so_sv_dat)
col3.metric("Diem cao nhat", sv_cao_nhat["Tong_ket"])
col4.metric("Diem thap nhat", sv_thap_nhat["Tong_ket"])

st.write("Sinh vien cao nhat:", sv_cao_nhat["Ho_ten"])
st.write("Sinh vien thap nhat:", sv_thap_nhat["Ho_ten"])

# 7. TRA CUU SINH VIEN
st.subheader("Tra cuu diem sinh vien")

ten_sv = st.selectbox(
    "Chon sinh vien:",
    df["Ho_ten"]
)

sv = df[df["Ho_ten"] == ten_sv].iloc[0]

st.write("Ho ten:", sv["Ho_ten"])
st.write("Diem chuyen can:", sv["Chuyen_can"])
st.write("Diem giua ky:", sv["Giua_ky"])
st.write("Diem cuoi ky:", sv["Cuoi_ky"])
st.write("Diem tong ket:", round(sv["Tong_ket"], 2))
st.write("Xep loai:", sv["Xep_loai"])

# 8. BIEU DO
st.subheader("Bieu do diem tong ket")

fig, ax = plt.subplots(figsize=(10, 5))

ax.bar(df["Ho_ten"], df["Tong_ket"])
ax.set_title("Diem tong ket cua 10 sinh vien")
ax.set_xlabel("Ho ten sinh vien")
ax.set_ylabel("Diem tong ket")
ax.set_ylim(0, 10)

st.pyplot(fig)

# 9. THONG TIN NGUOI TAO
st.divider()

st.caption("Nguoi thuc hien: LAM THI THANH TUYEN")
