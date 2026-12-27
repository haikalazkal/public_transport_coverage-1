CREATE DATABASE IF NOT EXISTS transport_coverage;
USE transport_coverage;

CREATE TABLE IF NOT EXISTS halte (
    id INT AUTO_INCREMENT PRIMARY KEY,
    halte_id VARCHAR(50) NOT NULL UNIQUE,
    nama VARCHAR(150) NOT NULL,
    latitude DOUBLE NOT NULL,
    longitude DOUBLE NOT NULL,
    frekuensi_harian INT DEFAULT 0
);

CREATE TABLE IF NOT EXISTS rute (
    id INT AUTO_INCREMENT PRIMARY KEY,
    rute_id VARCHAR(50) NOT NULL UNIQUE,
    nama_rute VARCHAR(150) NOT NULL,
    frekuensi_harian INT DEFAULT 0,
    geometry TEXT
);

CREATE TABLE IF NOT EXISTS populasi (
    id INT AUTO_INCREMENT PRIMARY KEY,
    wilayah VARCHAR(150) NOT NULL,
    jumlah_penduduk INT DEFAULT 0
);

CREATE TABLE IF NOT EXISTS permukiman (
    id INT AUTO_INCREMENT PRIMARY KEY,
    wilayah VARCHAR(150) NOT NULL,
    luas DOUBLE,
    geometry LONGTEXT
);

CREATE TABLE IF NOT EXISTS coverage (
    id INT AUTO_INCREMENT PRIMARY KEY,
    wilayah VARCHAR(150) NOT NULL,
    luas_wilayah DOUBLE,
    luas_terlayani DOUBLE,
    persentase_cakupan DOUBLE,
    frekuensi DOUBLE,
    status VARCHAR(50)
);
