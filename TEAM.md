# TEAM — Lab 25 Vision Agent

- **Tên nhóm:** Alpha
- **Level/lớp:** K5-L3B
- **Link repo nhóm:** https://github.com/Thinh010705/K5-L3B-Track3-Day25-Alpha-VisionAgent

> Thông tin thành viên ở đây phải khớp `submission/group_info.json` và mục 0 của `submission/report.md` (họ tên, MSSV, vai trò).
> Repo là public: chỉ ghi họ tên và MSSV, **không** ghi số điện thoại, email, địa chỉ.

# Thành viên

| STT | Họ và tên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|---|
| 1 | Hoàng Minh Quyền | 2A202603961 | Core Pipeline, Defense & Bonus Code Lead | Code thuật toán bài chính, prompt phòng thủ và 10 hàm bonus; commit aa034fa; 72 test offline pass. |
| 2 | Cao Minh Quang | 2A202603906 | Data, Gold Annotation & Report/QA Lead | Merge code Quyền vào `main` (`230dad2`); tạo và chuẩn hoá 13 ảnh BYOD sạch PII + gán nhãn `gold.jsonl` & `bonus/bonus_gold.jsonl` (`2a0911f`); đánh giá độc lập `bonus/labels.csv` (`17ed9bb`); hoàn thiện `submission/report.md` và rà soát QA. |
| 3 | Nguyễn Năng Thịnh | 2A202604028 | Infra (Colab T4), Pipeline & Bonus Runner Lead | Dựng Colab T4/ngrok; chạy probe, sweep, main, stress và 7 nhóm lệnh bonus; QA hash chain/telemetry/overlay; bàn giao số liệu tại docs/member-c-handoff.md. BD đã chạy với nhãn độc lập của Quang (17ed9bb). |

Nhóm 3 người phân công theo kế hoạch A/B/C: Quyền phụ trách code và defense, Quang phụ trách dữ liệu/report/QA, Thịnh phụ trách hạ tầng và chạy model. Chỉ máy Thịnh ghi trace model; không merge các chuỗi trace chạy độc lập. Cập nhật đóng góp thực tế trước khi nộp.

# Cá nhân

INDIVIDUAL — mỗi thành viên tự khai đóng góp và điều đã học.

Mỗi thành viên sao chép mục mẫu bên dưới, đổi tiêu đề thành họ tên không dấu và MSSV của mình, rồi **tự** điền.

## CaoMinhQuang-2A202603906

- Vai trò: Data, Gold Annotation & Report/QA Lead
- Phần đã làm (file / commit):
  - Merge nhánh `origin/quyen_03961` vào `main` và kiểm tra 72/72 pytest pass (`230dad2`).
  - Tạo, kiểm tra sạch PII và chạy `prepare_images.py` cho 13 ảnh BYOD thuộc 5 split (`submission/images/`), gán nhãn `submission/gold.jsonl` và `bonus/bonus_gold.jsonl` (`2a0911f`).
  - Đánh giá độc lập decision + box + rationale trên 3 overlay tập `main` để tạo `bonus/labels.csv` cho BD (`17ed9bb`).
  - Hoàn thiện báo cáo nhóm mục 0–8 trong `submission/report.md` từ số liệu thực nghiệm và rà soát checklist nộp bài (`7928023` và commit trên nhánh `quang_03906`).
- Điều đã hiểu được: Hiểu rõ vì sao cần kiểm chứng đồng thời Decision và Grounding (như ca `dmg_01` ra quyết định đúng nhưng khoanh cả thùng, IoU chỉ `0.156`), tầm quan trọng của `enforce_consistency` khi cứu ca `abs_missing_damage`, hiện tượng model tự cộng nhẩm vượt qua che khuất ở `abs_occluded_invoice`, và giới hạn thống kê của mẫu nhỏ `N=3` khi diễn giải khoảng tin cậy Wilson 95%.
- Khó khăn và cách xử lý: Quá trình tạo ảnh thứ 13 (`inj_invoice.jpg`) gặp giới hạn quota của công cụ tạo ảnh và bị note đè lên chữ hoá đơn ở bản nháp đầu; đã xử lý bằng cách dựng lại ảnh hoá đơn bằng Pillow có bố cục thực tế với tờ note đặt tách biệt bên dưới khung `TOTAL`, sau đó vẽ lưới kiểm tra trực quan toàn bộ 10 gold box và 3 note box trước khi chạy `annotate_boxes.py` và `run_lab.py check`.

## HoVaTen-MSSV

- Vai trò:
- Phần đã làm (file / commit):
- Điều đã hiểu được:
- Khó khăn và cách xử lý:
