from flask import Blueprint, render_template, request, redirect, url_for, flash
from model import db, Experience
from Backend.admin.dashboard import admin_required

experience_bp = Blueprint("experience", __name__)


@experience_bp.route("/admin/experience")
@admin_required
def experience_page():
    experiences = Experience.query.order_by(Experience.sort_order.asc()).all()
    return render_template("admin/experience.html", experiences=experiences)


@experience_bp.route("/admin/experience/add", methods=["POST"])
@admin_required
def add_experience():
    item = Experience(
        title=request.form.get("title"),
        place=request.form.get("place"),
        period=request.form.get("period"),
        description=request.form.get("description"),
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
    item.sort_order = int(request.form.get("sort_order") or 0)
    db.session.commit()
    flash("Experience berhasil diperbarui.", "success")
    return redirect(url_for("experience.experience_page"))


@experience_bp.route("/admin/experience/<int:item_id>/delete", methods=["POST"])
@admin_required
def delete_experience(item_id):
    item = Experience.query.get_or_404(item_id)
    db.session.delete(item)
    db.session.commit()
    flash("Experience berhasil dihapus.", "success")
    return redirect(url_for("experience.experience_page"))
