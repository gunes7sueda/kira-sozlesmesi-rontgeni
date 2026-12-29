PROJE 1
Kira Sözleşmesi
Röntgeni
Hafta hafta uygulama rehberi · 5 haftalık MVP planı
Projenin amacı
Kiracının yüklediği kira sözleşmesini maddelere ayıran, riskli olabilecek maddeleri ilgili kanun
referanslarıyla işaretleyen bir web uygulaması geliştirmek. Hedef, 5 hafta içinde çalışan bir ilk
sürüme (MVP) ulaşmaktır.
Önemli sınır: Uygulama hukuki danışmanlık vermez; yalnızca “bu madde kontrol edilmeli” uyarısı
üretir.
1. Gerekli araçlar ve kaynaklar
Bileşen
Kullanılacak araç / kaynak
Dil ve ortam
OCR ve PDF
Python 3.11+, VS Code, Git
Tesseract OCR (Türkçe dil paketi: tur), PyMuPDF, pdfplumber, Pillow
RAG
LLM
LangChain veya LlamaIndex, ChromaDB, sentence-transformers (çok dilli bir
gömme modeli; ör. multilingual-e5)
20–30 anonimleştirilmiş örnek sözleşme (kişisel bilgiler silinmiş; kişisel
çevreden veya açık şablonlardan)
Claude API (madde analizi ve JSON çıktı üretimi)
Arayüz
Hukuki kaynak
Streamlit; rapor çıktısı için ReportLab veya WeasyPrint
mevzuat.gov.tr üzerinden Türk Borçlar Kanunu’nun kira hükümleri (yaklaşık
m. 299–378). Madde numaralarını ve güncel durumu kaynaktan teyit et.
Veri
2. Hafta hafta uygulama planı
Hafta 1: Problem ve veri
• 5–10 kiracıyla görüş: En çok hangi konularda zorlanıyorlar? (Depozito, kira artışı, tahliye, aidat ve
diğer şartlar.)
• 20–30 örnek sözleşme topla ve kişisel bilgileri silerek anonimleştir.
• Kanun maddelerini indir; sade bir “riskli madde tipleri” listesi oluştur (en az 8 tip).
• Hafta çıktısı: Veri klasörü, risk tipleri tablosu ve GitHub deposu (repo).
Hafta 2: Metin çıkarma
• PDF’ten metin çıkarma (PyMuPDF) ve fotoğraftan metin okuma (Tesseract) kodunu yaz.
• Metni maddelere ayıran bir fonksiyon geliştir (“Madde 1” ve numaralı başlıklar gibi).
• Madde ayırma doğruluğunu 10 sözleşme üzerinde elle kontrol et.
• Hafta çıktısı: extract.py dosyası ve %90’ın üzerinde doğru madde ayırma.
Hafta 3: RAG ve risk analizi
• Kanun metinlerini parçalara ayır ve ChromaDB’ye yükle.
• Her sözleşme maddesi için ilgili kanun parçalarını getir. LLM’e “riskli mi, neden, önerilen düzeltme
nedir?” sorularını JSON formatında yönelt.
• 30 maddeyi elle etiketle ve doğruluğu precision/recall ölçütleriyle değerlendir.
• Hafta çıktısı: analyze.py dosyası ve değerlendirme tablosu.
Hafta 4: Arayüz
• Streamlit arayüzü oluştur: Dosya yükleme → maddelerin yeşil, sarı ve kırmızı renklerle işaretlenmesi
→ kanun referansı ve önerinin yer aldığı detay paneli.
• “Mülk sahibine gönderilecek düzeltme talebi” metni üreten bir düğme ekle.
• PDF rapor indirme özelliği ekle.
• Hafta çıktısı: Çalışan uygulama.
Hafta 5: Test ve yayın
• Uygulamayı 5 gerçek kullanıcıya denet; hatalı sonuçları listele ve düzelt.
• Her ekranda “Hukuki danışmanlık değildir.” uyarısına yer ver.
• Uygulamayı Streamlit Community Cloud veya Hugging Face Spaces’e yükle.
• README dosyasını, ekran görüntülerini ve 2 dakikalık demo videosunu hazırla.
• Hafta çıktısı: Test edilmiş, yayınlanmış MVP ve proje dokümantasyonu.
Bonus geliştirme fikirleri
Yargıtay kararlarını ikinci bir bilgi kaynağı olarak ekle. Ayrıca aynı sözleşmeyi ev sahibi açısından da
analiz ederek karşılaştırmalı bir görünüm sun.