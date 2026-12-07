<div align="center">
  <img src="assets/logo-bpma.png" alt="Logo BPMA" width="180" />
  <h1>📺 Dashboard Informasi & Kegiatan BPMA</h1>
  <p>
    <strong>Sistem Digital Signage & Layar Informasi Interaktif untuk TV Lobi dan Papan Informasi Digital Badan Pengelola Migas Aceh (BPMA).</strong>
  </p>

  <p>
    <img src="https://img.shields.io/badge/Platform-Digital%20Signage%20%2F%20Smart%20TV-008744?style=for-the-badge" alt="Platform" />
    <img src="https://img.shields.io/badge/Resolution-16:9%20Full%20HD%20%2F%204K-0F2C3F?style=for-the-badge" alt="Resolution" />
    <img src="https://img.shields.io/badge/Status-Active-success?style=for-the-badge" alt="Status" />
  </p>
</div>

---

## 📖 Tentang Proyek

**Dashboard Informasi & Kegiatan BPMA** adalah antarmuka layar informasi publik (*Digital Signage UI*) yang dirancang khusus untuk ditampilkan pada layar TV lobi kantor maupun papan digital iklan (*digital display*). 

Aplikasi ini menyajikan informasi kelembagaan secara *real-time*, dinamis, dan mudah dibaca dari jarak pandang layar lebar—mulai dari dokumentasi berita & agenda kegiatan BPMA, jadwal waktu shalat harian wilayah Banda Aceh, pergerakan harga komoditas energi global, kondisi cuaca terkini, hingga *running text* pengumuman resmi.

---

## ✨ Fitur Utama

| Modul / Komponen | Deskripsi Fitur |
| :--- | :--- |
| **📰 Kegiatan & Agenda BPMA** | *Carousel* kartu berita otomatis (dengan indikator progres *slide*) yang menampilkan foto dokumentasi, label kategori (`BERITA BPMA`), serta ringkasan agenda kegiatan terkini. |
| **🕌 Jadwal Shalat Kota Banda Aceh** | Menampilkan waktu shalat harian (*Subuh, Syuruk, Dzuhur, Ashar, Maghrib, Isya*) lengkap dengan penanggalan Hijriah dan penanda otomatis waktu shalat berikutnya (`BERIKUTNYA`). |
| **📈 Harga Komoditas Berjangka (*Live*)** | Panel tab interaktif (`Shalat` / `Komoditas`) yang memantau harga komoditas energi dan logam secara langsung (*Tembaga, Minyak Mentah WTI, Minyak Brent, Gas Alam, Emas, Perak*) dengan indikator kenaikan/penurunan warna. |
| **🌤️ Widget Cuaca Banda Aceh** | Menampilkan suhu udara terkini (contoh: `31°C - Hujan`) beserta ikon kondisi cuaca lokal secara *real-time*. |
| **📢 Running Text (*Info Terkini*)** | Pita teks berjalan di bagian bawah layar untuk menyampaikan pengumuman penting, visi misi, maupun informasi publik hulu migas secara berkelanjutan. |

---

## 🖼️ Pratinjau Antarmuka (*UI Preview*)

### 1. Tampilan Utama (Mode Jadwal Shalat & Berita)
> Menampilkan tata letak layar penuh (*widescreen*) dengan panel berita kegiatan di sisi kiri serta jadwal shalat dan cuaca di sisi kanan.

![Tampilan Utama Dashboard BPMA](assets/preview-main.png)

### 2. Panel Komoditas Berjangka (*Live Market*)
> Tampilan panel informasi saat beralih ke tab **Komoditas** untuk memantau pergerakan harga minyak mentah, gas alam, dan logam mulia.

![Panel Harga Komoditas](assets/preview-komoditas.png)

---

## 🎨 Prinsip Desain & Karakteristik Visual

- **Keterbacaan Jarak Jauh (*Signage-First Typography*):** Menggunakan hierarki ukuran huruf yang tegas dan kontras tinggi agar nyaman dibaca pada layar TV maupun papan display ruangan.
- **Identitas Visual Korporat:** Mengadopsi palet warna hijau khas **BPMA** dipadukan dengan latar belakang terang bersih (*clean light mode*) untuk kesan modern, profesional, dan informatif.
- **Tata Letak Modular (*Grid Layout*):** Pembagian layar proporsional (panel konten utama + panel informasi samping + *ticker* bawah) sehingga berbagai jenis informasi dapat dipantau dalam satu pandangan tanpa terlihat penuh sesak.

---

## 🚀 Cara Menjalankan (Lokal / Perangkat Display)

1. **Clone repositori ini:**
   ```bash
   git clone [https://github.com/username-anda/nama-repositori-bpma.git](https://github.com/username-anda/nama-repositori-bpma.git)
   cd nama-repositori-bpma
