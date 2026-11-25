"""
Database Migration & Setup for AI-Powered Student Career Study System.
Ensures full compatibility for students from Low (Beginner) to Pro (Advanced).
"""

import sqlite3
import json
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "edupulse.db")

def migrate():
    conn = sqlite3.connect(DB_PATH, timeout=20.0)
    conn.execute("PRAGMA journal_mode=WAL")
    
    # 1. Update student_profile table
    cur = conn.cursor()
    cur.execute("PRAGMA table_info(student_profile)")
    existing_cols = [row[1] for row in cur.fetchall()]
    cur.close()

    needed_cols = [
        ("marks_percentage", "REAL DEFAULT 85.0"),
        ("career_match_pct", "INTEGER DEFAULT 92"),
        ("skill_gaps_count", "INTEGER DEFAULT 4"),
        ("skill_levels_json", "TEXT DEFAULT '{}'"),
        ("interests_json", "TEXT DEFAULT '[]'"),
        ("career_goals", "TEXT DEFAULT ''"),
        ("experience_level", "TEXT DEFAULT 'Intermediate'"), # Beginner, Intermediate, Pro
        ("learning_style", "TEXT DEFAULT 'Visual & Hands-on'")
    ]

    for col_name, col_type in needed_cols:
        if col_name not in existing_cols:
            try:
                conn.execute(f"ALTER TABLE student_profile ADD COLUMN {col_name} {col_type}")
                conn.commit()
                print(f"Added column {col_name} to student_profile")
            except Exception as e:
                print(f"Note on {col_name}: {e}")

    # 2. Multi-Level Preset Profiles for Testing & Evaluation
    # Seed 3 distinct profiles: Beginner, Intermediate, Pro
    cur = conn.cursor()
    cur.execute("""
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
    conn.commit()

    presets = [
        ("beginner", "Priya Sharma", "Beginner", "Apex Institute of Technology", "Computer Science & Engineering",
         "2nd Semester (1st Year)", 8.2, 81.5, "Full Stack Web Developer", 78, 6,
         "First-year student starting my programming journey. Seeking step-by-step guidance from absolute fundamentals to my first web project.",
         json.dumps(["Python Basics", "HTML/CSS", "Logic & Math", "Git Fundamentals", "Problem Solving"]),
         json.dumps({"Programming Logic": 72, "Web Fundamentals": 68, "Problem Solving": 60, "Git & GitHub": 45, "Algorithms": 35}),
         15),
        ("intermediate", "Arman Pandey", "Intermediate", "Apex Institute of Technology & Science", "Computer Science & Engineering",
         "6th Semester (3rd Year)", 8.85, 86.4, "AI & Machine Learning Engineer", 92, 4,
         "Passionate computer science student aiming to engineer scalable machine learning models and intelligent data systems.",
         json.dumps(["Python", "Data Structures", "SQL", "Machine Learning Basics", "Git", "Problem Solving"]),
         json.dumps({"Python": 88, "Data Structures": 75, "SQL & DB": 80, "Machine Learning": 65, "System Architecture": 50}),
         25),
        ("pro", "Rahul Verma", "Pro", "Apex Institute of Technology", "Computer Science & Engineering",
         "8th Semester (Final Year)", 9.4, 92.0, "Senior AI Systems & Cloud Architect", 96, 2,
         "Final-year student preparing for top-tier product placements. Specializing in high-throughput distributed systems, PyTorch LLMs, and cloud deployments.",
         json.dumps(["Python", "PyTorch", "C++", "Distributed Systems", "Docker", "Kubernetes", "AWS", "System Design", "LeetCode Hard"]),
         json.dumps({"Advanced Algorithms": 95, "ML & PyTorch": 92, "Distributed Systems": 88, "Cloud & DevOps": 85, "System Design": 82}),
         35)
    ]

    for p in presets:
        cur.execute("""
            INSERT OR REPLACE INTO student_presets (
                preset_key, full_name, experience_level, university, major, current_semester,
                gpa, marks_percentage, target_career, career_match_pct, skill_gaps_count,
                bio, skills_json, skill_levels_json, weekly_goal_hours
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, p)

    # 3. Create Resource Library Table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS resource_library (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            level TEXT NOT NULL,
            category TEXT NOT NULL,
            description TEXT,
            url TEXT,
            is_free INTEGER DEFAULT 1,
            badge TEXT
        )
    """)

    resources = [
        # Beginner Resources
        ("Python for Beginners (Zero to Hero)", "Beginner", "Programming", "Learn syntax, functions, loops, and OOP step-by-step with interactive quizzes.", "https://docs.python.org/3/tutorial/", 1, "Essential"),
        ("CS50: Introduction to Computer Science", "Beginner", "Foundations", "Harvard University's legendary intro to algorithms, memory, and computational thinking.", "https://cs50.harvard.edu/", 1, "Harvard"),
        ("freeCodeCamp Responsive Web Design", "Beginner", "Web Dev", "Master HTML5, CSS3, Flexbox, and CSS Grid with hands-on real browser projects.", "https://www.freecodecamp.org/", 1, "Free Cert"),
        ("MIT 6.0001: Intro to Computational Thinking", "Beginner", "Math & Logic", "Problem-solving principles using Python data structures.", "https://ocw.mit.edu/", 1, "MIT OCW"),

        # Intermediate Resources
        ("NeetCode 150 - Data Structures & Algorithms", "Intermediate", "DSA", "Structured coding interview pattern guide for Array, Two Pointer, Trees, and DP.", "https://neetcode.io/", 1, "High Impact"),
        ("FastAPI Official Production Tutorial", "Intermediate", "Backend", "Build lightning-fast async REST APIs with automatic Swagger docs & Pydantic.", "https://fastapi.tiangolo.com/", 1, "Official Docs"),
        ("DeepLearning.AI Machine Learning Specialization", "Intermediate", "AI / ML", "Andrew Ng's classic masterclass on regression, neural nets, and trees.", "https://www.coursera.org/", 1, "Top Rated"),
        ("Full Stack Open - University of Helsinki", "Intermediate", "Full Stack", "Modern React, Node.js, Express, MongoDB, and TypeScript deep dive.", "https://fullstackopen.com/en/", 1, "Uni Cert"),

        # Pro Resources
        ("System Design Primer by Donne Martin", "Pro", "System Design", "Comprehensive guide to scaling microservices, caching, load balancing, and CAP theorem.", "https://github.com/donnemartin/system-design-primer", 1, "GitHub 250k★"),
        ("PyTorch Deep Learning & Transformer Internals", "Pro", "Deep Learning", "Attention mechanisms, multi-GPU training, model quantization, and ONNX.", "https://pytorch.org/tutorials/", 1, "Production"),
        ("Kubernetes the Hard Way by Kelsey Hightower", "Pro", "DevOps & Cloud", "Bootstrap Kubernetes clusters from scratch on cloud infrastructure.", "https://github.com/kelseyhightower/kubernetes-the-hard-way", 1, "Enterprise"),
        ("High Performance Python & Concurrency", "Pro", "Performance", "Profiling, multiprocessing, async event loops, and Cython compilation.", "https://wiki.python.org/moin/PythonSpeed", 1, "Expert")
    ]

    cur.execute("SELECT COUNT(*) FROM resource_library")
    if cur.fetchone()[0] == 0:
        cur.executemany("""
            INSERT INTO resource_library (title, level, category, description, url, is_free, badge)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, resources)

    conn.commit()
    conn.close()
    print("Database fully upgraded with Low-to-Pro student features!")

if __name__ == "__main__":
    migrate()
