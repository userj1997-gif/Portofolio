import json
import uuid
from pathlib import Path

from flask import Blueprint, current_app, render_template, request, redirect, url_for, flash
from werkzeug.utils import secure_filename

from model import db, Experience
from Backend.admin.dashboard import admin_required
from Backend.admin.upload import cloudinary_is_ready, upload_to_cloudinary

experience_bp = Blueprint("experience", __name__)


def _save_experience_photo(file_storage):
    if not file_storage or not file_storage.filename:
        return None
    if cloudinary_is_ready():
        return upload_to_cloudinary(file_storage, folder="portfolio/experience")

    # Local fallback so photo upload works immediately even before Cloudinary .env is set
    upload_dir = Path(current_app.root_path) / "Frontend" / "utama" / "assets" / "experience"
    upload_dir.mkdir(parents=True, exist_ok=True)
    safe_name = secure_filename(file_storage.filename) or "photo.png"
    unique_name = f"{uuid.uuid4().hex[:8]}_{safe_name}"
    file_storage.save(str(upload_dir / unique_name))
    return f"/static/assets/experience/{unique_name}"


def _parse_manual_urls(raw_text):
    if not raw_text:
        return []
    return [line.strip() for line in raw_text.splitlines() if line.strip()]


@experience_bp.route("/admin/experience")
@admin_required
def experience_page():
    experiences = Experience.query.order_by(Experience.sort_order.asc()).all()
    return render_template("admin/experience.html", experiences=experiences)


@experience_bp.route("/admin/experience/add", methods=["POST"])
@admin_required
def add_experience():
    photos = _parse_manual_urls(request.form.get("photo_urls"))
    for f in request.files.getlist("photo_files"):
        url = _save_experience_photo(f)
        if url:
            photos.append(url)

    item = Experience(
        title=request.form.get("title"),
        place=request.form.get("place"),
        period=request.form.get("period"),
        description=request.form.get("description"),
        photos=json.dumps(photos),
        is_active=request.form.get("is_active") == "1",
        sort_order=int(request.form.get("sort_order") or 0),
    )
    db.session.add(item)
    db.session.commit()
    flash("Experience berhasil ditambahkan.", "success")
    return redirect(url_for("experience.experience_page"))


@experience_bp.route("/admin/experience/<int:item_id>/update", methods=["POST"])
@admin_required
def update_experience(item_id):
    item = Experience.query.get_or_404(item_id)
    item.title = request.form.get("title")
    item.place = request.form.get("place")
    item.period = request.form.get("period")
    item.description = request.form.get("description")
    item.is_active = request.form.get("is_active") == "1"
    item.sort_order = int(request.form.get("sort_order") or 0)

    photos = _parse_manual_urls(request.form.get("photo_urls"))
    for f in request.files.getlist("photo_files"):
        url = _save_experience_photo(f)
        if url:
            photos.append(url)
    item.photos = json.dumps(photos)

    db.session.commit()
    flash("Experience berhasil diperbarui.", "success")
    return redirect(url_for("experience.experience_page"))


@experience_bp.route("/admin/experience/<int:item_id>/photo/delete", methods=["POST"])
@admin_required
def delete_experience_photo(item_id):
    item = Experience.query.get_or_404(item_id)
    target_url = (request.form.get("photo_url") or "").strip()
    remaining = [u for u in item.photo_list if u != target_url]
    item.photos = json.dumps(remaining)
    db.session.commit()
    flash("Foto dokumentasi dihapus.", "success")
    return redirect(url_for("experience.experience_page"))


@experience_bp.route("/admin/experience/<int:item_id>/toggle-active", methods=["POST"])
@admin_required
def toggle_experience_active(item_id):
    item = Experience.query.get_or_404(item_id)
    item.is_active = not bool(item.is_active)
    db.session.commit()
    flash(f"Status '{item.title}' diubah menjadi {'Aktif' if item.is_active else 'Selesai'}.", "success")
    return redirect(url_for("experience.experience_page"))


@experience_bp.route("/admin/experience/<int:item_id>/delete", methods=["POST", "GET"])
@admin_required
def delete_experience(item_id):
    if request.method == "POST":
        item = db.session.get(Experience, item_id)
        if item:
            db.session.delete(item)
            db.session.commit()
            flash("Experience berhasil dihapus.", "success")
        else:
            flash("Experience sudah dihapus sebelumnya.", "info")
    return redirect(url_for("experience.experience_page"))
