import time
from atproto import Client

# --- GİRİŞ BİLGİLERİ ---
HANDLE = "becaecosystem.bsky.social"
APP_PASSWORD = "2222-1111-0000-1111" # Şifren eklendi ;)

client = Client()

def geri_takip_et():
    try:
        print("Sisteme giriş yapılıyor... 🔑")
        client.login(HANDLE, APP_PASSWORD)
        print(f"✅ Giriş BAŞARILI: @{HANDLE}")
        print("-" * 40)
        print("🤝 GERİ TAKİP PROTOKOLÜ BAŞLATILDI")

        cursor = None
        toplam_takip = 0

        while True:
            # Takipçilerini çekiyoruz
            params = {'actor': HANDLE}
            if cursor:
                params['cursor'] = cursor
            
            followers_response = client.app.bsky.graph.get_followers(params)
            
            if not followers_response.followers:
                break

            print(f"📡 {len(followers_response.followers)} takipçi sayfası inceleniyor...")

            for follower in followers_response.followers:
                # Kendi hesabın değilse ve zaten takip etmiyorsan
                if follower.handle != HANDLE and not follower.viewer.following:
                    try:
                        client.follow(follower.did)
                        toplam_takip += 1
                        print(f"✅ Geri takip edildi: @{follower.handle}")
                        # API limitlerine takılmamak için nazik bir mola
                        time.sleep(1.2) 
                    except Exception as e:
                        print(f"❌ Hata @{follower.handle}: {e}")
                else:
                    print(f"⏩ Atlandı (Zaten takipte veya sen): @{follower.handle}")

            cursor = followers_response.cursor
            if not cursor:
                break

        print("-" * 40)
        print(f"🎉 İŞLEM TAMAMLANDI!")
        print(f"📊 Toplam {toplam_takip} gerçek dosta geri takip atıldı.")

    except Exception as e:
        print(f"❌ KRİTİK HATA: {e}")

if __name__ == "__main__":
    geri_takip_et()