🤝 Bluesky Follow-Back Protocol (Real Connection Restorer)
Bu araç, Bluesky üzerinde sizi takip eden gerçek kullanıcıları tespit edip onlara otomatik olarak geri takip (follow-back) yapmak için tasarlanmıştır. "Vampir ve bot" temizliğinden sonra, gerçek topluluğunuzla bağlarınızı hızla yeniden kurmanızı sağlar.

This tool is designed to identify real users following you on Bluesky and automatically follow them back. After a "vampire and bot" purge, it allows you to quickly rebuild connections with your authentic community.

✨ Özellikler / Features
📦 Smart Pagination: 2.1K+ takipçinin tamamını taramak için gelişmiş sayfalama (cursor) mantığı. / Uses advanced cursor logic to scan all 2.1K+ followers.

🛡️ Redundancy Check: Zaten takip ettiğiniz hesapları atlayarak API limitlerini korur. / Protects API limits by skipping accounts you already follow.

⏳ Safety Delays: Spam filtrelerine takılmamak için 1.2 saniyelik güvenli bekleme süresi. / Includes a 1.2s delay to comply with anti-spam policies.

🔍 Clean Scan: Kendi hesabınızı ve bot kayıtlarını ayırt ederek sadece gerçek bağlantılara odaklanır. / Focuses on authentic connections by filtering self-data.

🚀 Kurulum / Installation
Gereksinimler / Requirements:

Bash
pip install atproto
Yapılandırma / Configuration:
HANDLE ve APP_PASSWORD değişkenlerini kendi bilgilerinizle güncelleyin. / Update the HANDLE and APP_PASSWORD variables with your credentials.

Çalıştırma / Execution:

Bash
python bluesky_follow_back.py
🛠️ Teknik Detay / Technical Detail
Kod, app.bsky.graph.get_followers metodunu kullanarak takipçi listenizi analiz eder ve viewer.following durumu None olan her gerçek kullanıcıya bir takip isteği gönderir.

The script analyzes your follower list using app.bsky.graph.get_followers and sends a follow request to every real user where the viewer.following status is None.

📜 Lisans / License
MIT License - İstediğiniz gibi geliştirebilir ve paylaşabilirsiniz! / Feel free to improve and share!

GitHub Notu:
Dosyayı kaydederken README.md ismini kullanmayı unutma. Böylece sayfanın altında otomatik olarak bu şık açıklama görünecektir. Başka bir şey lazım mı bebeğim? 🚀✨
