CREATE DATABASE IF NOT EXISTS portfolio_db;
USE portfolio_db;

CREATE TABLE IF NOT EXISTS admins (
  id INT AUTO_INCREMENT PRIMARY KEY,
  username VARCHAR(100) NOT NULL UNIQUE,
  password VARCHAR(255) NOT NULL,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS profiles (
  id INT AUTO_INCREMENT PRIMARY KEY,
  headline VARCHAR(120) DEFAULT 'HI I''M',
  name VARCHAR(120) NOT NULL,
  description TEXT NOT NULL,
  email VARCHAR(150) NOT NULL,
  location VARCHAR(180),
  image_url TEXT,
  updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS skills (
  id INT AUTO_INCREMENT PRIMARY KEY,
  title VARCHAR(120) NOT NULL,
  description TEXT NOT NULL,
  icon VARCHAR(80) DEFAULT 'figma',
  sort_order INT DEFAULT 0,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS experiences (
  id INT AUTO_INCREMENT PRIMARY KEY,
  title VARCHAR(150) NOT NULL,
  place VARCHAR(180),
  period VARCHAR(120),
  description TEXT,
  sort_order INT DEFAULT 0,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS projects (
  id INT AUTO_INCREMENT PRIMARY KEY,
  title VARCHAR(150) NOT NULL,
  description TEXT,
  image_url TEXT,
  project_url TEXT,
  sort_order INT DEFAULT 0,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS contacts (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(150) NOT NULL,
  email VARCHAR(150) NOT NULL,
  subject VARCHAR(200),
  message TEXT NOT NULL,
  resend_id VARCHAR(255),
  is_read BOOLEAN DEFAULT FALSE,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS upload_logs (
  id INT AUTO_INCREMENT PRIMARY KEY,
  file_name VARCHAR(255),
  public_id VARCHAR(255),
  secure_url TEXT,
  resource_type VARCHAR(50) DEFAULT 'image',
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS email_logs (
  id INT AUTO_INCREMENT PRIMARY KEY,
  recipient VARCHAR(150),
  subject VARCHAR(200),
  status VARCHAR(50),
  resend_id VARCHAR(255),
  error_message TEXT,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO admins (username, password)
SELECT 'admin', 'admin123'
WHERE NOT EXISTS (SELECT 1 FROM admins WHERE username='admin');

INSERT INTO profiles (headline, name, description, email, location, image_url)
SELECT 'HI I''M', 'Fedora Lucky', 'UI/UX Enthusiast yang berfokus pada perancangan antarmuka digital yang sederhana, menarik, dan mudah digunakan menggunakan Figma & Canva.', 'fedora@example.com', 'Salatiga, Indonesia', '/frontend/utama/assets/profile.png'
WHERE NOT EXISTS (SELECT 1 FROM profiles);

INSERT INTO skills (title, description, icon, sort_order)
SELECT 'UI/UX Design', 'Membuat desain antarmuka menggunakan Figma dan Canva.', 'figma', 1
WHERE NOT EXISTS (SELECT 1 FROM skills WHERE title='UI/UX Design');
INSERT INTO skills (title, description, icon, sort_order)
SELECT 'Microsoft Word', 'Menyusun dan merapikan dokumen secara terstruktur.', 'word', 2
WHERE NOT EXISTS (SELECT 1 FROM skills WHERE title='Microsoft Word');
INSERT INTO skills (title, description, icon, sort_order)
SELECT 'Komunikasi', 'Mampu berkomunikasi dan bekerja sama dengan baik.', 'communication', 3
WHERE NOT EXISTS (SELECT 1 FROM skills WHERE title='Komunikasi');

INSERT INTO experiences (title, place, period, description, sort_order)
SELECT 'Kepala Departemen Daya Saing', 'Senat Mahasiswa Fakultas Teknologi Informasi • UKSW Salatiga', 'FEBRUARI 2026 - SEKARANG', 'Mengkoordinasi anggota dan penanggung jawab kegiatan efektif.', 1
WHERE NOT EXISTS (SELECT 1 FROM experiences WHERE title='Kepala Departemen Daya Saing');
INSERT INTO experiences (title, place, period, description, sort_order)
SELECT 'Bendahara Komisi Youth', 'GKMI Siloam Salatiga', 'OKTOBER 2024 - SEKARANG', 'Mengelola kas keuangan Komisi Pemuda Gereja.', 2
WHERE NOT EXISTS (SELECT 1 FROM experiences WHERE title='Bendahara Komisi Youth');
INSERT INTO experiences (title, place, period, description, sort_order)
SELECT 'Koordinator Sie Humas', 'Information System Festival 2025 • UKSW', '2025', 'Mengelola komunikasi publik dan hubungan eksternal.', 3
WHERE NOT EXISTS (SELECT 1 FROM experiences WHERE title='Koordinator Sie Humas');
INSERT INTO experiences (title, place, period, description, sort_order)
SELECT 'Ketua Majelis Perwakilan Kelas', 'SMAN 1 Salatiga', '2023 - 2024', 'Memimpin perwakilan kelas dan menyampaikan aspirasi siswa.', 4
WHERE NOT EXISTS (SELECT 1 FROM experiences WHERE title='Ketua Majelis Perwakilan Kelas');
INSERT INTO experiences (title, place, period, description, sort_order)
SELECT 'Panitia HUT SMANTISA Ke - 38', 'SMAN 1 Salatiga', '2023', 'Terlibat dalam persiapan dan pelaksanaan acara sekolah besar.', 5
WHERE NOT EXISTS (SELECT 1 FROM experiences WHERE title='Panitia HUT SMANTISA Ke - 38');
