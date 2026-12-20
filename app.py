import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. Cau hinh trang web
st.set_page_config(
    page_title="Quan ly diem sinh vien",
    page_icon="📚",
    layout="wide"
)

# 2. Tieu de
st.title("QUAN LY DIEM SINH VIEN")
st.write("Ung dung quan ly va thong ke diem sinh vien")

# 3. Tao du lieu 10 sinh vien
data = {
    'Ho va ten': [
        'Nguyen Van An',
        'Tran Thi Binh',
        'Le Van Cuong',
        'Pham Thi Dung',
        'Hoang Van Em',
        'Nguyen Thi Hoa',
        'Tran Van Khoa',
        'Le Thi Lan',
        'Pham Van Minh',
        'Do Thi Nga'
    ],
    'Chuyen can': [9, 8, 7, 10, 6, 8, 9, 7, 8, 9],
    'Giua ky': [8, 7, 6, 9, 5, 8, 7, 6, 9, 8],
    'Cuoi ky': [9, 8, 7, 10, 5, 9, 8, 7, 8, 9]
}

# 4. Ham tinh diem va xep loai
def tinh_diem(cc, gk, ck):
    return cc * 0.2 + gk * 0.3 + ck * 0.5

def xep_loai(diem):
    if diem >= 8.5:
        return 'Gioi'
    elif diem >= 7:
        return 'Kha'
    elif diem >= 5.5:
        return 'Trung binh'
    else:
        return 'Yeu'

# 5. Luu du lieu trong phien lam viec
if 'df' not in st.session_state:
    st.session_state.df = pd.DataFrame(data)

def cap_nhat_diem(df):
    df['Diem tong ket'] = df.apply(
        lambda row: tinh_diem(
            row['Chuyen can'],
            row['Giua ky'],
            row['Cuoi ky']
        ),
        axis=1
    )
    df['Xep loai'] = df['Diem tong ket'].apply(xep_loai)
    return df

st.session_state.df = cap_nhat_diem(st.session_state.df)
df = st.session_state.df

# 6. Thanh dieu khien ben trai
st.sidebar.header("BO LOC DU LIEU")

tu_khoa = st.sidebar.text_input("Tim kiem theo ten sinh vien")

loai_chon = st.sidebar.selectbox(
    "Loc theo xep loai",
    ["Tat ca", "Gioi", "Kha", "Trung binh", "Yeu"]
)

diem_min, diem_max = st.sidebar.slider(
    "Chon khoang diem tong ket",
    min_value=0.0,
    max_value=10.0,
    value=(0.0, 10.0),
    step=0.1
)

# 7. Loc du lieu
df_loc = df.copy()

if tu_khoa:
    df_loc = df_loc[
        df_loc['Ho va ten'].str.contains(
            tu_khoa,
            case=False,
            na=False
        )
    ]

if loai_chon != "Tat ca":
    df_loc = df_loc[df_loc['Xep loai'] == loai_chon]

df_loc = df_loc[
    (df_loc['Diem tong ket'] >= diem_min) &
    (df_loc['Diem tong ket'] <= diem_max)
]

# 8. Thong ke chung
st.header("1. THONG KE TONG QUAN")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Tong sinh vien", len(df))

with col2:
    st.metric("Diem trung binh", round(df['Diem tong ket'].mean(), 2))

with col3:
    st.metric("Diem cao nhat", round(df['Diem tong ket'].max(), 2))

with col4:
    st.metric("Diem thap nhat", round(df['Diem tong ket'].min(), 2))

# 9. Thong ke xep loai
st.header("2. THONG KE XEP LOAI")

thong_ke = df['Xep loai'].value_counts()

st.write(thong_ke)

# 10. Bang diem
st.header("3. BANG DIEM SINH VIEN")

st.write("Danh sach sinh vien sau khi loc:")

st.dataframe(df_loc, use_container_width=True)

# 11. Bieu do diem
st.header("4. BIEU DO DIEM TONG KET")

fig, ax = plt.subplots(figsize=(10, 6))

ax.barh(
    df_loc['Ho va ten'],
    df_loc['Diem tong ket']
)

ax.set_xlabel("Diem tong ket")
ax.set_ylabel("Ho va ten")
ax.set_xlim(0, 10)
ax.set_title("Diem tong ket cua sinh vien")

plt.tight_layout()

st.pyplot(fig)
plt.close(fig)

# 12. Them sinh vien moi
st.header("5. THEM SINH VIEN")

with st.form("form_them_sinh_vien"):
    ho_ten = st.text_input("Ho va ten sinh vien")

    cc = st.number_input(
        "Diem chuyen can",
        min_value=0.0,
        max_value=10.0,
        value=8.0
    )

    gk = st.number_input(
        "Diem giua ky",
        min_value=0.0,
        max_value=10.0,
        value=8.0
    )

    ck = st.number_input(
        "Diem cuoi ky",
        min_value=0.0,
        max_value=10.0,
        value=8.0
    )

    nut_them = st.form_submit_button("Them sinh vien")

    if nut_them:
        if ho_ten.strip() == "":
            st.error("Vui long nhap ho va ten!")
        elif ho_ten.strip().lower() in df['Ho va ten'].str.lower().values:
            st.error("Sinh vien nay da ton tai!")
        else:
            diem = tinh_diem(cc, gk, ck)
            loai = xep_loai(diem)

            dong_moi = pd.DataFrame([{
                'Ho va ten': ho_ten.strip(),
                'Chuyen can': cc,
                'Giua ky': gk,
                'Cuoi ky': ck,
                'Diem tong ket': diem,
                'Xep loai': loai
            }])

            st.session_state.df = pd.concat(
                [st.session_state.df, dong_moi],
                ignore_index=True
            )

            st.success("Da them sinh vien thanh cong!")
            st.rerun()

# 13. Tai bang diem ve may
st.header("6. XUAT DU LIEU")

file_csv = df.to_csv(index=False).encode('utf-8-sig')

st.download_button(
    label="Tai bang diem CSV",
    data=file_csv,
    file_name="bang_diem_sinh_vien.csv",
    mime="text/csv"
)