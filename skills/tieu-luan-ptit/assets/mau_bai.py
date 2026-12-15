"""Nội dung một tiểu luận cho skill tieu-luan-ptit. Chép file này (và hinh-mau.png nếu còn dùng) sang thư mục làm bài,
đặt tên mới, rồi viết đè lên phần mẫu. Dựng: python <skill>/scripts/dung_tieu_luan.py bai.py <ra.docx>

Đánh dấu trong chữ:
  **đậm**, *nghiêng*
  [@khoa] hoặc [@khoa, tr. 12; @khoa2]  trích dẫn; khóa nằm trong SOURCES, bản dựng đổi thành [n], [n, tr. 12]
  \u00a0                                dấu cách không ngắt, giữ hai chữ trên cùng một dòng: "3\u00a0triệu đồng"

Các loại khối, theo thứ tự đọc:
  ("muc", tên)                      mục của Mở đầu, tự đánh số 1., 2., …
  ("h2", tên) … ("h5", tên)         mục 1.1, 1.1.1, 1.1.1.1, a., tự đánh số; không chấm, không hai chấm ở cuối
  ("p", đoạn văn)
  ("bullet", ý), ("bullet2", ý con) gạch đầu dòng “–” và “+”
  ("num", bước), ("num2", ý con)    danh sách 1), 2) và a), b); mỗi danh sách tự bắt đầu lại từ 1)
  ("guide", lời dặn)                dòng hướng dẫn chữ xám; phải xóa hết trước khi nộp
  ("table", dict(caption, header, rows, widths, center, source, note, split))
      widths tính bằng twip (567 twip = 1 cm), tổng tối đa 9072 (16 cm); center là các cột căn giữa;
      source bắt đầu bằng “Nguồn:”; note là dòng ghi chú tùy chọn; split=True cho bảng dài hơn một trang
  ("figure", dict(image, width_cm, caption, source))
      image tính từ thư mục của file này (hoặc META["image_root"]); width_cm tối đa 16
Bảng và hình chỉ đặt trong chương hoặc phụ lục. Chú thích và tên mục không chứa trích dẫn: nguồn ghi ở dòng “Nguồn:”.

Bản dựng tự làm ba việc, không cần đánh dấu:
  giữ liền khoảng số (11–12, 2021–2026) và trích dẫn có trang ([14, tr. 88]) trên cùng một dòng;
  xếp chữ viết tắt theo a, b, c;
  đánh số trích dẫn theo danh mục và bỏ khỏi danh mục những nguồn không được trích.
"""

META = dict(
    # Bắt buộc.
    faculty="Khoa Tài chính Kế toán 1",
    kind="Tiểu luận giữa kỳ",                          # in hoa to trên bìa
    course="Tên học phần",                             # đúng như thời khóa biểu
    # Tên đề tài trên bìa: tự ngắt dòng ở chỗ hợp lý, không tách từ ghép (“tài / chính”).
    title_lines=["Tên đề tài viết thành một", "hoặc hai dòng cân nhau"],
    place_date="Hà Nội, tháng 11 năm 2026",            # tháng nộp bài
    author="Nguyễn Văn A",                             # tác giả và người sửa cuối trong thuộc tính file
    # Tùy chọn (giá trị mặc định ghi trong ngoặc).
    school="Học viện Công nghệ Bưu chính Viễn thông",  # (như bên trái)
    subtitle="phụ đề sau dấu hai chấm, để trống nếu không có",   # ("")
    course_code="",                                    # ("") ví dụ "FIA1376"; có thì ghi vào thuộc tính file
    cover_info=[("Giảng viên:", "ThS. Họ và tên"), ("Mã học phần:", "…"), ("Mã lớp:", "…"), ("Nhóm:", "…")],
    keywords="từ khóa 1; từ khóa 2",                   # ("") thuộc tính file
    header=None,                                       # (tên học phần) chữ bên trái đầu trang
    max_pages=20,                                      # (không giới hạn) báo khi bản dựng vượt số trang này
    front_lists=True,                                  # (True) False: bỏ Danh mục bảng, Danh mục hình (bài ngắn)
    image_root=None,                                   # (thư mục file này) nơi tìm ảnh của các hình
    # Độ rộng cột tính bằng twip, chỉ đặt khi muốn khác mặc định:
    # cover_info_widths=(2790, 3410),   (tự tính để khối thông tin nằm giữa khung bìa)
    # member_widths=(850, 4200, 2300),  bảng thành viên trên bìa
    # abbr_widths=(1450, 3620, 4002),   bảng chữ viết tắt
)

# Bài cá nhân: để MEMBERS = [] và thêm ("Sinh viên:", "…"), ("Mã sinh viên:", "…") vào cover_info.
MEMBERS = [("Họ và tên thành viên 1", "Mã sinh viên"), ("Họ và tên thành viên 2", "Mã sinh viên")]

# Chỉ giữ chữ viết tắt thực sự dùng; lần đầu xuất hiện trong bài phải viết đầy đủ kèm chữ viết tắt trong ngoặc.
ABBREVIATIONS = [("AI", "Artificial Intelligence", "Trí tuệ nhân tạo"),
                 ("TAM", "Technology Acceptance Model", "Mô hình chấp nhận công nghệ")]

PAGE_BUDGET = {"Mở đầu": 1, "Chương 1": 3, "Chương 2": 4, "Kết luận": 1}

INTRO = [
    ("muc", "Lý do chọn đề tài"),
    ("guide", "khoảng 0,5 trang. Bối cảnh, vấn đề cụ thể và vì sao đề tài đáng nghiên cứu. Mỗi con số đi kèm nguồn, "
              "nơi khảo sát, cỡ mẫu và năm."),
    ("muc", "Mục tiêu nghiên cứu"),
    ("guide", "khoảng 0,3 trang. Một câu mục tiêu chung, sau đó 3–4 mục tiêu cụ thể ứng với các chương."),
    ("muc", "Đối tượng và phạm vi nghiên cứu"),
    ("guide", "khoảng 0,2 trang. Câu về đối tượng tách khỏi câu về phạm vi; phạm vi gồm nội dung, không gian và thời "
              "gian."),
    ("muc", "Phương pháp nghiên cứu"),
    ("guide", "khoảng 0,3 trang. Gọi đúng tên các phương pháp thực sự dùng và tiêu chí chọn nguồn; không tự khảo sát "
              "thì nói rõ."),
    ("muc", "Kết cấu của tiểu luận"),
    ("p", "Ngoài Mở đầu, Kết luận và Tài liệu tham khảo, tiểu luận gồm hai chương: Chương 1 trình bày cơ sở lý thuyết, "
          "Chương 2 trình bày …"),
]

CHAPTERS = [
    ("Cơ sở lý thuyết", [
        ("guide", "khoảng 3 trang. Khái niệm chính có định nghĩa dẫn nguồn; lý thuyết hoặc mô hình mà các chương sau "
                  "dùng tới."),
        ("h2", "Tên mục cấp hai"),
        ("p", "Đoạn văn mẫu có trích dẫn. Theo mô hình chấp nhận công nghệ (Technology Acceptance Model – TAM), việc "
              "người dùng chấp nhận một công nghệ phụ thuộc chủ yếu vào hai yếu tố: cảm nhận về tính hữu ích và cảm "
              "nhận về tính dễ sử dụng [@davis1989]."),
        ("h3", "Tên mục cấp ba"),
        ("p", "Đoạn văn mẫu có chữ **đậm**, chữ *nghiêng* và một số tiền viết liền với đơn vị: 3\u00a0triệu đồng."),
        ("bullet", "Gạch đầu dòng cấp một, viết thành câu đủ chủ ngữ và vị ngữ."),
        ("bullet2", "Ý con cấp hai."),
        ("num", "Bước thứ nhất của một danh sách có thứ tự."),
        ("num2", "Ý con của bước thứ nhất."),
        ("num", "Bước thứ hai."),
        ("h2", "Mẫu bảng và hình"),
        ("p", "Bảng 1.1 và Hình 1.1 là mẫu trình bày: bảng có chú thích ở trên, hình có chú thích ở dưới, cả hai có "
              "dòng nguồn và được nhắc tới trong đoạn văn trước khi xuất hiện."),
        ("table", dict(
            caption="Tên bảng viết ngắn gọn",
            header=("Tiêu chí", "Cột thứ hai", "Cột thứ ba"),
            rows=[("Dòng thứ nhất", "…", "…"), ("Dòng thứ hai", "…", "…")],
            widths=[3072, 3000, 3000],
            center=(1, 2),
            source="Nguồn: Nhóm tác giả tổng hợp từ [@oecd2021]",
        )),
        ("figure", dict(image="hinh-mau.png", width_cm=12, caption="Tên hình viết ngắn gọn",
                        source="Nguồn: Nhóm tác giả đề xuất")),
    ]),
    ("Thực trạng", [
        ("guide", "khoảng 4 trang. Mỗi nhận định có số liệu hoặc dẫn chứng kèm nguồn; số liệu chỉ lấy đúng như nguồn in."),
        ("h2", "Tên mục cấp hai"),
        # \u00a0 trước trích dẫn giữ số [n] cùng dòng với chữ đứng trước nó.
        ("p", "Đoạn văn mẫu trích một văn bản pháp luật\u00a0[@qh2015_88], một trang web có ngày truy "
              "cập\u00a0[@google_gemini_gia] và một bài trên tạp chí điện tử\u00a0[@nghia2026]."),
    ]),
]

CONCLUSION = [
    ("guide", "khoảng 0,5–1 trang. Tóm tắt kết quả theo từng mục tiêu, nêu hạn chế và hướng phát triển; không đưa "
              "thông tin mới, không tự khen."),
    ("p", "Đoạn kết luận mẫu …"),
]

# Phụ lục (tùy chọn): mỗi phụ lục một trang mới, sau Tài liệu tham khảo; bảng và hình đánh số PL1.1, PL1.2…
APPENDICES = [
    ("Tên phụ lục", [
        ("p", "Phụ lục chứa những tài liệu dài mà mạch chính của bài không cần đọc ngay, ví dụ bảng hỏi khảo sát "
              "hoặc bảng số liệu gốc."),
        ("table", dict(caption="Tên bảng trong phụ lục", header=("Câu hỏi", "Lựa chọn"),
                       rows=[("Câu 1", "…"), ("Câu 2", "…")], widths=[5000, 4072],
                       source="Nguồn: Nhóm tác giả thiết kế")),
    ]),
]

# Danh mục tài liệu: chỉ nguồn đã tự mở và đọc. Nguồn không được trích sẽ không vào danh mục.
# lang: "vi" hoặc "en"; sort: tên để xếp thứ tự (tác giả Việt theo tên, nước ngoài theo họ, tổ chức theo tên tổ chức).
SOURCES = {
    "qh2015_88": dict(lang="vi", sort="Quốc hội", kind="law", author="Quốc hội", year="2015",
                      title="Luật Kế toán số 88/2015/QH13", place="Hà Nội"),
    "nghia2026": dict(lang="vi", sort="Nghĩa", kind="online_article", author="Phạm Trung Nghĩa", year="2026",
                      title="Nâng cao kỹ năng tài chính cá nhân cho sinh viên trong bối cảnh kinh tế số",
                      journal="Tạp chí Quản lý nhà nước",
                      url="https://www.quanlynhanuoc.vn/2026/06/22/nang-cao-ky-nang-tai-chinh-ca-nhan-cho-sinh-vien-"
                          "trong-boi-canh-kinh-te-so/"),
    "davis1989": dict(lang="en", sort="Davis", kind="article", author="Davis, F. D.", year="1989",
                      title="Perceived Usefulness, Perceived Ease of Use, and User Acceptance of Information Technology",
                      journal="MIS Quarterly", volume="13(3)", pages="319–340"),
    "google_gemini_gia": dict(lang="en", sort="Google", kind="online", author="Google", year="2026",
                              title="Gemini Developer API pricing",
                              url="https://ai.google.dev/gemini-api/docs/pricing"),
    "oecd2021": dict(lang="en", sort="OECD", kind="book", author="OECD", year="2021",
                     title="Digital Delivery of Financial Education: Design and Practice", publisher="OECD Publishing",
                     place="Paris"),
}

# Từ ghép riêng của đề tài, để ngat_dong_bang.py báo khi một ô bảng ngắt dòng giữa hai âm tiết của chúng.
COMPOUNDS = []
