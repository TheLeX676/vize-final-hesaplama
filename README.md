# 📘 Vize – Final Hesaplama Sistemi (Python Tkinter)

Bu proje, **Python ve Tkinter** kullanılarak geliştirilmiş, öğrencilerin vize ve final notlarına göre **ders geçme durumlarını** hesaplamalarını sağlayan **arayüzlü (GUI) bir masaüstü uygulamasıdır**.

---

## 🚀 Özellikler

* 📊 **Vize %40 – Final %60** ağırlıklandırma
* ✅ Vize notuna göre **finalden alınması gereken minimum notu** hesaplama
* 🧮 Final notu girildiğinde:

  * Genel ortalama hesaplama
  * **Geçti / Kaldı** sonucu gösterme
* ❌ Hatalı girişlerde kullanıcı uyarıları
* 🪟 Basit, sade ve kullanıcı dostu arayüz

---

## 🧠 Hesaplama Mantığı

```text
Ortalama = (Vize × 0.40) + (Final × 0.60)
Geçme Notu = 60
```

Finalden alınması gereken minimum not:

```text
Gerekli Final = (60 - (Vize × 0.40)) / 0.60
```

---

## 🛠️ Kullanılan Teknolojiler

* **Python 3.x**
* **Tkinter** (Python standart GUI kütüphanesi)

> ⚠️ Ek bir kütüphane gerektirmez.

---

## ▶️ Kurulum ve Çalıştırma

1. Bu repoyu klonlayın:

```bash
git clone https://github.com/kullaniciadi/vize-final-hesaplama.git
```

2. Proje klasörüne girin:

```bash
cd vize-final-hesaplama
```

3. Uygulamayı çalıştırın:

```bash
python main.py
```

---

## 🧪 Kullanım

1. **Vize notunu** girin
2. (İsteğe bağlı) **Final notunu** girin
3. **HESAPLA** butonuna basın
4. Sonuç ekranında:

   * Finalden almanız gereken minimum notu
   * Ortalama ve geçme durumunu görüntüleyin

---

## 📸 Ekran Görüntüsü (Opsiyonel)

> Buraya uygulamanın ekran görüntüsünü ekleyebilirsiniz.

```md
![Uygulama Görüntüsü](screenshot.png)
```

---

## 📦 EXE Yapmak (Opsiyonel)

```bash
pip install pyinstaller
pyinstaller --onefile --windowed main.py
```

Oluşan `.exe` dosyası `dist` klasörü içinde yer alır.

---

## 👨‍🎓 Hedef Kitle

* Üniversite öğrencileri
* Python öğrenenler
* Tkinter GUI örneği arayan geliştiriciler

---

## 🤝 Katkıda Bulunma

1. Forkla 🍴
2. Yeni bir branch oluştur
3. Değişikliklerini commit et
4. Pull Request gönder

Her türlü katkıya açıktır 🙌

---

## 📄 Lisans

Bu proje **MIT Lisansı** ile lisanslanmıştır.

---

## ✨ Geliştirici

* **Arda**
* Python & Yazılım Öğrencisi

> ⭐ Projeyi beğendiysen yıldız atmayı unutma!
