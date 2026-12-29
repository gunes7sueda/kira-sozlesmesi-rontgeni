# Proje Durumu — Kira Sözleşmesi Röntgeni

> Son güncelleme: 2026-12-29
> Kaynak plan: `PROJE_PLANI.md`
> Durum, depodaki mevcut dosyalara göre işaretlenmiştir.

## Özet

| Hafta | Konu | Tamamlanan | Eksik | Durum |
| :--- | :--- | :---: | :---: | :--- |
| Hafta 1 | Problem ve veri | 3 / 4 | 1 | Kısmen tamam |
| Hafta 2 | Metin çıkarma | 0 / 4 | 4 | Başlanmadı |
| Hafta 3 | RAG ve risk analizi | 0 / 4 | 4 | Başlanmadı |
| Hafta 4 | Arayüz | 0 / 4 | 4 | Başlanmadı |
| Hafta 5 | Test ve yayın | 0 / 5 | 5 | Başlanmadı |

**Genel ilerleme: 3 / 21 adım tamamlandı (%14).** Depoda yalnızca Hafta 1 çıktıları (veri seti, risk tipleri, TBK referansları) bulunmaktadır; uygulama kodu (`extract.py`, `analyze.py`, Streamlit arayüzü) henüz yoktur.

---

## Hafta 1: Problem ve veri

- [ ] **5–10 kiracıyla görüşme yapıldı ve notları kaydedildi** — EKSİK
  Tüm dosyalar (docs/, veri/, scripts/, README, git geçmişi) tarandı; görüşme notu, anket veya kiracı şikayet kaydı **hiçbir dosyada yok**. `veri/risk_tipleri.*` içindeki `sikayet_sikligi` alanı yalnızca tahmini bir önem derecesidir, gerçek görüşme verisi değildir. Görüşme özetleri için önerilen konum: `docs/kiraci_gorusmeleri.md` (anonim, kişisel veri içermeyen notlar).
- [x] **20–30 örnek sözleşme toplandı ve anonimleştirildi**
  `veri/ornek_sozlesmeler/` altında 25 adet `sozlesme_01.txt` … `sozlesme_25.txt` mevcut; kişisel veriler `[ADRES_GIZLENDI]`, `[TC_KIMLIK_NO]`, `[IBAN_GIZLENDI]` gibi yer tutucularla maskelenmiş. Anonimleştirme betiği: `scripts/anonimlestir.py`. Ayrıca sözleşme başına etiketler `veri/ornek_sozlesmeler/etiketler.csv` dosyasında (25 satır).
- [x] **Kanun maddeleri indirildi ve en az 8 riskli madde tipi tanımlandı**
  `veri/mevzuat/tbk_kira_maddeleri.json` içinde 25 TBK maddesi özeti ve `veri/mevzuat/tbk_kaynak_bilgisi.md` kaynak notu var. `veri/risk_tipleri.json` / `.csv` ve `docs/risk_tipleri_tablosu.md` içinde **12 risk tipi** (R01–R12) tanımlı (hedef ≥ 8).
- [x] **Hafta çıktısı: Veri klasörü, risk tipleri tablosu ve GitHub deposu**
  `veri/`, `docs/risk_tipleri_tablosu.md` ve git deposu (main dalı, commit geçmişi mevcut) hazır. Doğrulama betiği: `scripts/veri_kontrol.py`. Not: `PROJE_PLANI.md` şu an untracked durumda; commit edilmeli.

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
