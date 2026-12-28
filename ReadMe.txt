# CENG101 - TCP Client-Server Toplama Uygulaması

**Ad Soyad:** Berkan Aydoğan  
**Öğrenci Numarası:** 200444079  

Bu proje, Python'un standart `socket` kütüphanesi kullanılarak tek thread'li bir TCP sunucusu (`server.py`) ve ona bağlanan bir istemci (`client.py`) ile ağ üzerinden iki sayının toplanmasını amaçlar. Toplama işlemi sunucu tarafında gerçekleştirilir.

## Nasıl Çalıştırılır?

İki ayrı terminal penceresi açın ve proje klasörünün içine gidin:

1. **Birinci terminalde (Sunucu):**
   ```bash
   python server.py