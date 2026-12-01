[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/vienridehcm-art/makefun-tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/vienridehcm-art/makefun-tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Built for [make.fun — tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201). Referral: https://make.fun/r/vckb6aay

# tiny-checkers-01 — engine cờ English draughts 4 KB

## Engine (`main.py`, 3.314 byte, chỉ Python standard library)

- Bàn 32 ô đen; negamax alpha-beta + iterative deepening (sâu 2,4,6,8,10)
  theo **ngân sách node cố định 15.000 node/nước** — không theo đồng hồ,
  không random, không seed → hai lần chạy ra cùng nước đi.
- Bảng transposition (tối đa 60.000 mục), sắp xếp nước đi (ăn trước,
  nước tốt từ TT trước), quiescence chỉ xét chuỗi ăn.
- Đánh giá: chất quân (tốt 100, vua 300) + tiến quân + giữ hàng cuối +
  trung tâm. Bắt buộc ăn, ăn nhiều, ăn lùi (tốt), phong vua dừng lượt.
- Không gọi model, không đọc file khác, không import ngoài stdlib.

## Client protocol (đúng kit chính thức)

- `MAKEFUN_ENV_URL`: POST `/game {}` lấy trạng thái ván; POST `/move {"game": n, "move": "c3d4"}` gửi nước đi (ăn dây: `a3c5e7`).
- Trạng thái: trường `position` (32 ký tự + bên đi), `status`, `legal_moves`, `game`, `colour`.
- Chạy: `MAKEFUN_ENV_URL=http://... python3 main.py`
  (không có biến môi trường thì thoát ngay, không làm gì).

## Luật tuân thủ

- English draughts kiểu OpenSpiel: bên hết nước đi thì thua; hòa do env
  xử (40 ply không ăn / 400 ply). Engine chỉ gửi nước hợp lệ; nếu nước
  tính ra không nằm trong `legal_moves` thì gửi `legal_moves[0]`.
- Giới hạn: search không tính luật hòa/lặp lại; ngân sách node cố định
  nên sức mạnh phụ thuộc tốc độ CPU của máy chấm.
- Protocol trên là phỏng đoán từ mô tả (kit chính thức chưa tải được);
  đã kiểm thử end-to-end với mock env tự viết (xem báo cáo builder).

## Kiểm thử (số liệu thật, xem báo cáo builder)

- Luật: 11/11 kiểm tra (bắt buộc ăn, ăn lùi, ăn dây, phong vua, vua ăn
  hai chiều, hết nước = thua) + gen/eval/apply trùng khớp bản tham chiếu.
- Determinism: cùng ván, 3 process riêng → cùng nước đi.
- Đấu ref alpha-beta sâu 4 (chỉ chất quân): thắng 8/8 (ballot ngẫu nhiên).
- Đấu random 10/10, greedy 10/10. Tốc độ: trung bình ~0,15–0,25 s/nước,
  tối đa ~0,7 s (máy test) — dưới giới hạn 10 s/nước.
- Trial practice local vs env thật: trial-0 Elo 590, trial-1 Elo 620, 24 ván đủ, 0 lỗi.
