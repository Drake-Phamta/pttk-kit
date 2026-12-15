# -*- coding: utf-8 -*-
# Thông tin của bài: sửa hết các dòng có "<...>". build_essay.py và front.py đọc file này.
META = {
    "author": "<Họ và tên đầy đủ, có dấu>",          # thuộc tính tác giả của file Word, PDF
    "student_id": "<B23DCxx000>",
    "class": "<04>",
    "group": "<10>",                                   # bỏ trống "" nếu lớp không chia nhóm
    "lecturer": "<Học hàm, học vị, tên giảng viên>",   # bỏ trống "" nếu không ghi trên bìa
    "version": "<V1>",                                 # bỏ trống "" nếu lớp không ghi phiên bản
    "place_date": "Hanoi, <Month> <Year>",
    "title": "<Main title of the essay>",
    "subtitle": "<Analysis and Design of ... with ...>",
    "header": "Information Systems Analysis and Design: <short name of your system>",
    "subject": "Information Systems Analysis and Design - course essay",
    # thư mục ảnh cho figure("ten.png"); figure("vp/png/A10.png") thì lấy theo đường dẫn trong thư mục dự án
    "figdir": "Anh_bieu_do",
    # các phần ghép theo thứ tự; bỏ hoặc thêm file ở đây
    "parts": ["front.py", "ch1.py", "ch2.py", "ch3.py", "ch4.py", "ch5.py", "ch6.py", "back.py"],
    # tên file ra (không đuôi, không dấu, không ký tự < > : " / \ | ? *), theo quy định thầy ghi cho lớp,
    # ví dụ lớp 04 nhóm 10: "minorthesis_04_10_nguyenvana"
    "file_name": "minorthesis_lop_nhom_ten",
}
