from flask import Blueprint, render_template, request, redirect, url_for, flash
from model import db, Project
from Backend.admin.dashboard import admin_required
from Backend.admin.upload import upload_to_cloudinary

projects_bp = Blueprint("projects", __name__)


@projects_bp.route("/admin/projects")
@admin_required
def projects_page():
    projects = Project.query.order_by(Project.sort_order.asc()).all()
    return render_template("admin/projects.html", projects=projects)


@projects_bp.route("/admin/projects/add", methods=["POST"])
@admin_required
def add_project():
    image_url = request.form.get("image_url") or ""
    uploaded_url = upload_to_cloudinary(request.files.get("image_file"))
    if uploaded_url:
        image_url = uploaded_url
    item = Project(
        title=request.form.get("title"),
        description=request.form.get("description"),
        image_url=image_url,
        project_url=request.form.get("project_url"),
        sort_order=int(request.form.get("sort_order") or 0),
    )
    db.session.add(item)
    db.session.commit()
    flash("Project berhasil ditambahkan.", "success")
    return redirect(url_for("projects.projects_page"))


@projects_bp.route("/admin/projects/<int:item_id>/update", methods=["POST"])
@admin_required
def update_project(item_id):
    item = Project.query.get_or_404(item_id)
    item.title = request.form.get("title")
    item.description = request.form.get("description")
    item.project_url = request.form.get("project_url")
    item.sort_order = int(request.form.get("sort_order") or 0)
    manual_url = request.form.get("image_url")
    if manual_url:
        item.image_url = manual_url
    uploaded_url = upload_to_cloudinary(request.files.get("image_file"))
    if uploaded_url:
        item.image_url = uploaded_url
    db.session.commit()
    flash("Project berhasil diperbarui.", "success")
    return redirect(url_for("projects.projects_page"))


@projects_bp.route("/admin/projects/<int:item_id>/delete", methods=["POST"])
@admin_required
def delete_project(item_id):
    item = Project.query.get_or_404(item_id)
    db.session.delete(item)
    db.session.commit()
    flash("Project berhasil dihapus.", "success")
    return redirect(url_for("projects.projects_page"))
