# -*- coding: utf-8 -*-
# Chương 1: Requirement Determination. Viết bằng tiếng Anh, ngôi thứ nhất. Hướng dẫn: playbook/06_viet_tieu_luan.md.
# Mỗi "TODO" phải được thay bằng chữ của bạn (tools/soat_pdf.py báo chỗ còn sót).

chapter("Requirement Determination")

h2("1.1. Requirements in the Development Life Cycle")
# Yêu cầu nằm ở đâu trong SDLC, vì sao sai ở đây đắt nhất (Q3).
p("TODO: Requirements in the Development Life Cycle.")

h2("1.2. Investigation Approach")
# Thu thập yêu cầu bằng cách nào, với ai; bảng kỹ thuật thu thập (Q6).
p("TODO: Investigation Approach. Table " + nt() + " lists the techniques I used.", keep=True)
table("Fact-finding techniques I used", [
    ["Technique", "What it gives", "How I applied it"],
    ["TODO", "TODO", "TODO"],
], [3.5, 6.0, 6.5])

h2("1.3. Business Context and Activities")
# Doanh nghiệp của chuyên đề, quy mô, hoạt động chính (Q1).
p("TODO: Business Context and Activities.")

h2("1.4. Stakeholder Analysis")
# Bảng bên liên quan: loại, vai trò, mối quan tâm (Q4).
p("TODO: Stakeholder Analysis.")

h2("1.5. Information Analysis")
# Thông tin cần quản lý, ai tạo, ai dùng.
p("TODO: Information Analysis.")

h2("1.6. Current Problems")
# Bảng vấn đề → nguyên nhân gốc → hệ quả.
p("TODO: Current Problems.")

h3("1.6.1. The As-Is Process")
# BPMN As-Is: pool, lane; chỉ ra từng vấn đề trên hình (Q13).
p("TODO: The As-Is Process.")
p("Figure " + nf() + " TODO: one sentence that introduces the figure before it appears.", keep=True)
figure("hinh_mau.png", "TODO: a caption that says what the figure shows", width_cm=15)
# ảnh thật: figure("vp/png/B1.png", "...") (đường dẫn trong thư mục dự án). Sơ đồ rộng: landscape(); figure(...); portrait()

h2("1.7. Scope, Boundary and Context")
# Trong và ngoài phạm vi.
p("TODO: Scope, Boundary and Context.")

h2("1.8. System Objectives")
# Mục tiêu đo được.
p("TODO: System Objectives.")

h3("1.8.1. The To-Be Process")
# BPMN To-Be; so với As-Is: bước nào hệ thống làm thay (Q13).
p("TODO: The To-Be Process.")

h2("1.9. From Stakeholders to Needs")
# Nhu cầu N01... gắn với bên liên quan.
p("TODO: From Stakeholders to Needs.")

h2("1.10. Business Rules")
# Bảng BR01...: luật, nguồn, nơi kiểm trong hệ thống (Q28).
p("TODO: Business Rules.")

h3("1.10.1. Transaction States")
# Trạng thái đơn hàng, thanh toán và các chuyển trạng thái được phép.
p("TODO: Transaction States.")

h2("1.11. Functional Requirements")
# FR01...: tác nhân, kích hoạt, kết quả; ưu tiên (Q5, Q8).
p("TODO: Functional Requirements.")

h2("1.12. Non-functional Requirements")
# NFR có con số và cách đo (Q9).
p("TODO: Non-functional Requirements.")

h2("1.13. Requirement Cards and Acceptance Criteria")
# Vài thẻ yêu cầu, tiêu chí chấp nhận.
p("TODO: Requirement Cards and Acceptance Criteria.")

h2("1.14. Prioritization")
# MoSCoW và lý do.
p("TODO: Prioritization.")

h2("1.15. Validating the Requirements")
# Bản nháp yếu → bản tốt; cách kiểm định.
p("TODO: Validating the Requirements.")

h2("1.16. Managing Requirement Change")
# Quy trình khi có yêu cầu mới (Q10).
p("TODO: Managing Requirement Change.")

h2("1.17. Traceability")
# Ma trận nhu cầu → FR → use case (Q8, Q50).
p("TODO: Traceability.")

h2("1.18. Requirements for the AI Extension")
# Yêu cầu riêng của phần AI (Q47).
p("TODO: Requirements for the AI Extension.")

h2("1.19. Actors")
# Actor và loại.
p("TODO: Actors.")

h2("1.20. Use Case Model")
# Giới thiệu mô hình use case.
p("TODO: Use Case Model.")

h3("1.20.1. General Use Case Diagram")
# Use case tổng quát; include, extend, generalization đúng nghĩa (Q14).
p("TODO: General Use Case Diagram.")

h3("1.20.2. Detailed Use Case Diagrams")
# Mỗi phân hệ một sơ đồ.
p("TODO: Detailed Use Case Diagrams.")

h2("1.21. Use Case Specifications")
# Đặc tả các use case chính: tiền điều kiện, luồng chính, luồng thay thế, ngoại lệ, hậu điều kiện, luật (Q15).
p("TODO: Use Case Specifications.")

h2("1.22. Chapter Summary")
# Tóm tắt bằng số; sáu thành phần của HTTT; SRS nằm ở đâu (Q1, Q7).
p("TODO: Chapter Summary.")
