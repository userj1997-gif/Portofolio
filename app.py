from pathlib import Path
from datetime import datetime
from html import escape

import requests
from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS

from config import Config
from model import Contact, EmailLog, db, seed_data
from Backend.admin.login import login_bp
from Backend.admin.dashboard import dashboard_bp
from Backend.admin.profiles import profiles_bp
from Backend.admin.skills import skills_bp
from Backend.admin.experience import experience_bp
from Backend.admin.projects import projects_bp
from Backend.admin.upload import upload_bp
from Backend.utama.utama import utama_bp


def create_app(config_overrides=None):
    app = Flask(__name__, template_folder="Frontend", static_folder="Frontend/utama", static_url_path="/static")
    app.config.from_object(Config)
    if config_overrides:
        app.config.update(config_overrides)
    CORS(app, resources={r"/api/*": {"origins": "*"}})
    db.init_app(app)

    def build_contact_email_html(name, email, subject, message, sent_at):
        safe_name = escape(name)
        safe_email = escape(email)
        safe_subject = escape(subject or "Pesan dari Portfolio")
        safe_message = escape(message).replace("\n", "<br>")
        safe_sent_at = escape(sent_at)

        return f"""
        <!doctype html>
        <html>
          <body style="margin:0; padding:0; background-color:#f6f7fb; font-family:Arial, sans-serif; color:#1f2937;">
            <div style="max-width:640px; margin:0 auto; padding:24px;">
              <div style="background-color:#ffffff; border:1px solid #e5e7eb; border-radius:8px; padding:24px;">
                <h1 style="margin:0 0 16px; font-size:22px; line-height:1.3; color:#111827;">
                  New Portfolio Contact Message
                </h1>
                <p style="margin:0 0 20px; font-size:14px; line-height:1.6; color:#4b5563;">
                  A new message has been submitted through your Portfolio Contact Form.
                </p>
                <table style="width:100%; border-collapse:collapse; font-size:14px;">
                  <tr>
                    <td style="width:140px; padding:12px; border:1px solid #e5e7eb; background-color:#f9fafb; font-weight:bold;">Nama</td>
                    <td style="padding:12px; border:1px solid #e5e7eb;">{safe_name}</td>
                  </tr>
                  <tr>
                    <td style="width:140px; padding:12px; border:1px solid #e5e7eb; background-color:#f9fafb; font-weight:bold;">Email</td>
                    <td style="padding:12px; border:1px solid #e5e7eb;">{safe_email}</td>
                  </tr>
                  <tr>
                    <td style="width:140px; padding:12px; border:1px solid #e5e7eb; background-color:#f9fafb; font-weight:bold;">Subject</td>
                    <td style="padding:12px; border:1px solid #e5e7eb;">{safe_subject}</td>
                  </tr>
                  <tr>
                    <td style="width:140px; padding:12px; border:1px solid #e5e7eb; background-color:#f9fafb; font-weight:bold;">Pesan</td>
                    <td style="padding:12px; border:1px solid #e5e7eb; line-height:1.6;">{safe_message}</td>
                  </tr>
                  <tr>
                    <td style="width:140px; padding:12px; border:1px solid #e5e7eb; background-color:#f9fafb; font-weight:bold;">Waktu pengiriman</td>
                    <td style="padding:12px; border:1px solid #e5e7eb;">{safe_sent_at}</td>
                  </tr>
                </table>
              </div>
              <p style="margin:16px 0 0; font-size:12px; line-height:1.5; color:#6b7280; text-align:center;">
                This email was automatically generated from your Portfolio Contact Form.
              </p>
            </div>
          </body>
        </html>
        """

    def send_resend_email(name, email, form_subject, message):
        api_key = app.config.get("RESEND_API_KEY")
        sender = app.config.get("RESEND_FROM_EMAIL")
        recipient = app.config.get("RESEND_TO_EMAIL")
        if not api_key or not sender or not recipient:
            error_message = "RESEND_API_KEY, RESEND_FROM_EMAIL, atau RESEND_TO_EMAIL belum diisi."
            print(error_message)
            return {"status": "not_configured", "id": None, "error": error_message}

        sent_at = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S %Z")
        html_email = build_contact_email_html(name, email, form_subject, message, sent_at)
        payload = {
            "from": sender,
            "to": [recipient],
            "reply_to": email,
            "subject": f"Portfolio Contact - {name}",
            "html": html_email,
        }
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        }

        try:
            response = requests.post(
                "https://api.resend.com/emails",
                headers=headers,
                json=payload,
                timeout=10,
            )
            try:
                response.raise_for_status()
            except requests.HTTPError as exc:
                print(response.status_code)
                print(response.text)
                return {"status": "failed", "id": None, "error": str(exc)}

            try:
                response_data = response.json() if response.content else {}
            except ValueError:
                response_data = {}

            print("Email sent successfully")
            return {"status": "sent", "id": response_data.get("id"), "error": None}
        except requests.RequestException as exc:
            print(str(exc))
            return {"status": "failed", "id": None, "error": str(exc)}
        except Exception as exc:
            print(str(exc))
            return {"status": "failed", "id": None, "error": str(exc)}

    @app.route("/contact", methods=["POST"])
    def contact_form_handler():
        payload = request.form.to_dict() if request.form else {}
        if not payload and request.is_json:
            payload = request.get_json(silent=True) or {}

        name = (payload.get("name") or "").strip()
        email = (payload.get("email") or "").strip()
        subject = (payload.get("subject") or "Pesan dari Portfolio").strip()
        message = (payload.get("message") or "").strip()

        if not name or not email or not message:
            return jsonify({"success": False, "message": "Nama, email, dan pesan wajib diisi."}), 400

        contact = Contact(name=name, email=email, subject=subject, message=message)
        email_log = EmailLog(
            recipient=app.config.get("RESEND_TO_EMAIL"),
            subject=subject,
            status="pending",
        )

        try:
            db.session.add(contact)
            db.session.add(email_log)
            db.session.commit()
        except Exception:
            db.session.rollback()
            return jsonify({"success": False, "message": "Gagal menyimpan pesan. Silakan coba lagi."}), 500

        email_result = send_resend_email(name, email, subject, message)
        contact.resend_id = email_result.get("id")
        email_log.status = email_result.get("status")
        email_log.resend_id = email_result.get("id")
        email_log.error_message = email_result.get("error")

        try:
            db.session.commit()
        except Exception as exc:
            db.session.rollback()
            print(str(exc))

        return jsonify({"success": True, "message": "Pesan berhasil dikirim. Terima kasih!"})

    @app.route("/static/admin/<path:filename>")
    def admin_static(filename):
        admin_dir = Path(app.root_path) / "Frontend" / "admin"
        return send_from_directory(str(admin_dir), filename)

    app.register_blueprint(utama_bp)
    app.register_blueprint(login_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(profiles_bp)
    app.register_blueprint(skills_bp)
    app.register_blueprint(experience_bp)
    app.register_blueprint(projects_bp)
    app.register_blueprint(upload_bp)

    seed_data(app)
    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
