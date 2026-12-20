import json
from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import inspect, text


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
    photos = db.Column(db.Text, default="[]")
    is_active = db.Column(db.Boolean, default=False)
    sort_order = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    @property
    def photo_list(self):
        if not self.photos:
            return []
        try:
            data = json.loads(self.photos)
            if isinstance(data, list):
                return [str(u).strip() for u in data if str(u).strip()]
        except (ValueError, TypeError):
            pass
        return [u.strip() for u in str(self.photos).splitlines() if u.strip()]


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

        # Safely migrate existing DBs that don't yet have experiences.photos
        inspector = inspect(db.engine)
        if "experiences" in inspector.get_table_names():
            cols = [c["name"] for c in inspector.get_columns("experiences")]
            if "photos" not in cols:
                db.session.execute(text("ALTER TABLE experiences ADD COLUMN photos TEXT"))
                db.session.commit()
            if "is_active" not in cols:
                db.session.execute(text("ALTER TABLE experiences ADD COLUMN is_active BOOLEAN DEFAULT 0"))
                db.session.execute(text("UPDATE experiences SET is_active = 1 WHERE UPPER(COALESCE(period, '')) LIKE '%PRESENT%' OR UPPER(COALESCE(period, '')) LIKE '%SEKARANG%'"))
                db.session.commit()

        if not Admin.query.filter_by(username=app.config["ADMIN_USERNAME"]).first():
            db.session.add(Admin(username=app.config["ADMIN_USERNAME"], password=app.config["ADMIN_PASSWORD"]))

        if not Profile.query.first():
            db.session.add(Profile(
                headline="HI I'M",
                name="Fedora Lucky",
                email="fedorawidyadhari@gmail.com",
                location="Salatiga, Indonesia",
                description="UI/UX Enthusiast certified in Oracle Database & Administration — focused on crafting clean, intuitive digital interfaces and reliable database solutions using Figma, Canva, and Oracle.",
                image_url="/static/assets/PROFILE.png"
            ))

        if Skill.query.count() == 0:
            db.session.add_all([
                Skill(title="UI/UX Design", description="Designing intuitive user interfaces and prototypes using Figma and Canva.", icon="figma", sort_order=1),
                Skill(title="Microsoft Word", description="Structuring, formatting, and organizing professional documents cleanly.", icon="word", sort_order=2),
                Skill(title="Communication", description="Communicating clearly and collaborating effectively across teams and organizations.", icon="communication", sort_order=3),
                Skill(title="Oracle Database & Administration", description="Certified in Oracle Database and Oracle Database Administration coursework — experienced in relational database design, SQL querying, and administration.", icon="database", sort_order=4),
            ])

        if Experience.query.count() == 0:
            db.session.add_all([
                Experience(title="Head of Competitiveness Department", place="Faculty of Information Technology Student Senate • UKSW Salatiga", period="FEBRUARY 2026 - PRESENT", description="Coordinating team members and leading departmental initiatives effectively.", is_active=True, sort_order=1),
                Experience(title="Treasurer of Youth Commission", place="GKMI Siloam Salatiga", period="OCTOBER 2024 - PRESENT", description="Managing budgets, financial records, and cash flow for the Youth Commission.", is_active=True, sort_order=2),
                Experience(title="Public Relations Coordinator", place="Information System Festival 2025 • UKSW", period="2025", description="Leading public communications, media outreach, and external partnerships.", is_active=False, sort_order=3),
                Experience(title="Chair of Student Representative Council", place="SMAN 1 Salatiga", period="2023 - 2024", description="Leading student class representatives and voicing student aspirations.", is_active=False, sort_order=4),
                Experience(title="Committee Member — 38th Anniversary of SMANTISA", place="SMAN 1 Salatiga", period="2023", description="Contributed to planning and executing a large-scale school anniversary event.", is_active=False, sort_order=5),
            ])

        if Project.query.count() == 0:
            db.session.add_all([
                Project(title="Figma Web Concept", description="UI/UX interface design and interactive layout exploration crafted in Figma.", image_url="/static/assets/project-figma-1.png", project_url="#", sort_order=1),
                Project(title="Mobile UI", description="Clean and responsive mobile application interface mockup.", image_url="/static/assets/project-mobile.png", project_url="#", sort_order=2),
                Project(title="Design System", description="Curated collection of scalable screen layouts and reusable UI components.", image_url="/static/assets/project-figma-2.png", project_url="#", sort_order=3),
            ])

        db.session.commit()
