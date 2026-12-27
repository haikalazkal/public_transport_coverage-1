# Perubahan dari versi Cirebon/CIAYUMAJAKUNING ke DKI Jakarta

## Yang berubah
1. Konteks wilayah menjadi DKI Jakarta.
2. Fokus transportasi menjadi jaringan TransJakarta.
3. Sumber halte/rute diarahkan ke GTFS resmi dan ArcGIS public service.
4. Polygon dasar diarahkan ke batas kelurahan DKI dan dapat dipersempit ke zona permukiman.
5. Populasi diarahkan ke Data Penduduk Satu Data Jakarta 2025.
6. Dashboard diberi judul dan label khusus DKI Jakarta.
7. Ditambahkan script `scripts/download_dki_data.py`.
8. Ditambahkan catatan sumber data untuk kebutuhan laporan.

## Yang belum otomatis
Dataset Data Penduduk Satu Data Jakarta perlu diunduh dari portal dan diagregasi ke kelurahan.
Polygon permukiman perlu dipilih dari layer pola ruang/RDTR yang terdokumentasi.
Hal ini sengaja tidak diisi dengan data dummy supaya hasil analisis tidak terlihat sebagai data resmi.
