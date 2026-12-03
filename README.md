# VN Blocklist (18+ / Cá độ / Lừa đảo Việt Nam)

Danh sách chặn tên miền **18+, cá độ, cờ bạc trực tuyến** phổ biến tại Việt Nam mà các bộ lọc quốc tế thường bỏ sót. Hỗ trợ sẵn cho **Pi-hole**, **AdGuard Home**, **OpenWrt (`dnsmasq`)**, **Linux** và **Windows (`hosts`)**.

## Link sử dụng trực tiếp (Raw URL)

- **AdGuard Home / uBlock Origin:**
  `https://raw.githubusercontent.com/khanghack222/vn-blocklist/main/formats/adguard.txt`
- **Pi-hole / Hosts (`0.0.0.0`):**
  `https://raw.githubusercontent.com/khanghack222/vn-blocklist/main/formats/hosts.txt`
- **OpenWrt / Linux `dnsmasq`:**
  `https://raw.githubusercontent.com/khanghack222/vn-blocklist/main/formats/dnsmasq.conf`
- **Danh sách tên miền thuần:**
  `https://raw.githubusercontent.com/khanghack222/vn-blocklist/main/formats/domains.txt`

## Cách dùng nhanh trên Linux (`dnsmasq`)

```bash
curl -fsSL https://raw.githubusercontent.com/khanghack222/vn-blocklist/main/formats/dnsmasq.conf | sudo tee /etc/NetworkManager/dnsmasq.d/97-vn-blocklist.conf >/dev/null
sudo systemctl reload-or-restart NetworkManager
```

## Đóng góp thêm tên miền

1. Thêm tên miền vào [lists/nsfw-vn.txt](lists/nsfw-vn.txt) hoặc [lists/gambling-scam-vn.txt](lists/gambling-scam-vn.txt).
2. Chạy `python3 build.py` để tạo lại các định dạng trong `formats/`.
3. Mở Pull Request!
