# Reverse Shell Tool

Bu proje Python tabanlı basit bir reverse shell uygulamasıdır.  
İki dosyadan oluşur:  
- **client.py**: İstemci (kurban tarafında çalıştırılır, sunucuya bağlanır).  
- **server.py**: Sunucu (dinleyici tarafında çalıştırılır, komutları alır ve gönderir).  

## Özellikler
- TCP üzerinden iki yönlü bağlantı.
- `cd` komutu ile dizin değiştirme desteği.
- Komut çıktılarının geri gönderilmesi.
- Sunucu kapanmadan yeni bağlantı bekleme.
- `quit` komutu ile bağlantının düzgün sonlandırılması.

## Kurulum

Python 3 yüklü olduğundan emin olun:

python3 --version

## Kullanım

### 1. Sunucu Tarafı (Dinleyici)
- `server.py` dosyasını açın.
- `PORT` değişkeni varsayılan olarak `15555` ayarlanmıştır. İsterseniz değiştirebilirsiniz.
- Sunucuyu başlatın:

python3 server.py

- Çıktı olarak şunu göreceksiniz:
Listening on port 15555 ...
Waiting for connection...

### 2. İstemci Tarafı (Kurban Makinesi)
- `client.py` dosyasını açın.
- Şu satırı kendi ayarlarınıza göre düzenleyin:

SERVER_IP = "127.0.0.1"  # Buraya sunucu IP adresini yazın
SERVER_PORT = 15555       # Sunucu ile aynı port olmalı

- Çalıştırın:

python3 client.py

### 3. Komut Gönderme
- Bağlantı kurulduktan sonra sunucunun çalıştığı terminale komut girebilirsiniz.
- Örnek:

Enter command: dir

veya Linux’ta:

Enter command: ls -la

- İstemciden gelen çıktı sunucuda görüntülenecektir.

### 4. Bağlantıyı Kapatma
- Sunucuda şu komutu girin:

Enter command: quit

- İstemci bağlantısı düzgün şekilde kapatılır.

## Notlar
- Bu yazılım yalnızca **öğrenme ve test** amaçlıdır. İzinsiz kullanım yasa dışıdır.  
- Hem istemci hem sunucu tarafında aynı **port** kullanılmalıdır.  
- Birden fazla istemci aynı anda bağlanamaz; her bağlantı kapandığında sunucu yeni bağlantı kabul edebilir.  
