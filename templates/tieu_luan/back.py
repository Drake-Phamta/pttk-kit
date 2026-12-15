# -*- coding: utf-8 -*-
# Kết luận và tài liệu tham khảo.

unnumbered("CONCLUSION")
# Mỗi chương một câu kết quả bằng số; ba bài học; ba điểm mạnh và ba giới hạn tự đánh giá (Q45, Q49).
p("TODO: what each chapter produced, with numbers.")
p("TODO: three lessons, three strengths and three limitations of the system, and what you would improve.")

unnumbered("REFERENCES")
# Chỉ ghi nguồn đã mở và đọc; số [n] theo thứ tự trích trong bài. Mẫu kiểu ghi (theo bài V6):
refs = [
    "TODO lecturer, Information System Analysis and Design: assignment briefs, the notes on AI in e-commerce and the "
    "oral examination question bank, Posts and Telecommunications Institute of Technology, 2026.",
    "A. Dennis, B. H. Wixom and R. M. Roth, Systems Analysis and Design, 7th ed. Hoboken, NJ: Wiley, 2018.",
    "Object Management Group, OMG Unified Modeling Language (OMG UML), Version 2.5.1, 2017.",
]
for i, ref in enumerate(refs, 1):
    para = p(f"[{i}] {ref}", size=12, align=J, after=3)
    para.paragraph_format.left_indent = Cm(0.8)
    para.paragraph_format.first_line_indent = Cm(-0.8)
