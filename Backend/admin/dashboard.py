from functools import wraps
from flask import Blueprint, render_template, redirect, url_for, session, request
from model import Profile, Skill, Experience, Project, Contact, UploadLog, EmailLog


def admin_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get("admin_logged_in"):
            return redirect(url_for("login.login"))
        return view(*args, **kwargs)
    return wrapped


dashboard_bp = Blueprint("dashboard", __name__)


@dashboard_bp.route("/admin")
@admin_required
def dashboard():
    return render_template(
        "admin/dashboard.html",
        profile=Profile.query.first(),
        skills_count=Skill.query.count(),
        experiences_count=Experience.query.count(),
        projects_count=Project.query.count(),
        contacts_count=Contact.query.count(),
        uploads_count=UploadLog.query.count(),
        emails_count=EmailLog.query.count(),
    )


@dashboard_bp.route("/admin/kontak")
@admin_required
def kontak():
    contacts = Contact.query.order_by(Contact.created_at.desc()).all()
    return render_template("admin/dashboard.html", contacts=contacts, show_contacts=True)
