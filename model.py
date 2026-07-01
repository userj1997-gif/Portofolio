from datetime import datetime
from flask_sqlalchemy import SQLAlchemy


db = SQLAlchemy()


class Admin(db.Model):
    __tablename__ = "admins"
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class Profile(db.Model):
    __tablename__ = "profiles"
    id = db.Column(db.Integer, primary_key=True)
    headline = db.Column(db.String(120), default="HI I'M")
    name = db.Column(db.String(120), nullable=False)
    description = db.Column(db.Text, nullable=False)
    email = db.Column(db.String(150), nullable=False)
    location = db.Column(db.String(180))
    image_url = db.Column(db.Text)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class Skill(db.Model):
    __tablename__ = "skills"
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(120), nullable=False)
    description = db.Column(db.Text, nullable=False)
    icon = db.Column(db.String(80), default="figma")
    sort_order = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class Experience(db.Model):
    __tablename__ = "experiences"
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    place = db.Column(db.String(180))
    period = db.Column(db.String(120))
    description = db.Column(db.Text)
    sort_order = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class Project(db.Model):
    __tablename__ = "projects"
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text)
    image_url = db.Column(db.Text)
    project_url = db.Column(db.Text)
    sort_order = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class Contact(db.Model):
    __tablename__ = "contacts"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False)
    email = db.Column(db.String(150), nullable=False)
    subject = db.Column(db.String(200))
    message = db.Column(db.Text, nullable=False)
    resend_id = db.Column(db.String(255))
    is_read = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class UploadLog(db.Model):
    __tablename__ = "upload_logs"
    id = db.Column(db.Integer, primary_key=True)
    file_name = db.Column(db.String(255))
    public_id = db.Column(db.String(255))
    secure_url = db.Column(db.Text)
    resource_type = db.Column(db.String(50), default="image")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class EmailLog(db.Model):
    __tablename__ = "email_logs"
    id = db.Column(db.Integer, primary_key=True)
    recipient = db.Column(db.String(150))
    subject = db.Column(db.String(200))
    status = db.Column(db.String(50))
    resend_id = db.Column(db.String(255))
    error_message = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


def seed_data(app):
    with app.app_context():
        db.create_all()

        if not Admin.query.filter_by(username=app.config["ADMIN_USERNAME"]).first():
            db.session.add(Admin(username=app.config["ADMIN_USERNAME"], password=app.config["ADMIN_PASSWORD"]))

        if not Profile.query.first():
            db.session.add(Profile(
                headline="HI I'M",
                name="Fedora Lucky",
                email="fedora@example.com",
                location="Salatiga, Indonesia",
                description="UI/UX Enthusiast yang berfokus pada perancangan antarmuka digital yang sederhana, menarik, dan mudah digunakan menggunakan Figma & Canva.",
                image_url="/static/assets/PROFILE.png"
            ))

        if Skill.query.count() == 0:
            db.session.add_all([
                Skill(title="UI/UX Design", description="Membuat desain antarmuka menggunakan Figma dan Canva.", icon="figma", sort_order=1),
                Skill(title="Microsoft Word", description="Menyusun dan merapikan dokumen secara terstruktur.", icon="word", sort_order=2),
                Skill(title="Komunikasi", description="Mampu berkomunikasi dan bekerja sama dengan baik.", icon="communication", sort_order=3),
            ])

        if Experience.query.count() == 0:
            db.session.add_all([
                Experience(title="Kepala Departemen Daya Saing", place="Senat Mahasiswa Fakultas Teknologi Informasi • UKSW Salatiga", period="FEBRUARI 2026 - SEKARANG", description="Mengkoordinasi anggota dan penanggung jawab kegiatan efektif.", sort_order=1),
                Experience(title="Bendahara Komisi Youth", place="GKMI Siloam Salatiga", period="OKTOBER 2024 - SEKARANG", description="Mengelola kas keuangan Komisi Pemuda Gereja.", sort_order=2),
                Experience(title="Koordinator Sie Humas", place="Information System Festival 2025 • UKSW", period="2025", description="Mengelola komunikasi publik dan hubungan eksternal.", sort_order=3),
                Experience(title="Ketua Majelis Perwakilan Kelas", place="SMAN 1 Salatiga", period="2023 - 2024", description="Memimpin perwakilan kelas dan menyampaikan aspirasi siswa.", sort_order=4),
                Experience(title="Panitia HUT SMANTISA Ke - 38", place="SMAN 1 Salatiga", period="2023", description="Terlibat dalam persiapan dan pelaksanaan acara sekolah besar.", sort_order=5),
            ])

        if Project.query.count() == 0:
            db.session.add_all([
                Project(title="Project Figma", description="Rancangan tampilan UI/UX menggunakan Figma.", image_url="/static/assets/project-figma-1.png", project_url="#", sort_order=1),
                Project(title="Mobile UI", description="Mockup aplikasi mobile.", image_url="/static/assets/project-mobile.png", project_url="#", sort_order=2),
                Project(title="Design System", description="Kumpulan rancangan layar dan komponen.", image_url="/static/assets/project-figma-2.png", project_url="#", sort_order=3),
            ])

        db.session.commit()
