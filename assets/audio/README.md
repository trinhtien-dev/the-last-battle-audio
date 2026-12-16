# Audio Assets Catalog

Thư mục quản lý tài nguyên âm thanh cho dự án, đã lọc bỏ các file trùng lặp và phân nhóm theo chức năng.

## Cấu trúc thư mục

```text
assets/audio/
├── bgm/        # Nhạc nền & stinger (4 files)
├── ui/         # Âm thanh giao diện / menu (3 files)
├── combat/     # Hiệu ứng chiến đấu (4 files)
└── character/  # Di chuyển & trạng thái nhân vật (5 files)
```

---

## 1. BGM (`assets/audio/bgm/`)

| File | Thời lượng | Dung lượng | Mô tả âm thanh | Tên file gốc |
| :--- | :---: | :---: | :--- | :--- |
| `intro.mp3` | `00:16` | 523 KB | Nhạc mở màn phong cách samurai (đàn shamisen, trống taiko, chiêng) | `alone-samurai-in-mountain-430719.mp3` |
| `in_game.mp3` | `01:25` | 1,661 KB | Nhạc nền u ám / căng thẳng trong trận (dark ambient) | `in_game.mp3` |
| `victory.mp3` | `01:34` | 2,206 KB | Nhạc chiến thắng hoành tráng (giao hưởng / kèn đồng) | `victory.mp3` |
| `end_game.mp3` | `00:24` | 583 KB | Nhạc kết màn êm dịu (tiếng sáo & đàn hạc) | `end_game.mp3` |

## 2. UI (`assets/audio/ui/`)

| File | Thời lượng | Dung lượng | Mô tả âm thanh | Tên file gốc |
| :--- | :---: | :---: | :--- | :--- |
| `click.mp3` | `< 1s` | 3.8 KB | Tiếng click nút sắc gọn | `click.mp3` |
| `menu_select.mp3` | `< 1s` | 6.6 KB | Tiếng chọn / di chuyển mục menu (đã cắt gọn khoảng lặng) | `menu-selection-102220 (mp3cut.net).mp3` |
| `game_start.mp3` | `00:02` | 66.8 KB | Tiếng kim loại / chốt khóa sắc nét khi bắt đầu trận | `click game.mp3` |

## 3. Combat (`assets/audio/combat/`)

| File | Thời lượng | Dung lượng | Mô tả âm thanh | Tên file gốc |
| :--- | :---: | :---: | :--- | :--- |
| `sword_draw.mp3` | `< 1s` | 285 KB | Tiếng rút kiếm khỏi vỏ | `skill1.mp3` |
| `sword_clash.mp3` | `< 1s` | 265 KB | Tiếng 2 lưỡi kiếm chạm nhau (đỡ / giao kiếm) | `skill2.mp3` |
| `sword_slash.mp3` | `< 1s` | 282 KB | Tiếng vung kiếm chém trúng mục tiêu | `skill3.mp3` |
| `shield_block.mp3` | `< 1s` | 4.7 KB | Tiếng kim loại va đập khi đỡ bằng khiên | `shield.mp3` |

## 4. Character (`assets/audio/character/`)

| File | Thời lượng | Dung lượng | Mô tả âm thanh | Tên file gốc |
| :--- | :---: | :---: | :--- | :--- |
| `walk.mp3` | `00:03` | 88.7 KB | Chuỗi bước chân nặng liên tiếp (~6 bước) | `walk.mp3` |
| `run.mp3` | `< 1s` | 37.3 KB | Tiếng bước chân ngắn gọn (dùng cho chạy / sải nhanh) | `run.mp3` |
| `jump.wav` | `< 1s` | 40.1 KB | Tiếng lấy đà nhảy của nhân vật | `jump.wav` |
| `hurt.wav` | `< 1s` | 96.1 KB | Tiếng rên khi bị trúng đòn | `hurt.wav` |
| `death.mp3` | `< 1s` | 17.2 KB | Tiếng ngã gục / tử trận ngắn | `death_player.mp3` |

---

## Các file trùng lặp đã xóa (6 files)

| File đã xóa | Lý do xóa | File giữ lại tương ứng |
| :--- | :--- | :--- |
| `StockTune-Blossoms In The Breeze_1765897285.mp3` | Trùng nguồn với `end_game.mp3` (bản gốc dài `04:00`) | `bgm/end_game.mp3` |
| `temple-in-electric-shadow-23238.mp3` | Trùng bài với `in_game.mp3` (bản gốc `01:36`) | `bgm/in_game.mp3` |
| `menu-selection-102220.mp3` | Bản gốc còn dư khoảng lặng của `menu_select.mp3` | `ui/menu_select.mp3` |
| `hieu_ung_am_thanh_tieng_Dau_kiem-www_tiengdong_com.mp3` | Bản gốc dài `3s` (4 tiếng ghép) của `sword_clash.mp3` | `combat/sword_clash.mp3` |
| `tieng_dao_kiem_chem_ke_thu-www_tiengdong_com.mp3` | Bản gốc dư khoảng lặng của `sword_slash.mp3` | `combat/sword_slash.mp3` |
| `death.mp3` | Bản tổng hợp `8s` (~6 tiếng rên) chứa `death_player.mp3` | `character/death.mp3` |
