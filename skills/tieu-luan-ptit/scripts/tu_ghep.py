"""Common two-syllable words of academic Vietnamese: a line break between their syllables reads as two words.

Used by ngat_dong_bang.py (table cells) and soat_pdf.py (titles). A content file adds its own words in COMPOUNDS.
"""
BASE = {
    "giao dịch", "ngân hàng", "tài chính", "chính xác", "sản phẩm", "tiết kiệm", "danh mục", "cảnh báo", "thời gian",
    "người dùng", "dữ liệu", "hạng mục", "chi tiêu", "giọng nói", "hóa đơn", "ngân sách", "phân loại", "nhận diện",
    "hướng dẫn", "chương trình", "giáo dục", "quảng cáo", "miễn phí", "tính năng", "kết nối", "liên kết", "trợ lý",
    "gợi ý", "dự báo", "khuyến nghị", "phù hợp", "thương mại", "kiểm thử", "kiểm tra", "công thức", "thông tin",
    "xác nhận", "bảo mật", "sự cố", "nhật ký", "ẩn danh", "thử nghiệm", "đánh giá", "hành vi", "ghi chép", "biểu mẫu",
    "trò chuyện", "đồng hồ", "số dư", "kịch bản", "biến động", "ngôn ngữ", "tự nhiên", "trả lời", "quy tắc",
    "quy trình", "công bằng", "sinh viên", "hoàn cảnh", "tùy chỉnh", "đơn giản", "chính sách", "tài trợ", "mức độ",
    "chỉ tiêu", "nghiêm trọng", "tiếp nhận", "yêu cầu", "thang đo", "cảm nhận", "hữu ích", "so sánh", "quen thuộc",
    "nhập liệu", "trung bình", "phân tích", "diễn giải", "nổi bật", "trích xuất", "bắt buộc", "cố định", "tối thiểu",
    "ý kiến", "giả định", "đơn vị", "chuẩn hóa", "phân quyền", "mã hóa", "tin cậy", "đánh dấu", "công khai",
    "nội dung", "rà soát", "cá nhân", "ngắn hạn", "dài hạn", "phỏng vấn", "bảng hỏi", "tình huống", "câu hỏi",
    "giới hạn", "bỏ qua", "thực hiện", "chuyển tiền", "mục tiêu", "sai số", "tỷ lệ", "hiệu quả", "thông thường",
    "lợi ích", "xung đột", "phụ thuộc", "khác nhau", "ước lượng", "xảy ra", "thiệt hại", "doanh nghiệp", "kế toán",
    "chứng từ", "kiểm soát", "báo cáo", "lợi nhuận", "doanh thu", "chi phí", "tài sản", "nguồn vốn", "công nợ",
    "thuế suất", "hạch toán", "kiểm toán", "quản lý", "quản trị", "nghiên cứu", "phương pháp", "kết quả", "giải pháp",
    "ứng dụng", "công nghệ", "hệ thống", "mô hình", "thị trường", "khách hàng", "dịch vụ", "pháp luật", "quy định",
    "văn bản", "nhà nước", "chính phủ", "xã hội", "kinh tế", "phát triển", "chiến lược", "đổi mới", "sáng tạo",
    "thực trạng", "nguyên nhân", "hạn chế", "rủi ro", "khả thi", "đề xuất", "trí tuệ", "nhân tạo", "học máy",
    "tự động", "điện tử", "trực tuyến", "thanh toán", "tiền mặt", "lãi suất", "tín dụng", "đầu tư", "bảo hiểm",
    "lý thuyết", "cơ sở", "tổng quan", "vai trò", "đặc điểm", "khái niệm", "lịch sử", "cách mạng", "chủ nghĩa",
}


def split_between(left, right, compounds=BASE):
    """True when the break between two lines falls inside a compound: “tài / chính”. “chuẩn hóa / đơn vị” is not a
    split “hóa đơn”: when either syllable also forms a word with its own neighbour, the break falls between words."""
    left, right = left.lower().split(), right.lower().split()
    if not left or not right:
        return False
    pair = f"{left[-1]} {right[0]}".strip(",.;:()")
    before = f"{left[-2]} {left[-1]}".strip(",.;:()") if len(left) > 1 else ""
    after = f"{right[0]} {right[1]}".strip(",.;:()") if len(right) > 1 else ""
    return pair in compounds and before not in compounds and after not in compounds
