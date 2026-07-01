from flask import Blueprint, current_app, flash, render_template
from model import db, UploadLog

upload_bp = Blueprint("upload", __name__)


def cloudinary_is_ready():
    return bool(
        current_app.config.get("CLOUDINARY_CLOUD_NAME")
        and current_app.config.get("CLOUDINARY_API_KEY")
        and current_app.config.get("CLOUDINARY_API_SECRET")
    )


def upload_to_cloudinary(file_storage, folder=None):
    if not file_storage or file_storage.filename == "":
        return None
    if not cloudinary_is_ready():
        flash("Cloudinary belum dikonfigurasi di file .env.", "error")
        return None

    import cloudinary
    import cloudinary.uploader

    cloudinary.config(
        cloud_name=current_app.config["CLOUDINARY_CLOUD_NAME"],
        api_key=current_app.config["CLOUDINARY_API_KEY"],
        api_secret=current_app.config["CLOUDINARY_API_SECRET"],
        secure=True,
    )

    target_folder = folder or current_app.config.get("CLOUDINARY_FOLDER", "portfolio")
    result = cloudinary.uploader.upload(file_storage, folder=target_folder, resource_type="image")
    log = UploadLog(
        file_name=file_storage.filename,
        public_id=result.get("public_id"),
        secure_url=result.get("secure_url"),
        resource_type=result.get("resource_type", "image"),
    )
    db.session.add(log)
    return result.get("secure_url")


@upload_bp.route("/admin/upload")
def upload_log():
    logs = UploadLog.query.order_by(UploadLog.created_at.desc()).all()
    return render_template("admin/dashboard.html", upload_logs=logs, show_uploads=True)
