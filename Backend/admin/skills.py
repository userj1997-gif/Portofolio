from flask import Blueprint, render_template, request, redirect, url_for, flash
from model import db, Skill
from Backend.admin.dashboard import admin_required

skills_bp = Blueprint("skills", __name__)


@skills_bp.route("/admin/skills")
@admin_required
def skills_page():
    skills = Skill.query.order_by(Skill.sort_order.asc()).all()
    return render_template("admin/skills.html", skills=skills)


@skills_bp.route("/admin/skills/add", methods=["POST"])
@admin_required
def add_skill():
    skill = Skill(
        title=request.form.get("title"),
        description=request.form.get("description"),
        icon=request.form.get("icon") or "figma",
        sort_order=int(request.form.get("sort_order") or 0),
    )
    db.session.add(skill)
    db.session.commit()
    flash("Skill berhasil ditambahkan.", "success")
    return redirect(url_for("skills.skills_page"))


@skills_bp.route("/admin/skills/<int:skill_id>/update", methods=["POST"])
@admin_required
def update_skill(skill_id):
    skill = Skill.query.get_or_404(skill_id)
    skill.title = request.form.get("title")
    skill.description = request.form.get("description")
    skill.icon = request.form.get("icon") or "figma"
    skill.sort_order = int(request.form.get("sort_order") or 0)
    db.session.commit()
    flash("Skill berhasil diperbarui.", "success")
    return redirect(url_for("skills.skills_page"))


@skills_bp.route("/admin/skills/<int:skill_id>/delete", methods=["POST"])
@admin_required
def delete_skill(skill_id):
    skill = Skill.query.get_or_404(skill_id)
    db.session.delete(skill)
    db.session.commit()
    flash("Skill berhasil dihapus.", "success")
    return redirect(url_for("skills.skills_page"))
