---
name: pttk-ptit
description: Bộ kit môn Phân tích và thiết kế hệ thống thông tin (PTIT, Information Systems Analysis and Design) - làm tiểu luận 6 chương bằng tiếng Anh, sơ đồ Visual Paradigm (use case, activity, DFD, BPMN, class, ERD, sequence), Synchronize to ERD, Generate Database, Instant Generator, code ba tầng Controller/Service/DAO/Model, soát bài, chuẩn bị demo và vấn đáp theo ngân hàng 50 câu và 5 tiêu chí của thầy. Dùng skill này mỗi khi sinh viên nhắc tới môn PTTK HTTT, tiểu luận/minor thesis của môn, Visual Paradigm, data model, kế thừa lớp sản phẩm, "code VP sinh chạy chưa", buổi demo, vấn đáp, hay câu hỏi trong ngân hàng 50 câu.
---

# Bộ kit PTTK HTTT (PTIT)

Bộ kit đầy đủ nằm ở: `{{KIT_PATH}}`

Khi skill này được gọi:

1. Đọc `{{KIT_PATH}}/CLAUDE.md` (luật cứng, câu hỏi phải hỏi sinh viên, bản đồ bộ kit, cổng chất lượng).
2. Đọc `{{KIT_PATH}}/playbook/00_lo_trinh.md` và chọn lộ trình theo số ngày tới buổi demo hoặc vấn đáp.
3. Đọc phần playbook đúng việc đang làm:
   - thầy chấm gì, 5 tiêu chí, ngân hàng câu hỏi: `playbook/01_thay_cham_gi.md`
   - quy trình, ba file VP: `playbook/02_quy_trinh.md`
   - sơ đồ, ký pháp, 15 điểm sạch: `playbook/03_bieu_do_vp.md`
   - data model, Synchronize, Generate Database, chuẩn hoá: `playbook/04_data_model_db.md`
   - thiết kế, tầng, Instant Generator, "code VP sinh chạy chưa", code, test: `playbook/05_thiet_ke_code.md`
   - viết tiểu luận (cấu trúc, văn phong, định dạng): `playbook/06_viet_tieu_luan.md`
   - dựng và soát: `playbook/07_dung_va_soat.md`
   - demo và vấn đáp, thi thử: `playbook/08_demo_va_van_dap.md`
   - cài đặt Windows và Mac, chuẩn bị máy: `playbook/09_may_moc.md`
   - các bẫy đã gặp: `playbook/10_bay_da_gap.md`
   - dùng tài liệu tham khảo mà không chép: `playbook/11_dung_tai_lieu_tham_khao.md`
4. Dự án của sinh viên thường ở `{{KIT_PATH}}/du_an/`; nhật ký `du_an/CONTROL.md`. Chưa có thì tạo bằng
   `python {{KIT_PATH}}/tools/tao_du_an.py` (Mac: `python3`), sau khi hỏi sinh viên các câu ở mục 2 của `CLAUDE.md`.

Luật không đổi: bài là của sinh viên (không chép câu, sơ đồ, code của bài tham khảo); sinh viên phải tự thao tác VP
được; bài nộp tiếng Anh; không gạch ngang dài; sơ đồ sạch tuyệt đối; tên khớp từ yêu cầu tới code; không bịa số liệu;
`private/` không bao giờ lên chỗ công khai.
