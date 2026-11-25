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

from flask import Flask, render_template, request, jsonify, redirect, url_for, send_file
import json
import os
from datetime import datetime, timedelta
import database
import ai_engine

app = Flask(__name__)
app.secret_key = "ai_student_career_study_system_secure_key"

# Ensure database is initialized
database.init_db()

def get_current_profile():
    conn = database.get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM student_profile LIMIT 1")
    row = cursor.fetchone()
    conn.close()
    if row:
        p = dict(row)
        try:
            p['skills'] = json.loads(p.get('skills_json') or '[]')
        except:
            p['skills'] = []
        try:
            p['skill_levels'] = json.loads(p.get('skill_levels_json') or '{}')
        except:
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
        except:
            p['interests'] = ["Artificial Intelligence", "Machine Learning"]
        if not p.get('marks_percentage'):
            p['marks_percentage'] = 85.0
        if not p.get('career_match_pct'):
            p['career_match_pct'] = 92
        if not p.get('skill_gaps_count'):
            p['skill_gaps_count'] = 4
        if not p.get('job_security_score'):
            p['job_security_score'] = 96
        if not p.get('experience_level'):
            p['experience_level'] = "Intermediate"
        return p
    return {
        "full_name": "Arman Pandey",
        "email": "arman.pandey@university.edu",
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

# ==================== PRESENTATION ALIGNED PAGES ====================

@app.route('/')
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

@app.route('/careers')
def careers_page():
    """
    Screen 2: Careers (Slide 3 & 7)
    ML-based Career Recommendations covering ALL 10 Tech Industry Domains,
    Future Job Security Index, Skill Gaps, Hero Projects, and Salaries.
    """
    profile = get_current_profile()
    conn = database.get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM career_assessments ORDER BY id DESC LIMIT 1")
    latest_assessment = cursor.fetchone()
    conn.close()

    assessment_data = None
    if latest_assessment:
        try:
            assessment_data = json.loads(latest_assessment["top_matches"])
        except:
            assessment_data = None

    if not assessment_data:
        assessment_data = ai_engine.analyze_career_match({
            "skills": profile.get("skills", ["Python", "SQL", "Data Structures"]),
            "interests": profile.get("interests", ["Artificial Intelligence", "Machine Learning"]),
            "marks_percentage": profile.get("marks_percentage", 85.0),
            "experience_level": profile.get("experience_level", "Intermediate"),
            "coding_comfort": 8,
            "math_comfort": 8
        })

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
def viva_guide_page():
    """Interactive College Project Defense & Technical Interview Q&A Guide."""
    profile = get_current_profile()
    return render_template('viva_guide.html', profile=profile)

@app.route('/download-viva-pdf')
def download_viva_pdf():
    """Serves the generated PROJECT_VIVA_AND_INTERVIEW_GUIDE.pdf file."""
    pdf_path = os.path.join(os.path.dirname(__file__), 'PROJECT_VIVA_AND_INTERVIEW_GUIDE.pdf')
    if not os.path.exists(pdf_path):
        import generate_viva_interview_pdf
        generate_viva_interview_pdf.generate_full_guide(pdf_path)
    return send_file(pdf_path, as_attachment=True, download_name="PROJECT_VIVA_AND_INTERVIEW_GUIDE.pdf")

@app.route('/presentation')
def presentation_page():
    """Redirects cleanly to dashboard."""
    return redirect(url_for('dashboard'))

# ==================== API ENDPOINTS ====================

@app.route('/api/career/assess', methods=['POST'])
def api_career_assess():
    """Processes profile data through ML scoring engine across all 10 tracks."""
    data = request.get_json() or {}
    results = ai_engine.analyze_career_match(data)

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
            WHERE id = 1
        """, (top_match["match_percentage"], top_match["skill_gaps_count"], top_match["profile"]["title"]))
        
        # Dynamically rebuild roadmap for this career
        database.update_weekly_roadmap_for_career(top_match["profile"]["title"])

    conn.commit()
    conn.close()

    return jsonify({"success": True, "results": results})

@app.route('/api/career/select', methods=['POST'])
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
        WHERE id = (SELECT id FROM student_profile LIMIT 1)
    """, (career_title, match_pct, gaps_count))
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
def api_assess_job_security():
    """Evaluates student's technical skill resilience against AI automation."""
    data = request.get_json() or {}
    skills = data.get('skills', [])
    exp_level = data.get('experience_level', 'Intermediate')
    projects = int(data.get('project_count', 3))
    marks = float(data.get('marks_percentage', 85.0))

    sec_info = ai_engine.calculate_job_security_index(skills, experience_level=exp_level, project_count=projects, marks=marks)

    conn = database.get_db()
    cursor = conn.cursor()
    cursor.execute("UPDATE student_profile SET job_security_score = ? WHERE id = (SELECT id FROM student_profile LIMIT 1)", (sec_info["job_security_score"],))
    conn.commit()
    conn.close()

    return jsonify({"success": True, "assessment": sec_info})

@app.route('/api/roadmap/<int:week_id>/toggle', methods=['POST'])
def api_toggle_roadmap_week(week_id):
    """Toggles completion of a week in the study roadmap."""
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
        cursor.execute("UPDATE student_profile SET skill_gaps_count = MAX(skill_gaps_count - 1, 0) WHERE id = 1")

    conn.commit()
    conn.close()

    return jsonify({"success": True, "completed": new_status})

@app.route('/api/tasks', methods=['POST'])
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
def api_delete_task(task_id):
    """Deletes task."""
    conn = database.get_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()
    return jsonify({"success": True})

@app.route('/api/study/log', methods=['POST'])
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
    level = data.get('level') or prof.get('experience_level', 'Intermediate')
    ai_reply = ai_engine.generate_ai_chat_response(user_msg, mode=mode, level=level)

    cursor.execute("""
        INSERT INTO chat_history (sender, message, mode, timestamp)
        VALUES (?, ?, ?, ?)
    """, ("assistant", ai_reply, mode, now_str))

    conn.commit()
    conn.close()

    return jsonify({"success": True, "reply": ai_reply, "timestamp": now_str})

@app.route('/api/chat/clear', methods=['POST'])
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
def api_analyze_resume():
    """Evaluates student resume text."""
    data = request.get_json() or {}
    resume_text = data.get('resume_text', '')
    profile = get_current_profile()
    target_role = data.get('target_role') or profile.get('target_career', 'AI, Machine Learning & LLM Engineer')

    analysis = ai_engine.analyze_resume_text(resume_text, target_role)
    return jsonify({"success": True, "analysis": analysis})

@app.route('/api/profile', methods=['POST'])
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
        sql = f"UPDATE student_profile SET {', '.join(updates)} WHERE id = (SELECT id FROM student_profile LIMIT 1)"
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
def api_switch_preset():
    """Switches active student profile to Beginner, Intermediate, or Pro preset."""
    data = request.get_json() or {}
    preset_key = data.get('preset_key', 'intermediate').lower()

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
        WHERE id = (SELECT id FROM student_profile LIMIT 1)
    """, (
        preset["full_name"], preset["experience_level"], preset["university"], preset["major"], preset["current_semester"],
        preset["gpa"], preset["marks_percentage"], preset["target_career"], preset["career_match_pct"], preset["skill_gaps_count"],
        preset["bio"], preset["skills_json"], preset["skill_levels_json"], preset["weekly_goal_hours"]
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
def api_run_diagnostic():
    """Evaluates 4 quick onboarding questions and determines student level."""
    data = request.get_json() or {}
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
    cursor.execute("UPDATE student_profile SET experience_level = ? WHERE id = 1", (calculated_level,))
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
    app.run(debug=False, host='0.0.0.0', port=5000)
