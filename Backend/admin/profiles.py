from flask import Blueprint, render_template, request, redirect, url_for, flash
from model import db, Profile
from Backend.admin.dashboard import admin_required
from Backend.admin.upload import upload_to_cloudinary

profiles_bp = Blueprint("profiles", __name__)


@profiles_bp.route("/admin/profiles")
@admin_required
def profiles_page():
    profile = Profile.query.first()
    return render_template("admin/profiles.html", profile=profile)


@profiles_bp.route("/admin/profiles/save", methods=["POST"])
@admin_required
def save_profile():
    profile = Profile.query.first() or Profile(name="", description="", email="")
    profile.headline = request.form.get("headline")
    profile.name = request.form.get("name")
    profile.email = request.form.get("email")
    profile.location = request.form.get("location")
    profile.description = request.form.get("description")

    manual_url = request.form.get("image_url")
    if manual_url:
        profile.image_url = manual_url

    uploaded_url = upload_to_cloudinary(request.files.get("image_file"))
    if uploaded_url:
        profile.image_url = uploaded_url

    db.session.add(profile)
    db.session.commit()
    flash("Profile berhasil disimpan.", "success")
    return redirect(url_for("profiles.profiles_page"))
