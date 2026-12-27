# Public Transportation Coverage Analysis — DKI Jakarta

Project analisis cakupan layanan transportasi umum di DKI Jakarta menggunakan Flask,
GeoPandas/Shapely/PyProj dan Plotly.

## Fokus analisis

Pertanyaan utama:
> Wilayah permukiman mana di DKI Jakarta yang belum terjangkau layanan transportasi umum
> berdasarkan radius pelayanan halte?

Radius default: 500 meter. Pilihan dashboard: 500 m, 1 km, 1,5 km, 2 km.

## Sumber data yang direkomendasikan

1. **Halte dan rute TransJakarta**
   - TransJakarta Network ArcGIS FeatureServer:
     https://services8.arcgis.com/mpSDBlkEzjS62WgX/ArcGIS/rest/services/TransJakarta_Network/FeatureServer
   - Data resmi lokasi halte Satu Data Jakarta:
     https://satudata.jakarta.go.id/open-data/detail/data-lokasi-transjakarta-dki-jakarta
   - GTFS resmi TransJakarta:
     https://gtfs.transjakarta.co.id/files/file_gtfs.zip

2. **Populasi**
   - Satu Data Jakarta — Data Penduduk, 61.268 baris tingkat RT, periode 2025:
     https://satudata.jakarta.go.id/dataset/data-penduduk
   - Untuk analisis dashboard, data penduduk sebaiknya diagregasi ke tingkat kelurahan.

3. **Polygon wilayah**
   - Batas kelurahan DKI Jakarta tersedia melalui ArcGIS FeatureServer:
     https://services8.arcgis.com/mpSDBlkEzjS62WgX/ArcGIS/rest/services/Batas_Kelurahan_Provinsi_DKI_Jakarta/FeatureServer
   - Rencana Pola Ruang/RDTR Jakarta dapat digunakan untuk memilih zona permukiman:
     https://tataruang.jakarta.go.id/server/rest/services/RDTR_2022/Rencana_Pola_Ruang_RDTR_2022/MapServer

## Cara menyiapkan data

Jalankan:

```bash
python scripts/download_dki_data.py
```

Script akan mengambil data spasial yang tersedia dari sumber publik dan membuat struktur
file di folder `data/dki/`.

Data penduduk 61.268 baris disarankan diunduh dari Satu Data Jakarta lalu disimpan sebagai:

`data/dki/populasi_rt.csv`

Kemudian script/agregasi dapat mengubahnya menjadi:

`data/dki/populasi_kelurahan.csv`

## Struktur data final

- `data/dki/halte.csv`
- `data/dki/rute.geojson`
- `data/dki/permukiman.geojson`
- `data/dki/populasi_kelurahan.csv`

## Catatan requirement 500+ objek

Dataset penduduk memiliki puluhan ribu baris dan dataset TransJakarta memiliki ribuan halte,
sehingga target 500+ observasi realistis. Untuk laporan, gunakan jumlah baris setelah proses
cleaning/deduplication sebagai jumlah observasi final.

## Menjalankan aplikasi

```bash
pip install -r requirements.txt
python app.py
```

Buka `http://127.0.0.1:5000`.

## Teknologi

- Flask
- Pandas
- GeoPandas
- Shapely
- PyProj
- Plotly
- MySQL connector (opsional untuk tahap penyimpanan)

## Catatan metodologi

Buffer harus dibuat pada CRS projected dengan satuan meter. Project menggunakan EPSG:32748
untuk analisis jarak/luas, kemudian hasil diproyeksikan kembali ke EPSG:4326 untuk peta web.

Cakupan dihitung dari irisan polygon permukiman dengan union buffer halte, bukan dari angka
cakupan yang sudah jadi. Ini membuat proses analisis spasial dapat dipertanggungjawabkan.
