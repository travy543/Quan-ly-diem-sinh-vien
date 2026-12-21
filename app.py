Python 3.14.11 (tags/v3.14.11:28de0e3, Dec  8 2026, 12:52:58) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.

import streamlit as st
import pandas as pd
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
tieude = ["Họ và tên", "Điểm chuyên cần", "Điểm giữa kỳ", "Điểm cuối kỳ"]
nguoi1 = ["Lan",8,2,7]
nguoi2 = ["Hồng",8,9,9]
nguoi3 = ["Vân",9,7,6]
nguoi4 = ["Hương",9,8,8]
nguoi5 = ["Khanh",5,6,8]
nguoi6 = ["Hằng",7,7,9]
nguoi7 = ["Kim",9,3,2]
nguoi8 = ["Long",8,1,1]
nguoi9 = ["Khánh",2,3,8]
nguoi10 = ["Khoa",7,9,6]
danhsach = [nguoi1, nguoi2, nguoi3, nguoi4, nguoi5, nguoi6, nguoi7, nguoi8, nguoi9, nguoi10]
dataframe = pd.DataFrame(danhsach, columns=tieude)
dataframe["Tong_ket"] = 0.2*dataframe["Điểm chuyên cần"] + 0.3*dataframe["Điểm giữa kỳ"] + 0.5*dataframe["Điểm cuối kỳ"]
import pandas as pd
import matplotlib.pyplot as plt
tieude = ["Họ và tên", "Điểm chuyên cần", "Điểm giữa kỳ", "Điểm cuối kỳ"]
nguoi1 = ["Lan",8,2,7]
nguoi2 = ["Hồng",8,9,9]
nguoi3 = ["Vân",9,7,6]
nguoi4 = ["Hương",9,8,8]
nguoi5 = ["Khanh",5,6,8]
nguoi6 = ["Hằng",7,7,9]
nguoi7 = ["Kim",9,3,2]
nguoi8 = ["Long",8,1,1]
nguoi9 = ["Khánh",2,3,8]
nguoi10 = ["Khoa",7,9,6]
danhsach = [nguoi1, nguoi2, nguoi3, nguoi4, nguoi5, nguoi6, nguoi7, nguoi8, nguoi9, nguoi10]
dataframe = pd.DataFrame(danhsach, columns = tieude)
dataframe["Tong_ket"] = 0.2*dataframe["Điểm chuyên cần"] + 0.3*dataframe["Điểm giữa kỳ"] + 0.5*dataframe["Điểm cuối kỳ"]
def Xep_loai(Tong_ket):
    if Tong_ket >= 8.5:
        return "Giỏi"
    elif Tong_ket >= 7:
        return "Khá"
    elif Tong_ket >= 5:
        return "Trung bình"
    else:
        return "Yếu"
dataframe["Xep_loai"] = dataframe["Tong_ket"].apply(Xep_loai)
diemtrungbinh = dataframe["Tong_ket"].mean()
svcaonhat = dataframe.loc[dataframe["Tong_ket"].idxmax()]
svthapnhat = dataframe.loc[dataframe["Tong_ket"].idxmin()]
sosvdat = (dataframe["Tong_ket"] >= 5).sum()
print("Điểm trung bình của lớp là: ",diemtrungbinh)
print("Sinh viên cao nhất:", svcaonhat["Họ và tên"], svcaonhat["Tong_ket"])
print("Sinh viên thấp nhất:", svthapnhat["Họ và tên"], svthapnhat["Tong_ket"])
print("Số sinh viên đạt:", sosvdat)
... 
... plt.figure(figsize=(10, 5))
... plt.barh(dataframe["Họ và tên"], dataframe["Tong_ket"], color='skyblue')
... plt.title("Biểu đồ điểm tổng kết của 10 sinh viên")
... plt.xlabel("Sinh viên")
... plt.ylabel("Điểm tổng kết")
... plt.ylim(0, 10)
... plt.show()
... 
... display(dataframe)
... st.subheader("1. Bảng điểm sinh viên")
... st.dataframe(dataframe, use_container_width=True)
... diemtrungbinh = dataframe["Tổng kết"].mean()
... svcaonhat = dataframe.loc[dataframe["Tổng kết"].idxmax()]
... svthapnhat = dataframe.loc[dataframe["Tổng kết"].idxmin()]
... sosvdat = (dataframe["Tổng kết"] >= 5).sum()
... 
... st.subheader("2. Thống kê kết quả")
... 
... cot1, cot2, cot3 = st.columns(3)
... 
... cot1.metric("Điểm trung bình", round(diemtrungbinh, 2))
... cot2.metric("Điểm cao nhất", svcaonhat["Tổng kết"])
... cot3.metric("Số sinh viên đạt", int(sosvdat))
... 
... st.write("Sinh viên có điểm cao nhất:", svcaonhat["Họ và tên"])
... st.write("Sinh viên có điểm thấp nhất:", svthapnhat["Họ và tên"])
... 
... st.subheader("3. Tra cứu điểm sinh viên")
... 
... ten_sv = st.selectbox(
...     "Chọn tên sinh viên:",
...     dataframe["Họ và tên"]
... )
... 
... thongtin = dataframe[dataframe["Họ và tên"] == ten_sv]
... st.write(thongtin)
... 
... 
... st.subheader("4. Biểu đồ điểm tổng kết")
... 
... bieudo = dataframe.set_index("Họ và tên")["Tổng kết"]
... st.bar_chart(bieudo)
... 
... 
... st.caption("Người thực hiện: Nguyễn Thị Trà Vy - MSSV: 042308112256")
