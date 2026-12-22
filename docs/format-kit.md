# Format file `.kitdtxkdg`

Zip biasa (bisa dibuka dengan aplikasi zip mana pun). Isi:

```
kit.json
images/   gambar pad & latar (.png / .jpg)
sounds/   suara pad (.wav 16-bit; aplikasi juga menerima mp3/ogg/m4a saat import dan mengubahnya ke wav)
```

Kalau `kit.json` ada di dalam satu folder di zip, aplikasi tetap menemukannya.

## kit.json

```json
{
  "format": "dtx-kit",
  "version": 1,
  "name": "Contoh Kit 4 Pad",
  "author": "DTX",
  "aspect": 2.2,
  "background": "bg.jpg",
  "bgOpacity": 1.0,
  "padOpacity": 1.0,
  "bgZoom": 1.0,
  "bgPanX": 0.0,
  "bgPanY": 0.0,
  "pads": [
    {
      "id": 1, "cx": 0.30, "cy": 0.60, "size": 0.46,
      "image": "kick.png", "sound": "pad1.wav",
      "volume": 1.0, "tune": 0.0, "loop": false, "choke": true, "bass": true
    }
  ]
}
```

| Field | Arti |
|---|---|
| `aspect` | lebar ÷ tinggi "panggung" kit. Panggung dipasang *contain* di area pad. |
| `background` | nama file di `images/` (boleh `null`) |
| `bgOpacity`, `padOpacity` | transparansi latar dan pad, 0..1 |
| `bgZoom` | zoom latar 1..4 (1 = pas menutupi area pad). Opsional, default 1 |
| `bgPanX`, `bgPanY` | geser latar -1..1 (0 = tengah). Opsional, default 0 |
| `id` | 1..128. Nomor 1..16 juga dipakai untuk binding keyboard/MIDI. |
| `cx`, `cy` | titik tengah pad, pecahan lebar/tinggi panggung (0..1) |
| `size` | **tinggi** pad, pecahan tinggi panggung. Lebar mengikuti rasio gambar. |
| `image` | file di `images/`; `null` = pad polos bawaan |
| `sound` | file di `sounds/`; `null` = belum ada suara |
| `volume` | 0..1.5 · `tune` -12..12 semitone · `loop` · `choke` · `bass` (picu getar layar) |

Urutan pad dalam array = urutan tumpukan (pad terakhir paling atas). Bagian transparan pada PNG tidak ikut
menerima ketukan. Field yang tidak dikenal diabaikan.

## Keamanan import
Aplikasi menolak entry zip yang keluar folder (`../`), membatasi total isi 400 MB, dan selalu menyimpan kit
yang diimpor sebagai kit **baru** (tidak menimpa kit yang sudah ada).
