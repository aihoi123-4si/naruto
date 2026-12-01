# naruto# Ninja Chakra Online — Expanded Edition

Game fan-made chạy bằng Streamlit và HTML Canvas/JavaScript. Bản này phát triển theo code gốc đã gửi, giữ mô hình thế giới ninja, chỉ số, kỹ năng, kiếm, quái, Boss, nhiệm vụ, NPC, shop, gacha, dịch chuyển và lưu tiến trình.

## Chạy trên máy

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy GitHub + Streamlit Community Cloud

1. Tạo repository GitHub mới.
2. Tải `app.py`, `requirements.txt`, và `README.md` lên repository.
3. Vào Streamlit Community Cloud, chọn repository và file chính `app.py`.

## Điều khiển

- WASD: di chuyển; chuột trái: đánh thường.
- Z / X / C / V: kỹ năng nhẫn thuật; Space: né; E: dùng thuốc.
- F: tương tác NPC; I: túi đồ; J: nhiệm vụ; M: bản đồ; P: tạm dừng.
- N: khu vực tiếp theo đã mở khóa; H: bảng chọn nhân vật.
- F1–F4: Naruto / Sasuke / Kakashi / Itachi.
- T: biến thân Cửu Vĩ hoặc Susanoo; Y: đổi Sharingan / Mangekyou / Rinnegan.
- B: gọi Boss Akatsuki (Pain, Itachi, Kisame, Obito).
- Trong bảng nhiệm vụ, nhấn 1–6 để nhận; trong bảng shop dùng số/chữ để mua; ESC để đóng.

## Nội dung

- 6 vùng, 12 loại quái và 6 Boss khu vực.
- 10 kiếm, 12 nhẫn thuật, 5 bậc độ hiếm.
- Nhân vật Naruto, Sasuke, Kakashi, Itachi; biến thân Cửu Vĩ/Susanoo; nhãn thuật.
- Akatsuki Raid, nhiệm vụ cốt truyện, NPC, cửa hàng, gacha, túi đồ, dịch chuyển.
- Lưu tiến trình bằng LocalStorage trên trình duyệt. Xóa dữ liệu trình duyệt có thể làm mất save.
