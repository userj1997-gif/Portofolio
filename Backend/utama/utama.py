from flask import Blueprint, render_template, jsonify, request, current_app
from model import db, Profile, Skill, Experience, Project, Contact, EmailLog

utama_bp = Blueprint("utama", __name__)


@utama_bp.route("/")
def utama():
    return render_template(
        "utama/index.html",
        profile=Profile.query.first(),
        skills=Skill.query.order_by(Skill.sort_order.asc()).all(),
        experiences=Experience.query.order_by(Experience.sort_order.asc()).all(),
        projects=Project.query.order_by(Project.sort_order.asc()).all(),
    )


@utama_bp.route("/api/portfolio")
def api_portfolio():
    profile = Profile.query.first()
    return jsonify({
        "profile": {
            "headline": profile.headline if profile else "",
            "name": profile.name if profile else "",
            "email": profile.email if profile else "",
            "location": profile.location if profile else "",
            "description": profile.description if profile else "",
            "image_url": profile.image_url if profile else "",
        },
        "skills": [{"id": s.id, "title": s.title, "description": s.description, "icon": s.icon, "sort_order": s.sort_order} for s in Skill.query.order_by(Skill.sort_order.asc()).all()],
        "experiences": [{"id": e.id, "title": e.title, "place": e.place, "period": e.period, "description": e.description, "photos": e.photo_list, "is_active": bool(e.is_active), "sort_order": e.sort_order} for e in Experience.query.order_by(Experience.sort_order.asc()).all()],
        "projects": [{"id": p.id, "title": p.title, "description": p.description, "image_url": p.image_url, "project_url": p.project_url, "sort_order": p.sort_order} for p in Project.query.order_by(Project.sort_order.asc()).all()],
    })


def send_resend_email(name, email, subject, message):
    api_key = current_app.config.get("RESEND_API_KEY")
    recipient = current_app.config.get("RESEND_TO_EMAIL")
    if not api_key or not recipient:
        return {"status": "not_configured", "id": None, "error": "RESEND_API_KEY atau RESEND_TO_EMAIL belum diisi."}
    try:
        import resend
        resend.api_key = api_key
        params = {
            "from": current_app.config.get("RESEND_FROM_EMAIL", "onboarding@resend.dev"),
            "to": [recipient],
            "subject": subject or "Pesan dari Portfolio",
            "html": f"<p><b>Nama:</b> {name}</p><p><b>Email:</b> {email}</p><p>{message}</p>",
        }
        response = resend.Emails.send(params)
        return {"status": "sent", "id": response.get("id"), "error": None}
    except Exception as exc:
        return {"status": "failed", "id": None, "error": str(exc)}


@utama_bp.route("/api/contact", methods=["POST"])
def api_contact():
    data = request.get_json(silent=True) or request.form
    name = data.get("name")
    email = data.get("email")
    subject = data.get("subject") or "Pesan dari Portfolio"
    message = data.get("message")

    if not name or not email or not message:
        return jsonify({"error": "Nama, email, dan pesan wajib diisi."}), 400

    email_result = send_resend_email(name, email, subject, message)
    contact = Contact(name=name, email=email, subject=subject, message=message, resend_id=email_result.get("id"))
    log = EmailLog(
        recipient=current_app.config.get("RESEND_TO_EMAIL"),
        subject=subject,
        status=email_result.get("status"),
        resend_id=email_result.get("id"),
        error_message=email_result.get("error"),
    )
    db.session.add(contact)
    db.session.add(log)
    db.session.commit()
    return jsonify({"message": "Pesan berhasil disimpan.", "email_status": email_result.get("status")})
