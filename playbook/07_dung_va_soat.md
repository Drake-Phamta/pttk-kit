# 07. Dựng tiểu luận và soát lỗi

## 1. Hai cách làm bài

| Cách | Hợp với | Ghi chú |
|---|---|---|
| **A. Bộ dựng** `templates/tieu_luan/` (bài V6 dùng cách này) | muốn định dạng tự động, đánh số hình và bảng tự động, dựng lại nhiều lần | chữ viết trong file Python (`ch1.py`...); dựng ra .docx bằng python-docx, rồi Word cập nhật mục lục và xuất PDF |
| **B. Viết thẳng trong Word** | đã có bài Word, còn ít thời gian | dùng Styles (Heading 1, 2, 3; Caption), References → Insert Caption cho hình và bảng, References → Table of Contents; bộ soát vẫn chạy trên PDF |

Cả hai cách: soát bằng các script ở mục 3 trên file PDF.

## 2. Bộ dựng (cách A)

Cài: `pip install python-docx pymupdf pillow` (Mac: `pip3`), hoặc `python tools/cai_dat.py`.

```
templates/tieu_luan/
  build_essay.py      bộ dựng: định dạng, hàm viết (p, h2, h3, figure, table, code, dash, num, eq, landscape)
  config.py           thông tin bìa, tiêu đề, đầu trang, danh sách phần, thư mục ảnh
  front.py            bìa, abstract, viết tắt, mục lục, introduction
  ch1.py ... ch6.py   sáu chương: đề mục + hướng dẫn viết từng mục (thay bằng chữ của bạn)
  back.py             conclusion, references
  make.py             dựng .docx → Word cập nhật mục lục + xuất PDF → soát (tools/soat_pdf.py, tools/trang_trong.py)
  omml.py             công thức Word (OMML) cho hàm eq()
  Anh_bieu_do/        ảnh mẫu; ảnh của bạn đặt ở du_an/Anh_bieu_do/ hoặc du_an/vp/png/
```

Không viết bài trong `templates/`: `python tools/tao_du_an.py` đã chép cả thư mục này sang `du_an/Nguon/` (kèm
`kit_path.txt` để `make.py` tìm bộ soát của kit). Sửa `config.py`, viết vào `chN.py`. Dựng:

- **Windows**: `python Nguon\make.py`. Script dựng .docx, mở Word ẩn qua COM (cần `pip install pywin32`), cập nhật
  mục lục, xuất PDF với chất lượng ảnh đầy đủ, đóng Word, in số trang và trang có khoảng trống lớn. Word chạy trong
  tiến trình riêng nên không đụng cửa sổ Word đang mở; file ra thì không được đang mở trong Word.
- **Mac** (chưa thử trên Mac): `python3 Nguon/make.py`. Script dựng .docx rồi mở bằng Word và in hai bước tay:
  (1) bấm vào mục lục, chuột phải → Update Field → Update entire table; (2) File → Save As → File Format: PDF →
  lưu cùng tên vào cùng thư mục. Xong bấm Enter trong terminal để script chạy phần soát. Word cho Mac có thể hỏi quyền
  truy cập thư mục (Grant Access): cho phép. Không có Word: cài LibreOffice và chạy `make.py --libreoffice` để xem
  thử (số trang trong mục lục có thể chưa đúng, bản nộp nên xuất bằng Word).

Hàm viết hay dùng (xem đầu `build_essay.py`):

```python
chapter("Requirement Determination")             # CHAPTER 1. REQUIREMENT DETERMINATION, sang trang mới
h2("1.1. Requirements in the Development Life Cycle")
p("Plain paragraph with **bold** and S_{sub} subscripts. Figure " + nf() + " shows ...")
figure("vp/png/B1.png", "As-Is business process ...", width_cm=16)
table("Business rules", [["Rule", "Statement"], ["BR01", "..."]], widths=[2, 14])
code("""public void addItem(Product p, int qty) { ... }""")
dash("a dash list item"); num(1, "a numbered item")
landscape(); figure(...); portrait()              # một khối trang ngang cho sơ đồ rộng
```

Kinh nghiệm bố cục (bài V6):
- Trang trống nửa dưới gần như luôn do chuỗi "giữ với đoạn sau" (đề mục + câu dẫn + hình/bảng) thiếu vài pt: thu hình
  0.5 cm, rút câu dẫn còn một dòng, hoặc dời hình.
- Mỗi lần chèn trang ngang mất trung bình nửa trang dọc phía trước: gom các hình ngang liền nhau thành một khối, đặt
  khối ở cuối mục.
- Không nối cả cụm "A → B" bằng dấu cách không ngắt: đoạn canh đều sẽ giãn chữ rất xấu.

## 3. Bộ soát (chạy sau mỗi lần dựng)

| Lệnh | Kiểm |
|---|---|
| `python tools/soat_pdf.py bai.pdf` | header PDF, số trang, metadata; chữ tiếng Việt sót; gạch ngang dài, dấu chấm tròn; lỗi trường Word ("Error! Reference source not found"); đường dẫn máy (`C:\...`, `/Users/...`); TODO, XXX; số trang mục lục khớp trang thật; trích dẫn [n] khớp danh mục; đề mục, chú thích bảng rơi cuối trang; chú thích hình không có hình; từ lặp ("the the"); hình, bảng được nhắc mà không có, hoặc có mà không được nhắc |
| `python tools/trang_trong.py bai.pdf` | khoảng trống cuối mỗi trang (cm), tổng chỗ phí |
| `python tools/xem_trang.py bai.pdf [trang]` | ảnh từng trang và một tờ tổng quan để xem bằng mắt (Claude mở ảnh để xem) |
| `python tools/soat_van_phong.py bai.pdf` | gạch ngang dài, chấm tròn, cụm sáo rỗng, câu quá dài, "we" lẫn "I", số thập phân dấu phẩy |
| `python tools/so_trung.py bai.pdf ref1.pdf ref2.pdf` | câu trùng nguyên văn (8 từ trở lên) với bài tham khảo |
| `python tools/so_sanh_pdf.py cu.pdf moi.pdf` | trang nào đổi giữa hai bản dựng (để xem tận mắt đúng những trang đó) |

Quy tắc: bộ soát báo sạch **chưa** phải là xong. Sau mỗi lần sửa, xem tận mắt mọi trang bị đổi.

## 4. Soát độc lập

Trước khi nộp, cho một subagent chỉ đọc (không sửa) đóng vai giảng viên khó tính. Prompt mẫu:

> Bạn là giảng viên môn Phân tích và thiết kế HTTT, chấm rất kỹ. Đọc `du_an/Bai_nop/<bài>.pdf` (dùng PyMuPDF trích
> chữ từng trang). Đối chiếu với: danh sách sơ đồ trong `du_an/vp/png/`, code trong `du_an/app/`, schema
> `du_an/db/schema.sql`, năm tiêu chí trong `playbook/01_thay_cham_gi.md` và ngân hàng câu hỏi trong
> `private/de_bai/`. Tìm lỗi thật: số liệu mâu thuẫn giữa các chỗ, tên lệch giữa bài, sơ đồ,
> code; câu khẳng định không có bằng chứng; ký pháp sai; mục thiếu so với năm tiêu chí; câu khó hiểu; lỗi tiếng Anh.
> Với mỗi lỗi: trang, câu trích nguyên văn, vì sao sai, sửa thế nào. Không báo lỗi bạn không chắc.

Sửa hết lỗi thật, dựng lại, chạy lại bộ soát. Bài V6 qua lượt soát độc lập cuối cùng tìm thêm 9 lỗi thật sau khi
mọi script đã sạch (chuẩn hoá, cân bằng DFD, số liệu ở mục "Does the generated code run?").

## 5. Trước khi nộp

- [ ] PDF mở được, bắt đầu bằng `%PDF-`, đúng tên file theo quy định của lớp.
- [ ] Bìa đúng tên, mã sinh viên, lớp, nhóm, phiên bản, tháng năm.
- [ ] Mục lục khớp trang; không lỗi trường; mọi hình và bảng được nhắc.
- [ ] Không câu trùng với bài tham khảo; không gạch ngang dài; không chữ tiếng Việt sót.
- [ ] Mọi con số khớp lần chạy thật gần nhất (test, số bảng, số lớp, kết quả AI).
- [ ] Bản .docx và .pdf chép vào `Bai_nop/`; bản cũ chuyển vào `Luu_tru/` kèm ngày.
