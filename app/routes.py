
from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    current_app,
    send_file,
    abort,
    jsonify
)

from app.ai_service import generate_reply

from app.database import (
    save_screening,
    get_all_screenings,
    get_screening_by_id
)

from app.extractor import extract_resume_text
from app.matcher import calculate_match
from werkzeug.utils import secure_filename

import os
import uuid
import re


main = Blueprint("main", __name__)


# ==========================================
# HELPER FUNCTIONS
# ==========================================

def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower()
        in current_app.config["ALLOWED_EXTENSIONS"]
    )


def get_file_size(file):
    file.stream.seek(0, os.SEEK_END)
    size = file.stream.tell()
    file.stream.seek(0)
    return size


# ==========================================
# HOME
# ==========================================

@main.route("/")
def home():
    return render_template("index.html")


# ==========================================
# PWA SERVICE WORKER
# ==========================================

@main.route("/service-worker.js")
def service_worker():
    response = current_app.send_static_file(
        "service-worker.js"
    )

    response.headers["Content-Type"] = (
        "application/javascript"
    )

    response.headers["Cache-Control"] = "no-cache"

    return response


# ==========================================
# RESUME SCREENING
# ==========================================

@main.route("/dashboard", methods=["GET", "POST"])
def dashboard():

    if request.method == "POST":

        resume = request.files.get("resume")

        job_description = request.form.get(
            "job_description", ""
        ).strip()

        # Check uploaded resume
        if not resume or resume.filename == "":
            flash("Please upload a resume.")
            return redirect(url_for("main.dashboard"))

        # Check file format
        if not allowed_file(resume.filename):
            flash(
                "Supported formats: PDF, DOCX, JPG, JPEG and PNG."
            )
            return redirect(url_for("main.dashboard"))

        # Check job description
        if not job_description:
            flash("Please enter a job description.")
            return redirect(url_for("main.dashboard"))

        # ==========================================
        # FILE SIZE VALIDATION
        # ==========================================

        file_size = get_file_size(resume)

        extension = resume.filename.rsplit(
            ".", 1
        )[1].lower()

        if extension in {"pdf", "docx"}:
            max_size = current_app.config["MAX_DOCUMENT_SIZE"]
            size_message = (
                "PDF and DOCX files must be 5 MB or smaller."
            )
        else:
            max_size = current_app.config["MAX_IMAGE_SIZE"]
            size_message = (
                "Image resumes must be 500 KB or smaller."
            )

        if file_size > max_size:
            flash(size_message)
            return redirect(url_for("main.dashboard"))

        # ==========================================
        # SAVE RESUME
        # ==========================================

        original_filename = secure_filename(
            resume.filename
        )

        filename = (
            f"{uuid.uuid4().hex}_{original_filename}"
        )

        upload_path = os.path.join(
            current_app.config["STORED_RESUME_FOLDER"],
            filename
        )

        try:

            resume.save(upload_path)

            # Extract resume text
            resume_text = extract_resume_text(
                upload_path
            )

            if not resume_text:
                flash(
                    "No readable text was found in this resume."
                )

                return redirect(
                    url_for("main.dashboard")
                )

            # Calculate matching score
            result = calculate_match(
                resume_text,
                job_description
            )

            # Save screening in database
            save_screening(
                resume_filename=original_filename,
                resume_path=upload_path,
                job_description=job_description,
                resume_text=resume_text,
                result=result
            )

            # Debug information
            print(
                "\n========== TALENTIQ ANALYSIS =========="
            )

            print(
                "RESUME TEXT:",
                resume_text[:1000]
            )

            print(
                "JOB DESCRIPTION:",
                job_description[:500]
            )

            print(
                "MATCH RESULT:",
                result
            )

            print(
                "=======================================\n"
            )

            return render_template(
                "results.html",
                result=result
            )

        except Exception:

            current_app.logger.exception(
                "TALENTIQ RESUME ANALYSIS FAILED"
            )

            flash(
                "Unable to process this resume. Please try another file."
            )

            return redirect(
                url_for("main.dashboard")
            )

    return render_template("dashboard.html")


# ==========================================
# RESULTS
# ==========================================

@main.route("/results")
def results():
    return render_template(
        "results.html",
        result=None
    )


# ==========================================
# CANDIDATES
# ==========================================

@main.route("/candidates")
def candidates():
    screenings = get_all_screenings()

    return render_template(
        "candidates.html",
        screenings=screenings
    )


# ==========================================
# REPORTS
# ==========================================

@main.route("/reports")
def reports():
    screenings = get_all_screenings()

    return render_template(
        "reports.html",
        screenings=screenings
    )


@main.route("/reports/<int:screening_id>")
def screening_report(screening_id):

    screening = get_screening_by_id(screening_id)

    if screening is None:
        abort(404)

    return render_template(
        "report_detail.html",
        screening=screening
    )


# ==========================================
# VIEW ORIGINAL RESUME
# ==========================================

@main.route("/resume/<int:screening_id>")
def view_resume(screening_id):

    screening = get_screening_by_id(screening_id)

    if screening is None:
        abort(404)

    resume_path = os.path.abspath(
        screening["resume_path"]
    )

    storage_folder = os.path.abspath(
        current_app.config["STORED_RESUME_FOLDER"]
    )

    if (
        os.path.commonpath([storage_folder, resume_path])
        != storage_folder
        or not os.path.isfile(resume_path)
    ):
        abort(404)

    return send_file(
        resume_path,
        as_attachment=False,
        download_name=screening["resume_filename"]
    )


# ==========================================
# TALENTIQ AI ASSISTANT
# ==========================================

@main.route("/ai-assistant")
def ai_assistant():

    screenings = get_all_screenings()

    return render_template(
        "chat.html",
        screenings=screenings
    )


@main.route("/api/chat", methods=["POST"])
def chat_api():

    data = request.get_json(silent=True) or {}

    message = data.get("message", "").strip()
    screening_id = data.get("screening_id")

    if not message:
        return jsonify({
            "error": "Please enter a message."
        }), 400

    if len(message) > 2000:
        return jsonify({
            "error": "Message is too long. Maximum 2000 characters."
        }), 400

    screening_context = None

    if screening_id not in (None, ""):

        try:
            screening_id = int(screening_id)

        except (ValueError, TypeError):
            return jsonify({
                "error": "Invalid screening report ID."
            }), 400

        screening = get_screening_by_id(screening_id)

        if screening is None:
            return jsonify({
                "error": "The selected screening report was not found."
            }), 404

        screening_context = f"""
        Screening ID: {screening['id']}
        Match Score: {screening['match_score']}%
        Matching Skills: {screening['matching_skills']}
        Missing Skills: {screening['missing_skills']}
        Resume Skills: {screening['resume_skills']}
        Required Skills: {screening['required_skills']}
        Job Description: {screening['job_description'][:4000]}
        """

    try:
        reply = generate_reply(
            message,
            screening_context=screening_context
        )

        return jsonify({
            "reply": reply
        })

    except Exception:
        current_app.logger.exception(
            "TalentIQ Gemini error"
        )

        return jsonify({
            "error": (
                "Sorry, the AI assistant is temporarily unavailable. "
                "Please try again."
            )
        }), 500


# ==========================================
# SETTINGS
# ==========================================

@main.route("/settings")
def settings():
    return render_template("settings.html")


# ==========================================
# ERROR
# ==========================================

@main.route("/error")
def error():
    return render_template("error.html")
