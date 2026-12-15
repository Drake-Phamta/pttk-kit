# 00. Lộ trình theo thời gian còn lại

Chọn lộ trình theo số ngày tới buổi demo hoặc vấn đáp tiếp theo. Mọi lộ trình giữ cùng một thứ tự ưu tiên:

1. **Năm tiêu chí của thầy** (kế thừa; Data Model → DB; Class Design = lớp phân tích + method; Layer → sinh code;
   Code + Demo) phải thấy được trong bài, trong VP và chạy được trước mặt thầy.
2. **Ba thao tác VP** sinh viên tự làm trơn tru: Synchronize to ERD, Generate Database, Instant Generator.
3. **Câu trả lời** cho các câu chắc chắn gặp ("code VP sinh chạy chưa", "có gì mới", "có gì ấn tượng") và cho các
   nhóm câu trọng số cao của ngân hàng 50 câu.
4. **Bài viết** đủ mục, đúng văn phong, đúng định dạng.
5. Phần trang trí (showcase, trang web, slide) chỉ làm khi 1 đến 4 đã xong.

Bản dùng thử Visual Paradigm chỉ có 30 ngày: cài sao cho 30 ngày đó phủ hết buổi demo và buổi vấn đáp.

## Lộ trình C: dưới 3 ngày

Mục tiêu: bước vào phòng thi chỉ ra được 5 tiêu chí trên chính bài của mình và trả lời được các câu chính. Không viết
lại tiểu luận nếu thầy không yêu cầu nộp lại; phần bổ sung thể hiện trong VP, trong code và trong lời trả lời.

| Giờ | Việc | Sản phẩm |
|---|---|---|
| 0 đến 1 | Kiểm kê: Claude đọc bài nộp gần nhất (PDF), danh sách sơ đồ trong file VP, code. Lập bảng 5 tiêu chí × (trang trong bài, sơ đồ VP, trạng thái: có / thiếu / yếu) | `du_an/CONTROL.md` mục "Kiểm kê" |
| 1 đến 2 | Kế thừa trong biểu đồ lớp phân tích: lớp cha trừu tượng (ví dụ Product) và các lớp con theo loại hàng của chuyên đề, generalization mũi tên tam giác rỗng; lớp phân tích không kiểu, không id | sơ đồ VP + ảnh |
| 2 đến 4 | File Data Model: thêm kiểu, id, multiplicity, role name, «ORM Persistable», Table per subclass; Synchronize to ERD; lưu thêm một **file tập dượt chưa sync** | `2_DataModel.vpp`, `2_DataModel_truoc_sync.vpp` |
| 4 đến 5 | Generate Database ra DDL; tạo CSDL SQLite thật từ DDL đó; mở bằng DB Browser | file `.ddl`, file `.db` |
| 5 đến 6 | Instant Generator ra code khung; biên dịch thử bằng `tools/compile_generated.py`; ghi số lỗi | câu trả lời "code VP sinh chạy chưa" có số liệu |
| 6 đến 8 | Kịch bản 5 tiêu chí (mẫu `templates/du_an/VP_DEMO.md`): mỗi tiêu chí một dòng: trang trong bài, file và sơ đồ VP, một câu nói, một thao tác. Tập 3 lần | `du_an/docs/VP_DEMO.md` |
| 8 đến 12 | Ngân hàng 50 câu: Claude soạn câu trả lời từ chính dự án (mẫu `templates/du_an/DEFENSE.md`), ưu tiên nhóm 20 % và các câu ghi ở `playbook/01`, mục 4. Sinh viên đọc to, sửa thành lời của mình | `du_an/docs/DEFENSE.md` |
| 12 đến 14 | Thi thử với Claude hai vòng (prompt ở `playbook/08`, mục 6). Ghi câu nào khựng, soạn lại, thi lại câu đó | danh sách câu yếu đã sửa |
| tối trước | Chuẩn bị máy theo `playbook/09`, mục 4. Ngủ đủ | máy sẵn sàng |

Nếu chỉ còn vài giờ: làm dòng 1, dòng 5 (câu "code VP sinh chạy chưa"), dòng 6 (kịch bản 5 tiêu chí), tập
Synchronize một lần trên file tập dượt, rồi thi thử 20 phút.

## Lộ trình B: 3 đến 13 ngày

Mục tiêu: nâng bài hiện có lên mức bài tham khảo V6 và chuẩn bị đủ cho buổi thi.

| Ngày | Việc |
|---|---|
| 1 | Kiểm kê như lộ trình C, rồi đối chiếu bài với danh sách mục bắt buộc ở `playbook/06`, mục 2 và với 5 tiêu chí. Lập bảng khoảng trống (mỗi dòng: thiếu gì, nguồn của yêu cầu, cách làm, ước giờ). Chốt kế hoạch với sinh viên |
| 2 đến 3 | VP: chia thành ba file nối tiếp; sửa ký pháp theo `playbook/03`; kế thừa; ORM, Synchronize, Generate Database; file tập dượt; làm sạch mọi sơ đồ theo 15 điểm |
| 4 đến 5 | Thiết kế: lớp thiết kế có method (tham số, kiểu trả về); tầng và package; sequence thiết kế có khuôn mẫu theo tầng; Instant Generator; code theo đúng tên; test |
| 6 đến 8 | Tiểu luận: chuyển sang bộ dựng `templates/tieu_luan/` (hoặc giữ file Word nếu đã quen), viết các mục thiếu, cập nhật hình, chạy bộ soát, soát độc lập |
| 9 trở đi | DEFENSE, VP_DEMO, thi thử ba vòng; sửa câu yếu; chuẩn bị máy |

Ít hơn 9 ngày: rút ngắn mỗi khối nhưng giữ thứ tự; phần tiểu luận chỉ làm các mục thầy chấm.

## Lộ trình A: từ 2 tuần

Làm từ đầu theo `playbook/02_quy_trinh.md`, mỗi bước qua cổng chất lượng ở `CLAUDE.md`, mục 6.

| Tuần | Việc |
|---|---|
| 1 | Chọn chuyên đề thương mại điện tử của riêng mình. Chương 1: bối cảnh, bên liên quan, quy trình As-Is và To-Be (BPMN), vấn đề và nguyên nhân gốc, luật nghiệp vụ, trạng thái giao dịch, yêu cầu chức năng và phi chức năng, use case tổng quát và chi tiết, đặc tả. Chương 2: lớp phân tích có kế thừa, activity, context, DFD mức 1 |
| 2 | Chương 3: chọn một thành phần AI làm thật được và đo được (theo ghi chú AI của thầy). Chương 4: data model, Synchronize, Generate Database, chuẩn hoá. Chương 5: lớp thiết kế, tầng, sequence, Instant Generator |
| 3 | Chương 6: code, test, demo. Dựng tiểu luận, soát, soát độc lập. DEFENSE, VP_DEMO, thi thử |

Ghi tiến độ vào `du_an/CONTROL.md` mỗi ngày: đã xong gì (kèm cách kiểm), còn gì, quyết định nào và vì sao.

## Ước lượng thực tế

Bài tham khảo đi từ bản V2 (21/10) tới V6 (15/12), khoảng tám tuần, qua nhiều vòng sửa theo góp ý của thầy. Bộ kit giúp bỏ qua các vòng đi sai
(đã ghi ở `playbook/01`, mục 5 và `playbook/10`), nhưng không bỏ được thời gian sinh viên cần để tự làm và hiểu.
Nếu thời gian ít, làm ít mục mà chắc; một mục sinh viên không giải thích được còn hại hơn là thiếu mục đó.
