"""
Comprehensive College Project Defense, Viva & Technical Interview PDF Generator
Generates a formal multi-page PDF document: PROJECT_VIVA_AND_INTERVIEW_GUIDE.pdf
"""

import os
import sys

class VivaPDFGenerator:
    def __init__(self, filename):
        self.filename = filename
        self.pages = []
        self.fonts = {
            "F1": "Helvetica",
            "F2": "Helvetica-Bold",
            "F3": "Helvetica-Oblique",
            "F4": "Courier"
        }
        self.current_page = None
        self.current_y = 730
        self.margin_x = 50
        self.page_width = 612
        self.page_height = 792
        self.page_num = 0

    def new_page(self, title=""):
        self.current_page = []
        self.pages.append(self.current_page)
        self.page_num += 1
        self.current_y = 740

        # Header bar on page 2+
        if self.page_num > 1:
            self.draw_line(self.margin_x, 755, self.page_width - self.margin_x, 755, width=0.5, gray=0.6)
            header_text = title if title else "AI-POWERED STUDENT CAREER STUDY SYSTEM - VIVA & INTERVIEW GUIDE"
            self.draw_text(self.margin_x, 762, header_text, font="F3", size=8, gray=0.4)
            page_str = f"Page {self.page_num}"
            self.draw_text(self.page_width - self.margin_x - 40, 762, page_str, font="F3", size=8, gray=0.4)

        # Footer on all pages
        self.draw_line(self.margin_x, 40, self.page_width - self.margin_x, 40, width=0.5, gray=0.7)
        self.draw_text(self.margin_x, 28, "Confidential - College Capstone Defense & Placement Preparation Guide", font="F3", size=8, gray=0.4)

    def draw_text(self, x, y, text, font="F1", size=10, gray=0.0):
        # Escape parenthesis
        safe = text.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
        cmd = f"BT /{font} {size} Tf {gray:.2f} g {x:.1f} {y:.1f} Td ({safe}) Tj ET"
        self.current_page.append(cmd)

    def draw_line(self, x1, y1, x2, y2, width=1.0, gray=0.0):
        cmd = f"{gray:.2f} G {width:.1f} w {x1:.1f} {y1:.1f} m {x2:.1f} {y2:.1f} l S"
        self.current_page.append(cmd)

    def draw_rect(self, x, y, w, h, fill_gray=None, stroke_gray=0.0, line_width=1.0):
        cmds = []
        if fill_gray is not None:
            cmds.append(f"{fill_gray:.2f} g {x:.1f} {y:.1f} {w:.1f} {h:.1f} re f")
        if stroke_gray is not None:
            cmds.append(f"{stroke_gray:.2f} G {line_width:.1f} w {x:.1f} {y:.1f} {w:.1f} {h:.1f} re S")
        self.current_page.extend(cmds)

    def check_page_break(self, needed_space=30, section_title=""):
        if self.current_y - needed_space < 55:
            self.new_page(title=section_title)
            self.current_y = 720

    def add_section_header(self, title):
        self.check_page_break(needed_space=45, section_title=title)
        self.current_y -= 12
        # Section pill
        self.draw_rect(self.margin_x, self.current_y - 4, self.page_width - 2 * self.margin_x, 22, fill_gray=0.92, stroke_gray=0.75, line_width=0.7)
        self.draw_text(self.margin_x + 8, self.current_y + 2, title.upper(), font="F2", size=10, gray=0.1)
        self.current_y -= 20

    def add_paragraph(self, text, font="F1", size=9.5, gray=0.15, leading=13, max_width_chars=82, indent=0):
        words = text.split()
        lines = []
        current_line = []
        current_len = 0

        for w in words:
            if current_len + len(w) + 1 <= max_width_chars:
                current_line.append(w)
                current_len += len(w) + 1
            else:
                lines.append(" ".join(current_line))
                current_line = [w]
                current_len = len(w)

        if current_line:
            lines.append(" ".join(current_line))

        for line in lines:
            self.check_page_break(needed_space=leading + 2)
            self.draw_text(self.margin_x + indent, self.current_y, line, font=font, size=size, gray=gray)
            self.current_y -= leading

    def add_qa_item(self, q_num, question, answer, category=""):
        needed = 60
        self.check_page_break(needed_space=needed)
        self.current_y -= 8

        # Question header
        q_label = f"Q{q_num}: {question}"
        if category:
            self.draw_text(self.margin_x, self.current_y, f"[{category.upper()}]", font="F2", size=8, gray=0.45)
            self.current_y -= 11

        self.add_paragraph(q_label, font="F2", size=10, gray=0.05, leading=13, max_width_chars=80, indent=0)
        self.current_y -= 3

        # Answer body
        self.draw_text(self.margin_x, self.current_y, "Answer:", font="F2", size=9, gray=0.2)
        self.current_y -= 12

        paragraphs = answer.split("\n\n")
        for p in paragraphs:
            clean_p = p.strip()
            if clean_p.startswith("- ") or clean_p.startswith("* "):
                # bullet list
                items = clean_p.split("\n")
                for it in items:
                    it_clean = it.strip().lstrip("-*").strip()
                    self.check_page_break(needed_space=14)
                    self.draw_text(self.margin_x + 12, self.current_y, "*", font="F2", size=9, gray=0.3)
                    self.add_paragraph(it_clean, font="F1", size=9, gray=0.2, leading=12, max_width_chars=76, indent=22)
            else:
                self.add_paragraph(clean_p, font="F1", size=9, gray=0.2, leading=12.5, max_width_chars=80, indent=10)
                self.current_y -= 4

        self.current_y -= 6
        self.draw_line(self.margin_x, self.current_y, self.page_width - self.margin_x, self.current_y, width=0.3, gray=0.85)
        self.current_y -= 8

    def build_pdf(self):
        num_pages = len(self.pages)
        font_obj_start = 3
        font_objs = {}
        for idx, (fkey, fname) in enumerate(self.fonts.items()):
            font_objs[fkey] = font_obj_start + idx

        page_obj_start = font_obj_start + len(self.fonts)

        kids_refs = []
        for i in range(num_pages):
            p_obj_id = page_obj_start + 2 * i
            kids_refs.append(f"{p_obj_id} 0 R")

        header = b"%PDF-1.4\n"
        obj1 = b"1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n"
        kids_str = " ".join(kids_refs)
        obj2 = f"2 0 obj\n<< /Type /Pages /Kids [{kids_str}] /Count {num_pages} >>\nendobj\n".encode("ascii")

        font_data = []
        for fkey, fname in self.fonts.items():
            fid = font_objs[fkey]
            font_data.append(f"{fid} 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /{fname} >>\nendobj\n".encode("ascii"))

        pages_data = []
        for i, page_cmds in enumerate(self.pages):
            p_id = page_obj_start + 2 * i
            c_id = p_id + 1

            font_dict_entries = " ".join([f"/{k} {v} 0 R" for k, v in font_objs.items()])
            p_obj = (
                f"{p_id} 0 obj\n"
                f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] "
                f"/Contents {c_id} 0 R "
                f"/Resources << /Font << {font_dict_entries} >> >> >>\n"
                f"endobj\n"
            ).encode("ascii")

            stream_body = "\n".join(page_cmds).encode("ascii", errors="replace")
            c_obj = (
                f"{c_id} 0 obj\n"
                f"<< /Length {len(stream_body)} >>\n"
                f"stream\n"
            ).encode("ascii") + stream_body + b"\nendstream\nendobj\n"

            pages_data.append(p_obj)
            pages_data.append(c_obj)

        all_objs = [obj1, obj2] + font_data + pages_data

        offsets = [0]
        cur_offset = len(header)
        for obj in all_objs:
            offsets.append(cur_offset)
            cur_offset += len(obj)

        xref_offset = cur_offset
        xref_entries = [f"{off:010d} 00000 n \n".encode("ascii") for off in offsets[1:]]
        xref = f"xref\n0 {len(all_objs) + 1}\n0000000000 65535 f \n".encode("ascii") + b"".join(xref_entries)

        trailer = (
            f"trailer\n"
            f"<< /Size {len(all_objs) + 1} /Root 1 0 R >>\n"
            f"startxref\n"
            f"{xref_offset}\n"
            f"%%EOF\n"
        ).encode("ascii")

        with open(self.filename, "wb") as f:
            f.write(header)
            for obj in all_objs:
                f.write(obj)
            f.write(xref)
            f.write(trailer)

        print(f"SUCCESS: Generated PDF at {self.filename} ({num_pages} pages, {len(all_objs)} objects)")


def generate_full_guide(output_path):
    gen = VivaPDFGenerator(output_path)

    # =========================================================================
    # PAGE 1: TITLE & EXECUTIVE SUMMARY
    # =========================================================================
    gen.new_page("PROJECT EXECUTIVE BRIEF")
    gen.draw_rect(gen.margin_x, 620, gen.page_width - 2 * gen.margin_x, 95, fill_gray=0.95, stroke_gray=0.6, line_width=1.0)
    gen.draw_text(gen.margin_x + 16, 688, "AI-POWERED STUDENT CAREER STUDY SYSTEM", font="F2", size=16, gray=0.1)
    gen.draw_text(gen.margin_x + 16, 670, "Personalized Career Guidance & Study Planning Using AI and Machine Learning", font="F2", size=10, gray=0.35)
    gen.draw_text(gen.margin_x + 16, 642, "Official College Capstone Defense, Technical Architecture & Viva Q&A Guide", font="F3", size=9, gray=0.45)
    gen.draw_text(gen.margin_x + 16, 628, "Academic Year: 2026 | Department of Computer Science & Engineering", font="F1", size=8.5, gray=0.5)

    gen.current_y = 600

    gen.add_section_header("1. Executive Summary & Problem Statement")
    gen.add_paragraph(
        "Modern engineering education suffers from a critical misalignment between university curricula and contemporary "
        "tech industry demands. Students frequently encounter four primary bottlenecks: (1) Generic, non-individualized career "
        "counseling, (2) Uncertainty regarding whether their prospective roles face automation by Generative AI, (3) Lack of "
        "step-by-step progressive roadmaps from basic syntax to enterprise architecture, and (4) Information overload from "
        "unstructured internet tutorials."
    )
    gen.add_paragraph(
        "This project introduces a full-stack, production-grade web application engineered to solve this challenge. "
        "It integrates: (a) Multi-dimensional Cosine Similarity feature vector matching against 10 modern tech domains, "
        "(b) A proprietary Future Job Security / AI Automation Resilience Algorithm (0-100 score), (c) A dynamic 8-week study "
        "curriculum populated with 3-tier syllabi (Basic -> Intermediate -> Advanced), (d) Curated verified YouTube masterclasses "
        "(Striver, NeetCode, Andrew Ng, Andrej Karpathy, TechWorld with Nana), and (e) An interactive Pomodoro focus tracker and "
        "AI tutoring chatbot (AURA)."
    )

    gen.add_section_header("2. Technology Stack & Architectural Specifications")
    tech_specs = [
        "- Presentation Layer: HTML5, Modern Tailwind CSS, JavaScript (ES6+), Chart.js (Radar & Bar), FontAwesome icons.",
        "- Application Layer: Python 3.13, Flask REST API micro-framework, WSGI architecture.",
        "- AI & ML Engine: Multi-factor Cosine Similarity scoring, Feature Vector encoding, Heuristic AI Resilience modeling.",
        "- Persistence Layer: SQLite3 relational database with dynamic schema migration and WAL concurrency mode.",
        "- Network Architecture: Bounded to 0.0.0.0:5000 supporting localhost and campus Wi-Fi mobile testing."
    ]
    for ts in tech_specs:
        gen.add_paragraph(ts, font="F1", size=8.5, leading=12, indent=10)

    # =========================================================================
    # PAGE 2: 10 TECH CAREERS & AI RESILIENCE BENCHMARKS
    # =========================================================================
    gen.new_page("CAREER TAXONOMY & AI RESILIENCE BENCHMARKS")
    gen.add_section_header("3. 10 Tech Industry Career Tracks & AI Resilience Scores")
    gen.add_paragraph(
        "The system tracks 10 high-growth engineering domains evaluated against AI automation risk (2026-2030 horizon). "
        "Roles with direct hardware interfaces, infrastructure resilience, and distributed systems complexity demonstrate the highest resilience."
    )

    careers = [
        ("1. AI, Machine Learning & LLM Engineer", "96%", "Ultra-High", "INR 15-38 LPA", "$125k-$195k", "PyTorch, Transformers, MLOps, RAG"),
        ("2. Cloud Architect, DevOps & SRE", "95%", "Ultra-High", "INR 14-34 LPA", "$115k-$180k", "AWS/GCP, Kubernetes, Terraform, CI/CD"),
        ("3. Low-Level Systems & OS Kernel", "97%", "Ultra-High", "INR 15-40 LPA", "$120k-$190k", "C/C++, Rust, Linux Kernel, RTOS, CUDA"),
        ("4. Cybersecurity & AppSec Defense", "96%", "Ultra-High", "INR 12-30 LPA", "$110k-$170k", "Network Security, OWASP, SIEM, Splunk"),
        ("5. Quantitative & FinTech Engineer", "95%", "Ultra-High", "INR 22-55 LPA", "$140k-$240k", "C++, Limit Order Books, Stochastic Math"),
        ("6. Big Data & Distributed Systems", "93%", "High", "INR 13-32 LPA", "$115k-$175k", "Apache Spark, Kafka, Snowflake, Airflow"),
        ("7. Full Stack Cloud Engineer", "92%", "High", "INR 12-28 LPA", "$105k-$165k", "React, Next.js, FastAPI, PostgreSQL, Redis"),
        ("8. Mobile Software Engineer", "91%", "High", "INR 11-26 LPA", "$100k-$160k", "Flutter, Kotlin, Swift, Offline Caching"),
        ("9. Game Dev & 3D Real-Time Graphics", "93%", "High", "INR 12-28 LPA", "$100k-$165k", "Unreal Engine 5, C++, HLSL Shaders, OpenGL"),
        ("10. Technical Product Manager (TPM)", "91%", "High", "INR 16-36 LPA", "$115k-$185k", "System Architecture, PRDs, SQL, A/B Testing")
    ]

    for c in careers:
        gen.check_page_break(needed_space=24)
        c_title, c_score, c_tier, c_inr, c_usd, c_skills = c
        gen.draw_text(gen.margin_x, gen.current_y, c_title, font="F2", size=9, gray=0.1)
        meta_str = f"Resilience: {c_score} ({c_tier}) | Sal: {c_inr} / {c_usd}"
        gen.draw_text(gen.margin_x + 220, gen.current_y, meta_str, font="F1", size=8, gray=0.35)
        gen.current_y -= 11
        gen.draw_text(gen.margin_x + 12, gen.current_y, f"Core Skills: {c_skills}", font="F3", size=8, gray=0.45)
        gen.current_y -= 13

    # =========================================================================
    # VIVA Q&A: CATEGORY 1 - CONCEPT & ARCHITECTURE
    # =========================================================================
    gen.new_page("TOP VIVA QUESTIONS & MODEL ANSWERS")
    gen.add_section_header("Category A: Project Concept & High-Level Architecture")

    gen.add_qa_item(
        1,
        "What is the objective of the AI-Powered Student Career Study System?",
        "The objective is to provide college students with an adaptive, personalized engineering career and study planner. "
        "It uses Machine Learning (Cosine Similarity on Feature Vectors) to evaluate student skills against 10 industry roles, "
        "calculates future job security against AI automation, and dynamically creates an 8-week 3-tier study roadmap with "
        "verified YouTube playlists from world-renowned educators.",
        "Concept"
    )

    gen.add_qa_item(
        2,
        "Walk the examiner through the end-to-end working flow of the website.",
        "The flow proceeds in 5 distinct phases:\n\n"
        "- Phase 1 (Input): Student enters academic percentage, GPA, experience level (Beginner/Intermediate/Pro), and selects their technical skills.\n"
        "- Phase 2 (Analysis): The Python AI engine calculates skill match % and identifies missing skill gaps.\n"
        "- Phase 3 (Visualization): Interactive charts on the Dashboard display skill gaps and AI resilience metrics.\n"
        "- Phase 4 (Action): The 8-week Roadmap provides week-by-week basic, intermediate, and advanced syllabi with YouTube links. Completing milestones updates dashboard skill gaps.\n"
        "- Phase 5 (Output): 1-click generation of a printable diagnostic report ready for college submission.",
        "Workflow"
    )

    gen.add_qa_item(
        3,
        "How is this different from static platforms like Roadmap.sh or W3Schools?",
        "Roadmap.sh provides static generic roadmaps that look identical for everyone. Our platform is personalized: it reads the student's actual marks, calculates an exact match score, identifies their specific missing gaps, adapts explanations to their level (Beginner vs Pro), integrates a 25-minute Pomodoro study tracker, and dynamically recalculates readiness when skills or roles change.",
        "Differentiation"
    )

    gen.add_qa_item(
        4,
        "Explain the 3-tier architecture of your application.",
        "- Presentation Layer: Responsive HTML5/Tailwind CSS with Chart.js radar and bar graphs.\n"
        "- Application Layer: Flask REST API routing requests, parsing JSON, and executing AI engine algorithms.\n"
        "- Persistence Layer: SQLite3 relational database managing profiles, weekly milestones, and resources.",
        "Architecture"
    )

    # =========================================================================
    # VIVA Q&A: CATEGORY 2 - MACHINE LEARNING & ALGORITHMS
    # =========================================================================
    gen.new_page("AI & MACHINE LEARNING ALGORITHMS")
    gen.add_section_header("Category B: AI Engine & Machine Learning Algorithms")

    gen.add_qa_item(
        5,
        "Which Machine Learning algorithm is used for Career Matching, and what is the math?",
        "We implemented Cosine Similarity on Multi-Dimensional Feature Vectors.\n\n"
        "Each career domain has a benchmark vector V_role containing required skills. The student's skills are encoded as vector V_student. "
        "The match score is calculated as the cosine of the angle between both vectors:\n\n"
        "Similarity(V_student, V_role) = (V_student . V_role) / (||V_student|| * ||V_role||)\n\n"
        "Cosine similarity is preferred over Euclidean distance because it evaluates orientation rather than magnitude, ensuring beginners with few skills still get an accurate directional match.",
        "ML Algorithm"
    )

    gen.add_qa_item(
        6,
        "How do you calculate the Future Job Security & AI Resilience Index?",
        "The Job Security Index (0-100 score) is calculated using a multi-factor weighted heuristic formula:\n\n"
        "- Domain Base Resilience (Weight: 40%): Bare-metal kernel, systems architecture, and security have the lowest AI automation risk.\n"
        "- Experience Tier Multiplier (Weight: 25%): Beginner (0.85), Intermediate (1.00), Pro (1.15) reflecting architectural judgment.\n"
        "- Project Complexity Factor (Weight: 20%): Evaluates real-world deployed projects versus trivial tutorial clones.\n"
        "- Academic Problem Solving Foundation (Weight: 15%): Academic percentage and core math/DSA foundations.",
        "Job Security"
    )

    gen.add_qa_item(
        7,
        "How does the AI Assistant (AURA) adapt its responses to student levels?",
        "The assistant receives the student's level state (Beginner, Intermediate, Pro):\n\n"
        "- Beginner: Uses simple analogies (e.g. comparing Dynamic Programming memoization to remembering 1+1=2) with zero jargon.\n"
        "- Intermediate: Emphasizes software design patterns, clean code, unit testing, and modular architecture.\n"
        "- Pro: Analyzes time/space complexity proofs, cache locality, distributed consensus, and senior interview trade-offs.",
        "AI Assistant"
    )

    gen.add_qa_item(
        8,
        "Explain how the ATS Resume Scanner works in the Profile module.",
        "The ATS scanner processes candidate resume text through 4 NLP heuristic stages:\n\n"
        "- 1. Action Verb Detection: Searches for leadership action verbs (engineered, architected, optimized, deployed).\n"
        "- 2. Quantifiable Metric Verification: Validates Google X-Y-Z formula by identifying percentages, throughput numbers, and latency figures.\n"
        "- 3. Keyword Extraction: Cross-references target role core skills against resume content.\n"
        "- 4. ATS Scoring & Fix Recommendations: Outputs a 0-100 grade and actionable critique bullet points.",
        "Resume NLP"
    )

    # =========================================================================
    # VIVA Q&A: CATEGORY 3 - DATABASE, BACKEND & ROADMAP
    # =========================================================================
    gen.new_page("DATABASE DESIGN & DYNAMIC ROADMAPS")
    gen.add_section_header("Category C: Database Design, APIs & Dynamic Roadmaps")

    gen.add_qa_item(
        9,
        "Explain your database schema and primary tables.",
        "The database is managed via SQLite3 and consists of 4 primary relational tables:\n\n"
        "- student_profile: Stores user credentials, marks percentage, GPA, experience level, target career, and career match score.\n"
        "- weekly_roadmap: Stores week_number, week_title, phase_name, description, syllabus_json, youtube_json, and completed flag.\n"
        "- resource_library: Catalogs verified free courses, documentation, and external platforms.\n"
        "- task_tracker: Logs active study tasks, focus milestones, and completion status.",
        "Database"
    )

    gen.add_qa_item(
        10,
        "What happens in the system when a student switches their target career?",
        "When the user selects a new career (via /api/career/select or the Master Syllabus Explorer):\n\n"
        "- 1. The database updates the student_profile table with the new role and recalculates the match percentage.\n"
        "- 2. The database executes update_weekly_roadmap_for_career(): it clears previous milestones and dynamically populates 8 new weeks matching the chosen domain.\n"
        "- 3. Each week is dynamically infused with the 3-tier syllabus and curated YouTube playlists.\n"
        "- 4. The dashboard charts immediately refresh to reflect the new role requirements.",
        "Dynamic Execution"
    )

    gen.add_qa_item(
        11,
        "How is the 3-Tier syllabus structured across every milestone?",
        "Every single week contains a progressive 3-tier educational taxonomy:\n\n"
        "- Green Tier (Basic Foundations): Core language syntax, variables, standard libraries, and setup.\n"
        "- Yellow Tier (Intermediate Building): Design patterns, database connectivity, testing, and framework integration.\n"
        "- Red Tier (Advanced Scale & Placement): Concurrency, latency optimization, distributed systems, and placement interview questions.",
        "Syllabus"
    )

    gen.add_qa_item(
        12,
        "What famous YouTube playlists are integrated into the platform?",
        "We hand-picked top-tier, reputable educators globally:\n\n"
        "- Data Structures & Algorithms: Striver's A2Z DSA Sheet (take U forward) & NeetCode 150.\n"
        "- Machine Learning & Deep Learning: Andrew Ng (DeepLearning.AI), StatQuest, and Andrej Karpathy (Zero to Hero).\n"
        "- DevOps & Cloud: TechWorld with Nana (Docker/K8s) & Kunal Kushwaha.\n"
        "- Web Development: Chai aur Code (Hitesh Choudhary) & Dave Gray.\n"
        "- Cybersecurity: NetworkChuck & John Hammond.\n"
        "- Systems & C++: The Cherno (C++ Masterclass) & Low Level Learning.\n"
        "- System Design: Gaurav Sen System Design Primer.",
        "YouTube Curation"
    )

    # =========================================================================
    # VIVA Q&A: CATEGORY 4 - ENGINEERING DECISIONS & CHALLENGES
    # =========================================================================
    gen.new_page("ENGINEERING DECISIONS & VIVA DEFENSE")
    gen.add_section_header("Category D: Engineering Decisions & Technical Challenges")

    gen.add_qa_item(
        13,
        "What major technical challenges did you face and how did you resolve them?",
        "- Challenge 1 (Windows Encoding): Non-ASCII characters (emojis and currency symbols) crashed Python on Windows terminals with charmap codec errors. Resolved by strictly sanitizing backend Python code to pure ASCII and rendering glyphs only in HTML.\n"
        "- Challenge 2 (Database Schema Drift): Adding 3-tier syllabi and YouTube JSON columns required backward-compatible migrations. Resolved by writing dynamic SQLite PRAGMA table_info checkers before execution.\n"
        "- Challenge 3 (Network Accessibility): Evaluators needed to test on mobile devices during demonstrations. Resolved by binding Flask to host='0.0.0.0' to permit seamless LAN connections.",
        "Engineering"
    )

    gen.add_qa_item(
        14,
        "Why did you choose SQLite instead of MongoDB or PostgreSQL for this project?",
        "SQLite is zero-configuration, serverless, and embedded directly inside Python. It eliminates database server startup overhead during viva demonstrations and runs identically on any evaluation laptop. Furthermore, SQLite easily handles thousands of queries per second with WAL (Write-Ahead Logging) mode, making it ideal for a student portfolio platform.",
        "Database Choice"
    )

    gen.add_qa_item(
        15,
        "How do you test and verify that all endpoints are functioning?",
        "We built an automated diagnostic suite that spins up the Flask test client and validates HTTP 200 OK responses across all 8 web routes (/dashboard, /careers, /roadmap, /progress, /assistant, /profile, /resources, /report) and validates JSON payloads from /api/curriculum/<id>.",
        "Testing"
    )

    gen.add_qa_item(
        16,
        "What are the future enhancements planned for this project?",
        "- 1. Live GitHub Repository Scanner: Using the GitHub API to inspect student commit history and automatically detect acquired skills.\n"
        "- 2. AI Voice Viva Simulator: Speech-to-text powered mock technical viva interviews with real-time feedback.\n"
        "- 3. LeetCode / Codeforces Profile Scraper: Automatically updating DSA problem-solving streaks and skill gap metrics.",
        "Future Scope"
    )

    # =========================================================================
    # PAGE 6: LIVE DEMO TIPS & CLOSING VIVA CHECKLIST
    # =========================================================================
    gen.new_page("COLLEGE PRESENTATION & VIVA WALKTHROUGH")
    gen.add_section_header("5. Step-by-Step Live Demo Checklist for Examiners")
    gen.add_paragraph(
        "Follow these exact steps during your college project defense to deliver an impressive presentation:"
    )

    demo_steps = [
        ("Step 1: Open Dashboard (http://127.0.0.1:5000/)", "Highlight the top metric cards (94% Match, 3 Skill Gaps, 96/100 Job Security) and explain that the Bar & Radar charts visually show gaps against industry standards."),
        ("Step 2: Navigate to Careers & Security (/careers)", "Show the 10 tech domains. Click on 'AI, Machine Learning & LLM Engineer' to reveal the AI Resilience score, salary benchmarks (INR 15-38 LPA), and required hero projects."),
        ("Step 3: Open Study Roadmap (/roadmap)", "Click 'View Syllabus' on any week to showcase the 3-tier syllabus (Basic -> Intermediate -> Advanced) and verified YouTube playlists. Click 'Master Syllabus Explorer' to prove you can browse all 10 tracks dynamically!"),
        ("Step 4: Check off a Milestone", "Click 'Mark Complete' on a week. Show the examiner that the progress bar updates and skill gaps reduce in real-time!"),
        ("Step 5: Demonstrate AI Assistant AURA (/assistant)", "Type 'Explain my roadmap strategy' or 'Explain Dynamic Programming'. Show how the bot adapts its explanation based on student level."),
        ("Step 6: Show Diagnostic Report (/report)", "Open the report and click 'Print / Save as PDF' to show examiners a ready-to-submit evaluation document!")
    ]

    for title, desc in demo_steps:
        gen.check_page_break(needed_space=24)
        gen.draw_text(gen.margin_x, gen.current_y, title, font="F2", size=9, gray=0.1)
        gen.current_y -= 11
        gen.add_paragraph(desc, font="F1", size=8.5, leading=11.5, indent=12)
        gen.current_y -= 4

    gen.build_pdf()


if __name__ == "__main__":
    out_dir = r"C:\Users\Arman Pandey\Downloads\ai-student-career-study-system"
    pdf_file = os.path.join(out_dir, "PROJECT_VIVA_AND_INTERVIEW_GUIDE.pdf")
    generate_full_guide(pdf_file)
