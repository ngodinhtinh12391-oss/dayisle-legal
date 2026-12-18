#!/usr/bin/env python3
"""Sinh 3 trang, mỗi trang có tiếng Anh và tiếng Việt. Chạy: python3 build.py"""
MAIL = '<a href="mailto:kendyngo123@gmail.com">kendyngo123@gmail.com</a>'
NAV = '<nav><a href="index.html">Dayisle</a><a href="privacy.html">Privacy · Riêng tư</a><a href="support.html">Support · Hỗ trợ</a></nav>'

def page(name, title, en, vi):
    html = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><link rel="stylesheet" href="style.css"></head><body><main>{NAV}
<p class="jump"><a href="#en">English</a><a href="#vi">Tiếng Việt</a></p>
<section id="en" lang="en">{en}</section>
<section id="vi" lang="vi">{vi}</section>
</main></body></html>
'''
    open(name, "w").write(html)

page("index.html", "Dayisle",
 '''<h1>Dayisle</h1><p class="meta">A focus timer for iPhone</p>
<div class="card">Every focus session is one day on your own small island. Finish a session, earn wood and stone, and build the place a little further.</div>''',
 '''<h1>Dayisle</h1><p class="meta">Ứng dụng hẹn giờ tập trung cho iPhone</p>
<div class="card">Mỗi phiên tập trung là một ngày trên hòn đảo nhỏ của bạn. Làm xong một phiên, bạn nhận gỗ và đá để dựng đảo thêm một chút.</div>''')

page("privacy.html", "Dayisle Privacy Policy",
 f'''<h1>Privacy Policy</h1><p class="meta">Effective 18 December 2026</p>
<div class="card"><strong>Dayisle collects no data.</strong> There is no account, no analytics, no advertising and no tracking.</div>
<h2>What stays on your iPhone</h2><p>Your sessions, your island, your companion’s name and your settings are stored only on your iPhone. We never receive them. If you back up your iPhone with iCloud or a computer, Apple’s backup may include them. “Erase all data” in Settings removes them from the app, and deleting the app removes them too.</p>
<h2>Notifications</h2><p>If you allow notifications, Dayisle schedules them on your iPhone: one when a session or break ends, and an evening reminder if you turn it on. They are not sent from a server. You can turn them off in the iOS Settings app at any time.</p>
<h2>Internet</h2><p>The app makes no network requests. The privacy and support links in Settings open these pages in your browser. The pages are hosted on GitHub Pages, and GitHub may log technical information such as your IP address.</p>
<h2>Children</h2><p>Dayisle collects no information from anyone, including children.</p>
<h2>Changes and contact</h2><p>If this policy changes, the new version will be posted here with a new date. Questions: {MAIL}. If you email us, we use your address only to reply.</p>''',
 f'''<h1>Chính sách riêng tư</h1><p class="meta">Có hiệu lực từ ngày 18 tháng 12 năm 2026</p>
<div class="card"><strong>Dayisle không thu thập dữ liệu.</strong> Không tài khoản, không thống kê người dùng, không quảng cáo, không theo dõi.</div>
<h2>Những gì ở lại trên iPhone của bạn</h2><p>Các phiên tập trung, hòn đảo, tên bạn đồng hành và cài đặt chỉ được lưu trên iPhone của bạn. Chúng tôi không nhận được những dữ liệu này. Nếu bạn sao lưu iPhone bằng iCloud hoặc máy tính, bản sao lưu của Apple có thể có chúng. Mục “Xoá toàn bộ dữ liệu” trong Cài đặt sẽ xoá chúng khỏi ứng dụng; gỡ ứng dụng cũng vậy.</p>
<h2>Thông báo</h2><p>Nếu bạn cho phép, Dayisle đặt thông báo ngay trên iPhone: một lần khi hết phiên hoặc hết giờ nghỉ, và một lời nhắc buổi tối nếu bạn bật. Thông báo không gửi từ máy chủ nào. Bạn có thể tắt bất cứ lúc nào trong Cài đặt của iOS.</p>
<h2>Kết nối mạng</h2><p>Ứng dụng không gửi hay nhận gì qua mạng. Hai liên kết riêng tư và hỗ trợ trong Cài đặt sẽ mở các trang này bằng trình duyệt. Trang được đặt trên GitHub Pages, nên GitHub có thể ghi lại thông tin kỹ thuật như địa chỉ IP.</p>
<h2>Trẻ em</h2><p>Dayisle không thu thập thông tin của bất kỳ ai, kể cả trẻ em.</p>
<h2>Thay đổi và liên hệ</h2><p>Nếu chính sách thay đổi, bản mới sẽ được đăng tại đây kèm ngày mới. Mọi câu hỏi xin gửi về {MAIL}. Khi bạn gửi email, chúng tôi chỉ dùng địa chỉ đó để trả lời.</p>''')

page("support.html", "Dayisle Support",
 f'''<h1>Support</h1><p class="meta">Dayisle for iPhone</p>
<div class="card">Need help or have an idea? Email {MAIL}.</div>
<h2>How do I earn wood and stone?</h2><p>You get 2 wood for each minute of focus. Sessions of 25 minutes or more also give stone. From the second day in a row you get 10% more wood per day, up to 50%.</p>
<h2>What happens if I end early?</h2><p>You keep the wood for every full 5 minutes. Nothing is taken from your island, and missing a day never breaks anything you have built.</p>
<h2>Does the timer run when my iPhone is locked?</h2><p>Yes. Allow notifications to know when time is up. The clock also shows on the Lock Screen.</p>
<h2>The sounds stopped. Why?</h2><p>Sounds play during a session and while the Sounds sheet is open. They stop when you pause.</p>
<h2>How do I move something on my island?</h2><p>Tap the hammer, tap the piece, then tap a new spot. “Put away” keeps the piece so you can place it again for free.</p>
<h2>How do I change the language?</h2><p>Open Settings in Dayisle and tap Language. iOS shows the language choice for the app. If it is missing, add a second language to your iPhone first.</p>''',
 f'''<h1>Hỗ trợ</h1><p class="meta">Dayisle cho iPhone</p>
<div class="card">Cần giúp đỡ hoặc có góp ý? Gửi email tới {MAIL}.</div>
<h2>Làm sao để có gỗ và đá?</h2><p>Mỗi phút tập trung cho bạn 2 gỗ. Phiên từ 25 phút trở lên có thêm đá. Từ ngày thứ hai liên tiếp, mỗi ngày bạn được thêm 10% gỗ, tối đa 50%.</p>
<h2>Kết thúc sớm thì sao?</h2><p>Bạn vẫn giữ phần gỗ của từng 5 phút trọn vẹn. Đảo không mất gì, và nghỉ một ngày cũng không làm hỏng những gì bạn đã dựng.</p>
<h2>Khoá màn hình thì đồng hồ có chạy không?</h2><p>Có. Hãy cho phép thông báo để biết khi hết giờ. Đồng hồ cũng hiện trên màn hình khoá.</p>
<h2>Vì sao âm thanh dừng lại?</h2><p>Âm thanh phát trong phiên và khi bảng Âm thanh đang mở. Khi bạn tạm dừng, âm thanh cũng dừng.</p>
<h2>Làm sao để dời đồ trên đảo?</h2><p>Chạm vào hình cái búa, chạm món đồ, rồi chạm ô mới. “Cất đi” sẽ giữ món đó để bạn đặt lại mà không tốn gì.</p>
<h2>Đổi ngôn ngữ ở đâu?</h2><p>Mở Cài đặt trong Dayisle rồi chạm Ngôn ngữ. iOS sẽ hiện phần chọn ngôn ngữ cho ứng dụng. Nếu không thấy, hãy thêm ngôn ngữ thứ hai cho iPhone trước.</p>''')
