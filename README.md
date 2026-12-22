<div align="center">

<img src="docs/img/banner.svg" alt="DTX-PAD-HUB" width="100%"/>

# DTX-PAD-HUB

### Skin, suara, preset, kit, dan event untuk **DTX Pad Kendang**, semuanya di satu tempat

![Platform](https://img.shields.io/badge/Platform-Android-F5C542?style=for-the-badge&labelColor=4B4B4B&logo=android&logoColor=white)
![Konten](https://img.shields.io/badge/Konten-Online-F5C542?style=for-the-badge&labelColor=4B4B4B)
![Update](https://img.shields.io/badge/Update-Tanpa%20Update%20APK-F5C542?style=for-the-badge&labelColor=4B4B4B)
![Website](https://img.shields.io/badge/Website-GitHub%20Pages-F5C542?style=for-the-badge&labelColor=4B4B4B&logo=github&logoColor=white)

[🌐 Website](https://siapagatau.github.io/DTX-PAD-HUB/) · [📦 Daftar Preset](https://siapagatau.github.io/DTX-PAD-HUB/preset.html) · [▶️ Play Store](https://play.google.com/store/apps/details?id=com.dtxpads.kendang.premium) · [💬 WhatsApp](https://wa.me/6288216335309)

</div>

---

## 📖 Daftar Isi

- [✨ Isi Repo](#-isi-repo)
- [🧠 Cara Kerja](#-cara-kerja)
- [🎨 Galeri Skin](#-galeri-skin)
- [➕ Menambah Konten](#-menambah-konten)
- [🌐 Website](#-website)
- [🧱 Struktur](#-struktur)
- [❓ FAQ](#-faq)

---

## ✨ Isi Repo

| | Konten | Jumlah saat ini | Folder | Di aplikasi |
|---|---|:---:|---|---|
| 🎨 | **Skin** | 15 | [`skin/`](skin) | Pilih Skin |
| 🏆 | **Event** berhadiah skin | 7 | [`event/`](event) | Pilih Skin → Event |
| 🔊 | **Suara** WAV | 40 | [`suara/`](suara) | Set Suara → Online dari GitHub |
| 🎛️ | **Preset** kendang | 33 | [`preset/`](preset) | Load → Online dari GitHub |
| 🧰 | **Kit** pad bebas | 1 | [`kit/`](kit) | Kit → Online |

## 🧠 Cara Kerja

```mermaid
flowchart LR
    R[🗂️ DTX-PAD-HUB] --> S[🎨 skin + event]
    R --> A[🔊 suara]
    R --> P[🎛️ preset]
    R --> K[🧰 kit]
    S --> APP[📱 DTX Pad Kendang]
    A --> APP
    P --> APP
    K --> APP
    R --> W[🌐 Website]
```

> 💡 Cukup upload file ke folder yang tepat. Pengguna melihatnya setelah daftar di aplikasi dimuat ulang.

## 🎨 Galeri Skin

<div align="center">

<table>
<tr>
<td align="center" width="25%"><img src="skin/skin-03/skin.svg" alt="White Carbon" width="100%"/><br/><sub>White Carbon</sub></td>
<td align="center" width="25%"><img src="skin/skin-04/skin.svg" alt="Red Carbon" width="100%"/><br/><sub>Red Carbon</sub></td>
<td align="center" width="25%"><img src="skin/skin-05/skin.svg" alt="Teal Carbon" width="100%"/><br/><sub>Teal Carbon</sub></td>
<td align="center" width="25%"><img src="skin/skin-06/skin.svg" alt="Black Carbon" width="100%"/><br/><sub>Black Carbon</sub></td>
</tr>
<tr>
<td align="center" width="25%"><img src="skin/skin-07/skin.svg" alt="Purple Carbon" width="100%"/><br/><sub>Purple Carbon</sub></td>
<td align="center" width="25%"><img src="skin/skin-09/skin.svg" alt="Tall Pad" width="100%"/><br/><sub>Tall Pad</sub></td>
<td align="center" width="25%"><img src="skin/skin-10/skin.svg" alt="Black Original" width="100%"/><br/><sub>Black Original</sub></td>
<td align="center" width="25%"><img src="skin/skin-11/skin.svg" alt="Ashley DME-705" width="100%"/><br/><sub>Ashley DME-705</sub></td>
</tr>
</table>

</div>

Ada juga skin event Pokémon yang dibuka lewat misi di aplikasi.

## ➕ Menambah Konten

<details>
<summary>🔊 <b>Suara</b></summary>

Upload `.wav` ke `suara/<nama kategori>/`. Folder baru otomatis jadi kategori baru.
</details>

<details>
<summary>🎛️ <b>Preset</b></summary>

Upload `.zip` preset ke `preset/`. Nama file menjadi nama preset.
</details>

<details>
<summary>🧰 <b>Kit</b></summary>

Export kit dari aplikasi, lalu upload `.kitdtxkdg` ke `kit/`. Pratinjau opsional: gambar dengan nama yang sama.
Format lengkap: [`docs/format-kit.md`](docs/format-kit.md).
</details>

<details>
<summary>🎨 <b>Skin</b></summary>

1. Buat `skin/<id>/` berisi `skin.svg`, `skin.json`, `preview.svg`.
2. Daftarkan di `skin/index.json` beserta `sha256` dan `size` tiap file.
3. Ikuti [`docs/panduan-skin.md`](docs/panduan-skin.md).

```bash
sha256sum skin/<id>/*
stat -c "%s %n" skin/<id>/*
```
</details>

<details>
<summary>🏆 <b>Event</b></summary>

Edit `event/events.json` dan taruh banner di `event/banners/`. `skin_id` harus sudah terdaftar di `skin/index.json`.
</details>

## 🌐 Website

Di GitHub: **Settings → Pages → Source: GitHub Actions**. Setiap perubahan di `website/` diterbitkan otomatis.

## 🧱 Struktur

```text
DTX-PAD-HUB/
├── skin/       🎨 index.json + folder tiap skin
├── event/      🏆 events.json + banners/
├── suara/      🔊 kategori WAV
├── preset/     🎛️ preset .zip
├── kit/        🧰 kit .kitdtxkdg
├── website/    🌐 halaman promosi + daftar preset
├── tools/      🛠️ skrip pembuat kit
└── docs/       📚 panduan dan catatan
```

## ❓ FAQ

<details>
<summary><b>Konten baru belum muncul?</b></summary>

Tekan tombol muat ulang di aplikasi. Daftar disimpan sementara di HP, dan GitHub membatasi jumlah permintaan.
</details>

<details>
<summary><b>Skin gagal diunduh?</b></summary>

Biasanya `sha256` atau `size` di `skin/index.json` belum diperbarui.
</details>

<details>
<summary><b>Boleh ganti nama folder atau repo?</b></summary>

Jangan. Aplikasi membaca `siapagatau/DTX-PAD-HUB` (branch `main`) dan nama folder di atas secara langsung.
</details>

---

<div align="center">

Nama merek dan karakter adalah milik pemiliknya masing-masing. Proyek ini tidak berafiliasi dengan mereka.

**Dibuat untuk para pemain kendang 🥁**

</div>
