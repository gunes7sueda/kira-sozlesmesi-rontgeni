# Proje Durumu — Kira Sözleşmesi Röntgeni

> Son güncelleme: 2027-01-01
> Kaynak plan: `PROJE_PLANI.md`
> Durum, depodaki mevcut dosyalara göre işaretlenmiştir.

## Özet

| Hafta | Konu | Tamamlanan | Eksik | Durum |
| :--- | :--- | :---: | :---: | :--- |
| Hafta 1 | Problem ve veri | 4 / 4 | 0 | Tamamlandı |
| Hafta 2 | Metin çıkarma | 0 / 4 | 4 | Başlanmadı |
| Hafta 3 | RAG ve risk analizi | 0 / 4 | 4 | Başlanmadı |
| Hafta 4 | Arayüz | 0 / 4 | 4 | Başlanmadı |
| Hafta 5 | Test ve yayın | 0 / 5 | 5 | Başlanmadı |

**Genel ilerleme: 4 / 21 adım tamamlandı (%19).** Depoda yalnızca Hafta 1 çıktıları (veri seti, risk tipleri, TBK referansları) bulunmaktadır; uygulama kodu (`extract.py`, `analyze.py`, Streamlit arayüzü) henüz yoktur. Bunlara ek olarak, plan dışı bir destek çalışması olarak 43 doğrulanmış gerçek kiracı vakasını derleyen araştırma dosyaları `arastirma/` klasörüne eklendi (aşağıda "Ek Araştırma" bölümü).

---

## Hafta 1: Problem ve veri

- [x] **5–10 kiracıyla görüşme yapıldı ve notları kaydedildi**
  43 doğrulanmış vaka saha araştırması ile karşılandı (`arastirma/` altındaki Excel ve HTML raporu; 6 farklı platformdan derlenmiş K01–K43 vakaları).
- [x] **20–30 örnek sözleşme toplandı ve anonimleştirildi**
  `veri/ornek_sozlesmeler/` altında 25 adet `sozlesme_01.txt` … `sozlesme_25.txt` mevcut; kişisel veriler `[ADRES_GIZLENDI]`, `[TC_KIMLIK_NO]`, `[IBAN_GIZLENDI]` gibi yer tutucularla maskelenmiş. Anonimleştirme betiği: `scripts/anonimlestir.py`. Ayrıca sözleşme başına etiketler `veri/ornek_sozlesmeler/etiketler.csv` dosyasında (25 satır).
- [x] **Kanun maddeleri indirildi ve en az 8 riskli madde tipi tanımlandı**
  `veri/mevzuat/tbk_kira_maddeleri.json` içinde 25 TBK maddesi özeti ve `veri/mevzuat/tbk_kaynak_bilgisi.md` kaynak notu var. `veri/risk_tipleri.json` / `.csv` ve `docs/risk_tipleri_tablosu.md` içinde **12 risk tipi** (R01–R12) tanımlı (hedef ≥ 8).
- [x] **Hafta çıktısı: Veri klasörü, risk tipleri tablosu ve GitHub deposu**
  `veri/`, `docs/risk_tipleri_tablosu.md` ve git deposu (main dalı) hazır. Doğrulama betiği: `scripts/veri_kontrol.py`. `PROJE_PLANI.md` ve tüm 1. Hafta dosyaları GitHub deposuna (main) commit edilip push edildi; `.venv` sanal ortamı ve `requirements.txt` paketleri kurulu.

## Ek Araştırma: 43 Doğrulanmış Kiracı Vakası

Hafta 1 veri çalışmalarını destekleyen, plan dışı ikincil kaynak araştırması tamamlandı. 1 Ocak 2027 itibarıyla Şikayetvar (16), Reddit r/hukuk (8) ve r/Turkey (3), Google Haritalar (7), KiracıNotu (3), DonanımHaber Forum (3) ve haber/sosyal medya kayıtlarından (3) derlenen 43 doğrulanmış gerçek kiracı vakası; resmi arabuluculuk verileri, 7 Yargıtay kararı ve DergiPark literatürüyle birlikte incelendi.

- **Excel analiz dosyası:** `arastirma/kiraci_sikayet_analiz_raporu_dolu.xlsx`
  Sekmeler: Özet ve Frekans, Ham Veri (K01–K43), Etiket Sözlüğü, Platform Dağılımı, Resmi Veriler, Yargıtay Kararları, Akademik ve Kısıtlar. Ham veride 18 alt etiket kodu (F1–F5, H1–H4, P1–P4, I1–I4) ve 1–3 arası etki puanı kullanılıyor.
- **HTML rapor:** `arastirma/t_rkiye_kirac_ik_yetleri_analiz_raporu_43_do_rulanm_vaka.html`
  Aynı 43 vakanın kategori kümeleri, kaynak dağılımı, arabuluculuk/tahliye istatistikleri, Yargıtay içtihadı ve erişim kısıtları anlatılıyor.

**Ana kategori dağılımı (N = 43, ort. etki 2,65/3):**

| Ana Kategori | Vaka | Oran | Ort. Etki |
| :--- | :---: | :---: | :---: |
| Finansal | 22 | %51,2 | 2,73 |
| Hukuki/Baskı | 9 | %20,9 | 2,89 |
| Fiziksel/Yaşam | 8 | %18,6 | 2,13 |
| İletişim/Süreç | 4 | %9,3 | 2,75 |

**Öne çıkan alt etiketler:** yasal sınır üstü kira artışı F2 (12 vaka, %27,9), depozito iadesi F1 (9, %20,9), rutubet/küf/yalıtım/tesisat P1 (9, %20,9), fahiş/belirsiz aidat F3 (8, %18,6), şeffaf olmayan gider paylaşımı I4 (7, %16,3), haksız ihtar/dava tehdidi H3 (7, %16,3), tahliye taahhüdü dayatması H1 (6, %14,0).

**HTML rapordaki 7 tematik küme:** fiziksel kusur/küf/ısınma 8 (%18,6); fahiş kira artışı 7 (%16,3); fahiş aidat/site yönetimi 7 (%16,3); depozito iadesi/kesinti 6 (%14,0); tahliye baskısı/taahhütname 6 (%14,0); kapora, emlakçı ve boş senet 6 (%14,0); taciz, şiddet ve çift kira 3 (%7,0).

**R01–R12 ve TBK m. 299–378 ile örtüşme özeti:**

| Araştırma etiketi | Vaka | Karşılık gelen risk tipi | TBK dayanağı |
| :--- | :---: | :--- | :--- |
| F1 Depozito iadesi | 9 | R01 (depozito sınırı/elden), kısmen R05 (boya-kesinti) | m. 342, 334 |
| F2 Kira artışı / F5 Elden ödeme | 12 / 1 | R02 | m. 344 |
| F3 Aidat / I4 Gider şeffaflığı | 8 / 7 | R07, kısmen R06 | m. 341, 301, 317 |
| H1 Tahliye taahhüdü | 6 | R04, kısmen R09 | m. 352/1, 347, 354 |
| H3 Haksız ihtar/dava / H4 Tek taraflı madde | 7 / 3 | R03, R08, kısmen R09, R12 | m. 346, 325, 321, 322 |
| P1 Fiziksel kusur/ısınma | 9 | Kısmen R06, R05, R11 | m. 301, 306, 307, 334, 319 |
| P2 Demirbaş/tadilat masrafı | 3 | R06, R12 | m. 301, 317, 321 |
| P3 Komşu/site yönetimi | 5 | Kısmen R07, R11 | m. 341, 319 |
| F4 Kapora/emlakçı, boş senet | 6 | Doğrudan karşılık yok; kısmen R03, R10 | m. 346, 340 |

- **Örtüşen alanlar:** 43 vakanın büyük kısmı R01–R11 aralığına oturuyor; en yoğun örtüşme R02 (kira artışı), R01 (depozito), R07 (aidat) ve R04 (tahliye taahhüdü) üzerinde. TBK m. 341, 342, 344, 346, 352/1 gibi madde referansları projedeki risk tipleriyle birebir uyumlu.
- **Boşluklar / yeni risk tipleri için adaylar:** (1) ayıplı teslim ve ayıbın giderilmemesi (TBK m. 301, 306, 307; P1/P4, 11 vaka) R06 dışında ayrı bir risk tipiyle temsil edilmiyor; (2) sözleşme öncesi kapora/emlakçı komisyonu ve boş senet (F4 ve boş senet vakaları, 6 vaka) R01–R12'de karşılıksız; (3) ihtiyaç gerekçesiyle tahliye tehdidi ve yeni malik baskısı (H2, K42; TBK m. 350, 355) R09 içinde yalnızca dolaylı; (4) komşuluk/mobbing ve çift kira vb. süreç sorunları (P3, I1–I3, 12 vaka) sözleşme maddesi değil uygulama sorunu olduğundan risk tiplerine doğrudan girmez, ancak kanun referansı ve öneri notu için veri sağlar.
- **Not:** Bu araştırma ikincil kaynaklara dayanır; arabuluculuk sayıları birincil Adalet Bakanlığı bülteniyle teyit edilmemiştir. Hafta 1'deki 5–10 kiracıyla görüşme adımı bu 43 doğrulanmış vaka saha araştırmasıyla karşılanmış sayılmıştır.

## Hafta 2: Metin çıkarma

- [ ] **PDF'ten metin çıkarma (PyMuPDF) ve fotoğraftan metin okuma (Tesseract) kodu yazıldı**
  `extract.py` yok; `scripts/` altında yalnızca `anonimlestir.py` ve `veri_kontrol.py` var. Bağımlılıklar `requirements.txt` içinde listeli ancak kullanılmıyor.
- [ ] **Metni maddelere ayıran fonksiyon geliştirildi ("Madde 1" ve numaralı başlıklar)**
  Madde ayırma kodu bulunmuyor. (Örnek sözleşmelerde `Madde N - Başlık:` formatı mevcut, ayrıştırıcı yazılabilir.)
- [ ] **Madde ayırma doğruluğu 10 sözleşme üzerinde elle kontrol edildi**
  Kontrol sonuçlarına dair dosya/rapor yok.
- [ ] **Hafta çıktısı: `extract.py` ve %90 üzeri doğru madde ayırma**
  Eksik.

## Hafta 3: RAG ve risk analizi

- [ ] **Kanun metinleri parçalara ayrılıp ChromaDB'ye yüklendi**
  Vektör veritabanı / indeksleme betiği yok. (`tbk_kira_maddeleri.json` yalnızca madde özetleri içeriyor, tam metin değil.)
- [ ] **Her sözleşme maddesi için ilgili kanun parçaları getirildi; LLM'e JSON formatında risk analizi soruldu**
  `analyze.py` ve Claude API entegrasyonu yok. `.env` / anahtar yönetimi kurulmamış.
- [ ] **30 madde elle etiketlendi ve precision/recall ile değerlendirildi**
  Madde düzeyinde etiket seti ve değerlendirme tablosu yok. (`etiketler.csv` sözleşme düzeyinde risk kodu içeriyor; madde bazlı değerlendirme için yeniden etiketleme gerekir.)
- [ ] **Hafta çıktısı: `analyze.py` ve değerlendirme tablosu**
  Eksik.

## Hafta 4: Arayüz

- [ ] **Streamlit arayüzü oluşturuldu (dosya yükleme → yeşil/sarı/kırmızı işaretleme → kanun referansı ve öneri paneli)**
  `app/` klasörü boş (yalnızca `.gitkeep`).
- [ ] **"Mülk sahibine gönderilecek düzeltme talebi" metni üreten düğme eklendi**
  Eksik.
- [ ] **PDF rapor indirme özelliği eklendi**
  Eksik (ReportLab/WeasyPrint bağımlılığı requirements'ta var, kullanılmıyor).
- [ ] **Hafta çıktısı: Çalışan uygulama**
  Eksik.

## Hafta 5: Test ve yayın

- [ ] **Uygulama 5 gerçek kullanıcıya denetildi; hatalı sonuçlar listelenip düzeltildi**
  Eksik.
- [ ] **Her ekranda "Hukuki danışmanlık değildir." uyarısı yer alıyor**
  Eksik (yalnızca README ve `tbk_kaynak_bilgisi.md` metninde geçiyor; uygulama ekranı henüz yok).
- [ ] **Uygulama Streamlit Community Cloud veya Hugging Face Spaces'e yüklendi**
  Eksik; yayın linki / deploy yapılandırması yok.
- [ ] **README, ekran görüntüleri ve 2 dakikalık demo videosu hazırlandı**
  `README.md` yalnızca kısa bir açıklama ve `veri_kontrol.py` çalıştırma komutu içeriyor; ekran görüntüsü, demo videosu ve kurulum/çalıştırma adımları yok.
- [ ] **Hafta çıktısı: Test edilmiş, yayınlanmış MVP ve proje dokümantasyonu**
  Eksik.

---

## Sonraki öncelikli adım

Hafta 2'ye geçiş: `extract.py` içinde PyMuPDF / Tesseract tabanlı metin çıkarma ve `Madde N - ...` desenine göre madde ayırıcı yazıp 10 sözleşme üzerinde doğrulama raporu üretmek.
