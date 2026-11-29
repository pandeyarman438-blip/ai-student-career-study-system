"""
Flask Web Application for AI-Powered Student Career Study System.
Matches the presentation architecture (Slide 4) and screen navigation (Slide 8):
- Dashboard (/)
- Careers (/careers)
- Roadmap (/roadmap)
- Progress (/progress)
- Assistant (/assistant)
- Resources (/resources)
- Profile (/profile)
- Presentation (/presentation)
- Report (/report)
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for, send_file, session, flash
from functools import wraps
from werkzeug.security import generate_password_hash, check_password_hash
import json
import os
import re
import secrets
import smtplib
from email.message import EmailMessage
from datetime import datetime, timedelta
import database
import ai_engine

# Load optional .env file for SMTP / SECRET_KEY / GEMINI_API_KEY
_env_path = os.path.join(os.path.dirname(__file__), ".env")
if os.path.exists(_env_path):
    try:
        with open(_env_path, "r", encoding="utf-8") as _ef:
            for _line in _ef:
                _line = _line.strip()
                if _line and not _line.startswith("#") and "=" in _line:
                    _k, _v = _line.split("=", 1)
                    os.environ.setdefault(_k.strip(), _v.strip().strip('"').strip("'"))
    except Exception:
        pass

app = Flask(__name__)
app.config["TEMPLATES_AUTO_RELOAD"] = True
app.secret_key = os.environ.get("SECRET_KEY", "ai_student_career_study_system_secure_key")

# Ensure database is initialized
database.init_db()


def login_required(f):
    """Protects web pages and APIs behind user authentication."""
    @wraps(f)
    def decorated(*args, **kwargs):
        if "user_id" not in session:
            if request.path.startswith("/api/"):
                return jsonify({"success": False, "error": "Authentication required. Please log in."}), 401
            return redirect(url_for("login_page", next=request.path))
        return f(*args, **kwargs)
    return decorated


def get_mock_stats_for_user(user_id):
    """Returns summary mock test statistics for a user."""
    conn = database.get_db()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT COUNT(*) as total, COALESCE(AVG(score_pct), 0) as avg_score, COALESCE(MAX(score_pct), 0) as best_score
        FROM mock_test_attempts WHERE user_id = ?
    """, (user_id,))
    row = cursor.fetchone()
    cursor.execute("""
        SELECT id, role_title, score_pct, grade, created_at
        FROM mock_test_attempts WHERE user_id = ? ORDER BY id DESC LIMIT 1
    """, (user_id,))
    latest = cursor.fetchone()
    conn.close()
    return {
        "total": row["total"] if row else 0,
        "avg_score": int(round(row["avg_score"])) if row and row["total"] > 0 else None,
        "best_score": row["best_score"] if row else 0,
        "latest": dict(latest) if latest else None
    }


def get_current_profile():
    user_id = session.get("user_id", 1)
    conn = database.get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM student_profile WHERE user_id = ? ORDER BY id ASC LIMIT 1", (user_id,))
    row = cursor.fetchone()
    if not row:
        cursor.execute("SELECT * FROM student_profile ORDER BY id ASC LIMIT 1")
        row = cursor.fetchone()
    conn.close()

    if row:
        p = dict(row)
        try:
            p['skills'] = json.loads(p.get('skills_json') or '[]')
        except Exception:
            p['skills'] = []
        try:
            p['skill_levels'] = json.loads(p.get('skill_levels_json') or '{}')
        except Exception:
            p['skill_levels'] = {}
        if not p.get('skill_levels'):
            p['skill_levels'] = {
                "Core Programming": 88,
                "Data Structures": 75,
                "Cloud & Systems": 65,
                "Machine Learning": 70,
                "SQL & Data Stores": 80
            }
        try:
            p['interests'] = json.loads(p.get('interests_json') or '[]')
        except Exception:
            p['interests'] = ["Artificial Intelligence", "Machine Learning"]
        if not p.get('marks_percentage'):
            p['marks_percentage'] = 85.0
        if not p.get('career_match_pct'):
            p['career_match_pct'] = 92
        if p.get('skill_gaps_count') is None:
            p['skill_gaps_count'] = 4
        if not p.get('job_security_score'):
            p['job_security_score'] = 96
        if not p.get('experience_level'):
            p['experience_level'] = "Intermediate"
    else:
        p = {
            "id": 1,
            "user_id": user_id,
            "full_name": session.get("user_name", "Arman Pandey"),
            "email": session.get("user_email", "arman.pandey@university.edu"),
            "university": "Apex Institute of Technology & Science",
            "major": "Computer Science & Engineering",
            "current_semester": "6th Semester",
            "gpa": 8.85,
            "marks_percentage": 86.4,
            "target_career": "AI, Machine Learning & LLM Engineer",
            "career_match_pct": 92,
            "skill_gaps_count": 4,
            "job_security_score": 96,
            "experience_level": "Intermediate",
            "bio": "Dedicated CS student passionate about artificial intelligence, neural networks, and scalable distributed systems.",
            "skills": ["Python", "SQL", "Data Structures", "Machine Learning Basics", "Git"],
            "skill_levels": {"Core Programming": 88, "Data Structures": 75, "Cloud & Systems": 65, "Machine Learning": 70, "SQL & Data Stores": 80},
            "interests": ["Artificial Intelligence", "Machine Learning", "Software Development"],
            "study_streak": 8,
            "weekly_goal_hours": 25
        }

    # Enrich with Target Role Package & Mock Test Stats
    role_obj = ai_engine.get_role_package_by_title(p.get("target_career", ""))
    p["target_package"] = role_obj.get("packages", {})
    mock_stats = get_mock_stats_for_user(user_id)
    p["mock_avg"] = mock_stats["avg_score"]
    p["mock_tests_taken"] = mock_stats["total"]
    p["latest_mock"] = mock_stats["latest"]
    return p


@app.context_processor
def inject_global_context():
    """Provides notification alerts & auth state to all templates cleanly."""
    if "user_id" not in session:
        return {"nav_notifications": [], "is_authenticated": False}
    try:
        prof = get_current_profile()
        pkg = prof.get("target_package", {})
        alerts = [
            {
                "icon": "fa-indian-rupee-sign",
                "tone": "gold",
                "title": f"Target Role Package: {pkg.get('fresher_inr', 'INR 10 - 18 LPA')}",
                "desc": f"Fresher band for {prof.get('target_career')}. Senior reaches {pkg.get('senior_inr', '38+ LPA')}.",
                "url": url_for("job_assessment_page")
            },
            {
                "icon": "fa-triangle-exclamation",
                "tone": "amber",
                "title": f"{prof.get('skill_gaps_count', 0)} Skill Gaps Remaining",
                "desc": "Complete weekly roadmap milestones to boost your placement readiness.",
                "url": url_for("roadmap_page")
            }
        ]
        if prof.get("mock_avg") is not None:
            alerts.append({
                "icon": "fa-clipboard-check",
                "tone": "emerald",
                "title": f"Mock Test Avg: {prof['mock_avg']}% ({prof['mock_tests_taken']} tests)",
                "desc": "Take a role-specific timed mock test to sharpen placement readiness.",
                "url": url_for("mock_test_page")
            })
        else:
            alerts.append({
                "icon": "fa-stopwatch",
                "tone": "emerald",
                "title": "Take Your First Mock Test",
                "desc": "Test your DSA & role-specific knowledge with instant solutions.",
                "url": url_for("mock_test_page")
            })
        return {"nav_notifications": alerts, "is_authenticated": True}
    except Exception:
        return {"nav_notifications": [], "is_authenticated": True}


# ==================== AUTHENTICATION PAGES ====================

@app.route('/login', methods=['GET', 'POST'])
def login_page():
    """First screen shown to unauthenticated visitors: Sign In & Account Creation."""
    if "user_id" in session:
        return redirect(url_for("job_assessment_page"))

    if request.method == 'POST':
        email = (request.form.get('email') or '').strip().lower()
        password = request.form.get('password') or ''

        conn = database.get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE LOWER(email) = ?", (email,))
        user = cursor.fetchone()
        conn.close()

        if user and check_password_hash(user["password_hash"], password):
            session["user_id"] = user["id"]
            session["user_email"] = user["email"]
            session["user_name"] = user["full_name"]
            next_url = request.args.get("next") or request.form.get("next") or ""
            if next_url and next_url.startswith("/") and next_url != "/":
                return redirect(next_url)
            return redirect(url_for("job_assessment_page"))

        flash("Invalid email or password. Try demo credentials or register a new account.", "error")
        return render_template("login.html", active_tab="login", prefill_email=email)

    return render_template("login.html", active_tab="login")


@app.route('/register', methods=['GET', 'POST'])
def register_page():
    """Creates a new student account, initializes profile, and opens Job Assessment."""
    if "user_id" in session:
        return redirect(url_for("job_assessment_page"))

    if request.method == 'GET':
        return render_template("login.html", active_tab="register")

    full_name = (request.form.get('full_name') or '').strip()
    email = (request.form.get('email') or '').strip().lower()
    password = request.form.get('password') or ''
    exp_level = (request.form.get('experience_level') or 'Intermediate').strip()

    if not full_name or not email or len(password) < 4:
        flash("Please enter your full name, valid email, and password (min 4 characters).", "error")
        return render_template("login.html", active_tab="register", prefill_email=email, prefill_name=full_name)

    conn = database.get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM users WHERE LOWER(email) = ?", (email,))
    if cursor.fetchone():
        conn.close()
        flash("An account with this email already exists. Please sign in.", "error")
        return render_template("login.html", active_tab="login", prefill_email=email)

    cursor.execute("""
        INSERT INTO users (full_name, email, password_hash, role, experience_level, onboarding_completed, created_at)
        VALUES (?, ?, ?, 'student', ?, 0, ?)
    """, (full_name, email, generate_password_hash(password), exp_level, datetime.now().strftime("%Y-%m-%d %H:%M")))
    new_user_id = cursor.lastrowid
    conn.commit()
    conn.close()

    database.create_profile_for_user(new_user_id, full_name, email, exp_level)

    session["user_id"] = new_user_id
    session["user_email"] = email
    session["user_name"] = full_name
    return redirect(url_for("job_assessment_page"))


def _load_dotenv_file():
    """Loads/refreshes key=value pairs from .env if present."""
    env_path = os.path.join(os.path.dirname(__file__), ".env")
    if os.path.exists(env_path):
        try:
            with open(env_path, "r", encoding="utf-8") as ef:
                for line in ef:
                    line = line.strip()
                    if line and not line.startswith("#") and "=" in line:
                        k, v = line.split("=", 1)
                        k = k.strip()
                        v = v.strip().strip('"').strip("'")
                        if v:
                            os.environ[k] = v
        except Exception:
            pass


_load_dotenv_file()


def _build_otp_email_content(otp_code):
    """Builds subject, plain text, and HTML body for login OTP emails."""
    subject = f"Your EduPulse AI Login OTP: {otp_code}"
    text_body = (
        f"Hello,\n\nYour 6-digit One-Time Password (OTP) to sign in to EduPulse AI Career Study System is:\n\n"
        f"    {otp_code}\n\n"
        f"This OTP expires in 10 minutes. Do not share it with anyone.\n\n- EduPulse AI"
    )
    html_body = (
        f"""
        <div style="font-family:Arial,sans-serif;background:#061714;color:#f1f5f9;padding:24px;border-radius:16px;max-width:480px;">
            <h2 style="color:#fbbf24;margin:0 0 8px;">EduPulse AI Career System</h2>
            <p style="font-size:14px;color:#cbd5e1;">Use this 6-digit OTP to verify your email and sign in:</p>
            <div style="background:#0c2621;border:1px solid #10b981;padding:16px;border-radius:12px;text-align:center;margin:16px 0;">
                <span style="font-size:32px;font-weight:800;letter-spacing:8px;color:#34d399;">{otp_code}</span>
            </div>
            <p style="font-size:12px;color:#94a3b8;">Valid for 10 minutes. Ignore if you did not request this code.</p>
        </div>
        """
    )
    return subject, text_body, html_body


def _send_otp_via_https_api(to_email, otp_code, subject, text_body, html_body, smtp_from):
    """Sends OTP over HTTPS (port 443) for hosts like Render Free where SMTP ports are blocked."""
    import requests

    webhook_url = os.environ.get("EMAIL_WEBHOOK_URL", "").strip()
    if webhook_url:
        payload = {
            "to": to_email,
            "subject": subject,
            "text": text_body,
            "html": html_body,
            "otp": otp_code,
        }
        webhook_secret = os.environ.get("EMAIL_WEBHOOK_SECRET", "").strip()
        if webhook_secret:
            payload["secret"] = webhook_secret
        try:
            resp = requests.post(webhook_url, json=payload, timeout=15)
            if 200 <= resp.status_code < 300:
                try:
                    body = resp.json()
                    if isinstance(body, dict) and body.get("success") is False:
                        return False, f"Email webhook error: {body.get('error', resp.text[:200])}"
                except ValueError:
                    pass
                return True, "Email sent via HTTPS webhook"
            return False, f"Email webhook failed ({resp.status_code}): {resp.text[:200]}"
        except Exception as e:
            return False, f"Email webhook request failed: {e}"

    brevo_key = os.environ.get("BREVO_API_KEY", "").strip()
    if brevo_key:
        sender_email = os.environ.get("BREVO_SENDER_EMAIL", "").strip() or smtp_from
        if not sender_email or "your.email@" in sender_email:
            return False, "Set BREVO_SENDER_EMAIL or SMTP_FROM in environment variables."
        try:
            resp = requests.post(
                "https://api.brevo.com/v3/smtp/email",
                headers={"api-key": brevo_key, "Content-Type": "application/json"},
                json={
                    "sender": {"name": "EduPulse AI", "email": sender_email},
                    "to": [{"email": to_email}],
                    "subject": subject,
                    "htmlContent": html_body,
                    "textContent": text_body,
                },
                timeout=15,
            )
            if 200 <= resp.status_code < 300:
                return True, "Email sent via Brevo API"
            return False, f"Brevo API failed ({resp.status_code}): {resp.text[:200]}"
        except Exception as e:
            return False, f"Brevo API request failed: {e}"

    resend_key = os.environ.get("RESEND_API_KEY", "").strip()
    if resend_key:
        sender_email = os.environ.get("RESEND_FROM", "").strip() or "EduPulse AI <onboarding@resend.dev>"
        try:
            resp = requests.post(
                "https://api.resend.com/emails",
                headers={"Authorization": f"Bearer {resend_key}", "Content-Type": "application/json"},
                json={
                    "from": sender_email,
                    "to": [to_email],
                    "subject": subject,
                    "html": html_body,
                    "text": text_body,
                },
                timeout=15,
            )
            if 200 <= resp.status_code < 300:
                return True, "Email sent via Resend API"
            return False, f"Resend API failed ({resp.status_code}): {resp.text[:200]}"
        except Exception as e:
            return False, f"Resend API request failed: {e}"

    return None, ""


def send_otp_email(to_email, otp_code):
    """Sends a live 6-digit login OTP via HTTPS Email API (Render Free compatible) or SMTP."""
    _load_dotenv_file()
    smtp_host = os.environ.get("SMTP_HOST", "smtp.gmail.com").strip() or "smtp.gmail.com"
    smtp_port = int(os.environ.get("SMTP_PORT", "587") or 587)
    smtp_user = os.environ.get("SMTP_USER", "").strip()
    smtp_pass = os.environ.get("SMTP_PASS", "").strip().replace(" ", "")
    smtp_from = os.environ.get("SMTP_FROM", smtp_user).strip() or smtp_user

    subject, text_body, html_body = _build_otp_email_content(otp_code)

    https_sent, https_msg = _send_otp_via_https_api(to_email, otp_code, subject, text_body, html_body, smtp_from)
    if https_sent is not None:
        return https_sent, https_msg

    if not (smtp_user and smtp_pass) or "your.email@" in smtp_user or "your_16_char" in smtp_pass:
        return False, "Live Email is not configured. Set EMAIL_WEBHOOK_URL / BREVO_API_KEY / RESEND_API_KEY (for Render Free) or SMTP credentials in .env."

    try:
        msg = EmailMessage()
        msg["Subject"] = subject
        msg["From"] = smtp_from
        msg["To"] = to_email
        msg.set_content(text_body)
        msg.add_alternative(html_body, subtype="html")

        if smtp_port == 465:
            with smtplib.SMTP_SSL(smtp_host, smtp_port, timeout=15) as server:
                server.login(smtp_user, smtp_pass)
                server.send_message(msg)
        else:
            with smtplib.SMTP(smtp_host, smtp_port, timeout=15) as server:
                server.ehlo()
                server.starttls()
                server.ehlo()
                server.login(smtp_user, smtp_pass)
                server.send_message(msg)
        return True, "Email sent"
    except OSError as e:
        if getattr(e, "errno", None) == 101 or "unreachable" in str(e).lower() or "timed out" in str(e).lower():
            return False, (
                f"SMTP blocked/unreachable ({e}). Render Free blocks outbound SMTP ports 25/465/587 — "
                "set EMAIL_WEBHOOK_URL (Google Apps Script) or BREVO_API_KEY in Render Environment Variables."
            )
        return False, f"SMTP send failed: {e}"
    except Exception as e:
        return False, f"SMTP send failed: {e}"


@app.route('/api/auth/send-otp', methods=['POST'])
def api_send_login_otp():
    """Generates and sends a live 6-digit OTP to the user's email inbox."""
    data = request.get_json() or {}
    email = (data.get("email") or "").strip().lower()
    if not email or not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email):
        return jsonify({"success": False, "error": "Please enter a valid email address."}), 400

    otp_code = str(secrets.randbelow(900000) + 100000)
    now = datetime.now()
    expires_at = (now + timedelta(minutes=10)).strftime("%Y-%m-%d %H:%M:%S")
    created_at = now.strftime("%Y-%m-%d %H:%M:%S")

    conn = database.get_db()
    cursor = conn.cursor()
    cursor.execute("UPDATE email_otps SET used = 1 WHERE LOWER(email) = ? AND used = 0", (email,))
    cursor.execute("""
        INSERT INTO email_otps (email, otp_code, expires_at, used, created_at)
        VALUES (?, ?, ?, 0, ?)
    """, (email, otp_code, expires_at, created_at))
    conn.commit()
    conn.close()

    sent, info = send_otp_email(email, otp_code)
    if not sent:
        return jsonify({
            "success": False,
            "smtp_sent": False,
            "error": info
        }), 503

    return jsonify({
        "success": True,
        "email": email,
        "smtp_sent": True,
        "message": f"Live 6-digit OTP sent to {email}! Check your Inbox or Spam folder."
    })


@app.route('/api/auth/verify-otp', methods=['POST'])
def api_verify_login_otp():
    """Verifies the 6-digit email OTP, signs in (or auto-registers) the student, and opens Job Assessment."""
    data = request.get_json() or {}
    email = (data.get("email") or "").strip().lower()
    otp_code = (data.get("otp") or "").strip()
    full_name_opt = (data.get("full_name") or "").strip()

    if not email or not otp_code:
        return jsonify({"success": False, "error": "Email and 6-digit OTP are required."}), 400

    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    conn = database.get_db()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM email_otps
        WHERE LOWER(email) = ? AND otp_code = ? AND used = 0 AND expires_at >= ?
        ORDER BY id DESC LIMIT 1
    """, (email, otp_code, now_str))
    otp_row = cursor.fetchone()

    if not otp_row:
        conn.close()
        return jsonify({"success": False, "error": "Invalid or expired OTP. Please request a new code."}), 400

    cursor.execute("UPDATE email_otps SET used = 1 WHERE id = ?", (otp_row["id"],))
    cursor.execute("SELECT * FROM users WHERE LOWER(email) = ?", (email,))
    user = cursor.fetchone()

    if not user:
        derived_name = full_name_opt or email.split("@")[0].replace(".", " ").replace("_", " ").title()
        cursor.execute("""
            INSERT INTO users (full_name, email, password_hash, role, experience_level, onboarding_completed, created_at)
            VALUES (?, ?, ?, 'student', 'Intermediate', 0, ?)
        """, (derived_name, email, generate_password_hash(secrets.token_hex(16)), datetime.now().strftime("%Y-%m-%d %H:%M")))
        user_id = cursor.lastrowid
        user_name = derived_name
        conn.commit()
        conn.close()
        database.create_profile_for_user(user_id, user_name, email, "Intermediate")
    else:
        user_id = user["id"]
        user_name = user["full_name"]
        conn.commit()
        conn.close()

    session["user_id"] = user_id
    session["user_email"] = email
    session["user_name"] = user_name
    return jsonify({"success": True, "redirect_url": url_for("job_assessment_page")})


@app.route('/demo-login/<preset_key>')
def demo_login(preset_key):
    """One-click demo sign-in for quick presentation & testing."""
    email_map = {
        "intermediate": "arman.pandey@university.edu",
        "beginner": "priya.sharma@university.edu",
        "pro": "rahul.verma@university.edu"
    }
    target_email = email_map.get(preset_key.lower(), "arman.pandey@university.edu")

    conn = database.get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE LOWER(email) = ?", (target_email,))
    user = cursor.fetchone()
    conn.close()

    if user:
        session["user_id"] = user["id"]
        session["user_email"] = user["email"]
        session["user_name"] = user["full_name"]
        return redirect(url_for("job_assessment_page"))

    flash("Demo account unavailable. Please register.", "error")
    return redirect(url_for("login_page"))


@app.route('/logout')
def logout_page():
    """Logs out the current user and returns to Login page."""
    session.clear()
    return redirect(url_for("login_page"))

# ==================== PRESENTATION ALIGNED PAGES ====================

@app.route('/')
@login_required
def dashboard():
    """
    Screen 1: Dashboard (Slide 8)
    Displays Career Match (92%), Skill Gaps (4), Skill Levels (%) Bar Chart,
    study streak, syllabus progress, urgent tasks, and Future Job Security Score.
    """
    profile = get_current_profile()
    conn = database.get_db()
    cursor = conn.cursor()

    # Subjects
    cursor.execute("SELECT * FROM subjects ORDER BY progress_pct DESC")
    subjects = [dict(r) for r in cursor.fetchall()]

    # Tasks
    cursor.execute("SELECT * FROM tasks WHERE completed = 0 ORDER BY due_date ASC LIMIT 5")
    pending_tasks = [dict(r) for r in cursor.fetchall()]

    cursor.execute("SELECT COUNT(*) FROM tasks WHERE completed = 1")
    completed_tasks_count = cursor.fetchone()[0]

    # Weekly study hours
    today = datetime.now()
    seven_days_ago = (today - timedelta(days=7)).strftime("%Y-%m-%d")
    cursor.execute("SELECT SUM(duration_minutes) FROM study_logs WHERE log_date >= ?", (seven_days_ago,))
    sum_mins = cursor.fetchone()[0] or 0
    weekly_hours = round(sum_mins / 60.0, 1)

    # Weekly trend
    daily_labels = []
    daily_study_hours = []
    daily_target_hours = []
    target_daily = round(profile.get("weekly_goal_hours", 25) / 7.0, 1)

    for i in range(6, -1, -1):
        day = today - timedelta(days=i)
        day_str = day.strftime("%Y-%m-%d")
        daily_labels.append(day.strftime("%a"))
        cursor.execute("SELECT SUM(duration_minutes) FROM study_logs WHERE log_date = ?", (day_str,))
        d_mins = cursor.fetchone()[0] or 0
        daily_study_hours.append(round(d_mins / 60.0, 1))
        daily_target_hours.append(target_daily)

    # Active weekly roadmap preview
    cursor.execute("SELECT * FROM weekly_roadmap ORDER BY week_number ASC LIMIT 3")
    upcoming_weeks = [dict(r) for r in cursor.fetchall()]
    for w in upcoming_weeks:
        try:
            w['milestones'] = json.loads(w['milestones_json'] or '[]')
        except:
            w['milestones'] = []

    conn.close()

    # Skill levels for Chart.js bar chart (Slide 8)
    skill_names = list(profile["skill_levels"].keys())
    skill_values = list(profile["skill_levels"].values())

    return render_template(
        'index.html',
        profile=profile,
        subjects=subjects,
        pending_tasks=pending_tasks,
        completed_tasks_count=completed_tasks_count,
        weekly_hours=weekly_hours,
        daily_labels=json.dumps(daily_labels),
        daily_study_hours=json.dumps(daily_study_hours),
        daily_target_hours=json.dumps(daily_target_hours),
        skill_names=json.dumps(skill_names),
        skill_values=json.dumps(skill_values),
        upcoming_weeks=upcoming_weeks
    )

@app.route('/job-assessment')
@login_required
def job_assessment_page():
    """
    Post-Login All-Job Assessment & Role-Wise Package Explorer.
    Evaluates student across all 10 tech industry roles, displays personalized
    starting CTC estimates, Fresher/Mid/Senior packages, and readiness verdicts.
    """
    profile = get_current_profile()
    mock_avg = profile.get("mock_avg")
    assessments = ai_engine.analyze_all_jobs_with_packages({
        "skills": profile.get("skills", ["Python", "SQL", "Data Structures"]),
        "interests": profile.get("interests", ["Artificial Intelligence", "Machine Learning"]),
        "marks_percentage": profile.get("marks_percentage", 85.0),
        "experience_level": profile.get("experience_level", "Intermediate"),
        "coding_comfort": 8 if profile.get("experience_level") != "Beginner" else 5,
        "math_comfort": 8 if profile.get("experience_level") != "Beginner" else 5,
        "project_count": 3 if profile.get("experience_level") == "Intermediate" else (5 if profile.get("experience_level") == "Pro" else 1)
    }, mock_avg=mock_avg)

    sec_info = ai_engine.calculate_job_security_index(
        profile.get("skills", []),
        experience_level=profile.get("experience_level", "Intermediate"),
        marks=profile.get("marks_percentage", 85.0)
    )

    # Chart data for Role Package Comparison (INR LPA)
    pkg_chart = {
        "labels": [a["profile"]["title"].split("&")[0].split(",")[0].strip() for a in assessments],
        "fresher_max": [a["packages"].get("fresher_max_lpa", 15) for a in assessments],
        "mid_max": [a["packages"].get("mid_max_lpa", 28) for a in assessments],
        "senior_max": [a["packages"].get("senior_max_lpa", 55) for a in assessments],
    }

    return render_template(
        'job_assessment.html',
        profile=profile,
        assessments=assessments,
        job_security=sec_info,
        pkg_chart=json.dumps(pkg_chart)
    )


@app.route('/mock-test')
@login_required
def mock_test_page():
    """Interactive Timed Mock Test Arena across all 10 tech roles + Core CS."""
    profile = get_current_profile()
    user_id = session.get("user_id", 1)
    conn = database.get_db()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM mock_test_attempts WHERE user_id = ? ORDER BY id DESC LIMIT 15
    """, (user_id,))
    attempts = [dict(r) for r in cursor.fetchall()]
    for a in attempts:
        try:
            a["weak_topics"] = json.loads(a.get("weak_topics_json") or "[]")
        except Exception:
            a["weak_topics"] = []
    conn.close()

    mock_stats = get_mock_stats_for_user(user_id)
    trend_labels = [a["created_at"][:10] for a in reversed(attempts[:8])]
    trend_scores = [a["score_pct"] for a in reversed(attempts[:8])]

    return render_template(
        'mock_test.html',
        profile=profile,
        all_careers=ai_engine.CAREER_PROFILES,
        attempts=attempts,
        mock_stats=mock_stats,
        trend_labels=json.dumps(trend_labels),
        trend_scores=json.dumps(trend_scores)
    )


@app.route('/placements')
@login_required
def placements_page():
    """Company Placement & Offer Pipeline Tracker."""
    profile = get_current_profile()
    user_id = session.get("user_id", 1)
    conn = database.get_db()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM placement_applications WHERE user_id = ? ORDER BY id DESC
    """, (user_id,))
    applications = [dict(r) for r in cursor.fetchall()]
    conn.close()

    stages = ["Wishlist", "Applied", "Online Assessment", "Technical Round", "HR Round", "Offer Received"]
    stage_counts = {s: sum(1 for a in applications if a["stage"] == s) for s in stages}

    return render_template(
        'placements.html',
        profile=profile,
        applications=applications,
        stages=stages,
        stage_counts=stage_counts,
        all_careers=ai_engine.CAREER_PROFILES
    )


@app.route('/careers')
@login_required
def careers_page():
    """
    Screen 2: Careers (Slide 3 & 7)
    ML-based Career Recommendations covering ALL 10 Tech Industry Domains,
    Future Job Security Index, Skill Gaps, Hero Projects, and Salaries.
    """
    profile = get_current_profile()
    assessment_data = ai_engine.analyze_all_jobs_with_packages({
        "skills": profile.get("skills", ["Python", "SQL", "Data Structures"]),
        "interests": profile.get("interests", ["Artificial Intelligence", "Machine Learning"]),
        "marks_percentage": profile.get("marks_percentage", 85.0),
        "experience_level": profile.get("experience_level", "Intermediate"),
        "coding_comfort": 8,
        "math_comfort": 8
    }, mock_avg=profile.get("mock_avg"))

    # Job security index calculation
    sec_info = ai_engine.calculate_job_security_index(
        profile.get("skills", []),
        experience_level=profile.get("experience_level", "Intermediate"),
        marks=profile.get("marks_percentage", 85.0)
    )

    return render_template(
        'careers.html',
        profile=profile,
        careers=assessment_data,
        all_careers=ai_engine.CAREER_PROFILES,
        job_security=sec_info
    )

@app.route('/roadmap')
@login_required
def roadmap_page():
    """
    Screen 3: Roadmap (Slide 3, 6 & 7)
    Week-Wise Personalized Study Roadmap that systematically closes identified skill gaps.
    """
    profile = get_current_profile()
    conn = database.get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM weekly_roadmap ORDER BY week_number ASC")
    weeks = [dict(r) for r in cursor.fetchall()]
    for w in weeks:
        try:
            w['milestones'] = json.loads(w.get('milestones_json') or '[]')
        except:
            w['milestones'] = []
        try:
            w['syllabus'] = json.loads(w.get('syllabus_json') or '{}')
        except:
            w['syllabus'] = {}
        if not w['syllabus']:
            w['syllabus'] = ai_engine.get_detailed_curriculum_for_week(w.get('week_title', ''), w.get('career_id', ''))

        try:
            w['youtube_videos'] = json.loads(w.get('youtube_json') or '[]')
        except:
            w['youtube_videos'] = []
        if not w['youtube_videos']:
            w['youtube_videos'] = ai_engine.get_youtube_curated_for_week(w.get('week_title', ''), w.get('career_id', ''))

    completed_weeks = sum(1 for w in weeks if w['completed'] == 1)
    conn.close()

    return render_template(
        'roadmap.html',
        profile=profile,
        weeks=weeks,
        completed_weeks=completed_weeks,
        total_weeks=len(weeks),
        all_careers=ai_engine.CAREER_PROFILES
    )

@app.route('/progress')
@login_required
def progress_page():
    """
    Screen 4: Progress (Slide 7 & 8)
    Performance Visualization, Syllabus Tracker, Study Tasks, and Live Pomodoro Focus Hub.
    """
    profile = get_current_profile()
    conn = database.get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM subjects ORDER BY name ASC")
    subjects = [dict(r) for r in cursor.fetchall()]

    cursor.execute("SELECT * FROM tasks ORDER BY completed ASC, due_date ASC")
    tasks = [dict(r) for r in cursor.fetchall()]

    cursor.execute("SELECT * FROM study_logs ORDER BY id DESC LIMIT 10")
    recent_logs = [dict(r) for r in cursor.fetchall()]

    skill_names = list(profile["skill_levels"].keys())
    skill_values = list(profile["skill_levels"].values())

    conn.close()

    return render_template(
        'progress.html',
        profile=profile,
        subjects=subjects,
        tasks=tasks,
        recent_logs=recent_logs,
        skill_names=json.dumps(skill_names),
        skill_values=json.dumps(skill_values)
    )

@app.route('/assistant')
@login_required
def assistant_page():
    """
    Screen 5: Assistant (Slide 7, 8 & 9)
    AI Assistant / Study Chatbot + Real-Time Resume Analysis & Interview Preparation.
    """
    profile = get_current_profile()
    conn = database.get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM chat_history ORDER BY id ASC LIMIT 50")
    messages = [dict(r) for r in cursor.fetchall()]
    conn.close()

    return render_template('assistant.html', profile=profile, messages=messages)

@app.route('/profile')
@login_required
def profile_page():
    """
    Module 1: Student Profile & Input Form (Slide 5: Step 1)
    Also includes Future Scope ATS Resume Scanner (Slide 9).
    """
    profile = get_current_profile()
    career_titles = [c["title"] for c in ai_engine.CAREER_PROFILES]
    
    sec_info = ai_engine.calculate_job_security_index(
        profile.get("skills", []),
        experience_level=profile.get("experience_level", "Intermediate"),
        marks=profile.get("marks_percentage", 85.0)
    )

    return render_template(
        'profile.html',
        profile=profile,
        all_careers=career_titles,
        job_security=sec_info,
        career_profiles=ai_engine.CAREER_PROFILES
    )

@app.route('/resources')
@login_required
def resources_page():
    """
    Free Curated Resource Vault (Beginner, Intermediate, Pro tiers).
    """
    profile = get_current_profile()
    conn = database.get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM resource_library ORDER BY id ASC")
    resources = [dict(r) for r in cursor.fetchall()]
    conn.close()

    return render_template(
        'resources.html',
        profile=profile,
        resources=resources,
        youtube_playlists=ai_engine.FAMOUS_YOUTUBE_PLAYLISTS
    )

@app.route('/report')
@login_required
def report_page():
    """Clean, printable Academic & Career Diagnostic Report."""
    profile = get_current_profile()
    conn = database.get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM subjects ORDER BY progress_pct DESC")
    subjects = [dict(r) for r in cursor.fetchall()]
    cursor.execute("SELECT * FROM weekly_roadmap ORDER BY week_number ASC")
    weeks = [dict(r) for r in cursor.fetchall()]
    for w in weeks:
        try:
            w['milestones'] = json.loads(w['milestones_json'] or '[]')
        except:
            w['milestones'] = []
    conn.close()

    return render_template('report.html', profile=profile, subjects=subjects, weeks=weeks)

@app.route('/viva-guide')
@login_required
def viva_guide_page():
    """Interactive College Project Defense & Role-Wise Technical Interview Q&A Guide."""
    from career_data import ROLE_INTERVIEW_QUESTIONS, HR_BEHAVIORAL_QUESTIONS
    profile = get_current_profile()
    role_obj = ai_engine.get_role_package_by_title(profile.get("target_career", ""))
    default_role_id = role_obj.get("id", "ai_ml_engineer")
    return render_template(
        'viva_guide.html',
        profile=profile,
        career_profiles=ai_engine.CAREER_PROFILES,
        role_interviews=ROLE_INTERVIEW_QUESTIONS,
        hr_questions=HR_BEHAVIORAL_QUESTIONS,
        default_role_id=default_role_id
    )

@app.route('/download-viva-pdf')
@login_required
def download_viva_pdf():
    """Serves the generated PROJECT_VIVA_AND_INTERVIEW_GUIDE.pdf file if present, else opens printable Viva Guide."""
    pdf_path = os.path.join(os.path.dirname(__file__), 'PROJECT_VIVA_AND_INTERVIEW_GUIDE.pdf')
    if not os.path.exists(pdf_path):
        try:
            import generate_viva_interview_pdf
            generate_viva_interview_pdf.generate_full_guide(pdf_path)
        except Exception:
            return redirect(url_for('viva_guide_page'))
    return send_file(pdf_path, as_attachment=True, download_name="PROJECT_VIVA_AND_INTERVIEW_GUIDE.pdf")

@app.route('/presentation')
@login_required
def presentation_page():
    """Redirects cleanly to dashboard."""
    return redirect(url_for('dashboard'))

# ==================== API ENDPOINTS ====================

@app.route('/api/job-assessment/run', methods=['POST'])
@login_required
def api_run_job_assessment():
    """
    Runs full All-Job Assessment across all 10 tech roles, computes personalized
    starting package estimates, updates student profile & roadmap, and returns results.
    """
    data = request.get_json() or {}
    profile = get_current_profile()
    user_id = session.get("user_id", 1)

    skills = data.get("skills", profile.get("skills", []))
    if isinstance(skills, str):
        skills = [s.strip() for s in skills.split(",") if s.strip()]
    interests = data.get("interests", profile.get("interests", []))
    if isinstance(interests, str):
        interests = [i.strip() for i in interests.split(",") if i.strip()]

    try:
        marks = float(data.get("marks_percentage", profile.get("marks_percentage", 85.0)))
    except (ValueError, TypeError):
        marks = 85.0
    try:
        gpa = float(data.get("gpa", profile.get("gpa", 8.5)))
    except (ValueError, TypeError):
        gpa = 8.5
    try:
        coding_comfort = int(data.get("coding_comfort", 8))
    except (ValueError, TypeError):
        coding_comfort = 8
    try:
        math_comfort = int(data.get("math_comfort", 8))
    except (ValueError, TypeError):
        math_comfort = 8
    try:
        project_count = int(data.get("project_count", 3))
    except (ValueError, TypeError):
        project_count = 3

    exp_level = data.get("experience_level", profile.get("experience_level", "Intermediate"))
    if exp_level not in ("Beginner", "Intermediate", "Pro"):
        exp_level = "Intermediate"

    results = ai_engine.analyze_all_jobs_with_packages({
        "skills": skills,
        "interests": interests,
        "marks_percentage": marks,
        "experience_level": exp_level,
        "coding_comfort": coding_comfort,
        "math_comfort": math_comfort,
        "project_count": project_count
    }, mock_avg=profile.get("mock_avg"))

    sec_info = ai_engine.calculate_job_security_index(
        skills,
        experience_level=exp_level,
        project_count=project_count,
        marks=marks
    )

    conn = database.get_db()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO career_assessments (timestamp, skills_data, interests_data, top_matches, analysis_summary)
        VALUES (?, ?, ?, ?, ?)
    """, (
        datetime.now().strftime("%Y-%m-%d %H:%M"),
        json.dumps(skills),
        json.dumps(interests),
        json.dumps(results),
        f"Job Assessment: Top role {results[0]['profile']['title']} ({results[0]['match_percentage']}%)"
    ))

    if results:
        top_match = results[0]
        cursor.execute("""
            UPDATE student_profile
            SET career_match_pct = ?, skill_gaps_count = ?, target_career = ?,
                job_security_score = ?, marks_percentage = ?, gpa = ?,
                skills_json = ?, interests_json = ?, experience_level = ?
            WHERE id = ?
        """, (
            top_match["match_percentage"],
            top_match["skill_gaps_count"],
            top_match["profile"]["title"],
            sec_info["job_security_score"],
            marks,
            gpa,
            json.dumps(skills),
            json.dumps(interests),
            exp_level,
            profile["id"]
        ))
        cursor.execute("UPDATE users SET onboarding_completed = 1 WHERE id = ?", (user_id,))

    conn.commit()
    conn.close()

    if results:
        database.update_weekly_roadmap_for_career(results[0]["profile"]["title"])

    return jsonify({
        "success": True,
        "results": results,
        "job_security": sec_info
    })


@app.route('/api/mock-test/start', methods=['POST'])
@login_required
def api_mock_test_start():
    """Generates a timed mock test question set for the selected role & difficulty."""
    data = request.get_json() or {}
    role_id = data.get("role_id", "all")
    difficulty = data.get("difficulty", "Mixed")
    try:
        count = int(data.get("count", 10))
    except (ValueError, TypeError):
        count = 10

    questions = ai_engine.get_mock_test_questions(role_id=role_id, difficulty=difficulty, count=count)
    role_title = "All-Role Placement Readiness & Core CS"
    if role_id != "all":
        role_obj = ai_engine.CAREER_MAP.get(role_id)
        if role_obj:
            role_title = role_obj["title"]

    return jsonify({
        "success": True,
        "role_id": role_id,
        "role_title": role_title,
        "difficulty": difficulty,
        "questions": questions
    })


@app.route('/api/mock-test/submit', methods=['POST'])
@login_required
def api_mock_test_submit():
    """Grades a completed mock test, persists results in SQLite, and returns full explanations."""
    data = request.get_json() or {}
    role_id = data.get("role_id", "all")
    role_title = data.get("role_title", "All-Role Placement Readiness & Core CS")
    difficulty = data.get("difficulty", "Mixed")
    question_ids = data.get("question_ids", [])
    answers = data.get("answers", {})
    try:
        time_taken = int(data.get("time_taken_seconds", 0))
    except (ValueError, TypeError):
        time_taken = 0

    evaluation = ai_engine.evaluate_mock_test(question_ids, answers)
    user_id = session.get("user_id", 1)
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")

    conn = database.get_db()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO mock_test_attempts (
            user_id, role_id, role_title, difficulty, total_questions, correct_count,
            score_pct, grade, time_taken_seconds, weak_topics_json, details_json, created_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        user_id,
        role_id,
        role_title,
        difficulty,
        evaluation["total_questions"],
        evaluation["correct_count"],
        evaluation["score_pct"],
        evaluation["grade"],
        time_taken,
        json.dumps(evaluation["weak_topics"]),
        json.dumps(evaluation["details"]),
        now_str
    ))
    attempt_id = cursor.lastrowid
    conn.commit()
    conn.close()

    evaluation["attempt_id"] = attempt_id
    evaluation["created_at"] = now_str
    return jsonify({"success": True, "evaluation": evaluation})


@app.route('/api/mock-test/attempt/<int:attempt_id>')
@login_required
def api_mock_test_attempt_detail(attempt_id):
    """Retrieves stored details of a past mock test attempt."""
    user_id = session.get("user_id", 1)
    conn = database.get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM mock_test_attempts WHERE id = ? AND user_id = ?", (attempt_id, user_id))
    row = cursor.fetchone()
    conn.close()
    if not row:
        return jsonify({"success": False, "error": "Attempt not found"}), 404
    d = dict(row)
    try:
        d["weak_topics"] = json.loads(d.get("weak_topics_json") or "[]")
        d["details"] = json.loads(d.get("details_json") or "[]")
    except Exception:
        d["weak_topics"] = []
        d["details"] = []
    return jsonify({"success": True, "attempt": d})


@app.route('/api/placements', methods=['POST'])
@login_required
def api_add_placement():
    """Adds a company application to the student's placement pipeline."""
    data = request.get_json() or {}
    company = (data.get("company_name") or "").strip()
    role = (data.get("role_title") or "").strip()
    package_lpa = (data.get("package_lpa") or "12.0 LPA").strip()
    stage = (data.get("stage") or "Applied").strip()
    deadline = (data.get("deadline") or datetime.now().strftime("%Y-%m-%d")).strip()
    notes = (data.get("notes") or "").strip()

    if not company or not role:
        return jsonify({"success": False, "error": "Company and role are required"}), 400

    user_id = session.get("user_id", 1)
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")

    conn = database.get_db()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO placement_applications (user_id, company_name, role_title, package_lpa, stage, deadline, notes, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (user_id, company, role, package_lpa, stage, deadline, notes, now_str))
    new_id = cursor.lastrowid
    conn.commit()
    conn.close()

    return jsonify({"success": True, "id": new_id})


@app.route('/api/placements/<int:app_id>/stage', methods=['POST'])
@login_required
def api_update_placement_stage(app_id):
    """Updates interview/offer stage for a tracked company application."""
    data = request.get_json() or {}
    stage = (data.get("stage") or "").strip()
    if not stage:
        return jsonify({"success": False, "error": "Stage required"}), 400

    user_id = session.get("user_id", 1)
    conn = database.get_db()
    cursor = conn.cursor()
    cursor.execute("UPDATE placement_applications SET stage = ? WHERE id = ? AND user_id = ?", (stage, app_id, user_id))
    conn.commit()
    conn.close()
    return jsonify({"success": True, "stage": stage})


@app.route('/api/placements/<int:app_id>/delete', methods=['POST'])
@login_required
def api_delete_placement(app_id):
    """Deletes a company application from placement tracker."""
    user_id = session.get("user_id", 1)
    conn = database.get_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM placement_applications WHERE id = ? AND user_id = ?", (app_id, user_id))
    conn.commit()
    conn.close()
    return jsonify({"success": True})


@app.route('/api/career/assess', methods=['POST'])
@login_required
def api_career_assess():
    """Processes profile data through ML scoring engine across all 10 tracks."""
    data = request.get_json() or {}
    profile = get_current_profile()
    results = ai_engine.analyze_all_jobs_with_packages(data, mock_avg=profile.get("mock_avg"))

    conn = database.get_db()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO career_assessments (timestamp, skills_data, interests_data, top_matches, analysis_summary)
        VALUES (?, ?, ?, ?, ?)
    """, (
        datetime.now().strftime("%Y-%m-%d %H:%M"),
        json.dumps(data.get("skills", [])),
        json.dumps(data.get("interests", [])),
        json.dumps(results),
        f"Top match: {results[0]['profile']['title']} ({results[0]['match_percentage']}% with {results[0]['skill_gaps_count']} skill gaps)."
    ))

    if results:
        top_match = results[0]
        cursor.execute("""
            UPDATE student_profile 
            SET career_match_pct = ?, skill_gaps_count = ?, target_career = ?
            WHERE id = ?
        """, (top_match["match_percentage"], top_match["skill_gaps_count"], top_match["profile"]["title"], profile["id"]))

    conn.commit()
    conn.close()

    if results:
        database.update_weekly_roadmap_for_career(results[0]["profile"]["title"])

    return jsonify({"success": True, "results": results})

@app.route('/api/career/select', methods=['POST'])
@login_required
def api_select_career():
    """Allows student to select any career from the 10 tracks as their active target career."""
    data = request.get_json() or {}
    career_title = data.get('career_title', '').strip()
    if not career_title:
        return jsonify({"success": False, "error": "Career title required"}), 400

    profile = get_current_profile()
    results = ai_engine.analyze_career_match({
        "skills": profile.get("skills", []),
        "interests": [career_title],
        "marks_percentage": profile.get("marks_percentage", 85.0),
        "experience_level": profile.get("experience_level", "Intermediate")
    })

    match_pct = 92
    gaps_count = 3
    for r in results:
        if r["profile"]["title"].lower() == career_title.lower() or career_title.lower() in r["profile"]["title"].lower():
            match_pct = r["match_percentage"]
            gaps_count = r["skill_gaps_count"]
            break

    conn = database.get_db()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE student_profile SET target_career = ?, career_match_pct = ?, skill_gaps_count = ?
        WHERE id = ?
    """, (career_title, match_pct, gaps_count, profile["id"]))
    conn.commit()
    conn.close()

    # Rebuild roadmap
    database.update_weekly_roadmap_for_career(career_title)

    return jsonify({
        "success": True,
        "target_career": career_title,
        "career_match_pct": match_pct,
        "skill_gaps_count": gaps_count
    })

@app.route('/api/curriculum/<career_id>')
@login_required
def api_get_career_curriculum(career_id):
    """
    Returns the complete 8-week syllabus from Basic to Advanced,
    along with verified YouTube playlists for any selected career track.
    """
    rm = ai_engine.get_roadmap_for_career(career_id)
    cid = rm["career_id"]
    ctitle = rm["career_title"]
    milestones = rm["milestones"]

    curriculum = []
    for i, m in enumerate(milestones, start=1):
        title = m.get("title", f"Week {i}")
        syllabus = ai_engine.get_detailed_curriculum_for_week(title, cid)
        youtube = ai_engine.get_youtube_curated_for_week(title, cid)
        curriculum.append({
            "week_number": m.get("week", i),
            "week_title": title,
            "phase_name": m.get("phase", "Core Engineering"),
            "description": m.get("desc", ""),
            "syllabus": syllabus,
            "youtube": youtube
        })

    return jsonify({
        "success": True,
        "career_id": cid,
        "career_title": ctitle,
        "weeks": curriculum
    })

@app.route('/api/job_security/assess', methods=['POST'])
@login_required
def api_assess_job_security():
    """Evaluates student's technical skill resilience against AI automation."""
    data = request.get_json() or {}
    profile = get_current_profile()
    skills = data.get('skills', [])
    exp_level = data.get('experience_level', 'Intermediate')
    projects = int(data.get('project_count', 3))
    marks = float(data.get('marks_percentage', 85.0))

    sec_info = ai_engine.calculate_job_security_index(skills, experience_level=exp_level, project_count=projects, marks=marks)

    conn = database.get_db()
    cursor = conn.cursor()
    cursor.execute("UPDATE student_profile SET job_security_score = ? WHERE id = ?", (sec_info["job_security_score"], profile["id"]))
    conn.commit()
    conn.close()

    return jsonify({"success": True, "assessment": sec_info})

@app.route('/api/roadmap/<int:week_id>/toggle', methods=['POST'])
@login_required
def api_toggle_roadmap_week(week_id):
    """Toggles completion of a week in the study roadmap."""
    profile = get_current_profile()
    conn = database.get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT completed FROM weekly_roadmap WHERE id = ?", (week_id,))
    row = cursor.fetchone()
    if not row:
        conn.close()
        return jsonify({"success": False, "error": "Week not found"}), 404

    new_status = 0 if row['completed'] == 1 else 1
    cursor.execute("UPDATE weekly_roadmap SET completed = ? WHERE id = ?", (new_status, week_id))

    if new_status == 1:
        cursor.execute("UPDATE student_profile SET skill_gaps_count = MAX(skill_gaps_count - 1, 0) WHERE id = ?", (profile["id"],))

    conn.commit()
    conn.close()

    return jsonify({"success": True, "completed": new_status})

@app.route('/api/tasks', methods=['POST'])
@login_required
def api_add_task():
    """Adds a study task."""
    data = request.get_json() or {}
    title = data.get('title', '').strip()
    if not title:
        return jsonify({"success": False, "error": "Title required"}), 400

    subject = data.get('subject', 'General')
    priority = data.get('priority', 'Medium')
    due_date = data.get('due_date', datetime.now().strftime("%Y-%m-%d"))
    est_mins = int(data.get('estimated_minutes', 60))

    conn = database.get_db()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO tasks (title, subject, priority, due_date, estimated_minutes, completed, created_at)
        VALUES (?, ?, ?, ?, ?, 0, ?)
    """, (title, subject, priority, due_date, est_mins, datetime.now().strftime("%Y-%m-%d %H:%M")))
    new_id = cursor.lastrowid
    conn.commit()
    conn.close()

    return jsonify({"success": True, "task_id": new_id})

@app.route('/api/tasks/<int:task_id>/toggle', methods=['POST'])
@login_required
def api_toggle_task(task_id):
    """Toggles task completed status."""
    conn = database.get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT completed FROM tasks WHERE id = ?", (task_id,))
    row = cursor.fetchone()
    if not row:
        conn.close()
        return jsonify({"success": False, "error": "Task not found"}), 404

    new_status = 0 if row['completed'] == 1 else 1
    completed_at = datetime.now().strftime("%Y-%m-%d %H:%M") if new_status == 1 else None

    cursor.execute("UPDATE tasks SET completed = ?, completed_at = ? WHERE id = ?", (new_status, completed_at, task_id))
    conn.commit()
    conn.close()

    return jsonify({"success": True, "completed": new_status})

@app.route('/api/tasks/<int:task_id>/delete', methods=['POST'])
@login_required
def api_delete_task(task_id):
    """Deletes task."""
    conn = database.get_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()
    return jsonify({"success": True})

@app.route('/api/study/log', methods=['POST'])
@login_required
def api_log_study():
    """Logs study session."""
    data = request.get_json() or {}
    duration = int(data.get('duration_minutes', 25))
    subject = data.get('subject', 'General Study')
    notes = data.get('notes', 'Focus block completed')
    today_str = datetime.now().strftime("%Y-%m-%d")

    conn = database.get_db()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO study_logs (subject, duration_minutes, session_type, notes, log_date)
        VALUES (?, ?, 'Pomodoro', ?, ?)
    """, (subject, duration, notes, today_str))

    cursor.execute("SELECT study_streak FROM student_profile WHERE id = 1")
    row = cursor.fetchone()
    if row:
        streak = row['study_streak']
        cursor.execute("SELECT COUNT(*) FROM study_logs WHERE log_date = ?", (today_str,))
        if cursor.fetchone()[0] == 1:
            streak += 1
            cursor.execute("UPDATE student_profile SET study_streak = ? WHERE id = 1", (streak,))

    conn.commit()
    conn.close()

    return jsonify({"success": True, "logged_minutes": duration})

@app.route('/api/subjects/<int:subj_id>/progress', methods=['POST'])
@login_required
def api_update_subject_progress(subj_id):
    """Updates syllabus progress %."""
    data = request.get_json() or {}
    progress = int(data.get('progress_pct', 0))
    progress = max(0, min(100, progress))

    conn = database.get_db()
    cursor = conn.cursor()
    cursor.execute("UPDATE subjects SET progress_pct = ? WHERE id = ?", (progress, subj_id))
    conn.commit()
    conn.close()

    return jsonify({"success": True, "progress_pct": progress})

@app.route('/api/chat', methods=['POST'])
@login_required
def api_chat():
    """AI Study & Career Assistant chat endpoint."""
    data = request.get_json() or {}
    user_msg = data.get('message', '').strip()
    mode = data.get('mode', 'general')

    if not user_msg:
        return jsonify({"success": False, "error": "Message is empty"}), 400

    conn = database.get_db()
    cursor = conn.cursor()
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")

    cursor.execute("""
        INSERT INTO chat_history (sender, message, mode, timestamp)
        VALUES (?, ?, ?, ?)
    """, ("user", user_msg, mode, now_str))

    prof = get_current_profile()
    user_id = session.get("user_id", 1)

    # Gather full live system context across all modules for Aura AI
    cursor.execute("SELECT week_number, week_title, completed FROM weekly_roadmap ORDER BY week_number ASC")
    roadmap_rows = [dict(r) for r in cursor.fetchall()]

    cursor.execute("SELECT title, subject, priority, due_date FROM tasks WHERE completed = 0 ORDER BY due_date ASC LIMIT 6")
    pending_tasks = [dict(r) for r in cursor.fetchall()]

    cursor.execute("SELECT name, progress_pct FROM subjects ORDER BY progress_pct ASC LIMIT 5")
    subjects = [dict(r) for r in cursor.fetchall()]

    cursor.execute("SELECT company_name, role_title, package_lpa, stage FROM placement_applications WHERE user_id = ? ORDER BY id DESC LIMIT 6", (user_id,))
    placements = [dict(r) for r in cursor.fetchall()]

    cursor.execute("SELECT role_title, score_pct, grade, weak_topics_json FROM mock_test_attempts WHERE user_id = ? ORDER BY id DESC LIMIT 3", (user_id,))
    recent_mocks = []
    for m in cursor.fetchall():
        md = dict(m)
        try:
            md["weak_topics"] = json.loads(md.get("weak_topics_json") or "[]")
        except Exception:
            md["weak_topics"] = []
        recent_mocks.append(md)

    system_context = {
        "profile": prof,
        "roadmap": roadmap_rows,
        "pending_tasks": pending_tasks,
        "subjects": subjects,
        "placements": placements,
        "recent_mocks": recent_mocks
    }

    level = data.get('level') or prof.get('experience_level', 'Intermediate')
    ai_reply = ai_engine.generate_ai_chat_response(user_msg, mode=mode, level=level, system_context=system_context)

    cursor.execute("""
        INSERT INTO chat_history (sender, message, mode, timestamp)
        VALUES (?, ?, ?, ?)
    """, ("assistant", ai_reply, mode, now_str))

    conn.commit()
    conn.close()

    return jsonify({"success": True, "reply": ai_reply, "timestamp": now_str})

@app.route('/api/chat/clear', methods=['POST'])
@login_required
def api_clear_chat():
    """Resets chat history."""
    conn = database.get_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM chat_history")
    cursor.execute("""
        INSERT INTO chat_history (sender, message, mode, timestamp)
        VALUES (?, ?, ?, ?)
    """, (
        "assistant",
        "Hello! I am Aura, your AI Study & Career Assistant. How can I help you with your weekly roadmap, job security analysis, or exam preparation today?",
        "general",
        datetime.now().strftime("%Y-%m-%d %H:%M")
    ))
    conn.commit()
    conn.close()
    return jsonify({"success": True})

@app.route('/api/resume/analyze', methods=['POST'])
@login_required
def api_analyze_resume():
    """Evaluates student resume text."""
    data = request.get_json() or {}
    resume_text = data.get('resume_text', '')
    profile = get_current_profile()
    target_role = data.get('target_role') or profile.get('target_career', 'AI, Machine Learning & LLM Engineer')

    analysis = ai_engine.analyze_resume_text(resume_text, target_role)
    return jsonify({"success": True, "analysis": analysis})

@app.route('/api/profile', methods=['POST'])
@login_required
def api_update_profile():
    """
    Updates student profile safely and dynamically, re-runs ML matching,
    re-calculates Job Security & AI Resilience score, updates the weekly roadmap,
    and updates skill level charts so the whole site changes in real-time.
    """
    data = request.get_json() or {}
    full_name = data.get('full_name', '').strip()
    email = data.get('email', '').strip()
    university = data.get('university', '').strip()
    major = data.get('major', '').strip()
    current_semester = data.get('current_semester', '').strip()

    try:
        gpa = float(data.get('gpa', 8.8))
    except (ValueError, TypeError):
        gpa = 8.8
    try:
        marks = float(data.get('marks_percentage', 85.0))
    except (ValueError, TypeError):
        marks = 85.0
    try:
        weekly_goal = int(data.get('weekly_goal_hours', 25))
    except (ValueError, TypeError):
        weekly_goal = 25

    target_career = data.get('target_career', '').strip()
    bio = data.get('bio', '').strip()
    exp_level = data.get('experience_level', 'Intermediate').strip()

    raw_skills = data.get('skills', [])
    if isinstance(raw_skills, str):
        skills = [s.strip() for s in raw_skills.split(',') if s.strip()]
    else:
        skills = [s.strip() for s in raw_skills if s.strip()]

    # 1. Run ML Career Matching across all 10 domains
    assess_results = ai_engine.analyze_career_match({
        "skills": skills,
        "interests": [target_career] if target_career else ["Artificial Intelligence", "Software Engineering"],
        "marks_percentage": marks,
        "experience_level": exp_level,
        "coding_comfort": 8 if exp_level != "Beginner" else 5,
        "math_comfort": 8 if exp_level != "Beginner" else 5
    })

    target_match = None
    if target_career:
        for r in assess_results:
            if r["profile"]["title"].lower() == target_career.lower() or target_career.lower() in r["profile"]["title"].lower():
                target_match = r
                break
    if not target_match and assess_results:
        target_match = assess_results[0]
        target_career = target_match["profile"]["title"]

    career_match_pct = target_match["match_percentage"] if target_match else 92
    skill_gaps_count = target_match["skill_gaps_count"] if target_match else 4

    # 2. Dynamic Skill Levels for Dashboard Chart
    skills_lower = [s.lower() for s in skills]
    skill_levels = {}

    prog_score = 70 + (12 if any(s in skills_lower for s in ['python', 'c++', 'java', 'javascript', 'rust']) else 0)
    if marks >= 85: prog_score += 6
    skill_levels["Core Programming"] = min(prog_score, 98)

    dsa_score = 65 + (18 if any(s in skills_lower for s in ['data structures', 'algorithms', 'c++', 'leetcode']) else 0)
    skill_levels["Data Structures"] = min(dsa_score, 96)

    sys_score = 55 + (22 if any(s in skills_lower for s in ['docker', 'kubernetes', 'aws', 'cloud', 'system design', 'linux']) else 5)
    skill_levels["Cloud & Systems"] = min(sys_score, 95)

    if any(k in target_career.lower() for k in ["ai", "machine learning", "llm", "data science"]):
        ai_score = 60 + (25 if any(s in skills_lower for s in ['machine learning', 'pytorch', 'tensorflow', 'scikit-learn', 'deep learning']) else 5)
        skill_levels["Machine Learning"] = min(ai_score, 96)
    elif "security" in target_career.lower():
        sec_score = 60 + (25 if any(s in skills_lower for s in ['cybersecurity', 'security', 'ethical hacking', 'network']) else 5)
        skill_levels["Security & Defense"] = min(sec_score, 96)
    elif "system" in target_career.lower() or "embedded" in target_career.lower():
        emb_score = 60 + (25 if any(s in skills_lower for s in ['c', 'c++', 'rust', 'linux kernel', 'embedded']) else 5)
        skill_levels["Low-Level Systems"] = min(emb_score, 96)
    else:
        web_score = 60 + (25 if any(s in skills_lower for s in ['react', 'node.js', 'sql', 'typescript', 'rest apis']) else 5)
        skill_levels["Full Stack Architecture"] = min(web_score, 96)

    db_score = 68 + (18 if any(s in skills_lower for s in ['sql', 'database', 'postgresql', 'mongodb', 'snowflake']) else 0)
    skill_levels["SQL & Data Stores"] = min(db_score, 95)

    # 3. Job Security Score
    sec_info = ai_engine.calculate_job_security_index(skills, experience_level=exp_level, marks=marks)
    job_security_score = sec_info["job_security_score"]

    conn = database.get_db()
    cursor = conn.cursor()

    cursor.execute("PRAGMA table_info(student_profile)")
    existing_cols = {row['name'] for row in cursor.fetchall()}

    updates = []
    params = []

    fields_map = [
        ("full_name", full_name),
        ("university", university),
        ("major", major),
        ("current_semester", current_semester),
        ("gpa", gpa),
        ("marks_percentage", marks),
        ("target_career", target_career),
        ("career_match_pct", career_match_pct),
        ("skill_gaps_count", skill_gaps_count),
        ("job_security_score", job_security_score),
        ("bio", bio),
        ("skills_json", json.dumps(skills)),
        ("skill_levels_json", json.dumps(skill_levels)),
        ("weekly_goal_hours", weekly_goal)
    ]
    if email:
        fields_map.append(("email", email))
    if exp_level in ['Beginner', 'Intermediate', 'Pro']:
        fields_map.append(("experience_level", exp_level))

    for col, val in fields_map:
        if col in existing_cols:
            updates.append(f"{col} = ?")
            params.append(val)

    if updates:
        curr_prof = get_current_profile()
        params.append(curr_prof["id"])
        sql = f"UPDATE student_profile SET {', '.join(updates)} WHERE id = ?"
        cursor.execute(sql, params)

    # Save to career assessments table
    cursor.execute("""
        INSERT INTO career_assessments (timestamp, skills_data, interests_data, top_matches, analysis_summary)
        VALUES (?, ?, ?, ?, ?)
    """, (
        datetime.now().strftime("%Y-%m-%d %H:%M"),
        json.dumps(skills),
        json.dumps([target_career]),
        json.dumps(assess_results),
        f"Profile update triggered: {target_career} with {career_match_pct}% match and {skill_gaps_count} skill gaps."
    ))

    conn.commit()
    conn.close()

    # Rebuild roadmap to match target career
    database.update_weekly_roadmap_for_career(target_career)

    return jsonify({
        "success": True,
        "target_career": target_career,
        "career_match_pct": career_match_pct,
        "skill_gaps_count": skill_gaps_count,
        "job_security_score": job_security_score,
        "skill_levels": skill_levels,
        "top_matches": assess_results[:3]
    })

@app.route('/api/profile/switch_preset', methods=['POST'])
@login_required
def api_switch_preset():
    """Switches active student profile to Beginner, Intermediate, or Pro preset."""
    data = request.get_json() or {}
    preset_key = data.get('preset_key', 'intermediate').lower()
    curr_prof = get_current_profile()

    conn = database.get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM student_presets WHERE preset_key = ?", (preset_key,))
    row = cursor.fetchone()
    if not row:
        conn.close()
        return jsonify({"success": False, "error": "Preset not found"}), 404

    preset = dict(row)
    cursor.execute("""
        UPDATE student_profile SET
            full_name = ?, experience_level = ?, university = ?, major = ?, current_semester = ?,
            gpa = ?, marks_percentage = ?, target_career = ?, career_match_pct = ?, skill_gaps_count = ?,
            bio = ?, skills_json = ?, skill_levels_json = ?, weekly_goal_hours = ?
        WHERE id = ?
    """, (
        preset["full_name"], preset["experience_level"], preset["university"], preset["major"], preset["current_semester"],
        preset["gpa"], preset["marks_percentage"], preset["target_career"], preset["career_match_pct"], preset["skill_gaps_count"],
        preset["bio"], preset["skills_json"], preset["skill_levels_json"], preset["weekly_goal_hours"],
        curr_prof["id"]
    ))
    conn.commit()
    conn.close()

    # Rebuild roadmap for new preset's target career
    database.update_weekly_roadmap_for_career(preset["target_career"])

    return jsonify({
        "success": True,
        "preset": preset_key,
        "level": preset["experience_level"],
        "name": preset["full_name"],
        "target_career": preset["target_career"],
        "career_match_pct": preset["career_match_pct"],
        "skill_gaps_count": preset["skill_gaps_count"]
    })

@app.route('/api/diagnostic', methods=['POST'])
@login_required
def api_run_diagnostic():
    """Evaluates 4 quick onboarding questions and determines student level."""
    data = request.get_json() or {}
    curr_prof = get_current_profile()
    coding_exp = data.get('coding_exp', 'beginner').lower()
    project_count = int(data.get('project_count', 0))
    dsa_comfort = int(data.get('dsa_comfort', 3))

    if coding_exp == 'none' or (project_count == 0 and dsa_comfort <= 4):
        calculated_level = 'Beginner'
        preset_key = 'beginner'
    elif coding_exp == 'expert' or (project_count >= 4 and dsa_comfort >= 8):
        calculated_level = 'Pro'
        preset_key = 'pro'
    else:
        calculated_level = 'Intermediate'
        preset_key = 'intermediate'

    conn = database.get_db()
    cursor = conn.cursor()
    cursor.execute("UPDATE student_profile SET experience_level = ? WHERE id = ?", (calculated_level, curr_prof["id"]))
    conn.commit()
    conn.close()

    return jsonify({"success": True, "level": calculated_level, "preset_key": preset_key})

if __name__ == '__main__':
    import webbrowser
    import threading

    def open_browser():
        try:
            webbrowser.open("http://127.0.0.1:5000")
        except Exception:
            pass

    threading.Timer(1.2, open_browser).start()

    import socket
    local_ip = "127.0.0.1"
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        local_ip = s.getsockname()[0]
        s.close()
    except Exception:
        pass

    print("=" * 72)
    print("        AI-POWERED STUDENT CAREER STUDY SYSTEM")
    print("   Personalized Career Guidance & Study Planning Using AI & ML")
    print("=" * 72)
    print("  [*] SERVER ACTIVE AND RUNNING!")
    print(f"  [1] On YOUR Laptop (Chrome):         http://127.0.0.1:5000")
    print(f"  [2] On DUSARE KE LAPTOP / PHONE:     http://{local_ip}:5000")
    print("=" * 72)
    print("  [*] DUSARE LAPTOP ME KHOLNE KE LIYE:")
    print(f"      1. Dono laptop ko same Wi-Fi ya Phone Hotspot se connect karein.")
    print(f"      2. Dusare laptop ke Chrome me type karein: http://{local_ip}:5000")
    print("  [*] KEEP THIS TERMINAL OPEN while presenting!")
    print("  [*] Press Ctrl+C in this terminal to stop the server.")
    print("=" * 72)
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=False, host='0.0.0.0', port=port)
