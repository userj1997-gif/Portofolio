import re
from urllib.parse import urlparse

import requests
from flask import Blueprint, render_template, request, redirect, url_for, flash

from model import db, Project
from Backend.admin.dashboard import admin_required
from Backend.admin.upload import upload_to_cloudinary, upload_url_to_cloudinary

projects_bp = Blueprint("projects", __name__)


def resolve_thumbnail_from_link(project_url):
    """Automatically resolve a preview thumbnail URL from a Figma, GitHub, or website link."""
    url = (project_url or "").strip()
    if not url or url == "#" or not url.startswith(("http://", "https://")):
        return ""

    parsed = urlparse(url)
    host = parsed.netloc.lower()

    # 1. Figma link -> official Figma oEmbed API (returns real design thumbnail, never blocked by Unsupported Browser!)
    if "figma.com" in host:
        try:
            oembed = requests.get(
                "https://www.figma.com/api/oembed",
                params={"url": url},
                timeout=8,
            )
            if oembed.ok:
                data = oembed.json()
                thumb_url = (data.get("thumbnail_url") or "").strip()
                if thumb_url.startswith(("http://", "https://")):
                    # Mirror to Cloudinary so the signed Figma CDN URL never expires
                    mirrored = upload_url_to_cloudinary(thumb_url, label="figma-oembed-thumb.png")
                    return mirrored or thumb_url
        except Exception:
            pass

    # 2. GitHub repository -> official GitHub OpenGraph preview card
    if "github.com" in host:
        parts = [p for p in parsed.path.strip("/").split("/") if p]
        if len(parts) >= 2:
            owner, repo = parts[0], parts[1]
            return f"https://opengraph.githubassets.com/1/{owner}/{repo}"

    # 3. Try fetching og:image / twitter:image meta tag
    try:
        resp = requests.get(
            url,
            headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124.0 Safari/537.36"},
            timeout=6,
            allow_redirects=True,
        )
        if resp.ok and resp.text:
            html_head = resp.text[:40000]
            patterns = [
                r'<meta[^>]+property=["\']og:image["\'][^>]+content=["\']([^"\']+)["\']',
                r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+property=["\']og:image["\']',
                r'<meta[^>]+name=["\']twitter:image["\'][^>]+content=["\']([^"\']+)["\']',
                r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+name=["\']twitter:image["\']',
            ]
            for pat in patterns:
                match = re.search(pat, html_head, re.IGNORECASE)
                if match:
                    og_url = match.group(1).replace("&amp;", "&").strip()
                    if og_url.startswith(("http://", "https://")):
                        return og_url
    except Exception:
        pass

    # 4. Fallback: live webpage screenshot thumbnail service
    return f"https://image.thum.io/get/width/900/crop/600/{url}"


@projects_bp.route("/admin/projects")
@admin_required
def projects_page():
    projects = Project.query.order_by(Project.sort_order.asc()).all()
    return render_template("admin/projects.html", projects=projects)


@projects_bp.route("/admin/projects/add", methods=["POST"])
@admin_required
def add_project():
    project_url = (request.form.get("project_url") or "").strip()
    image_url = (request.form.get("image_url") or "").strip()
    auto_thumb = request.form.get("auto_thumbnail") == "1"

    uploaded_url = upload_to_cloudinary(request.files.get("image_file"))
    if uploaded_url:
        image_url = uploaded_url
    elif (auto_thumb or not image_url) and project_url:
        resolved = resolve_thumbnail_from_link(project_url)
        if resolved:
            image_url = resolved

    item = Project(
        title=request.form.get("title"),
        description=request.form.get("description"),
        image_url=image_url,
        project_url=project_url,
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
    old_url = (item.project_url or "").strip()
    new_url = (request.form.get("project_url") or "").strip()
    auto_thumb = request.form.get("auto_thumbnail") == "1"

    item.title = request.form.get("title")
    item.description = request.form.get("description")
    item.project_url = new_url
    item.sort_order = int(request.form.get("sort_order") or 0)

    manual_url = (request.form.get("image_url") or "").strip()
    uploaded_url = upload_to_cloudinary(request.files.get("image_file"))

    if uploaded_url:
        item.image_url = uploaded_url
    elif auto_thumb and new_url:
        resolved = resolve_thumbnail_from_link(new_url)
        if resolved:
            item.image_url = resolved
    elif new_url and new_url != old_url and new_url != "#" and not manual_url:
        resolved = resolve_thumbnail_from_link(new_url)
        if resolved:
            item.image_url = resolved
    elif manual_url:
        item.image_url = manual_url

    db.session.commit()
    flash("Project berhasil diperbarui.", "success")
    return redirect(url_for("projects.projects_page"))


@projects_bp.route("/admin/projects/<int:item_id>/delete", methods=["POST", "GET"])
@admin_required
def delete_project(item_id):
    if request.method == "POST":
        item = db.session.get(Project, item_id)
        if item:
            db.session.delete(item)
            db.session.commit()
            flash("Project berhasil dihapus.", "success")
        else:
            flash("Project sudah dihapus sebelumnya.", "info")
    return redirect(url_for("projects.projects_page"))
