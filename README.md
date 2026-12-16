![WebFilm](.github/brand/banner.png)

# WebFilm · Điều khiển video trên trình duyệt (mã nguồn v5.0.2)

[Phím tắt và tương thích](https://k4z3x0r.github.io/#webfilm) · [Lộ trình](ROADMAP.md) · [Tài liệu](https://k4z3x0r.github.io/#docs)

Bộ tập lệnh cho trình duyệt có phím tắt để tua video, chỉnh âm lượng, chuyển toàn màn hình và xem trong cửa sổ nổi. Khả năng tương thích tùy thuộc vào trang web và trình phát.

[Phím tắt](#phim-tat) · [Bản phát hành](https://github.com/k4z3x0r/bypass-webfilm/releases/latest) · [Kết quả kiểm thử](https://github.com/k4z3x0r/bypass-webfilm/actions/workflows/ci.yml) · [Giấy phép](LICENSE)

**Phiên bản** · Số trên tiêu đề là phiên bản trong mã nguồn. Khi báo lỗi, hãy ghi rõ bạn dùng bản phát hành nào hoặc mã sửa đổi nào.

> Tập lệnh có thể đọc và thay đổi nội dung trên các trang thuộc phạm vi hoạt động. Kiểm tra các quyền trước khi sử dụng. Không đưa cookie, liên kết phát riêng tư hay nhật ký duyệt web vào báo cáo công khai.

## Khả năng tương thích

| Thao tác | Phím | Điều kiện |
| --- | --- | --- |
| Tua 5 giây | ← hoặc → | Trình phát cho phép tua và đang nhận phím |
| Toàn màn hình | F | Trình duyệt cho phép trang chuyển chế độ |
| Cửa sổ nổi | P | Trình duyệt và video hỗ trợ Picture-in-Picture |

Chưa xác nhận đầy đủ trên mọi trình duyệt. Khi báo lỗi, ghi phiên bản trình duyệt, phiên bản tập lệnh và thao tác có thể lặp lại.

## Cấu trúc dự án

Dự án được cấu trúc theo tiêu chuẩn mã nguồn mở quốc tế cực kỳ gọn gàng, chỉ có duy nhất 5 mục ở thư mục gốc:

```text
bypass-webfilm/
├── scripts/                # 📂 Toàn bộ 68+ Userscripts cho từng web & Master All-In-One Suite
│   ├── cinema-pro-all.user.js   # 👑 Bản Master Gộp (All-In-One: 1 script chạy toàn bộ 68+ web)
│   ├── rophim.user.js           # 🎬 Rổ Phim VIP 2099 + 1 Tỷ Coin
│   ├── motchill.user.js         # 🍿 Motchill VIP & Stream Guard Killer
│   ├── fimfast.user.js          # ⚡ FimFast Pro AdBlock & M3U8
│   ├── hdviet.user.js           # 💎 HDViet VIP Unlocked Full HD
│   ├── animevietsub.user.js     # 🌸 AnimeVietsub OLED HDR & Skip Intro 85s
│   ├── phimmoi.user.js          # 🎥 PhimMoi & PhimMoiChill
│   ├── hoathinh3d.user.js       # 🐉 Hoạt Hình 3D Trung Quốc
│   ├── bstation.user.js         # 📺 Bstation & Bilibili VN Optimizer
│   └── ...                      # (70 files userscript drop-in production)
├── src/                    # 📂 Lõi JavaScript thuần (Engine Core)
│   └── core.js                  # Lõi thực thi ES2022 không kèm header (dành cho console/nhúng)
├── build_all_scripts.js    # 🛠️ Trình tạo mã & build tự động 70 Userscripts song song
├── run_audit.js            # 🧪 Bộ kiểm thử tự động toàn diện Sandbox VM
└── README.md               # 📖 Tài liệu hướng dẫn & Bảng link cài đặt 1-Click
```

---

## Tài liệu theo trình duyệt

### Bước 1: Cài đặt tiện ích UserScript Manager trên trình duyệt của bạn
Cài đặt một trong các tiện ích mở rộng miễn phí sau (Khuyên dùng **Tampermonkey** hoặc **Violentmonkey**):
- 🌐 **Tampermonkey**: [Chrome Web Store](https://chrome.google.com/webstore/detail/tampermonkey/dhdgffkkebhmkfjojejmpbldmpobfkfo) | [Firefox Add-ons](https://addons.mozilla.org/en-US/firefox/addon/tampermonkey/) | [Microsoft Edge](https://microsoftedge.microsoft.com/addons/detail/tampermonkey/iikmkjmpaadaobahmlepeloendndfphd)
- 🐒 **Violentmonkey**: [Trang chủ Violentmonkey](https://violentmonkey.github.io/get-it/)
- 📱 **Trên điện thoại Android**: Sử dụng trình duyệt **Kiwi Browser** hoặc **Firefox Mobile** và cài Tampermonkey như trên PC.
- 🍏 **Trên iPhone / iPad / Mac Safari**: Cài đặt tiện ích **Userscripts** hoặc **Stay** từ App Store.

---

### Danh mục tập lệnh

#### Gói tổng hợp

👉 **[BẤM VÀO ĐÂY ĐỂ CÀI ĐẶT BẢN ALL-IN-ONE](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/cinema-pro-all.user.js)**

---

#### 🎬 2. BẢN DÀNH RIÊNG CHO PHIM CHIẾU RẠP, PHIM LẺ & PHIM BỘ (35 Web)

| Trang web | Tập lệnh | Tên miền |
| :--- | :---: | :--- |
| 🎬 **Rophim** | 👉 **[CÀI ĐẶT ROPHIM](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/rophim.user.js)** | `rophim1.vip`, `www.rophim1.vip`, `rophim1.cc`... |
| 🎬 **Motchill** | 👉 **[CÀI ĐẶT MOTCHILL](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/motchill.user.js)** | `phimmotchill.online`, `motchill.online`, `motchilltv.org`... |
| 🎬 **NangCuc TV** | 👉 **[CÀI ĐẶT NANGCUC TV](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/nangcuc.user.js)** | `nangcuc.tv`, `nangcuc.net`, `nangcuc.cc`... |
| 🎬 **SubNhanh** | 👉 **[CÀI ĐẶT SUBNHANH](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/subnhanh.user.js)** | `subnhanh.org`, `subnhanh.com`, `subnhanh.vip`... |
| 🎬 **PhimMoi & PhimMoiChill** | 👉 **[CÀI ĐẶT PHIMMOI & PHIMMOICHILL](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/phimmoi.user.js)** | `phimmoiyyy.net`, `phimmoichill.net`, `phimmoichill.tv`... |
| 🎬 **DongPhim** | 👉 **[CÀI ĐẶT DONGPHIM](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/dongphim.user.js)** | `dongphim.net`, `dongphym.net`, `dongphim.cc`... |
| 🎬 **TVHay Thuyết Minh** | 👉 **[CÀI ĐẶT TVHAY THUYẾT MINH](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/tvhay.user.js)** | `tvhay.site`, `tvhay.org`, `tvhay.co`... |
| 🎬 **BiluTV** | 👉 **[CÀI ĐẶT BILUTV](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/bilutv.user.js)** | `bilutv.live`, `bilutva.com`, `bilutv.link`... |
| 🎬 **Phim1080** | 👉 **[CÀI ĐẶT PHIM1080](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/phim1080.user.js)** | `phim1080z.org`, `phim1080.net`, `phim1080.me`... |
| 🎬 **XemPhim** | 👉 **[CÀI ĐẶT XEMPHIM](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/xemphim.user.js)** | `xemphim.tv`, `xemphim.in`, `xemphim.club`... |
| 🎬 **Phim247** | 👉 **[CÀI ĐẶT PHIM247](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/phim247.user.js)** | `phim247.tv`, `phim247.vip` |
| 🎬 **PhimHD** | 👉 **[CÀI ĐẶT PHIMHD](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/phimhd.user.js)** | `phimhd.com`, `phimhd.tv` |
| 🎬 **PhimBatHu** | 👉 **[CÀI ĐẶT PHIMBATHU](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/phimbathu.user.js)** | `phimbathu.com`, `phimbathu.net` |
| 🎬 **PhimVang** | 👉 **[CÀI ĐẶT PHIMVANG](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/phimvang.user.js)** | `phimvang.com`, `phimvang.tv` |
| 🎬 **PhimChill** | 👉 **[CÀI ĐẶT PHIMCHILL](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/phimchill.user.js)** | `phimchill.net`, `phimchill.tv`, `phimchill.org`... |
| 🎬 **LuotPhim** | 👉 **[CÀI ĐẶT LUOTPHIM](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/luotphim.user.js)** | `luotphim.net`, `luotphim.tv`, `luotphim.cc`... |
| 🎬 **PhimNhanh** | 👉 **[CÀI ĐẶT PHIMNHANH](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/phimnhanh.user.js)** | `phimnhanh.tv`, `phimnhanh.net`, `phimnhanh.io`... |
| 🎬 **HayGhe** | 👉 **[CÀI ĐẶT HAYGHE](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/hayghe.user.js)** | `hayghe.tv`, `hayghe.net`, `hayghe.org`... |
| 🎬 **PhimKo** | 👉 **[CÀI ĐẶT PHIMKO](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/phimko.user.js)** | `phimko.net`, `phimko.com`, `phimko.tv`... |
| 🎬 **CuongPhim** | 👉 **[CÀI ĐẶT CUONGPHIM](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/cuongphim.user.js)** | `cuongphim.com`, `cuongphim.net`, `cuongphim.tv`... |
| 🎬 **BongNgo TV** | 👉 **[CÀI ĐẶT BONGNGO TV](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/bongngo.user.js)** | `bongngo.tv`, `bongngo.net`, `bongngotv.com`... |
| 🎬 **XomPhim** | 👉 **[CÀI ĐẶT XOMPHIM](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/xomphim.user.js)** | `xomphim.tv`, `xomphim.net`, `xomphim.com`... |
| 🎬 **PhimBom** | 👉 **[CÀI ĐẶT PHIMBOM](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/phimbom.user.js)** | `phimbom.tv`, `phimbom.net`, `phimbom.org`... |
| 🎬 **TVZing & ZingTV** | 👉 **[CÀI ĐẶT TVZING & ZINGTV](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/tvzing.user.js)** | `tvzing.net`, `tvzing.tv`, `zingtv.com`... |
| 🎬 **PhimChieuRap** | 👉 **[CÀI ĐẶT PHIMCHIEURAP](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/phimchieurap.user.js)** | `phimchieurap.tv`, `phimchieurap.net`, `phimchieurap.org`... |
| 🎬 **FimFast** | 👉 **[CÀI ĐẶT FIMFAST](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/fimfast.user.js)** | `fimfast.com`, `fimfast.tv`, `fimfast.net`... |
| 🎬 **HDViet** | 👉 **[CÀI ĐẶT HDVIET](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/hdviet.user.js)** | `hdviet.com`, `movies.hdviet.com`, `hdviet.net`... |
| 🎬 **PhimPlay** | 👉 **[CÀI ĐẶT PHIMPLAY](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/phimplay.user.js)** | `phimplay.net`, `phimplay.tv`, `phimplay.org`... |
| 🎬 **PhimGi** | 👉 **[CÀI ĐẶT PHIMGI](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/phimgi.user.js)** | `phimgi.net`, `phimgi.tv`, `phimgi.cc`... |
| 🎬 **KPhim** | 👉 **[CÀI ĐẶT KPHIM](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/kphim.user.js)** | `kphim.tv`, `kphim.net`, `kphim.co`... |
| 🎬 **PhimHub** | 👉 **[CÀI ĐẶT PHIMHUB](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/phimhub.user.js)** | `phimhub.tv`, `phimhub.net`, `phimhub.org`... |
| 🎬 **PhimVietsub** | 👉 **[CÀI ĐẶT PHIMVIETSUB](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/phimvietsub.user.js)** | `phimvietsub.org`, `phimvietsub.net`, `phimvietsub.tv`... |
| 🎬 **DauDauPhim** | 👉 **[CÀI ĐẶT DAUDAUPHIM](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/daudauphim.user.js)** | `daudau.tv`, `daudauphim.com`, `daudauphim.net`... |
| 🎬 **PhimBo** | 👉 **[CÀI ĐẶT PHIMBO](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/phimbo.user.js)** | `phimbo.net`, `phimbo.tv`, `phimbo.org`... |
| 🎬 **PhimLe** | 👉 **[CÀI ĐẶT PHIMLE](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/phimle.user.js)** | `phimle.tv`, `phimle.net`, `phimle.org`... |

---

#### 🌸 3. BẢN DÀNH RIÊNG CHO ANIME VIETSUB & HOẠT HÌNH 3D TRUNG QUỐC (19 Web)

| Trang web | Tập lệnh | Tên miền |
| :--- | :---: | :--- |
| 🎬 **AnimeVietsub** | 👉 **[CÀI ĐẶT ANIMEVIETSUB](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/animevietsub.user.js)** | `animevietsub.moe`, `animevietsub.link`, `animevietsub.global`... |
| 🎬 **HoatHinh3D** | 👉 **[CÀI ĐẶT HOATHINH3D](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/hoathinh3d.user.js)** | `hoathinh3d.biz`, `hoathinh3d.com`, `hoathinh3d.site`... |
| 🎬 **AnimeHay** | 👉 **[CÀI ĐẶT ANIMEHAY](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/animehay.user.js)** | `animehay.tv`, `animehay.live`, `animehay.site`... |
| 🎬 **Anime47** | 👉 **[CÀI ĐẶT ANIME47](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/anime47.user.js)** | `anime47.net`, `anime47.com`, `anime47.tv`... |
| 🎬 **DongHuaTV** | 👉 **[CÀI ĐẶT DONGHUATV](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/donghuatv.user.js)** | `donghuatv.com`, `donghua.tv`, `donghuatv.net`... |
| 🎬 **VuiGhe** | 👉 **[CÀI ĐẶT VUIGHE](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/vuighe.user.js)** | `vuighe.net`, `vuighe3.com`, `vuighe.com` |
| 🎬 **AnimeTVN** | 👉 **[CÀI ĐẶT ANIMETVN](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/animetvn.user.js)** | `animetvn.com`, `animetvn.tv`, `animetvn.net` |
| 🎬 **HoatHinh KungFu** | 👉 **[CÀI ĐẶT HOATHINH KUNGFU](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/hhkungfu.user.js)** | `hhkungfu.tv`, `hhkungfu.com`, `hhkungfu.net` |
| 🎬 **HoatHinh Panda** | 👉 **[CÀI ĐẶT HOATHINH PANDA](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/hhpanda.user.js)** | `hhpanda.com`, `hhpanda.tv` |
| 🎬 **KhoAnime** | 👉 **[CÀI ĐẶT KHOANIME](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/khoanime.user.js)** | `khoanime.tv`, `khoanime.net`, `khoanime.com`... |
| 🎬 **AnimeMoi** | 👉 **[CÀI ĐẶT ANIMEMOI](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/animemoi.user.js)** | `animemoi.com`, `animemoi.net`, `animemoi.tv`... |
| 🎬 **AnimeChill** | 👉 **[CÀI ĐẶT ANIMECHILL](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/animechill.user.js)** | `animechill.net`, `animechill.tv`, `animechill.org`... |
| 🎬 **VietAnime** | 👉 **[CÀI ĐẶT VIETANIME](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/vietanime.user.js)** | `vietanime.net`, `vietanime.tv`, `vietanime.org`... |
| 🎬 **AnimeZ** | 👉 **[CÀI ĐẶT ANIMEZ](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/animez.user.js)** | `animez.tv`, `animez.net`, `animez.org`... |
| 🎬 **MotAnime** | 👉 **[CÀI ĐẶT MOTANIME](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/motanime.user.js)** | `motanime.tv`, `motanime.net`, `motanime.org`... |
| 🎬 **KuroAnime** | 👉 **[CÀI ĐẶT KUROANIME](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/kuroanime.user.js)** | `kuroanime.net`, `kuroanime.tv`, `kuroanime.com`... |
| 🎬 **GhienAnime** | 👉 **[CÀI ĐẶT GHIENANIME](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/ghienanime.user.js)** | `ghienanime.net`, `ghienanime.tv`, `ghienanime.com`... |
| 🎬 **WibuVN** | 👉 **[CÀI ĐẶT WIBUVN](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/wibuvn.user.js)** | `wibu.tv`, `wibuvn.net`, `wibuvn.com`... |
| 🎬 **Bstation & Bilibili VN** | 👉 **[CÀI ĐẶT BSTATION & BILIBILI VN](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/bstation.user.js)** | `bilibili.tv`, `bilibili.com`, `bstarstatic.com` |

---

#### 📺 4. BẢN DÀNH CHO KHO NGUỒN MỞ, PHIM THUYẾT MINH & TỔNG HỢP (14 Web)

| Trang web | Tập lệnh | Tên miền |
| :--- | :---: | :--- |
| 🎬 **OPhim & KKPhim** | 👉 **[CÀI ĐẶT OPHIM & KKPHIM](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/ophim.user.js)** | `ophim.cc`, `ophim.live`, `kkphim.com`... |
| 🎬 **BiPhim & PhimChill** | 👉 **[CÀI ĐẶT BIPHIM & PHIMCHILL](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/biphim.user.js)** | `biphim.net`, `biphim.co`, `phimchill.tv`... |
| 🎬 **MotPhim** | 👉 **[CÀI ĐẶT MOTPHIM](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/motphim.user.js)** | `motphim.to`, `motphimtv.me`, `motphimtv.top`... |
| 🎬 **MePhim** | 👉 **[CÀI ĐẶT MEPHIM](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/mephim.user.js)** | `mephimtv.com`, `mephim.net`, `mephim.tv` |
| 🎬 **GhienPhim** | 👉 **[CÀI ĐẶT GHIENPHIM](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/ghienphim.user.js)** | `ghienphim.net`, `ghienphim.tv`, `ghienphim.org` |
| 🎬 **FullPhim** | 👉 **[CÀI ĐẶT FULLPHIM](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/fullphim.user.js)** | `fullphim.net`, `fullphim.tv`, `fullphim.org` |
| 🎬 **PhimHay** | 👉 **[CÀI ĐẶT PHIMHAY](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/phimhay.user.js)** | `phimhay.co`, `phimhay.net`, `phimhay.tv` |
| 🎬 **VietSubTV** | 👉 **[CÀI ĐẶT VIETSUBTV](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/vietsubtv.user.js)** | `vietsubtv.org`, `vietsubtv.com`, `vietsubtv.net` |
| 🎬 **BanhTV** | 👉 **[CÀI ĐẶT BANHTV](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/banhtv.user.js)** | `banhtv.net`, `banhtv.cc` |
| 🎬 **HDOnline** | 👉 **[CÀI ĐẶT HDONLINE](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/hdonline.user.js)** | `hdonline.co`, `hdonline.tv` |
| 🎬 **ChillHay** | 👉 **[CÀI ĐẶT CHILLHAY](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/chillhay.user.js)** | `chillhay.com`, `chillhay.tv` |
| 🎬 **XemPhimPlus** | 👉 **[CÀI ĐẶT XEMPHIMPLUS](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/xemphimplus.user.js)** | `xemphimplus.net` |
| 🎬 **TopSub** | 👉 **[CÀI ĐẶT TOPSUB](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/topsub.user.js)** | `topsub.org`, `topsub.net`, `topsub.tv`... |
| 🎬 **SSPhim** | 👉 **[CÀI ĐẶT SSPHIM](https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/ssphim.user.js)** | `ssphim.net`, `ssphim.tv`, `ssphim.org`... |

---

<a id="phim-tat"></a>

## Phím tắt trình phát

Phím tắt có thể thay đổi theo trình phát. Khi đang nhập văn bản, hãy đưa tiêu điểm trở lại video trước khi sử dụng.

| Phím Tắt | Chức Năng Chi Tiết | Lợi Ích & Mô Tả |
| :---: | :--- | :--- |
| **`S`** hoặc **`I`** | **Bỏ qua bài hát Intro (+85 giây)** | Nhảy vọt qua đoạn mở đầu bài hát anime/phim bộ ngay lập tức |
| **`←`** / **`→`** | **Tua lùi / Tua tới 5 giây** | Tua nhanh linh hoạt từng chi tiết nhỏ |
| **`Shift + ←`** / **`Shift + →`** | **Tua lùi / Tua tới 10 giây** | Tua đoạn trung bình |
| **`Ctrl + ←`** / **`Ctrl + →`** | **Tua lùi / Tua tới 30 giây** | Tua lướt nhanh cảnh hội thoại dài |
| **`↑`** / **`↓`** | **Tăng / Giảm âm lượng 5%** | Tinh chỉnh âm thanh chuẩn xác |
| **`F`** | **Toàn màn hình (Fullscreen Toggle)** | Phóng to tràn viền loại bỏ thanh điều hướng |
| **`P`** | **Picture-in-Picture (Cửa sổ nổi)** | Đưa video nổi lên góc màn hình để vừa làm việc vừa xem |
| **`T`** | **Chế độ Rạp phim (Cinema Theater Mode)** | Làm mờ tối 90% giao diện web xung quanh |
| **`E`** | **Bật / Tắt bộ lọc Anime OLED HDR** | Tăng độ sâu màu sắc và độ tương phản của video |
| **`H`** | **Ẩn / Hiện Bảng Điều Khiển VIP Hub** | Đóng mở nhanh menu Floating Hub mà không cần rê chuột |
| **`[`** / **`]`** | **Giảm / Tăng tốc độ phát video** | Chuyển đổi nhanh `0.5x`, `1.0x`, `1.25x`, `1.5x`, `2.0x`, `2.5x`, `3.0x` |
| **`Space`** (Cách) | **Phát / Tạm dừng video (Play/Pause)** | Tạm dừng tức thì không sợ dính bẫy click quảng cáo |
| **`M`** | **Tắt / Bật tiếng (Mute/Unmute)** | Tắt âm thanh nhanh |
| **`,`** / **`.`** | **Tua lùi / Tua tới từng khung hình (Frame Step)** | Soi từng frame ảnh độ phân giải cao |
| **`0`** đến **`9`** | **Nhảy nhanh đến 0% - 90% thời lượng** | Bấm phím `5` nhảy tới giữa phim (50%), phím `0` xem lại từ đầu |

---

## 📺 Hướng Dẫn Phát Trực Tiếp Trên Trình Phát Ngoại Vi

Để xem mượt mà nhất mà không phụ thuộc vào trình duyệt web, hãy sử dụng tính năng **1-Click Launch**:

### 1. PotPlayer (Windows) — Lựa chọn số 1:
- Tải [Daum PotPlayer](https://potplayer.daum.net/) chính thức.
- Trong quá trình cài đặt, tích chọn **"Associate with URL Protocol"** (hoặc mở PotPlayer > F5 > Associations > URL Associations).
- Khi bấm nút **"🚀 Mở PotPlayer"** trên Floating Hub, trình duyệt sẽ tự động gọi PotPlayer phát luồng trực tiếp với đầy đủ HDR, tăng âm 300%, làm nét hình ảnh MadVR!

### 2. VLC Media Player (Windows / macOS / Linux):
- Tải [VLC Media Player](https://www.videolan.org/).
- Bấm **"🧡 Mở VLC Player"** để mở luồng trực tiếp qua giao thức `vlc://`.
- Hoặc bấm **"💾 Tải Playlist .M3U"** và nhấp đúp file vừa tải về để thưởng thức ngay.

### 3. Tải Phim Bằng Internet Download Manager (IDM):
- Bấm nút **"📋 Sao Chép Link Luồng"** trên VIP Hub.
- Mở IDM > Chọn **Add URL** > Dán link m3u8 > Bấm **Download** để tải phim tốc độ tối đa đa luồng!

---

## Kiểm thử

Xem [lịch sử kiểm thử](https://github.com/k4z3x0r/bypass-webfilm/actions/workflows/ci.yml) và chọn lần chạy phù hợp với phiên bản đang dùng. Kiểm thử tự động chỉ bao phủ các tình huống đã mô phỏng.

## ⚖️ Giấy Phép & Tuyên Bố Miễn Trừ Trách Nhiệm (License)

- Dự án được phát hành dưới giấy phép **[MIT License](LICENSE)** vì mục đích nghiên cứu học thuật, tối ưu hóa giao diện người dùng và trải nghiệm cá nhân.
- Không lưu trữ, phát tán hoặc sở hữu bất kỳ tệp video hay nội dung số nào. Mọi luồng phát thuộc quyền sở hữu của các website máy chủ gốc.

<p align="center">
  Được phát triển với tình yêu mãnh liệt dành cho điện ảnh và mã nguồn mở. 🎬✨
</p>

### Quyền riêng tư từ bản 5.0.2

Tập lệnh dừng ba lần dò định kỳ khi thẻ bị ẩn. URL phát video không còn được in ra bảng điều khiển. Khung nhúng chỉ được chuyển URL cho nguồn HTTPS đã khai báo khi xác định được trang giới thiệu. Nếu trình duyệt ẩn nguồn giới thiệu, tính năng chuyển URL từ khung nhúng sẽ không hoạt động. Không chia sẻ liên kết phát có chữ ký hoặc nhật ký duyệt web. Chỉ chấp nhận liên kết video HTTPS không chứa thông tin đăng nhập, từ đúng cửa sổ và nguồn của khung nhúng. Liên kết HTTP, đường dẫn tương đối và khung chuyển hướng sang nguồn khác có thể không dùng được với nút sao chép hoặc mở ngoài.
