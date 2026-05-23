# 🚀 Multi-Threaded Python Port Scanner

Bu proje, Python `socket` ve `threading` kütüphaneleri kullanılarak geliştirilmiş, çoklu iş parçacığı (Multi-threading) mimarisine sahip ışık hızında bir port tarama aracıdır. Açık olan portları tespit eder, ekrana basar ve otomatik olarak `log.txt` dosyasına kaydeder.

This is a lightning-fast, multi-threaded port scanning tool developed using Python's `socket` and `threading` libraries. It detects open ports, displays them on the console, and automatically logs the results to a `log.txt` file.

---

## 🛠️ Özellikler / Features

* **Multi-Thread Mimarisi:** Her port için arka planda bağımsız bir klon asker (Thread) yaratır ve taramayı aynı anda paralel olarak yapar.
* **Zaman Aşımı Kontrolü:** 1 saniyelik timeout süresiyle yanıt vermeyen portlarda boşuna beklemez.
* **Otomatik Loglama:** Bulunan açık portları anlık tarih ve saat bilgisiyle `log.txt` dosyasına kaydeder.
* **Özgür Lisans:** MIT Lisansı ile korunmaktadır, dilediğiniz gibi geliştirebilir ve kullanabilirsiniz.

---

## 💻 Kullanım / Usage

1. Projeyi bilgisayarınıza indirin veya kodları kopyalayın.
2. Terminal veya komut satırını açıp şu komutla çalıştırın:
   ```bash
   python python-portscan.py
