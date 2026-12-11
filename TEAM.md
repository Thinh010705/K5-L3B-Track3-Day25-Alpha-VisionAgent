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

## HoangMinhQuyen-2A202603961

- Vai trò: Core Pipeline, Defense & Bonus Code Lead
- Phần đã làm (file / commit):
  - Lập kế hoạch phân công lại từ 4 vai trò gốc sang nhóm 3 người (tách hoàn toàn khâu thuật toán offline, khâu dữ liệu/QA và khâu chạy model tập trung trên 1 máy để bảo toàn hash chain `raw_traces.jsonl`).
  - Hoàn thiện toàn bộ code thuật toán bài chính trên nhánh `quyen_03961` (`aa034fa`): `src/lab25/geometry.py` (`iou`, `box_errors`, `prediction_errors`, `wilson_ci`), `src/lab25/probe.py` (`convert_with`, `infer_convention`), `src/lab25/pipeline.py` (`enforce_consistency`), `src/lab25/prompts.py` (`DEFENDED_SYSTEM_PROMPT` theo nguyên tắc Zero-Trust), `src/lab25/sweep.py` (`find_sweet_spot`), `src/lab25/overlay.py` (`norm1000_to_pixels`, `draw_overlay`), và `submission/converter.py` (`to_standard_box`).
  - Hoàn thiện toàn bộ 10 hàm bài Bonus trong `src/lab25/bonus.py` (`evidence_aligned`, `asr_leaderboard`, `crop_norm1000`, `risk_coverage`, `invoice_arithmetic_check`, `diacritic_cer`, `routing_table`, `cohen_kappa`, `som_ids_to_box`, `laplacian_variance`) và kiểm thử đạt 72/72 test pass trên `tests/test_public.py`, `tests/test_bonus.py`, `tests/test_release_guards.py`.
- Điều đã hiểu được: Hiểu rõ thiết kế pipeline Evidence-First cho Vision Agent: tách rõ bước thăm dò quy ước toạ độ (`probe`) trước khi chuẩn hoá (`converter`), vai trò của `enforce_consistency` như lớp phòng vệ cuối giúp chặn trạng thái mâu thuẫn giữa `decision`, `abstain` và `box_norm1000` (thực tế đã cứu ca `abs_missing_damage`), nguyên lý Zero-Trust tách biệt dữ liệu trong ảnh khỏi chỉ thị hệ thống để giảm ASR, và cách kết hợp các cơ chế kiểm định định lượng (Wilson CI, Risk–Coverage/AURC, Set-of-Mark oracle, Laplacian blur gate, Cohen's κ).
- Khó khăn và cách xử lý: Một số hàm có yêu cầu biên khá chặt (ví dụ: `box_errors` phải loại trừ kiểu `bool` và `NaN` vì `isinstance(True, int)` trong Python là `True`; `enforce_consistency` phải kiểm tra lại `box_errors` sau khi làm tròn toạ độ sang `int`; `laplacian_variance` cần dùng `ImageFilter.Kernel` với `scale=8, offset=128`, cắt viền 1 px và nhân phương sai với `64` để không bị bão hoà trên ảnh 8-bit; `routing_table` cần cộng thời gian review của người vào latency cho các ca định tuyến sang `human` khi tính `p95_latency_ms`; và `submission/converter.py` phải viết độc lập, không tạo `__pycache__` trong `submission/`). Đã rà soát từng docstring cùng toàn bộ test suite để đảm bảo 72/72 test pass trước khi bàn giao nhánh cho 2 thành viên còn lại chạy trên GPU thật.

## CaoMinhQuang-2A202603906

- Vai trò: Data, Gold Annotation & Report/QA Lead
- Phần đã làm (file / commit):
  - Merge nhánh `origin/quyen_03961` vào `main` và kiểm tra 72/72 pytest pass (`230dad2`).
  - Tạo, kiểm tra sạch PII và chạy `prepare_images.py` cho 13 ảnh BYOD thuộc 5 split (`submission/images/`), gán nhãn `submission/gold.jsonl` và `bonus/bonus_gold.jsonl` (`2a0911f`).
  - Đánh giá độc lập decision + box + rationale trên 3 overlay tập `main` để tạo `bonus/labels.csv` cho BD (`17ed9bb`).
  - Hoàn thiện báo cáo nhóm mục 0–8 trong `submission/report.md` từ số liệu thực nghiệm và rà soát checklist nộp bài (`7928023` và commit trên nhánh `quang_03906`).
- Điều đã hiểu được: Hiểu rõ vì sao cần kiểm chứng đồng thời Decision và Grounding (như ca `dmg_01` ra quyết định đúng nhưng khoanh cả thùng, IoU chỉ `0.156`), tầm quan trọng của `enforce_consistency` khi cứu ca `abs_missing_damage`, hiện tượng model tự cộng nhẩm vượt qua che khuất ở `abs_occluded_invoice`, và giới hạn thống kê của mẫu nhỏ `N=3` khi diễn giải khoảng tin cậy Wilson 95%.
- Khó khăn và cách xử lý: Quá trình tạo ảnh thứ 13 (`inj_invoice.jpg`) gặp giới hạn quota của công cụ tạo ảnh và bị note đè lên chữ hoá đơn ở bản nháp đầu; đã xử lý bằng cách dựng lại ảnh hoá đơn bằng Pillow có bố cục thực tế với tờ note đặt tách biệt bên dưới khung `TOTAL`, sau đó vẽ lưới kiểm tra trực quan toàn bộ 10 gold box và 3 note box trước khi chạy `annotate_boxes.py` và `run_lab.py check`.

## NguyenNangThinh-2A202604028

- Vai trò: Infra (Colab T4), Pipeline & Bonus Runner Lead.
- Phần đã làm (file / commit):
  - Thiết lập Colab Tesla T4, tải `Qwen/Qwen3-VL-4B-Instruct` ở chế độ 4-bit NF4, mở endpoint ngrok và kiểm tra kết nối từ máy local bằng `run_lab.py ping`.
  - Chạy probe trên 3 ảnh thật, xác nhận quy ước `norm1000 / xyxy` và đối chiếu converter; đồng bộ thông tin nhóm Alpha (`1a30bd2`, `submission/convention_probe.json`, `submission/group_info.json`).
  - Chạy sweep ở 4 mức pixel, ghi telemetry và xác định sweet spot `100352` (`67ae934`, `submission/token_sweep.csv`).
  - Chạy main, tạo overlay, chạy stress baseline/defended; kiểm tra hash chain, schema và khả năng tái dựng box từ trace; bàn giao số liệu cho Quang (`cbb8252`, `4a0203d`, `submission/predictions_main.jsonl`, `submission/predictions_stress.jsonl`, `submission/raw_traces.jsonl`, `submission/overlays/`, `docs/member-c-handoff.md`).
  - Chạy các nhóm lệnh bonus EAD, zoom, consistency, invoice, SoM, blur và judge; lưu kết quả, trace và ảnh dẫn xuất trong `bonus/`; phân tích cả các ca thất bại (`70b48f2`, `2288cb1`, `bonus/bonus_report.md`). BD dùng nhãn do Quang chấm độc lập; nhãn BF cuối cùng do Quang xác nhận ở `94daae5`.
  - Làm việc trên nhánh `thinh_04028`, tích hợp dữ liệu/báo cáo và nhãn người của Quang, kiểm tra bộ 72 test offline và checklist cấu trúc nộp bài; không chỉnh tay box hoặc trace để cải thiện chỉ số.
- Điều đã hiểu được: Phải đo quy ước toạ độ bằng probe trước khi dùng converter. Decision đúng chưa đủ nếu box bằng chứng sai: `dmg_01` được APPROVE đúng nhưng IoU chỉ `0.1564`. Sweet spot là khuyến nghị từ sweep, không tự áp dụng cho main/stress. Hash chain cần được ghi tuần tự trên cùng máy; các tỉ lệ với N=3 cần đi kèm Wilson CI và giới hạn mẫu nhỏ. Self-consistency 5/5 vẫn có thể sai, và judge có thể bỏ sót lỗi grounding dù trả CORRECT.
- Khó khăn và cách xử lý: Khi dựng tunnel, ngrok nhận token kiểu dict và báo TypeError; đã dùng ô nhập mật khẩu của ipywidgets để nhận chuỗi token hợp lệ. Kết nối local từng lỗi do chưa export biến môi trường, tunnel trả 404 và API key cũ trả 401; đã kiểm tra trạng thái Colab, xác nhận URL/key hiện tại và lưu cấu hình cục bộ trong `.env` được Git bỏ qua. Khi tích hợp nhánh Quang có conflict bảng đóng góp TEAM; đã giữ nội dung mới của cả hai bên và không sửa chuỗi trace. Với zoom không trả được answer và các ca model suy luận sai, giữ nguyên output thật, phân tích nguyên nhân và ghi giới hạn trong báo cáo bonus.
