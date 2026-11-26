"""
Database module for AI-Powered Student Career Study System.
Matches the presentation architecture:
- SQLite Database Layer
- Profile (Skills, Interests, Marks, Academic Goals)
- ML Career Recommendations & Skill Gaps
- Week-Wise Personalized Study Roadmaps
- Progress & Study Logs
- AI Chat History
"""

import sqlite3
import json
import os
from datetime import datetime, timedelta
from werkzeug.security import generate_password_hash

DB_PATH = os.path.join(os.path.dirname(__file__), "edupulse.db")

def get_db():
    conn = sqlite3.connect(DB_PATH, timeout=30.0)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA busy_timeout = 30000")
    return conn

def init_db():
    """Initializes tables and seeds data conforming to the project presentation."""
    conn = get_db()

    # 1. Student Profile Table
    conn.execute("""
        CREATE TABLE IF NOT EXISTS student_profile (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            email TEXT,
            university TEXT,
            major TEXT,
            current_semester TEXT,
            gpa REAL DEFAULT 8.6,
            marks_percentage REAL DEFAULT 84.5,
            target_career TEXT DEFAULT 'AI, Machine Learning & LLM Engineer',
            career_match_pct INTEGER DEFAULT 92,
            skill_gaps_count INTEGER DEFAULT 4,
            job_security_score INTEGER DEFAULT 96,
            bio TEXT,
            skills_json TEXT,
            skill_levels_json TEXT,
            interests_json TEXT,
            career_goals TEXT,
            experience_level TEXT DEFAULT 'Intermediate',
            learning_style TEXT DEFAULT 'Visual & Hands-on',
            study_streak INTEGER DEFAULT 8,
            weekly_goal_hours INTEGER DEFAULT 25
        )
    """)
    conn.commit()

    # Auto-migrate any missing columns cleanly
    cur = conn.cursor()
    cur.execute("PRAGMA table_info(student_profile)")
    existing_cols = [row[1] for row in cur.fetchall()]
    cur.close()

    needed_cols = [
        ("marks_percentage", "REAL DEFAULT 85.0"),
        ("career_match_pct", "INTEGER DEFAULT 92"),
        ("skill_gaps_count", "INTEGER DEFAULT 4"),
        ("job_security_score", "INTEGER DEFAULT 96"),
        ("skill_levels_json", "TEXT DEFAULT '{}'"),
        ("interests_json", "TEXT DEFAULT '[]'"),
        ("career_goals", "TEXT DEFAULT ''"),
        ("experience_level", "TEXT DEFAULT 'Intermediate'"),
        ("learning_style", "TEXT DEFAULT 'Visual & Hands-on'"),
        ("user_id", "INTEGER DEFAULT 1"),
    ]
    for col_name, col_type in needed_cols:
        if col_name not in existing_cols:
            try:
                conn.execute(f"ALTER TABLE student_profile ADD COLUMN {col_name} {col_type}")
                conn.commit()
            except Exception:
                pass

    cursor = conn.cursor()

    # 2. Week-Wise Personalized Study Roadmap Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS weekly_roadmap (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            career_id TEXT NOT NULL,
            week_number INTEGER NOT NULL,
            week_title TEXT NOT NULL,
            phase_name TEXT NOT NULL,
            description TEXT,
            milestones_json TEXT,
            syllabus_json TEXT,
            youtube_json TEXT,
            estimated_hours INTEGER DEFAULT 15,
            completed INTEGER DEFAULT 0
        )
    """)

    # Auto-migrate any missing columns in weekly_roadmap
    cur = conn.cursor()
    cur.execute("PRAGMA table_info(weekly_roadmap)")
    roadmap_cols = [row[1] for row in cur.fetchall()]
    cur.close()

    for col_name, col_type in [
        ("syllabus_json", "TEXT DEFAULT '{}'"),
        ("youtube_json", "TEXT DEFAULT '[]'")
    ]:
        if col_name not in roadmap_cols:
            try:
                conn.execute(f"ALTER TABLE weekly_roadmap ADD COLUMN {col_name} {col_type}")
                conn.commit()
            except Exception:
                pass

    # 3. Subjects & Syllabus Table (Progress Tracking)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS subjects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            code TEXT,
            instructor TEXT,
            target_grade TEXT,
            progress_pct INTEGER DEFAULT 0,
            color TEXT DEFAULT '#10b981'
        )
    """)

    # 4. Tasks & Milestones Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            subject TEXT,
            priority TEXT DEFAULT 'Medium',
            due_date TEXT,
            estimated_minutes INTEGER DEFAULT 60,
            completed INTEGER DEFAULT 0,
            created_at TEXT,
            completed_at TEXT
        )
    """)

    # 5. Study Session Logs (Performance Tracking)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS study_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            subject TEXT,
            duration_minutes INTEGER NOT NULL,
            session_type TEXT DEFAULT 'Pomodoro',
            notes TEXT,
            log_date TEXT NOT NULL
        )
    """)

    # 6. Career Assessments History
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS career_assessments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            skills_data TEXT,
            interests_data TEXT,
            top_matches TEXT,
            analysis_summary TEXT
        )
    """)

    # 7. AI Assistant Chat History
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sender TEXT NOT NULL,
            message TEXT NOT NULL,
            mode TEXT DEFAULT 'general',
            timestamp TEXT NOT NULL
        )
    """)

    # 8. Student Presets Table (Beginner, Intermediate, Pro)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS student_presets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            preset_key TEXT UNIQUE NOT NULL,
            full_name TEXT NOT NULL,
            experience_level TEXT NOT NULL,
            university TEXT,
            major TEXT,
            current_semester TEXT,
            gpa REAL,
            marks_percentage REAL,
            target_career TEXT,
            career_match_pct INTEGER,
            skill_gaps_count INTEGER,
            bio TEXT,
            skills_json TEXT,
            skill_levels_json TEXT,
            weekly_goal_hours INTEGER
        )
    """)

    # 9. Resource Library Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS resource_library (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            level TEXT NOT NULL,
            category TEXT NOT NULL,
            description TEXT,
            url TEXT,
            is_free INTEGER DEFAULT 1,
            badge TEXT DEFAULT 'Free'
        )
    """)

    # 10. Users Authentication Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            role TEXT DEFAULT 'student',
            experience_level TEXT DEFAULT 'Intermediate',
            onboarding_completed INTEGER DEFAULT 0,
            created_at TEXT NOT NULL
        )
    """)

    # 11. Mock Test Attempts Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS mock_test_attempts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER DEFAULT 1,
            role_id TEXT NOT NULL,
            role_title TEXT NOT NULL,
            difficulty TEXT DEFAULT 'Mixed',
            total_questions INTEGER NOT NULL,
            correct_count INTEGER NOT NULL,
            score_pct INTEGER NOT NULL,
            grade TEXT,
            time_taken_seconds INTEGER DEFAULT 0,
            weak_topics_json TEXT DEFAULT '[]',
            details_json TEXT DEFAULT '[]',
            created_at TEXT NOT NULL
        )
    """)

    # 12. Placement & Job Application Tracker Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS placement_applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER DEFAULT 1,
            company_name TEXT NOT NULL,
            role_title TEXT NOT NULL,
            package_lpa TEXT NOT NULL,
            stage TEXT DEFAULT 'Applied',
            deadline TEXT,
            notes TEXT,
            created_at TEXT NOT NULL
        )
    """)

    # 13. Email OTP Verification Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS email_otps (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT NOT NULL,
            otp_code TEXT NOT NULL,
            expires_at TEXT NOT NULL,
            used INTEGER DEFAULT 0,
            created_at TEXT NOT NULL
        )
    """)

    conn.commit()

    # Seed presets if empty
    cursor.execute("SELECT COUNT(*) FROM student_presets")
    if cursor.fetchone()[0] == 0:
        seed_presets(cursor)
        conn.commit()

    # Seed resources if empty
    cursor.execute("SELECT COUNT(*) FROM resource_library")
    if cursor.fetchone()[0] == 0:
        seed_resources(cursor)
        conn.commit()

    # Seed default data if profile doesn't exist or weekly_roadmap is empty
    cursor.execute("SELECT COUNT(*) FROM student_profile")
    if cursor.fetchone()[0] == 0:
        seed_presentation_data(cursor)
        conn.commit()

    cursor.execute("SELECT COUNT(*) FROM weekly_roadmap")
    if cursor.fetchone()[0] == 0:
        seed_roadmap_data(cursor)
        conn.commit()

    # Seed default login users, sample mock test attempts, and placement tracker
    cursor.execute("SELECT COUNT(*) FROM users")
    if cursor.fetchone()[0] == 0:
        seed_users_and_placements(cursor)
        conn.commit()

    conn.close()

def update_weekly_roadmap_for_career(career_title_or_id):
    """
    Dynamically rebuilds the weekly_roadmap table to reflect the 8-week curriculum
    of the student's selected career path, including detailed syllabus (Basic to Advanced)
    and curated famous YouTube playlists.
    """
    import ai_engine
    rm = ai_engine.get_roadmap_for_career(career_title_or_id)
    cid = rm["career_id"]
    milestones = rm["milestones"]

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM weekly_roadmap")

    for i, m in enumerate(milestones, start=1):
        completed = 1 if i <= 2 else 0
        title = m.get("title", f"Week {i}")
        syllabus = ai_engine.get_detailed_curriculum_for_week(title, cid)
        youtube_videos = ai_engine.get_youtube_curated_for_week(title, cid)

        cursor.execute("""
            INSERT INTO weekly_roadmap (
                career_id, week_number, week_title, phase_name, description,
                milestones_json, syllabus_json, youtube_json, estimated_hours, completed
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            cid,
            m.get("week", i),
            title,
            m.get("phase", "Core Engineering"),
            m.get("desc", ""),
            json.dumps([m.get("title")] if isinstance(m.get("desc"), str) else []),
            json.dumps(syllabus),
            json.dumps(youtube_videos),
            15 + (i % 3) * 2,
            completed
        ))

    conn.commit()
    conn.close()

def seed_roadmap_data(cursor):
    """Seed week-wise roadmap data using AI engine milestones with syllabus and YouTube playlists."""
    import ai_engine
    rm = ai_engine.get_roadmap_for_career("ai_ml_engineer")
    cid = rm["career_id"]
    for i, m in enumerate(rm["milestones"], start=1):
        completed = 1 if i <= 2 else 0
        title = m.get("title", f"Week {i}")
        syllabus = ai_engine.get_detailed_curriculum_for_week(title, cid)
        youtube_videos = ai_engine.get_youtube_curated_for_week(title, cid)

        cursor.execute("""
            INSERT INTO weekly_roadmap (
                career_id, week_number, week_title, phase_name, description,
                milestones_json, syllabus_json, youtube_json, estimated_hours, completed
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            cid,
            m.get("week", i),
            title,
            m.get("phase", "Core Foundations"),
            m.get("desc", ""),
            json.dumps([m.get("title")]),
            json.dumps(syllabus),
            json.dumps(youtube_videos),
            16,
            completed
        ))

def seed_presets(cursor):
    """Seeds Beginner, Intermediate, and Pro student presets."""
    presets = [
        ("beginner", "Priya Sharma", "Beginner", "Apex Institute of Technology", "Computer Science & Engineering",
         "2nd Semester (1st Year)", 8.2, 81.5, "Full Stack Cloud Software Engineer", 78, 6,
         "First-year student starting my programming journey. Seeking step-by-step guidance from absolute fundamentals to my first web project.",
         json.dumps(["Python Basics", "HTML/CSS", "Logic & Math", "Git Fundamentals", "Problem Solving"]),
         json.dumps({"Core Programming": 72, "Data Structures": 45, "Cloud & Systems": 35, "Full Stack Architecture": 68, "SQL & Data Stores": 50}),
         15),
        ("intermediate", "Arman Pandey", "Intermediate", "Apex Institute of Technology & Science", "Computer Science & Engineering",
         "6th Semester (3rd Year)", 8.85, 86.4, "AI, Machine Learning & LLM Engineer", 92, 4,
         "Passionate computer science student aiming to engineer scalable machine learning models, intelligent data systems, and neural architectures.",
         json.dumps(["Python", "Data Structures", "SQL", "Machine Learning Basics", "Git", "Problem Solving"]),
         json.dumps({"Core Programming": 88, "Data Structures": 75, "Cloud & Systems": 60, "Machine Learning": 72, "SQL & Data Stores": 80}),
         25),
        ("pro", "Rahul Verma", "Pro", "Apex Institute of Technology", "Computer Science & Engineering",
         "8th Semester (Final Year)", 9.4, 92.0, "Low-Level Systems, Embedded & OS Kernel Engineer", 96, 2,
         "Final-year student preparing for top-tier product placements. Specializing in high-throughput distributed systems, C++/Rust, and kernel internals.",
         json.dumps(["C++", "Rust", "Linux Kernel", "Operating Systems", "Data Structures", "Docker", "GDB", "System Design"]),
         json.dumps({"Core Programming": 96, "Data Structures": 94, "Cloud & Systems": 88, "Low-Level Systems": 92, "SQL & Data Stores": 85}),
         35)
    ]
    for p in presets:
        cursor.execute("""
            INSERT OR REPLACE INTO student_presets (
                preset_key, full_name, experience_level, university, major, current_semester,
                gpa, marks_percentage, target_career, career_match_pct, skill_gaps_count,
                bio, skills_json, skill_levels_json, weekly_goal_hours
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, p)

def seed_resources(cursor):
    """Seed free verified curated resources."""
    resources = [
        ("CS50: Introduction to Computer Science", "Beginner", "Computer Science", "World-renowned Harvard introduction to algorithms, C, Python, and SQL.", "https://cs50.harvard.edu/x/", 1, "Harvard"),
        ("Python for Everybody Specialization", "Beginner", "Programming", "Master Python syntax, data structures, networked APIs, and database fundamentals.", "https://www.py4e.com/", 1, "UMich"),
        ("DeepLearning.AI: Machine Learning Specialization", "Intermediate", "AI & Machine Learning", "Comprehensive modern foundation in Supervised, Unsupervised ML, Recommenders, and Neural Networks.", "https://www.deeplearning.ai/", 1, "Coursera"),
        ("Fast.ai: Practical Deep Learning for Coders", "Intermediate", "Deep Learning", "Top-down approach to training computer vision, NLP, and tabular deep learning models with PyTorch.", "https://course.fast.ai/", 1, "Fast.ai"),
        ("Full Stack Open 2024", "Intermediate", "Web Development", "Deep dive into modern web development: React, Redux, Node.js, REST APIs, GraphQL, and TypeScript.", "https://fullstackopen.com/", 1, "Helsinki"),
        ("NeetCode 150 & Blind 75 DSA Roadmap", "Intermediate", "Algorithms & DSA", "Systematic roadmap covering all essential patterns: Two Pointers, Trees, Graphs, and Dynamic Programming.", "https://neetcode.io/roadmap", 1, "NeetCode"),
        ("Operating Systems: Three Easy Pieces (OSTEP)", "Pro", "Systems & OS", "The premier textbook on virtualization (CPU/memory), concurrency (locks/threads), and persistence.", "https://pages.cs.wisc.edu/~remzi/OSTEP/", 1, "Wisc.edu"),
        ("MIT 6.824: Distributed Systems", "Pro", "Distributed Systems", "Engineering distributed architectures, Raft consensus, MapReduce, fault tolerance, and Paxos in Go.", "https://pdos.csail.mit.edu/6.824/", 1, "MIT CSAIL"),
        ("The System Design Primer", "Pro", "System Architecture", "Learn how to design large-scale systems for millions of concurrent users. Essential for FAANG.", "https://github.com/donnemartin/system-design-primer", 1, "GitHub"),
        ("OverTheWire: Bandit Wargame (Linux Security)", "Beginner", "Cybersecurity", "Gamified hands-on terminal training to learn Linux commands, file permissions, and security mechanics.", "https://overthewire.org/wargames/bandit/", 1, "Wargames")
    ]
    cursor.executemany("""
        INSERT INTO resource_library (
            title, level, category, description, url, is_free, badge
        ) VALUES (?, ?, ?, ?, ?, ?, ?)
    """, resources)

def seed_presentation_data(cursor):
    """Seed sample data perfectly matching Slide 8: 92% Career Match, 4 Skill Gaps, etc."""
    sample_skills = ["Python", "Data Structures", "SQL", "Machine Learning Basics", "Git", "Problem Solving"]
    skill_levels = {
        "Core Programming": 88,
        "Data Structures": 75,
        "SQL & Data Stores": 80,
        "Machine Learning": 72,
        "Cloud & Systems": 60
    }
    sample_interests = ["Artificial Intelligence", "Machine Learning", "Software Development", "Data Analytics"]

    cursor.execute("""
        INSERT INTO student_profile (
            full_name, email, university, major, current_semester,
            gpa, marks_percentage, target_career, career_match_pct, skill_gaps_count, job_security_score,
            bio, skills_json, skill_levels_json, interests_json, career_goals,
            study_streak, weekly_goal_hours
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        "Arman Pandey",
        "arman.pandey@university.edu",
        "Apex Institute of Technology & Science",
        "Computer Science & Engineering",
        "6th Semester (3rd Year)",
        8.85,
        86.4,
        "AI, Machine Learning & LLM Engineer",
        92,
        4,
        96,
        "Dedicated computer science student passionate about artificial intelligence, neural architectures, and intelligent data systems.",
        json.dumps(sample_skills),
        json.dumps(skill_levels),
        json.dumps(sample_interests),
        "Become an AI/ML Engineer building high-performance deep learning models and scalable intelligent web services.",
        8,
        25
    ))

    # Insert Enrolled Subjects
    subjects = [
        ("Advanced Algorithms & Data Structures", "CS-301", "Dr. Arvind Sharma", "A+", 82, "#10b981"),
        ("Artificial Intelligence & Neural Nets", "CS-304", "Prof. Sunita Rao", "A", 75, "#059669"),
        ("Database Management Systems", "CS-302", "Dr. R. K. Verma", "A+", 90, "#f59e0b"),
        ("Cloud Architecture & DevOps", "CS-308", "Prof. Michael Chen", "A", 60, "#047857"),
        ("Soft Skills & Interview Prep", "HS-201", "Dr. Lisa Wong", "A+", 95, "#d97706")
    ]
    cursor.executemany("""
        INSERT INTO subjects (name, code, instructor, target_grade, progress_pct, color)
        VALUES (?, ?, ?, ?, ?, ?)
    """, subjects)

    # Insert Tasks
    today = datetime.now()
    t1 = (today + timedelta(days=1)).strftime("%Y-%m-%d")
    t2 = (today + timedelta(days=2)).strftime("%Y-%m-%d")
    t3 = (today + timedelta(days=4)).strftime("%Y-%m-%d")
    t4 = (today + timedelta(days=6)).strftime("%Y-%m-%d")

    tasks = [
        ("Implement Backpropagation Algorithm in Python", "Artificial Intelligence & Neural Nets", "High", t1, 90, 0, today.strftime("%Y-%m-%d %H:%M")),
        ("Solve 5 Dynamic Programming Problems on LeetCode", "Advanced Algorithms & Data Structures", "High", t2, 120, 0, today.strftime("%Y-%m-%d %H:%M")),
        ("Build Dockerized API Service for Capstone Project", "Cloud Architecture & DevOps", "Medium", t3, 150, 0, today.strftime("%Y-%m-%d %H:%M")),
        ("Review SQL Indexing & Query Plans", "Database Management Systems", "Medium", t4, 45, 0, today.strftime("%Y-%m-%d %H:%M")),
        ("Prepare Technical Resume with Quantified Impact", "Soft Skills & Interview Prep", "Low", today.strftime("%Y-%m-%d"), 60, 1, today.strftime("%Y-%m-%d %H:%M"))
    ]
    cursor.executemany("""
        INSERT INTO tasks (title, subject, priority, due_date, estimated_minutes, completed, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, tasks)

    # Study Logs for past 7 days
    study_history = [
        ("Artificial Intelligence & Neural Nets", 120, "CNN Architecture and Convolution Math", 6),
        ("Advanced Algorithms & Data Structures", 90, "Dijkstra and Graph Shortest Path practice", 5),
        ("Database Management Systems", 75, "Relational Normalization & B-Tree indexes", 4),
        ("Artificial Intelligence & Neural Nets", 105, "Trained PyTorch classifier on CIFAR-10", 3),
        ("Cloud Architecture & DevOps", 60, "Configured AWS S3 and IAM security roles", 2),
        ("Advanced Algorithms & Data Structures", 120, "Trie implementation and space complexity", 1),
        ("Artificial Intelligence & Neural Nets", 80, "Hyperparameter tuning and gradient descent notes", 0)
    ]
    for subj, mins, note, days_ago in study_history:
        d = (today - timedelta(days=days_ago)).strftime("%Y-%m-%d")
        cursor.execute("""
            INSERT INTO study_logs (subject, duration_minutes, session_type, notes, log_date)
            VALUES (?, ?, 'Pomodoro', ?, ?)
        """, (subj, mins, note, d))

    # Welcome message in Chat
    cursor.execute("""
        INSERT INTO chat_history (sender, message, mode, timestamp)
        VALUES (?, ?, ?, ?)
    """, (
        "assistant",
        "Hello Arman! Welcome to your AI-Powered Student Career Study System. I am your integrated AI Study & Career Assistant. How can I help you optimize your weekly roadmap or prepare for your target role today?",
        "general",
        today.strftime("%Y-%m-%d %H:%M")
    ))


def seed_users_and_placements(cursor):
    """Seeds demo authentication accounts, sample mock tests, and placement applications."""
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")

    # Ensure primary student_profile row is linked to user_id=1
    cursor.execute("UPDATE student_profile SET user_id = 1 WHERE id = (SELECT id FROM student_profile ORDER BY id ASC LIMIT 1)")

    demo_users = [
        ("Arman Pandey", "arman.pandey@university.edu", generate_password_hash("arman123"), "student", "Intermediate", 1, now_str),
        ("Priya Sharma", "priya.sharma@university.edu", generate_password_hash("priya123"), "student", "Beginner", 0, now_str),
        ("Rahul Verma", "rahul.verma@university.edu", generate_password_hash("rahul123"), "student", "Pro", 1, now_str),
    ]
    cursor.executemany("""
        INSERT OR IGNORE INTO users (full_name, email, password_hash, role, experience_level, onboarding_completed, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, demo_users)

    # Seed profiles for Priya (user_id=2) and Rahul (user_id=3) if not present
    cursor.execute("SELECT COUNT(*) FROM student_profile WHERE user_id = 2")
    if cursor.fetchone()[0] == 0:
        cursor.execute("""
            INSERT INTO student_profile (
                user_id, full_name, email, university, major, current_semester,
                gpa, marks_percentage, target_career, career_match_pct, skill_gaps_count, job_security_score,
                bio, skills_json, skill_levels_json, interests_json, experience_level, study_streak, weekly_goal_hours
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            2, "Priya Sharma", "priya.sharma@university.edu", "Apex Institute of Technology",
            "Computer Science & Engineering", "2nd Semester (1st Year)", 8.2, 81.5,
            "Full Stack Cloud Software Engineer", 78, 6, 82,
            "First-year student starting my programming journey from fundamentals to my first web project.",
            json.dumps(["Python", "Git", "Problem Solving"]),
            json.dumps({"Core Programming": 72, "Data Structures": 48, "Cloud & Systems": 38, "Full Stack Architecture": 66, "SQL & Data Stores": 52}),
            json.dumps(["Web Development", "Software Development"]),
            "Beginner", 4, 15
        ))

    cursor.execute("SELECT COUNT(*) FROM student_profile WHERE user_id = 3")
    if cursor.fetchone()[0] == 0:
        cursor.execute("""
            INSERT INTO student_profile (
                user_id, full_name, email, university, major, current_semester,
                gpa, marks_percentage, target_career, career_match_pct, skill_gaps_count, job_security_score,
                bio, skills_json, skill_levels_json, interests_json, experience_level, study_streak, weekly_goal_hours
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            3, "Rahul Verma", "rahul.verma@university.edu", "Apex Institute of Technology",
            "Computer Science & Engineering", "8th Semester (Final Year)", 9.4, 92.0,
            "Low-Level Systems, Embedded & OS Kernel Engineer", 96, 2, 98,
            "Final-year student preparing for top-tier product placements in distributed systems, C++/Rust, and kernel internals.",
            json.dumps(["C++", "Rust", "Linux", "Operating Systems", "Data Structures", "Docker", "System Design"]),
            json.dumps({"Core Programming": 96, "Data Structures": 94, "Cloud & Systems": 88, "Low-Level Systems": 92, "SQL & Data Stores": 85}),
            json.dumps(["Low-Level Systems", "Operating Systems"]),
            "Pro", 19, 35
        ))

    # Seed sample mock test attempts for user_id=1
    cursor.execute("SELECT COUNT(*) FROM mock_test_attempts")
    if cursor.fetchone()[0] == 0:
        today = datetime.now()
        sample_attempts = [
            (1, "ai_ml_engineer", "AI, Machine Learning & LLM Engineer", "Intermediate", 10, 8, 80, "A (Strong Placement Fit)", 412,
             json.dumps(["LLM Fine-Tuning", "MLOps & Serving"]), json.dumps([]), (today - timedelta(days=4)).strftime("%Y-%m-%d %H:%M")),
            (1, "all", "All-Role Placement Readiness & Core CS", "Mixed", 10, 9, 90, "A+ (FAANG Ready)", 365,
             json.dumps(["System Design"]), json.dumps([]), (today - timedelta(days=1)).strftime("%Y-%m-%d %H:%M")),
        ]
        cursor.executemany("""
            INSERT INTO mock_test_attempts (
                user_id, role_id, role_title, difficulty, total_questions, correct_count,
                score_pct, grade, time_taken_seconds, weak_topics_json, details_json, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, sample_attempts)

    # Seed sample placement applications for user_id=1
    cursor.execute("SELECT COUNT(*) FROM placement_applications")
    if cursor.fetchone()[0] == 0:
        today = datetime.now()
        apps = [
            (1, "Microsoft IDC", "Software / AI Engineer (SDE-1)", "18.5 LPA", "Online Assessment", (today + timedelta(days=5)).strftime("%Y-%m-%d"), "Revise Graph DP & PyTorch RAG pipeline"),
            (1, "Google India", "AI/ML Engineering Intern", "1.1L / mo Stipend", "Technical Round", (today + timedelta(days=9)).strftime("%Y-%m-%d"), "Practice Transformers & System Design"),
            (1, "Atlassian", "Full Stack Cloud Engineer", "24.0 LPA", "Applied", (today + timedelta(days=14)).strftime("%Y-%m-%d"), "Referral submitted via alumni network"),
            (1, "Razorpay", "Backend & Data Systems SDE", "16.0 LPA", "Wishlist", (today + timedelta(days=20)).strftime("%Y-%m-%d"), "Build Redis rate limiter demo project"),
        ]
        cursor.executemany("""
            INSERT INTO placement_applications (
                user_id, company_name, role_title, package_lpa, stage, deadline, notes, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, [(a[0], a[1], a[2], a[3], a[4], a[5], a[6], now_str) for a in apps])


def create_profile_for_user(user_id, full_name, email, experience_level="Intermediate"):
    """Creates a clean initial student_profile row for a newly registered user."""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM student_profile WHERE user_id = ?", (user_id,))
    if not cursor.fetchone():
        cursor.execute("""
            INSERT INTO student_profile (
                user_id, full_name, email, university, major, current_semester,
                gpa, marks_percentage, target_career, career_match_pct, skill_gaps_count, job_security_score,
                bio, skills_json, skill_levels_json, interests_json, experience_level, study_streak, weekly_goal_hours
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            user_id,
            full_name,
            email,
            "Apex Institute of Technology & Science",
            "Computer Science & Engineering",
            "6th Semester",
            8.5,
            85.0,
            "AI, Machine Learning & LLM Engineer",
            78,
            5,
            88,
            f"Student profile for {full_name}. Ready to assess career matches, role packages, and mock tests.",
            json.dumps(["Python", "SQL", "Git"]),
            json.dumps({"Core Programming": 75, "Data Structures": 65, "Cloud & Systems": 55, "Machine Learning": 60, "SQL & Data Stores": 70}),
            json.dumps(["Artificial Intelligence", "Software Development"]),
            experience_level if experience_level in ("Beginner", "Intermediate", "Pro") else "Intermediate",
            1,
            20
        ))
        conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
    print("[*] Database initialized successfully.")
