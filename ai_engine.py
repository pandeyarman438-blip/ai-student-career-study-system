"""
AI & ML Engine for AI-Powered Student Career Study System.
Matches the presentation workflow (Slide 5):
Step 1: Student Input (Skills, Interests, Marks, Goals, Progress)
Step 2: Data Processing & Feature Vector Encoding
Step 3: ML Similarity & Career Scoring Engine + Future Job Security Index
Step 4: Week-Wise Personalized Study Roadmap & Skill-Gap Analysis
Step 5: AI Assistant & Resume Analysis (Slide 8 & 9)
"""

import json
import re
import os
import random
from datetime import datetime, timedelta
from career_data import ROLE_PACKAGES, MOCK_TEST_QUESTIONS

# ==============================================================================
# 10 COMPREHENSIVE TECH INDUSTRY CAREER TRACKS
# Covers: AI/ML, Full Stack, Data Engineering, Cloud/DevOps, Cybersecurity,
# Systems/Embedded/Rust, Mobile, FinTech/Quant, Product/TPM, and Game/3D Graphics.
# ==============================================================================
CAREER_PROFILES = [
    {
        "id": "ai_ml_engineer",
        "title": "AI, Machine Learning & LLM Engineer",
        "category": "Artificial Intelligence & Data",
        "icon": "brain",
        "job_security_score": 96,
        "job_security_tier": "Ultra-High AI Resilience",
        "ai_resilience_reason": "You are the creator of AI models, not their user. Deep mathematical reasoning, custom loss functions, and model weights optimization cannot be automated by code generators.",
        "faang_hiring_tier": "Tier 1: Google DeepMind, OpenAI, Nvidia, Meta, Anthropic",
        "salary_range": "$125,000 - $195,000 / INR 15 - 38 LPA",
        "salary_india": "INR 15 - 38 LPA",
        "salary_us": "$125,000 - $195,000",
        "growth_outlook": "+38% (Explosive Global Demand)",
        "description": "Architects, trains, fine-tunes, and deploys intelligent deep neural networks, transformer models, and Retrieval-Augmented Generation (RAG) systems into production.",
        "core_skills": ["Python", "Machine Learning", "PyTorch", "TensorFlow", "Data Structures", "Linear Algebra", "SQL", "MLOps", "Docker", "Transformers"],
        "recommended_certs": ["DeepLearning.AI TensorFlow Developer", "AWS Certified Machine Learning - Specialty", "Google Cloud Professional ML Engineer"],
        "interview_focus": "Vector Math, Gradient Descent Proofs, DSA (Graphs & DP), System Design for Model Serving",
        "hero_projects": [
            "End-to-End Enterprise RAG System with Hybrid Vector Search (Qdrant/FAISS) & Hallucination Guardrails",
            "Fine-Tuned LLaMA-3 Model with LoRA/QLoRA for Medical/Legal Domain Document Analysis",
            "High-Throughput Real-Time Computer Vision Pipeline on Edge Devices with TensorRT & Docker"
        ],
        "weekly_milestones": [
            {"week": 1, "title": "Vector Calculus & Linear Algebra Foundations", "desc": "NumPy vector calculus, matrix decompositions, eigenvalues, and probability distributions.", "phase": "Phase 1: Foundations"},
            {"week": 2, "title": "Advanced Algorithmic Foundations (DSA)", "desc": "Graph algorithms (Dijkstra, BFS/DFS, topological sort) and Big-O computational complexity.", "phase": "Phase 1: Foundations"},
            {"week": 3, "title": "Classical Scikit-Learn Pipelines & Evaluation", "desc": "Gradient Boosting (XGBoost), Random Forests, Cross-Validation, and ROC-AUC metrics.", "phase": "Phase 2: Core ML"},
            {"week": 4, "title": "Deep Neural Networks & Backpropagation from Scratch", "desc": "Multi-layer perceptron derivation, activation functions, loss gradients, and SGD/Adam optimizers.", "phase": "Phase 2: Core ML"},
            {"week": 5, "title": "Computer Vision & CNN Architectures", "desc": "PyTorch tensors, convolutional filters, transfer learning with ResNet, and YOLO object detection.", "phase": "Phase 3: Deep Architectures"},
            {"week": 6, "title": "Transformers, Attention & RAG Systems", "desc": "Self-attention mechanism, LangChain, vector embeddings, chunking strategies, and prompt engineering.", "phase": "Phase 3: Deep Architectures"},
            {"week": 7, "title": "Production Model Serving & MLOps", "desc": "FastAPI async endpoints, Docker containerization, vLLM / Triton inference server, and model monitoring.", "phase": "Phase 4: Production & MLOps"},
            {"week": 8, "title": "Capstone Showcase, GitHub Portfolio & Viva Prep", "desc": "Interactive Streamlit/React frontend, architectural diagrams, benchmark evaluation, and interview drills.", "phase": "Phase 4: Production & MLOps"}
        ]
    },
    {
        "id": "fullstack_engineer",
        "title": "Full Stack Cloud Software Engineer",
        "category": "Software Engineering",
        "icon": "code",
        "job_security_score": 91,
        "job_security_tier": "High AI Resilience",
        "ai_resilience_reason": "While AI assists with boilerplate code, complex distributed business logic, security permissions, responsive UX, and multi-tenant architectures require human engineers.",
        "faang_hiring_tier": "Tier 1: Google, Microsoft, Amazon, Atlassian, Stripe",
        "salary_range": "$105,000 - $165,000 / INR 12 - 28 LPA",
        "salary_india": "INR 12 - 28 LPA",
        "salary_us": "$105,000 - $165,000",
        "growth_outlook": "+26% (Evergreen Industry Foundation)",
        "description": "Designs and builds end-to-end modern cloud web applications, resilient REST/GraphQL APIs, scalable microservices, and interactive user interfaces.",
        "core_skills": ["JavaScript", "TypeScript", "React", "Node.js", "Python", "SQL", "REST APIs", "Docker", "Git", "System Design"],
        "recommended_certs": ["Meta Front-End / Back-End Developer", "AWS Certified Solutions Architect - Associate"],
        "interview_focus": "JavaScript Engine Internals, React Reconciliation, RESTful Schema Design, High-Concurrency Caching (Redis)",
        "hero_projects": [
            "Real-Time Collaborative Document Canvas with WebSockets, CRDTs, and Redis Pub/Sub",
            "Multi-Tenant SaaS Platform with Role-Based Access Control (RBAC), Stripe Billing, and Docker Compose",
            "High-Performance E-Commerce Microservices Engine with PostgreSQL, Kafka Event Bus, and Next.js SSR"
        ],
        "weekly_milestones": [
            {"week": 1, "title": "Modern JavaScript (ES6+), TypeScript & DOM", "desc": "Async/await, closures, prototypical inheritance, TypeScript interfaces, and responsive CSS.", "phase": "Phase 1: Foundations"},
            {"week": 2, "title": "Single Page Applications with React & Next.js", "desc": "Custom React hooks, state management (Zustand/Redux), Server Components, and SSR.", "phase": "Phase 1: Foundations"},
            {"week": 3, "title": "Backend Microservices with Node.js & FastAPI", "desc": "Express/FastAPI routing, schema validation (Pydantic/Zod), middleware, and error handling.", "phase": "Phase 2: Backend & APIs"},
            {"week": 4, "title": "Relational Database Modeling & PostgreSQL", "desc": "Third normal form (3NF), composite indexing, connection pooling, and complex SQL joins.", "phase": "Phase 2: Backend & APIs"},
            {"week": 5, "title": "Authentication, OAuth2 & Enterprise Security", "desc": "JWT access/refresh tokens, bcrypt hashing, CORS configuration, and OWASP Top 10 defenses.", "phase": "Phase 3: Security & Scale"},
            {"week": 6, "title": "In-Memory Caching & Distributed Message Queues", "desc": "Redis caching strategies (Cache-Aside, Write-Through), rate limiting, and BullMQ/Celery workers.", "phase": "Phase 3: Security & Scale"},
            {"week": 7, "title": "Docker Containers & Automated CI/CD Pipelines", "desc": "Multi-stage Docker builds, GitHub Actions automated testing, and zero-downtime cloud deploy.", "phase": "Phase 4: Cloud & Deployment"},
            {"week": 8, "title": "System Architecture, Portfolio & Mock Technical Viva", "desc": "Horizontal vs vertical scaling, load balancers, database sharding, and interview readiness.", "phase": "Phase 4: Cloud & Deployment"}
        ]
    },
    {
        "id": "cloud_devops_engineer",
        "title": "Cloud Architect, DevOps & Site Reliability Engineer",
        "category": "Infrastructure & Cloud",
        "icon": "cloud",
        "job_security_score": 95,
        "job_security_tier": "Ultra-High AI Resilience",
        "ai_resilience_reason": "Live infrastructure outages, distributed networking, multi-cloud fault tolerance, and zero-downtime deployments carry mission-critical financial risk that companies never entrust to automated AI bots.",
        "faang_hiring_tier": "Tier 1: Google Cloud, AWS, Microsoft Azure, Cloudflare, Netflix",
        "salary_range": "$115,000 - $180,000 / INR 14 - 34 LPA",
        "salary_india": "INR 14 - 34 LPA",
        "salary_us": "$115,000 - $180,000",
        "growth_outlook": "+30% (Critical Enterprise Dependency)",
        "description": "Automates multi-cloud architectures, Kubernetes microservices clusters, Infrastructure-as-Code (Terraform), and ensures 99.999% platform uptime.",
        "core_skills": ["Linux", "AWS / Azure / GCP", "Docker", "Kubernetes", "Terraform", "CI/CD", "Bash/Python", "Prometheus", "Git", "Networking"],
        "recommended_certs": ["Certified Kubernetes Administrator (CKA)", "AWS Certified Solutions Architect", "HashiCorp Certified Terraform Associate"],
        "interview_focus": "Linux Kernel Internals, TCP/IP & DNS Troubleshooting, Kubernetes Scheduling, Terraform State Drift, Incident Post-Mortems",
        "hero_projects": [
            "Production-Grade Kubernetes Cluster (EKS/GKE) with Ingress-NGINX, Cert-Manager, and Auto-Scaling (HPA)",
            "Complete Multi-Region AWS Infrastructure Provisioned via Reusable Terraform Modules",
            "Full Observability Stack with Prometheus, Grafana Alerting, and Distributed OpenTelemetry Tracing"
        ],
        "weekly_milestones": [
            {"week": 1, "title": "Linux Systems Administration & Shell Automation", "desc": "Process signals, user permissions, networking tools (netstat, curl, dig), and robust Bash scripts.", "phase": "Phase 1: Foundations"},
            {"week": 2, "title": "Docker Internals & Container Security", "desc": "Namespaces, cgroups, multi-stage production Dockerfiles, non-root users, and vulnerability scanning.", "phase": "Phase 1: Foundations"},
            {"week": 3, "title": "AWS / GCP Core Cloud Architecture", "desc": "VPC subnets, internet gateways, security groups, IAM least-privilege roles, and S3 object storage.", "phase": "Phase 2: Cloud Infrastructure"},
            {"week": 4, "title": "Infrastructure-as-Code with Terraform", "desc": "HCL syntax, remote S3 state backends with DynamoDB locking, variable maps, and modular code.", "phase": "Phase 2: Cloud Infrastructure"},
            {"week": 5, "title": "Kubernetes Architecture & Cluster Administration", "desc": "Control plane components, Pods, Deployments, Services, ConfigMaps, Secrets, and persistent volumes.", "phase": "Phase 3: Orchestration"},
            {"week": 6, "title": "Continuous Integration & GitOps Delivery", "desc": "GitHub Actions / GitLab CI pipelines, automated linting, test suites, and ArgoCD declarative sync.", "phase": "Phase 3: Orchestration"},
            {"week": 7, "title": "Cloud Observability, SRE & Incident Management", "desc": "Prometheus metric scraping, Grafana dashboards, PagerDuty integration, and SLA/SLO definition.", "phase": "Phase 4: SRE & Reliability"},
            {"week": 8, "title": "Chaos Engineering & Disaster Recovery Drills", "desc": "Simulating node failures, region failovers, backup restoration protocols, and architecture reviews.", "phase": "Phase 4: SRE & Reliability"}
        ]
    },
    {
        "id": "data_engineer",
        "title": "Data Engineering & Big Data Systems",
        "category": "Data & Distributed Systems",
        "icon": "database",
        "job_security_score": 94,
        "job_security_tier": "Ultra-High AI Resilience",
        "ai_resilience_reason": "AI models are completely starved without clean, distributed data pipelines. Streaming petabyte-scale data lakes with Kafka, Spark, and Snowflake requires deep human data governance and systems engineering.",
        "faang_hiring_tier": "Tier 1: Snowflake, Databricks, Uber, Airbnb, Meta, Amazon",
        "salary_range": "$115,000 - $175,000 / INR 13 - 32 LPA",
        "salary_india": "INR 13 - 32 LPA",
        "salary_us": "$115,000 - $175,000",
        "growth_outlook": "+32% (Rapid Expansion with AI boom)",
        "description": "Builds high-throughput distributed data pipelines, streaming architectures with Apache Kafka & Spark, and cloud data warehouses with Snowflake.",
        "core_skills": ["Python", "SQL", "Apache Spark", "Apache Kafka", "Airflow", "Snowflake / BigQuery", "Data Modeling", "Docker", "Linux"],
        "recommended_certs": ["Databricks Certified Data Engineer Associate", "Google Cloud Professional Data Engineer", "Snowflake SnowPro Core"],
        "interview_focus": "Distributed Joins (Broadcast vs Shuffle), Data Lakehouse Architecture (Delta/Parquet), Streaming Watermarking, Advanced SQL CTEs",
        "hero_projects": [
            "Real-Time Financial Transaction Anomaly Detection Pipeline with Apache Kafka & PySpark Streaming",
            "Automated ETL Lakehouse with Apache Airflow, dbt (Data Build Tool), and Snowflake Data Warehouse",
            "Petabyte-Scale Batch Processing Architecture using Apache Iceberg, AWS Glue, and Athena"
        ],
        "weekly_milestones": [
            {"week": 1, "title": "Advanced SQL & Relational Analytical Modeling", "desc": "Window functions (ROW_NUMBER, LEAD/LAG), CTEs, Kimball Star & Snowflake Dimensional Schemas.", "phase": "Phase 1: Foundations"},
            {"week": 2, "title": "Python for Data Engineering & Storage Formats", "desc": "Data manipulation with PyArrow, Parquet columnar storage, partitioning, and compression codecs.", "phase": "Phase 1: Foundations"},
            {"week": 3, "title": "Distributed Computing with Apache Spark", "desc": "Spark DAG execution, RDDs vs DataFrames, Shuffle partitions, Catalyst optimizer, and memory tuning.", "phase": "Phase 2: Distributed Processing"},
            {"week": 4, "title": "Cloud Warehouses with Snowflake & BigQuery", "desc": "Virtual warehouses, clustering keys, zero-copy cloning, time travel, and role-based data masking.", "phase": "Phase 2: Distributed Processing"},
            {"week": 5, "title": "Data Pipeline Orchestration with Apache Airflow", "desc": "Writing Python DAGs, Sensors, Bash/Python Operators, backfills, retries, and task dependencies.", "phase": "Phase 3: Pipeline Engineering"},
            {"week": 6, "title": "Streaming Event Architecture with Apache Kafka", "desc": "Producer/Consumer APIs, Kafka brokers, consumer groups, offsets, schemas with Avro, and KSQL.", "phase": "Phase 3: Pipeline Engineering"},
            {"week": 7, "title": "Data Transformation & CI/CD with dbt", "desc": "Modelling transformations in dbt, automated data quality testing, documentation, and lineage graphs.", "phase": "Phase 4: Production & Scale"},
            {"week": 8, "title": "Data Governance, Security & End-to-End Capstone", "desc": "GDPR compliance, access audits, system benchmark latency tests, and interview portfolio deck.", "phase": "Phase 4: Production & Scale"}
        ]
    },
    {
        "id": "cybersecurity_analyst",
        "title": "Cybersecurity, Penetration Testing & AppSec Defense",
        "category": "Security & Defense",
        "icon": "shield-halved",
        "job_security_score": 95,
        "job_security_tier": "Ultra-High AI Resilience",
        "ai_resilience_reason": "Cybersecurity is an adversarial arms race. As attackers use AI to generate zero-day exploits, organizations urgently require ethical hackers and security engineers to defend human-in-the-loop perimeters.",
        "faang_hiring_tier": "Tier 1: CrowdStrike, Palo Alto Networks, Google Mandiant, Microsoft Security, Defense Sector",
        "salary_range": "$110,000 - $170,000 / INR 12 - 30 LPA",
        "salary_india": "INR 12 - 30 LPA",
        "salary_us": "$110,000 - $170,000",
        "growth_outlook": "+35% (Massive Critical Shortage)",
        "description": "Secures enterprise infrastructure, discovers zero-day application vulnerabilities, performs ethical penetration testing, and coordinates incident defense.",
        "core_skills": ["Network Security", "Ethical Hacking", "Python/Bash", "Linux", "SIEM (Splunk)", "Cryptography", "Penetration Testing", "Burp Suite", "OWASP Top 10"],
        "recommended_certs": ["CompTIA Security+", "Offensive Security Certified Professional (OSCP)", "Certified Ethical Hacker (CEH)"],
        "interview_focus": "TCP Handshakes & Packet Dumps (Wireshark), OWASP Top 10 Exploitation & Remediations, Public Key Cryptography, Incident Triage",
        "hero_projects": [
            "Comprehensive Web Application Security Audit & Exploit Reproduction for OWASP Top 10 Vulnerabilities",
            "Automated Vulnerability Scanner & Subdomain Enumerator Tool Built in Python & Bash",
            "Enterprise Threat Detection Lab with Splunk SIEM, Snort IDS, and Automated Firewall Alerting"
        ],
        "weekly_milestones": [
            {"week": 1, "title": "Network Protocols & Packet Capture Analysis", "desc": "OSI 7 layers, TCP/UDP packet headers, Wireshark traffic inspection, DNS hijacking, and ARP spoofing.", "phase": "Phase 1: Foundations"},
            {"week": 2, "title": "Linux Security & System Hardening", "desc": "iptables/ufw firewalls, SSH key security, least privilege accounts, sudo rules, and auditd log analysis.", "phase": "Phase 1: Foundations"},
            {"week": 3, "title": "Applied Cryptography & PKI Architectures", "desc": "AES-256 symmetric encryption, RSA asymmetric key pairs, SHA-256 hashing, SSL/TLS handshakes, and salts.", "phase": "Phase 2: Security Mechanics"},
            {"week": 4, "title": "Web Application Penetration Testing (OWASP Top 10)", "desc": "SQL injection payloads, XSS bypasses, CSRF tokens, SSRF, and intercepting proxies with Burp Suite.", "phase": "Phase 2: Security Mechanics"},
            {"week": 5, "title": "Network Reconnaissance & Vulnerability Assessment", "desc": "Port scanning techniques with Nmap, automated vulnerability audits with Nessus, and CVE mapping.", "phase": "Phase 3: Active Defense"},
            {"week": 6, "title": "SIEM Analytics & Threat Detection with Splunk", "desc": "Log ingestion, search processing language (SPL), anomaly detection rules, and incident triage alerts.", "phase": "Phase 3: Active Defense"},
            {"week": 7, "title": "Incident Response, Malware Triage & Forensics", "desc": "Memory dump extraction with Volatility, disk forensic analysis, and creating post-mortem incident reports.", "phase": "Phase 4: Operations & Compliance"},
            {"week": 8, "title": "Security Frameworks (NIST/ISO 27001) & OSCP/Security+ Prep", "desc": "Compliance audits, penetration test reporting, red vs blue team trade-offs, and viva examination prep.", "phase": "Phase 4: Operations & Compliance"}
        ]
    },
    {
        "id": "systems_embedded_engineer",
        "title": "Low-Level Systems, Embedded & OS Kernel Engineer",
        "category": "Systems & Hardware",
        "icon": "microchip",
        "job_security_score": 97,
        "job_security_tier": "Maximum AI Resilience (Top 1%)",
        "ai_resilience_reason": "Direct pointer arithmetic, bare-metal hardware registers, real-time interrupt handlers, GPU kernels (CUDA), and OS kernel patches require extreme hardware context that LLMs cannot safely verify or run.",
        "faang_hiring_tier": "Tier 1: Nvidia, Apple, Qualcomm, AMD, Tesla Autopilot, Intel",
        "salary_range": "$120,000 - $190,000 / INR 15 - 40 LPA",
        "salary_india": "INR 15 - 40 LPA",
        "salary_us": "$120,000 - $190,000",
        "growth_outlook": "+28% (Severe Scarcity of Engineers)",
        "description": "Programs bare-metal microcontrollers, writes high-performance C/C++ and Rust software, builds custom Linux kernel modules, and optimizes GPU compute kernels.",
        "core_skills": ["C / C++", "Rust", "Linux Kernel", "Operating Systems", "Computer Architecture", "Data Structures", "GDB Debugging", "Assembly", "RTOS"],
        "recommended_certs": ["Linux Foundation Certified System Administrator", "Arm Embedded Systems Certificate"],
        "interview_focus": "Virtual Memory & Page Tables, Cache Locality (L1/L2/L3), Mutex/Deadlocks, Memory Alignment, C++ Move Semantics & RAII",
        "hero_projects": [
            "Custom Unix-Like Shell with Process Spawning, Piping, Signal Handlers, and Job Control in C",
            "Bare-Metal ARM Cortex Microcontroller Sensor Driver & FreeRTOS Multi-Tasking Scheduler",
            "High-Throughput Concurrent Memory Allocator with Memory Pooling & Thread Caching in Rust"
        ],
        "weekly_milestones": [
            {"week": 1, "title": "C Systems Programming & Memory Model", "desc": "Pointers, pointer arithmetic, dynamic heap memory (malloc/free), stack frames, and struct padding.", "phase": "Phase 1: Foundations"},
            {"week": 2, "title": "Modern C++ (C++17/20) & RAII Principles", "desc": "Smart pointers (`unique_ptr`, `shared_ptr`), move semantics, rvalue references, and template metaprogramming.", "phase": "Phase 1: Foundations"},
            {"week": 3, "title": "Operating Systems Internals & POSIX APIs", "desc": "Process fork/exec, thread creation (`pthread`), mutex locks, semaphores, condition variables, and signals.", "phase": "Phase 2: Kernel & Memory"},
            {"week": 4, "title": "Memory Management & File Systems", "desc": "Virtual memory, paging tables, page replacement algorithms, and inode-based file system design.", "phase": "Phase 2: Kernel & Memory"},
            {"week": 5, "title": "Rust for Safe High-Performance Systems", "desc": "Ownership, borrow checker, lifecycles, concurrency safety without data races, and unsafe blocks.", "phase": "Phase 3: Modern Systems"},
            {"week": 6, "title": "Real-Time Operating Systems (RTOS) & Drivers", "desc": "Preemptive scheduling, priority inversion solutions (priority inheritance), and UART/SPI/I2C protocols.", "phase": "Phase 3: Modern Systems"},
            {"week": 7, "title": "Assembly Basics, GDB & Performance Profiling", "desc": "x86-64 assembly instructions, disassembly, Valgrind memory leak inspection, and `perf` CPU profiling.", "phase": "Phase 4: Hardware & Optimization"},
            {"week": 8, "title": "Linux Kernel Module Development & Portfolio", "desc": "Character device drivers, kernel space vs user space communication, and senior systems interview prep.", "phase": "Phase 4: Hardware & Optimization"}
        ]
    },
    {
        "id": "mobile_engineer",
        "title": "Mobile Software Engineer (iOS & Android)",
        "category": "Client Applications",
        "icon": "mobile-screen-button",
        "job_security_score": 90,
        "job_security_tier": "High AI Resilience",
        "ai_resilience_reason": "Device sensor constraints, offline sync state machines, fluid multi-touch animations, and app-store compliance require nuanced human testing and native platform mastery.",
        "faang_hiring_tier": "Tier 1: Apple, Uber, Spotify, Meta (Instagram/WhatsApp), DoorDash",
        "salary_range": "$100,000 - $160,000 / INR 11 - 26 LPA",
        "salary_india": "INR 11 - 26 LPA",
        "salary_us": "$100,000 - $160,000",
        "growth_outlook": "+24% (Billions of Daily Smart Device Users)",
        "description": "Engineers native and cross-platform mobile apps for iOS and Android using Swift, Kotlin, Flutter, or React Native with smooth 60fps animations.",
        "core_skills": ["Flutter / React Native", "Kotlin / Swift", "Mobile UI/UX", "REST APIs", "SQLite / Room", "State Management", "Git", "App Store Deploy"],
        "recommended_certs": ["Google Associate Android Developer", "Meta React Native Specialization"],
        "interview_focus": "Mobile Lifecycle States, Offline Caching Strategy, Memory Leaks in Views, Gesture Response & Animation Frames",
        "hero_projects": [
            "Cross-Platform FinTech Expense Tracker with Offline SQLite Sync, Biometric Auth, and Push Notifications",
            "Real-Time Location & Geofencing Food Delivery App with Google Maps SDK and WebSockets",
            "Native Swift / SwiftUI Music Streaming Player with Background Audio Playback and CoreData Caching"
        ],
        "weekly_milestones": [
            {"week": 1, "title": "Mobile Programming Foundations (Dart/Kotlin/Swift)", "desc": "Language syntax, functional idioms, null safety, asynchronous futures, and collection streams.", "phase": "Phase 1: Foundations"},
            {"week": 2, "title": "Declarative UI Frameworks (Flutter / Jetpack / SwiftUI)", "desc": "Widget/View trees, responsive flex layouts, themes, typography, and interactive button inputs.", "phase": "Phase 1: Foundations"},
            {"week": 3, "title": "Architectural Patterns & State Management", "desc": "MVVM / BLoC / Provider architectures, immutable states, and separating UI from business logic.", "phase": "Phase 2: Architecture & Data"},
            {"week": 4, "title": "Local Persistence & Offline-First Strategy", "desc": "SQLite relational storage with Room/Drift, key-value preferences, and background data synchronization.", "phase": "Phase 2: Architecture & Data"},
            {"week": 5, "title": "REST API Integration & Network Resilience", "desc": "HTTP client interceptors, JSON serialization, automatic retry logic, and network connection listeners.", "phase": "Phase 3: Hardware & Device APIs"},
            {"week": 6, "title": "Native Hardware Access & Background Tasks", "desc": "GPS location tracking, camera capture, push notifications (FCM/APNs), and background workers.", "phase": "Phase 3: Hardware & Device APIs"},
            {"week": 7, "title": "Animations, Performance & Memory Profiling", "desc": "Fluid 60fps transitions, avoiding layout re-renders, profiling memory leaks with Android Studio / Xcode.", "phase": "Phase 4: Release & Portfolio"},
            {"week": 8, "title": "CI/CD Fastlane, App Store Publishing & Mock Viva", "desc": "Automated code signing, TestFlight distribution, Google Play store guidelines, and interview questions.", "phase": "Phase 4: Release & Portfolio"}
        ]
    },
    {
        "id": "fintech_quant_engineer",
        "title": "Quantitative Software Engineer & FinTech Systems",
        "category": "FinTech & High-Frequency Systems",
        "icon": "arrow-trend-up",
        "job_security_score": 96,
        "job_security_tier": "Ultra-High AI Resilience",
        "ai_resilience_reason": "Microsecond algorithmic trading pipelines, sub-millisecond execution, market microstructure, and high-stakes regulatory auditing require elite mathematical and systems rigor.",
        "faang_hiring_tier": "Tier 1: Jane Street, Citadel, Jump Trading, Goldman Sachs, Bloomberg, Two Sigma",
        "salary_range": "$140,000 - $240,000 / INR 22 - 55 LPA",
        "salary_india": "INR 22 - 55 LPA",
        "salary_us": "$140,000 - $240,000",
        "growth_outlook": "+31% (Extremely High Compensation & Prestige)",
        "description": "Architects ultra-low latency order matching engines, automated trading strategies, algorithmic risk engines, and financial data backtesters.",
        "core_skills": ["C++", "Python", "Algorithms & DSA", "Time Series Analysis", "Multi-Threading", "Low Latency Networking", "SQL", "Statistics"],
        "recommended_certs": ["CQF (Certificate in Quantitative Finance)", "CFA Investment Foundations"],
        "interview_focus": "Order Book Data Structures (B-Trees / Limit Order Book), Probability & Expected Value, Lock-Free Concurrency, CPU Cache Tuning",
        "hero_projects": [
            "Ultra-Low Latency In-Memory Limit Order Book Matching Engine in C++ with Lock-Free Ring Buffers",
            "Algorithmic Trading Backtesting Engine with Real-Time Slippage Modeling and Monte Carlo Risk Analysis",
            "High-Throughput Financial Tick Ingestion System with Zero-Copy Deserialization and Redis Stream Caching"
        ],
        "weekly_milestones": [
            {"week": 1, "title": "Probability, Statistics & Stochastic Calculus", "desc": "Random walks, Gaussian distributions, Bayes' Theorem, Sharpe ratios, and variance calculations.", "phase": "Phase 1: Math & Markets"},
            {"week": 2, "title": "Financial Market Microstructure & Order Types", "desc": "Bid-Ask spreads, market makers, Limit orders, Market orders, order books, and exchange protocols (FIX).", "phase": "Phase 1: Math & Markets"},
            {"week": 3, "title": "High-Performance Modern C++ for Finance", "desc": "Custom allocators, zero-cost abstractions, avoiding heap allocation in hot paths, and bit manipulation.", "phase": "Phase 2: Low-Latency Code"},
            {"week": 4, "title": "Lock-Free Concurrency & Multi-Threading", "desc": "Atomic operations, memory barriers (`std::memory_order`), lock-free ring buffers, and thread pinning.", "phase": "Phase 2: Low-Latency Code"},
            {"week": 5, "title": "Time Series Financial Data Modeling with Python", "desc": "Pandas vectorized backtests, Bollinger Bands, Moving Average Convergence Divergence (MACD), and ARIMA.", "phase": "Phase 3: Quantitative Modeling"},
            {"week": 6, "title": "Building a Fast Limit Order Book (LOB)", "desc": "Double-linked lists, binary search tree price levels, constant-time order cancellations, and executions.", "phase": "Phase 3: Quantitative Modeling"},
            {"week": 7, "title": "Risk Management & Monte Carlo Simulations", "desc": "Value-at-Risk (VaR), stress testing portfolios under extreme volatility, and maximum drawdown metrics.", "phase": "Phase 4: Production & Defense"},
            {"week": 8, "title": "Benchmarking, Microsecond Profiling & Quant Interviews", "desc": "Google Benchmark analysis, hardware cache miss reduction, mental math drills, and mock quant interviews.", "phase": "Phase 4: Production & Defense"}
        ]
    },
    {
        "id": "technical_product_manager",
        "title": "Technical Product Manager (TPM / APM)",
        "category": "Product & Engineering Leadership",
        "icon": "chess-knight",
        "job_security_score": 92,
        "job_security_tier": "High AI Resilience",
        "ai_resilience_reason": "Synthesizing executive stakeholder priorities, negotiating engineering trade-offs, empathetic user research, and strategic vision cannot be automated by algorithms.",
        "faang_hiring_tier": "Tier 1: Google (APM Program), Microsoft, Uber, Stripe, Amazon, LinkedIn",
        "salary_range": "$115,000 - $185,000 / INR 16 - 36 LPA",
        "salary_india": "INR 16 - 36 LPA",
        "salary_us": "$115,000 - $185,000",
        "growth_outlook": "+25% (High Executive Influence)",
        "description": "Bridges engineering, business strategy, and UX design to guide software products from customer discovery to market-leading execution.",
        "core_skills": ["System Architecture", "Product Strategy", "Agile / Scrum", "Data Analytics & SQL", "Roadmapping", "User Research", "API Design", "A/B Testing"],
        "recommended_certs": ["Certified Scrum Product Owner (CSPO)", "Google Project Management Professional"],
        "interview_focus": "Product Design Questions ('Design an alarm for the blind'), Metric Estimation (Fermi problems), Tech Trade-offs, Stakeholder Conflict Resolution",
        "hero_projects": [
            "Complete Product Requirement Document (PRD) & Interactive Prototype for an AI Study Planner with KPI Metrics",
            "Comprehensive Competitive Market Analysis & GTM (Go-To-Market) Strategy for Developer Tools",
            "Controlled A/B Experimentation Plan with Statistical Power Calculations and Funnel Drop-off Analysis"
        ],
        "weekly_milestones": [
            {"week": 1, "title": "Product Discovery & Customer Empathy Research", "desc": "User interviews, identifying friction points, jobs-to-be-done (JTBD) framework, and persona creation.", "phase": "Phase 1: Strategy & Discovery"},
            {"week": 2, "title": "Technical Literacy for PMs: APIs, Microservices & Data", "desc": "Reading API documentation, database schemas, latency vs throughput trade-offs, and cloud cost models.", "phase": "Phase 1: Strategy & Discovery"},
            {"week": 3, "title": "Crafting High-Impact Product Requirements Documents (PRDs)", "desc": "Problem statements, user stories, acceptance criteria, non-functional constraints, and wireframing.", "phase": "Phase 2: Execution & Roadmaps"},
            {"week": 4, "title": "Agile Sprint Planning & Cross-Functional Prioritization", "desc": "RICE scoring framework (Reach, Impact, Confidence, Effort), MoSCoW method, and managing backlog debt.", "phase": "Phase 2: Execution & Roadmaps"},
            {"week": 5, "title": "Data-Driven Decision Making & SQL Analytics", "desc": "Cohort retention curves, churn calculations, conversion funnels, and querying event logs with SQL.", "phase": "Phase 3: Metrics & Experiments"},
            {"week": 6, "title": "Experimentation Design & A/B Testing Best Practices", "desc": "Null hypothesis, sample size estimation, avoiding p-hacking, and interpreting multi-variant test lifts.", "phase": "Phase 3: Metrics & Experiments"},
            {"week": 7, "title": "Go-to-Market Strategy (GTM) & Launch Readiness", "desc": "Pricing tier models, rollout flags, customer success enablement, and post-launch health dashboards.", "phase": "Phase 4: Leadership & Portfolio"},
            {"week": 8, "title": "Executive Presentation, Portfolio Showcase & PM Case Rounds", "desc": "Pitching to leadership, handling mock design questions, case study interviews, and viva defense.", "phase": "Phase 4: Leadership & Portfolio"}
        ]
    },
    {
        "id": "game_3d_graphics_engineer",
        "title": "Game Development & 3D Real-Time Graphics",
        "category": "Interactive Media & Simulation",
        "icon": "gamepad",
        "job_security_score": 93,
        "job_security_tier": "High AI Resilience",
        "ai_resilience_reason": "Real-time GPU shader math (HLSL/GLSL), custom physics engine spatial partitioning, and 120fps frame-budget optimization require intricate visual judgment and hardware synchronization.",
        "faang_hiring_tier": "Tier 1: Epic Games, Unity, Sony PlayStation, Rockstar Games, EA, Riot Games",
        "salary_range": "$100,000 - $165,000 / INR 12 - 28 LPA",
        "salary_india": "INR 12 - 28 LPA",
        "salary_us": "$100,000 - $165,000",
        "growth_outlook": "+27% (Expanding into Virtual Simulation & VFX)",
        "description": "Builds high-performance 3D game engines, real-time shaders, physics simulations, and interactive gameplay mechanics using C++ and Unreal Engine 5.",
        "core_skills": ["C++", "Unreal Engine 5 / Unity", "3D Math & Vectors", "Shaders (HLSL/GLSL)", "Physics Engines", "Data Structures", "Animation Systems"],
        "recommended_certs": ["Unity Certified Professional Programmer", "Epic Games Unreal Engine Foundations"],
        "interview_focus": "3D Linear Algebra (Quaternions, Dot/Cross products), Scene Graph Traversal, Spatial Partitioning (Octrees/BVH), GPU Draw Calls",
        "hero_projects": [
            "Fully Playable 3D Action RPG Prototype in Unreal Engine 5 with Custom C++ Combat Ability System",
            "Real-Time OpenGL / DirectX 12 Graphics Engine with Deferred Rendering and Custom PBR Shaders",
            "Rigid-Body Physics Simulation with Collision Detection (GJK algorithm) and Impulse Resolution in C++"
        ],
        "weekly_milestones": [
            {"week": 1, "title": "3D Mathematics for Computer Graphics", "desc": "Vectors, matrices, dot products, cross products, transformation matrices, and quaternion rotations.", "phase": "Phase 1: Math & Graphics"},
            {"week": 2, "title": "Graphics Pipeline Architecture & OpenGL / Vulkan", "desc": "Vertex shaders, fragment shaders, rasterization, depth testing, framebuffers, and draw calls.", "phase": "Phase 1: Math & Graphics"},
            {"week": 3, "title": "Unreal Engine 5 Architecture & C++ Gameplay", "desc": "Actors, Components, Pawn possession, GameMode, and garbage collection mechanisms in Unreal C++.", "phase": "Phase 2: Game Systems"},
            {"week": 4, "title": "Physics Simulations & Spatial Partitioning", "desc": "Broad-phase vs narrow-phase collision detection, AABB bounding boxes, Octrees, and raycasting.", "phase": "Phase 2: Game Systems"},
            {"week": 5, "title": "Custom Shaders & Physically-Based Rendering (PBR)", "desc": "Albedo, metallic, roughness, normal mapping, and post-processing screen-space effects (bloom/ambient).", "phase": "Phase 3: Real-Time Rendering"},
            {"week": 6, "title": "Character Animation, State Machines & Inverse Kinematics", "desc": "Skeletal meshes, blend spaces, state machine transitions, and dynamic foot IK adjustments.", "phase": "Phase 3: Real-Time Rendering"},
            {"week": 7, "title": "Memory Optimization & Frame Budget Profiling", "desc": "Reducing draw calls via instanced rendering, LOD (Level of Detail), Unreal Insights, and GPU profiling.", "phase": "Phase 4: Polish & Portfolio"},
            {"week": 8, "title": "Playable Game Build, Video Showcase & Viva Presentation", "desc": "Packaging standalone executables, gameplay trailer recording, GitHub repo docs, and technical interview.", "phase": "Phase 4: Polish & Portfolio"}
        ]
    }
]

# Attach structured role packages to every career profile
for _cp in CAREER_PROFILES:
    _cp["packages"] = ROLE_PACKAGES.get(_cp["id"], {
        "intern_stipend_inr": "INR 30K - 80K / mo",
        "intern_stipend_usd": "$5,000 - $8,000 / mo",
        "fresher_inr": "INR 8 - 14 LPA",
        "fresher_min_lpa": 8.0,
        "fresher_max_lpa": 14.0,
        "mid_inr": "INR 16 - 28 LPA",
        "mid_min_lpa": 16.0,
        "mid_max_lpa": 28.0,
        "senior_inr": "INR 30 - 55+ LPA",
        "senior_min_lpa": 30.0,
        "senior_max_lpa": 55.0,
        "fresher_usd": "$95K - $130K",
        "fresher_min_usd": 95,
        "fresher_max_usd": 130,
        "mid_usd": "$130K - $175K",
        "mid_min_usd": 130,
        "mid_max_usd": 175,
        "senior_usd": "$180K - $260K+",
        "senior_min_usd": 180,
        "senior_max_usd": 260,
        "perk_highlights": "Performance Bonus + Stock Options",
        "top_recruiters_india": ["Google", "Microsoft", "Amazon"]
    })

# Quick lookup map by career ID
CAREER_MAP = {c["id"]: c for c in CAREER_PROFILES}

# ==============================================================================
# ML CAREER MATCHING & SIMILARITY ENGINE (Slide 5: Steps 2 & 3)
# ==============================================================================
def analyze_career_match(profile_data):
    """
    Executes the ML Workflow (Slide 5):
    - Cleans student skills, interests, marks, and preferences.
    - Constructs normalized feature vectors.
    - Computes similarity & matching scores across ALL 10 modern tech career profiles.
    - Computes exact skill gaps count and returns sorted results with rich industry context.
    """
    raw_skills = profile_data.get("skills", [])
    if isinstance(raw_skills, str):
        skills = [s.strip().lower() for s in raw_skills.split(',') if s.strip()]
    else:
        skills = [s.strip().lower() for s in raw_skills]

    raw_interests = profile_data.get("interests", [])
    if isinstance(raw_interests, str):
        interests = [i.strip().lower() for i in raw_interests.split(',') if i.strip()]
    else:
        interests = [i.strip().lower() for i in raw_interests]

    try:
        marks = float(profile_data.get("marks_percentage", 85.0))
    except (ValueError, TypeError):
        marks = 85.0

    try:
        coding_rating = int(profile_data.get("coding_comfort", 8))
    except (ValueError, TypeError):
        coding_rating = 8

    try:
        math_rating = int(profile_data.get("math_comfort", 8))
    except (ValueError, TypeError):
        math_rating = 8

    exp_level = profile_data.get("experience_level", "Intermediate")

    scored_careers = []

    for career in CAREER_PROFILES:
        score = 50.0  # Base prior

        # 1. Skill Overlap Matching (Core algorithmic weight: 35%)
        career_skills_lower = [s.lower() for s in career["core_skills"]]
        matched = []
        for cs in career["core_skills"]:
            cs_lower = cs.lower()
            if any(us in cs_lower or cs_lower in us for us in skills):
                matched.append(cs)

        missing = [s for s in career["core_skills"] if s not in matched]
        skill_overlap_ratio = len(matched) / max(len(career["core_skills"]), 1)
        score += skill_overlap_ratio * 35.0

        # 2. Domain & Interest Vector Alignment (Weight: 15%)
        cid = career["id"]
        category_lower = career["category"].lower()
        title_lower = career["title"].lower()

        if any(term in " ".join(interests) for term in [cid.replace('_', ' '), category_lower[:10]]):
            score += 10.0

        for user_int in interests:
            if user_int in title_lower or user_int in category_lower:
                score += 5.0
                break

        # Specific domain alignment boosts:
        if cid == "ai_ml_engineer":
            if any(k in interests for k in ["artificial intelligence", "machine learning", "deep learning", "ai", "data science"]):
                score += 8.0
            if math_rating >= 7:
                score += 4.0
        elif cid == "fullstack_engineer":
            if any(k in interests for k in ["web development", "software development", "building apps", "frontend", "backend"]):
                score += 8.0
            if coding_rating >= 7:
                score += 4.0
        elif cid == "cloud_devops_engineer":
            if any(k in interests for k in ["cloud computing", "devops", "systems", "automation", "infrastructure"]):
                score += 8.0
        elif cid == "cybersecurity_analyst":
            if any(k in interests for k in ["cybersecurity", "ethical hacking", "security", "networking"]):
                score += 8.0
        elif cid == "systems_embedded_engineer":
            if any(k in interests for k in ["operating systems", "embedded", "c++", "rust", "hardware", "systems"]):
                score += 8.0
            if coding_rating >= 8:
                score += 4.0
        elif cid == "fintech_quant_engineer":
            if any(k in interests for k in ["finance", "trading", "fintech", "algorithms", "math"]):
                score += 8.0
            if math_rating >= 8:
                score += 5.0
        elif cid == "data_engineer":
            if any(k in interests for k in ["data engineering", "big data", "data analytics", "sql", "databases"]):
                score += 8.0
        elif cid == "mobile_engineer":
            if any(k in interests for k in ["mobile", "android", "ios", "apps", "flutter"]):
                score += 8.0
        elif cid == "game_3d_graphics_engineer":
            if any(k in interests for k in ["gaming", "game development", "3d", "graphics", "unreal"]):
                score += 8.0
        elif cid == "technical_product_manager":
            if any(k in interests for k in ["product management", "leadership", "management", "strategy"]):
                score += 8.0

        # 3. Academic Marks & Experience Level Boost
        if marks >= 85:
            score += 3.0
        if exp_level == "Pro":
            score += 2.0
        elif exp_level == "Beginner" and len(matched) <= 2:
            score = max(score, 65.0)  # Encourage beginners with viable entry path

        # Bound score between 60% and 97%
        final_match_pct = int(min(max(score, 60), 97))

        scored_careers.append({
            "profile": career,
            "match_percentage": final_match_pct,
            "matched_skills": matched,
            "missing_skills": missing,
            "skill_gaps_count": len(missing),
            "job_security_score": career["job_security_score"],
            "job_security_tier": career["job_security_tier"],
            "ai_resilience_reason": career["ai_resilience_reason"],
            "salary_range": career["salary_range"],
            "recommendation_reason": f"Strong alignment ({final_match_pct}%) based on your coursework, technical skills ({len(matched)} matched), and passion for {career['category']}."
        })

    # Sort descending by match %
    scored_careers.sort(key=lambda x: x["match_percentage"], reverse=True)
    return scored_careers

# ==============================================================================
# FUTURE JOB SECURITY & AI RESILIENCE CALCULATOR
# ==============================================================================
def calculate_job_security_index(skills, experience_level="Intermediate", project_count=3, marks=85.0):
    """
    Evaluates how secure and AI-resilient the student's skill profile is in the tech industry.
    Returns:
    - job_security_score (0-100)
    - resilience_tier ('Ultra High', 'High', 'Moderate')
    - faang_readiness_pct
    - rationale breakdown
    - top action recommendations
    """
    skills_lower = [s.strip().lower() for s in skills]
    
    # High-leverage, AI-resilient skill pillars:
    systems_skills = {"c++", "rust", "c", "linux", "operating systems", "docker", "kubernetes", "cloud", "aws", "gcp"}
    ai_ml_core = {"pytorch", "machine learning", "tensorflow", "math", "linear algebra", "deep learning", "mlops"}
    architecture_skills = {"system design", "data structures", "algorithms", "microservices", "sql", "postgresql", "kafka"}
    security_skills = {"cybersecurity", "ethical hacking", "network security", "cryptography", "owasp"}

    matched_systems = [s for s in skills_lower if any(sys in s for sys in systems_skills)]
    matched_ai = [s for s in skills_lower if any(a in s for a in ai_ml_core)]
    matched_arch = [s for s in skills_lower if any(arc in s for arc in architecture_skills)]
    matched_sec = [s for s in skills_lower if any(sec in s for sec in security_skills)]

    base_score = 65.0
    base_score += min(len(matched_systems) * 5.0, 15.0)
    base_score += min(len(matched_ai) * 5.0, 15.0)
    base_score += min(len(matched_arch) * 4.0, 12.0)
    base_score += min(len(matched_sec) * 5.0, 10.0)

    # Experience level modifier
    if experience_level == "Pro":
        base_score += 6.0
    elif experience_level == "Beginner":
        base_score -= 3.0

    # Project experience boost
    if project_count >= 5:
        base_score += 5.0
    elif project_count >= 2:
        base_score += 3.0

    final_score = int(min(max(base_score, 62), 98))
    
    if final_score >= 90:
        tier = "Ultra-High AI Resilience"
        summary = "Your technical stack focuses on deep systems reasoning, infrastructure, or complex mathematical modeling that LLMs and AI cannot automate."
    elif final_score >= 78:
        tier = "High AI Resilience"
        summary = "Strong foundational readiness. Adding cloud orchestration (Docker/K8s) and System Design will secure top-tier job offers."
    else:
        tier = "Moderate - Level Up Needed"
        summary = "Focus on moving beyond syntax boilerplate into distributed systems, data structures, and production deployment."

    faang_readiness = int(min(max(final_score * 0.95 + (marks / 20.0), 55), 96))

    return {
        "job_security_score": final_score,
        "resilience_tier": tier,
        "faang_readiness_pct": faang_readiness,
        "summary": summary,
        "systems_mastery": len(matched_systems),
        "ai_data_mastery": len(matched_ai),
        "architecture_mastery": len(matched_arch),
        "security_mastery": len(matched_sec)
    }

# ==============================================================================
# DYNAMIC ROADMAP GENERATOR FOR ANY TECH CAREER
# ==============================================================================
def get_roadmap_for_career(career_title_or_id):
    """
    Returns the structured 8-week curriculum for any tech industry track.
    If not found, defaults to AI & ML Engineer.
    """
    target = career_title_or_id.lower().replace(" ", "_")
    matched_profile = None

    for c in CAREER_PROFILES:
        if c["id"] == target or c["title"].lower() == career_title_or_id.lower():
            matched_profile = c
            break
        if target in c["id"] or c["id"] in target:
            matched_profile = c
            break

    if not matched_profile:
        # Keyword fuzzy search
        for c in CAREER_PROFILES:
            if any(term in target for term in c["title"].lower().split()):
                matched_profile = c
                break

    if not matched_profile:
        matched_profile = CAREER_PROFILES[0]

    return {
        "career_id": matched_profile["id"],
        "career_title": matched_profile["title"],
        "milestones": matched_profile.get("weekly_milestones", [])
    }

# ==============================================================================
# FAMOUS YOUTUBE PLAYLISTS & MASTERCLASSES (CURATED REPUTABLE CHANNELS)
# ==============================================================================
FAMOUS_YOUTUBE_PLAYLISTS = [
    {
        "title": "Striver's A2Z DSA Course (Take U Forward)",
        "channel": "take U forward",
        "category": "Data Structures & Algorithms",
        "level": "Basic to Advanced",
        "videos_count": "450+ Videos / Complete Sheet",
        "url": "https://www.youtube.com/playlist?list=PLgUwDviBIf0oF6QL8m22w1hIDC1vJ_BHz",
        "description": "The gold standard for tech placements. Covers Arrays, Linked Lists, Binary Trees, Graphs, and Dynamic Programming with step-by-step intuition.",
        "badge": "Top Recommended DSA"
    },
    {
        "title": "Algorithms & Problem Solving (Abdul Bari)",
        "channel": "Abdul Bari",
        "category": "Algorithms & Problem Solving",
        "level": "Intermediate to Pro",
        "videos_count": "80+ Core Lectures",
        "url": "https://www.youtube.com/playlist?list=PLDN4rrl48XKpZkf03iYFl-O29szjTrs_O",
        "description": "Essential computer science algorithms (Divide & Conquer, Greedy, Dynamic Programming, Graph Algorithms, Backtracking) explained clearly.",
        "badge": "FAANG & Exam Favorite"
    },
    {
        "title": "Machine Learning by Andrew Ng & DeepLearning.AI",
        "channel": "DeepLearning.AI",
        "category": "AI & Machine Learning",
        "level": "Basic to Intermediate",
        "videos_count": "Full Specialization Series",
        "url": "https://www.youtube.com/playlist?list=PLkDaE6sCZn6FNC6YRfRQc_FbeQrF8BwGI",
        "description": "World-famous introductory machine learning lectures: Linear Regression, Logistic Regression, Regularization, Neural Networks, and Unsupervised Learning.",
        "badge": "Iconic Stanford Course"
    },
    {
        "title": "StatQuest with Josh Starmer: Machine Learning Playlist",
        "channel": "StatQuest with Josh Starmer",
        "category": "AI & Statistics",
        "level": "Basic to Advanced",
        "videos_count": "80+ Animated Masterclasses",
        "url": "https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF",
        "description": "Clear step-by-step visual explanations of Decision Trees, Random Forests, Gradient Boosting (XGBoost), PCA, ROC curves, and Neural Networks.",
        "badge": "Best Visual Intuition"
    },
    {
        "title": "Neural Networks: Zero to Hero & NanoGPT",
        "channel": "Andrej Karpathy (former Tesla AI / OpenAI)",
        "category": "Generative AI & Deep Learning",
        "level": "Intermediate to Pro",
        "videos_count": "Deep Architecture Series",
        "url": "https://www.youtube.com/playlist?list=PLAqhIrjkxbuWI23v9cThsA9GvCAUhRvKZ",
        "description": "Build micrograd, backpropagation, WaveNet, and a full GPT transformer from scratch in Python and PyTorch. Masterclass by top AI researcher.",
        "badge": "World's Best GenAI"
    },
    {
        "title": "Complete JavaScript & Full Stack React Course",
        "channel": "Chai aur Code (Hitesh Choudhary)",
        "category": "Full Stack Web Development",
        "level": "Basic to Intermediate",
        "videos_count": "Complete Full Stack Series",
        "url": "https://www.youtube.com/playlist?list=PLu71SKxNbfoBuX3f4EOACle2y-tRC5Q37",
        "description": "Master modern JavaScript (ES6+), DOM, async/await, React hooks, Tailwind CSS, API integration, and full stack project builds.",
        "badge": "Top Rated Web Dev"
    },
    {
        "title": "Docker & Kubernetes Complete Roadmap Bootcamp",
        "channel": "TechWorld with Nana",
        "category": "Cloud, DevOps & SRE",
        "level": "Basic to Advanced",
        "videos_count": "Comprehensive DevOps Hub",
        "url": "https://www.youtube.com/playlist?list=PLy7NrYWoggjziYQIDorlXjTvvwweTYoNC",
        "description": "Containerize full applications with Docker, write Kubernetes Pods, Deployments, Services, Ingress, and master production cloud deployment.",
        "badge": "Top Cloud & DevOps"
    },
    {
        "title": "Full Ethical Hacking & Network Penetration Testing",
        "channel": "freeCodeCamp.org / The Cyber Mentor",
        "category": "Cybersecurity & Networking",
        "level": "Basic to Intermediate",
        "videos_count": "15-Hour Complete Course",
        "url": "https://www.youtube.com/watch?v=3Kq1MIfTWCE",
        "description": "Learn Linux fundamentals, Wireshark packet capture, port scanning with Nmap, Burp Suite, and practical penetration testing.",
        "badge": "Best Practical Cyber"
    },
    {
        "title": "Modern C++ Programming: Scratch to Advanced",
        "channel": "The Cherno (ex-EA Games Engineer)",
        "category": "Low-Level Systems & Game Dev",
        "level": "Basic to Advanced",
        "videos_count": "100+ Systems Lessons",
        "url": "https://www.youtube.com/playlist?list=PLlrATfBNZ98dudnM48yfGUldqGD0S4FFb",
        "description": "The ultimate C++ guide: pointers, stack vs heap memory, smart pointers, templates, multi-threading, move semantics, and game engine internals.",
        "badge": "Best Systems & C++"
    },
    {
        "title": "System Design Primer & Scalable Architecture",
        "channel": "Gaurav Sen",
        "category": "System Design & Architecture",
        "level": "Intermediate to Pro",
        "videos_count": "FAANG System Design Series",
        "url": "https://www.youtube.com/playlist?list=PLMCXHnjXnTnvo6alSjVkgxV-VH6EPyvoX",
        "description": "Learn how to architect WhatsApp, Netflix, and Uber: caching strategies (Redis), message queues (Kafka), load balancers, and database sharding.",
        "badge": "Must Watch for L4/L5"
    }
]

# Comprehensive 3-Tier Syllabus and Curated YouTube Playlists Generator
# Designed for all 10 tech domains in the AI-Powered Student Career Study System

def get_detailed_curriculum_for_week(week_title, career_id=""):
    """
    Returns a structured 3-tier syllabus (Basic -> Intermediate -> Advanced)
    tailored to the milestone topic across all 10 tech career tracks.
    """
    wt = week_title.lower()
    cid = (career_id or "").lower()

    # 1. Math / Linear Algebra / Calculus / Probability
    if any(k in wt for k in ["math", "linear algebra", "vector", "calculus", "probability", "stochastic"]):
        return {
            "basic": [
                {"topic": "Vectors & Scalars in Python", "desc": "NumPy 1D/2D arrays, vector addition, Euclidean norm calculation, and scalar operations."},
                {"topic": "Dot Products & Geometric Projections", "desc": "Dot product formula, cosine similarity measurement, orthogonality, and hyperplanes."}
            ],
            "intermediate": [
                {"topic": "Matrix Transformations & Inversion", "desc": "Matrix multiplication, 2D/3D linear maps, determinants, and Gaussian elimination."},
                {"topic": "Multivariate Gradients & Derivatives", "desc": "Partial derivatives, Jacobian matrices, directional gradients, and loss contour optimization."}
            ],
            "advanced": [
                {"topic": "Eigenvalues & Principal Component Analysis (PCA)", "desc": "Characteristic polynomial, diagonalizing covariance matrices, and dimensionality reduction."},
                {"topic": "Singular Value Decomposition (SVD) & Stochastic Calculus", "desc": "Matrix factorization U Sigma V^T for latent embeddings, Brownian motion, and Ito's Lemma."}
            ]
        }

    # 2. DSA / Algorithms / Problem Solving
    if any(k in wt for k in ["algorithm", "dsa", "data structure", "complexity"]):
        return {
            "basic": [
                {"topic": "Asymptotic Analysis & Big-O Notation", "desc": "Understanding O(1), O(N), O(N log N), O(N^2) time & space complexity upper/lower bounds."},
                {"topic": "Arrays, Strings & Two-Pointer Pattern", "desc": "Sliding window, fast & slow pointers, string reversals, and in-place array manipulation."}
            ],
            "intermediate": [
                {"topic": "Trees & Binary Search Trees (BST)", "desc": "Level-order BFS, pre/in/post-order DFS traversals, tree depth, and Lowest Common Ancestor."},
                {"topic": "Graph Traversals & Representations", "desc": "Adjacency list implementation, Breadth-First Search for shortest paths, and cycle detection."}
            ],
            "advanced": [
                {"topic": "Dynamic Programming & Tabulation", "desc": "State transition recurrence relations, 0/1 Knapsack, Coin Change, and Longest Common Subsequence."},
                {"topic": "Advanced Graphs (Dijkstra & Topo Sort)", "desc": "Priority queue Dijkstra algorithm for weighted graphs and Kahn's algorithm for topological sorting."}
            ]
        }

    # 3. Classical Machine Learning & Scikit-Learn
    if any(k in wt for k in ["scikit", "classical machine learning", "feature engineering", "regression", "evaluation"]):
        return {
            "basic": [
                {"topic": "Supervised Learning Workflow", "desc": "Features, targets, train_test_split, regression vs classification, and MSE/RMSE evaluation."},
                {"topic": "Scikit-Learn Preprocessing & Pipelines", "desc": "StandardScaler, OneHotEncoder for categorical data, SimpleImputer for missing values, and Pipeline chaining."}
            ],
            "intermediate": [
                {"topic": "Decision Trees & Random Forests", "desc": "Information gain, Gini impurity, bagging, out-of-bag error, and feature importances."},
                {"topic": "Cross-Validation & ROC-AUC Metrics", "desc": "K-Fold cross-validation, Precision, Recall, F1-score, Confusion Matrix, and ROC curves."}
            ],
            "advanced": [
                {"topic": "Gradient Boosted Trees (XGBoost/LightGBM)", "desc": "Sequential residual fitting, shrinkage rate, tree pruning, and hyperparameter tuning with Optuna."},
                {"topic": "Model Serialization & ONNX Quantization", "desc": "Pickle / Joblib model exports, ONNX runtime conversion, and inference latency benchmarking."}
            ]
        }

    # 4. Neural Networks & Deep Learning
    if any(k in wt for k in ["neural", "backpropagation", "perceptron", "deep learning"]):
        return {
            "basic": [
                {"topic": "Single Neuron Perceptron", "desc": "Inputs, linear weights, bias term, dot products, and step threshold functions."},
                {"topic": "Activation Functions & Non-Linearity", "desc": "Sigmoid, Tanh, ReLU, and Leaky ReLU activations and why non-linear functions are required."}
            ],
            "intermediate": [
                {"topic": "Multi-Layer Perceptron (MLP) in PyTorch", "desc": "Tensors, autograd, torch.nn.Module, Linear layers, and CrossEntropyLoss."},
                {"topic": "Backpropagation Calculus from Scratch", "desc": "Applying multivariable chain rule to compute loss gradients dL/dW across all hidden layers."}
            ],
            "advanced": [
                {"topic": "Adaptive Optimizers (Adam, RMSProp)", "desc": "Exponentially decaying momentum vectors, squared gradient normalization, and learning rate warmups."},
                {"topic": "Batch Normalization & Dropout Regularization", "desc": "Mitigating internal covariate shift, inverted dropout during training, and weight decay."}
            ]
        }

    # 5. Computer Vision & CNNs
    if any(k in wt for k in ["vision", "cnn", "image"]):
        return {
            "basic": [
                {"topic": "Image Data Representation", "desc": "RGB channels, pixel intensity normalization (0-1), and PyTorch DataLoader transforms."},
                {"topic": "Convolution Operation & Filters", "desc": "2D kernel cross-correlation, edge detection filters, stride, and padding concepts."}
            ],
            "intermediate": [
                {"topic": "Convolutional Neural Networks (CNNs)", "desc": "Conv2d layers, MaxPool2d downsampling, Flatten, and building custom visual classifiers."},
                {"topic": "Transfer Learning with ResNet & EfficientNet", "desc": "Freezing backbone weights, fine-tuning classification heads, and data augmentation."}
            ],
            "advanced": [
                {"topic": "Real-Time Object Detection (YOLOv8 / Faster R-CNN)", "desc": "Bounding box regression, Intersection-over-Union (IoU), and Non-Maximum Suppression (NMS)."},
                {"topic": "Vision Transformers (ViT) & TensorRT Acceleration", "desc": "Patch embeddings, self-attention across image tokens, and GPU FP16 quantization."}
            ]
        }

    # 6. Transformers, GenAI, LLMs & RAG
    if any(k in wt for k in ["transformer", "genai", "llm", "rag", "langchain", "attention"]):
        return {
            "basic": [
                {"topic": "Tokenization & Vector Embeddings", "desc": "Byte-pair encoding (BPE), word embeddings, and cosine similarity between vector spaces."},
                {"topic": "Prompt Engineering Best Practices", "desc": "Few-shot prompting, system instructions, temperature control, and structured JSON outputs."}
            ],
            "intermediate": [
                {"topic": "Self-Attention Mechanism & Transformers", "desc": "Query, Key, Value (Q, K, V) matrix projections, Scaled Dot-Product Attention, and multi-head attention."},
                {"topic": "Retrieval-Augmented Generation (RAG) Systems", "desc": "Recursive text chunking, embedding generation, vector stores (FAISS/Qdrant), and retrieval pipelines."}
            ],
            "advanced": [
                {"topic": "Fine-Tuning Open LLMs with LoRA / QLoRA", "desc": "Low-Rank Adaptation parameter efficiency, 4-bit quantization, and PEFT library with HuggingFace."},
                {"topic": "High-Throughput Model Serving (vLLM & Triton)", "desc": "PagedAttention memory optimization, continuous batching, and low-latency streaming endpoints."}
            ]
        }

    # 7. JavaScript / TypeScript / Frontend / React
    if any(k in wt for k in ["javascript", "typescript", "react", "frontend", "dom", "single page"]):
        return {
            "basic": [
                {"topic": "Modern JavaScript (ES6+) Core", "desc": "let/const, arrow functions, destructuring, template literals, and array methods (map, filter, reduce)."},
                {"topic": "DOM Manipulation & Event Listeners", "desc": "Event bubbling, querySelector, adding/removing classes, and handling form submissions."}
            ],
            "intermediate": [
                {"topic": "React Hooks & Component Lifecycle", "desc": "useState, useEffect, useRef, useCallback, and lifting state across component hierarchies."},
                {"topic": "Tailwind CSS & Responsive Layouts", "desc": "Flexbox, CSS Grid, breakpoints (sm, md, lg), and dark mode class implementation."}
            ],
            "advanced": [
                {"topic": "Server-Side Rendering (SSR) with Next.js", "desc": "React Server Components, App Router, static site generation, and SEO performance optimization."},
                {"topic": "Global State Management (Zustand / Redux Toolkit)", "desc": "Immutable store patterns, selectors, async thunks, and persistent client cache."}
            ]
        }

    # 8. Microservices / Node / Backend / API
    if any(k in wt for k in ["microservices", "node", "fastapi", "backend", "api"]):
        return {
            "basic": [
                {"topic": "RESTful API Engineering with Express & FastAPI", "desc": "HTTP verbs (GET, POST, PUT, DELETE), Pydantic validation, status codes, and Swagger UI."},
                {"topic": "Middleware Architecture & Error Handling", "desc": "Centralized error handling, CORS headers, request logging, and rate limiting middleware."}
            ],
            "intermediate": [
                {"topic": "Relational Data Modeling & ORMs", "desc": "PostgreSQL relational schemas, foreign keys, Prisma/SQLAlchemy migrations, and connection pools."},
                {"topic": "JWT Authentication & Session Management", "desc": "Access and refresh tokens, bcrypt password hashing, HTTP-only secure cookies, and RBAC."}
            ],
            "advanced": [
                {"topic": "gRPC & Protocol Buffers", "desc": "High-performance binary serialization, bi-directional streaming, and inter-service RPC communication."},
                {"topic": "Distributed Tracing & Service Mesh", "desc": "OpenTelemetry instrumentation, correlation IDs, Jaeger tracing, and Istio traffic routing."}
            ]
        }

    # 9. Database / SQL / Analytical Modeling
    if any(k in wt for k in ["sql", "database", "relational", "postgresql"]):
        return {
            "basic": [
                {"topic": "SQL Fundamentals & Relational Joins", "desc": "INNER/LEFT/RIGHT JOINs, GROUP BY, HAVING, subqueries, and table schema normalization (3NF)."},
                {"topic": "ACID Transactions & Constraints", "desc": "Atomicity, Consistency, Isolation, Durability, PRIMARY KEY, UNIQUE, and FOREIGN KEY rules."}
            ],
            "intermediate": [
                {"topic": "Advanced SQL Window Functions", "desc": "ROW_NUMBER(), RANK(), DENSE_RANK(), LAG(), LEAD(), and partitioned aggregate running totals."},
                {"topic": "Database Indexing & Query Execution Plans", "desc": "B-Tree indexes, composite indexes, EXPLAIN ANALYZE interpretation, and sequential scan fixes."}
            ],
            "advanced": [
                {"topic": "PostgreSQL Partitioning & Sharding", "desc": "Range and list partitioning, write sharding, Citus distribution, and read-replica replication lag."},
                {"topic": "Connection Pooling & High-Concurrency Tuning", "desc": "PgBouncer configuration, vacuum tuning, WAL management, and deadlock resolution."}
            ]
        }

    # 10. Authentication / Security / OAuth2
    if any(k in wt for k in ["authentication", "oauth2", "enterprise security"]):
        return {
            "basic": [
                {"topic": "Password Security & Cryptographic Hashing", "desc": "Salted hashing with Argon2/bcrypt, rainbow table resistance, and credential validation."},
                {"topic": "Session Cookies vs Token Auth", "desc": "Stateful sessions in Redis vs stateless JWT tokens, SameSite cookie flags, and CSRF protection."}
            ],
            "intermediate": [
                {"topic": "OAuth2 & OpenID Connect (OIDC) Flows", "desc": "Authorization Code flow with PKCE, Google/GitHub social logins, ID tokens, and userinfo endpoints."},
                {"topic": "Role-Based & Attribute-Based Access Control", "desc": "RBAC permission matrices, ABAC context policies, middleware route guards, and audit logging."}
            ],
            "advanced": [
                {"topic": "Single Sign-On (SSO) & SAML 2.0", "desc": "Enterprise identity providers (Okta, Keycloak), metadata XML exchange, and federated claims."},
                {"topic": "Zero Trust Architecture & API Security", "desc": "Mutual TLS (mTLS), token introspection, replay attack mitigation, and secret rotation with Vault."}
            ]
        }

    # 11. Caching, Redis, Kafka & Message Queues
    if any(k in wt for k in ["caching", "redis", "message queues", "kafka", "streaming event"]):
        return {
            "basic": [
                {"topic": "In-Memory Caching Basics with Redis", "desc": "String keys, key expiry (TTL), caching database queries, and Cache-Aside pattern."},
                {"topic": "Redis Data Structures", "desc": "Hashes, Lists, Sets, and Sorted Sets (ZSET) for leaderboards and session stores."}
            ],
            "intermediate": [
                {"topic": "Cache Invalidation & Consistency Patterns", "desc": "Write-Through, Write-Behind, Write-Around, cache stampede mitigation, and bloom filters."},
                {"topic": "Message Queues with RabbitMQ / Redis PubSub", "desc": "Producers, consumers, message acknowledgments, dead-letter queues, and background task workers."}
            ],
            "advanced": [
                {"topic": "Apache Kafka Event Streaming Architecture", "desc": "Brokers, partitions, replication factor, consumer groups, consumer lag, and log compaction."},
                {"topic": "Exactly-Once Semantics & Outbox Pattern", "desc": "Transactional outbox pattern, idempotent consumers, schema registry, and Avro serialization."}
            ]
        }

    # 12. Linux, Shell Automation & Kernel
    if any(k in wt for k in ["linux", "shell automation", "posix", "kernel module"]):
        return {
            "basic": [
                {"topic": "Linux Filesystem & CLI Mastery", "desc": "Navigating /etc, /var, /proc, file permissions (chmod, chown), pipes, grep, awk, and sed."},
                {"topic": "Bash Scripting & Automation", "desc": "Variables, conditionals, loops, exit codes, crontab cron jobs, and error handling with set -e."}
            ],
            "intermediate": [
                {"topic": "Process Lifecycle & Signals", "desc": "Fork/exec, zombie and orphan processes, signals (SIGTERM, SIGKILL), and systemd service units."},
                {"topic": "Networking Utilities & Socket Basics", "desc": "netstat, ss, curl, dig, iptables/nftables firewall rules, and POSIX socket client/server."}
            ],
            "advanced": [
                {"topic": "Linux Namespaces & Cgroups", "desc": "PID, NET, MOUNT namespaces, CPU/memory resource limits, and how containers work underneath."},
                {"topic": "Loadable Kernel Modules (LKM) & eBPF", "desc": "Writing C kernel modules, init/exit routines, dmesg logging, and non-intrusive eBPF tracing."}
            ]
        }

    # 13. Docker & Containers
    if any(k in wt for k in ["docker", "container"]):
        return {
            "basic": [
                {"topic": "Containerization Fundamentals", "desc": "Images vs Containers, writing Dockerfiles, FROM, COPY, RUN, EXPOSE, and CMD instructions."},
                {"topic": "Docker CLI Operations", "desc": "Building images, running containers, port binding, environment variables, and log inspection."}
            ],
            "intermediate": [
                {"topic": "Multi-Stage Docker Builds", "desc": "Separating build dependencies from runtime environments to minimize image footprint to <150MB."},
                {"topic": "Docker Compose Multi-Container Stacks", "desc": "Orchestrating backend API, Redis caching layer, and PostgreSQL container with volume persistence."}
            ],
            "advanced": [
                {"topic": "Container Security & Rootless Mode", "desc": "Vulnerability scanning with Trivy, non-root user enforcement, read-only root filesystems, and minimal distroless bases."},
                {"topic": "Container Storage & Networking Drivers", "desc": "Bridge, host, overlay networks, and volume drivers for stateful application persistence."}
            ]
        }

    # 14. AWS / GCP / Cloud Architecture
    if any(k in wt for k in ["aws", "gcp", "cloud architecture", "core cloud"]):
        return {
            "basic": [
                {"topic": "Cloud Compute & Storage Primitives", "desc": "AWS EC2 instances, S3 object storage buckets, lifecycle policies, and VPC IP CIDR subnets."},
                {"topic": "Identity & Access Management (IAM)", "desc": "Least-privilege IAM users, groups, roles, policy JSON documents, and multi-factor auth (MFA)."}
            ],
            "intermediate": [
                {"topic": "High-Availability VPC Networking", "desc": "Public vs private subnets, NAT Gateways, Internet Gateways, Route Tables, and Security Groups."},
                {"topic": "Serverless & Managed Services", "desc": "AWS Lambda event triggers, API Gateway, Amazon RDS managed databases, and CloudFront CDN caching."}
            ],
            "advanced": [
                {"topic": "Enterprise Multi-Region Architecture", "desc": "Route 53 latency-based routing, cross-region S3 replication, and active-active failover design."},
                {"topic": "Cloud Cost Optimization & FinOps", "desc": "Reserved instances, Savings Plans, spot instance fleets, AWS Cost Explorer, and budget alerts."}
            ]
        }

    # 15. Terraform & Infrastructure-as-Code
    if any(k in wt for k in ["terraform", "infrastructure-as-code"]):
        return {
            "basic": [
                {"topic": "Declarative Infrastructure with HCL", "desc": "Terraform syntax, providers, resources, variables, output values, and terraform init/plan/apply."},
                {"topic": "Terraform State Management", "desc": "Local vs remote state, S3 backend state storage, and DynamoDB distributed state locking."}
            ],
            "intermediate": [
                {"topic": "Reusable Terraform Modules", "desc": "Creating modular VPC, ECS, and RDS definitions with dynamic inputs and reusable components."},
                {"topic": "Terraform Workspaces & Environments", "desc": "Isolating dev, staging, and production environments, tfvars files, and count/for_each loops."}
            ],
            "advanced": [
                {"topic": "Terraform Drift Detection & CI Automation", "desc": "Automating terraform plan in GitHub Actions with Atlantis, drift alerting, and state migration."},
                {"topic": "Policy as Code with Open Policy Agent (OPA)", "desc": "Enforcing security compliance rules, denying unencrypted resources, and tag enforcement before apply."}
            ]
        }

    # 16. Kubernetes & Cluster Administration
    if any(k in wt for k in ["kubernetes", "cluster"]):
        return {
            "basic": [
                {"topic": "Kubernetes Core Architecture", "desc": "Control plane (API Server, etcd, scheduler, controller) vs Worker nodes (kubelet, kube-proxy, container runtime)."},
                {"topic": "Pods, Deployments & Services", "desc": "Writing Pod and Deployment YAML specs, ReplicaSets, ClusterIP vs NodePort vs LoadBalancer services."}
            ],
            "intermediate": [
                {"topic": "Ingress Controllers & ConfigMaps/Secrets", "desc": "NGINX Ingress routing, TLS certificate automation with cert-manager, ConfigMaps, and Secret encryption."},
                {"topic": "Storage & StatefulSets", "desc": "PersistentVolumes (PV), PersistentVolumeClaims (PVC), StorageClasses, and running stateful workloads."}
            ],
            "advanced": [
                {"topic": "Helm Packaging & Production Upgrades", "desc": "Creating Helm charts, templates, values.yaml, release rollbacks, and umbrella charts."},
                {"topic": "Cluster Autoscaling & Network Policies", "desc": "Horizontal Pod Autoscaler (HPA), Cluster Autoscaler, resource requests/limits, and zero-trust Calico network policies."}
            ]
        }

    # 17. Continuous Integration, GitOps & Delivery
    if any(k in wt for k in ["continuous integration", "gitops", "delivery"]):
        return {
            "basic": [
                {"topic": "Git Branching Strategies", "desc": "GitFlow vs Trunk-Based development, feature branches, semantic commit messages, and PR reviews."},
                {"topic": "GitHub Actions CI Workflows", "desc": "Workflow YAML triggers (push, pull_request), runners, checkout, matrix builds, and caching dependencies."}
            ],
            "intermediate": [
                {"topic": "Automated Testing & Quality Gates", "desc": "Running unit tests, code coverage thresholds (Codecov), linters (flake8/eslint), and static security scans."},
                {"topic": "Automated Container Image Publishing", "desc": "Building Docker images, tagging with commit SHA and SemVer, and pushing to GitHub Container Registry (GHCR) or ECR."}
            ],
            "advanced": [
                {"topic": "GitOps with ArgoCD or Flux", "desc": "Declarative Git-driven cluster deployments, automatic synchronization, self-healing drift detection, and PR previews."},
                {"topic": "Progressive Delivery (Canary & Blue/Green)", "desc": "Argo Rollouts, traffic splitting, automated rollback on HTTP error spikes, and canary analysis."}
            ]
        }

    # 18. Observability, SRE & Incident Management
    if any(k in wt for k in ["observability", "sre", "incident management", "chaos"]):
        return {
            "basic": [
                {"topic": "The Three Pillars of Observability", "desc": "Metrics, Logs, and Distributed Traces: understanding when and how to leverage each telemetry signal."},
                {"topic": "Structured Logging & Centralization", "desc": "JSON application logs, Logstash/Fluentbit shipping, and log aggregation in Elasticsearch or Grafana Loki."}
            ],
            "intermediate": [
                {"topic": "Prometheus Metrics & PromQL", "desc": "Counters, Gauges, Histograms, PromQL query syntax, rate calculation, and Alertmanager routing."},
                {"topic": "Grafana Dashboard Engineering", "desc": "Building golden signals dashboards: Latency, Traffic, Errors, and Saturation with dynamic drilldowns."}
            ],
            "advanced": [
                {"topic": "SRE Service Level Objectives (SLOs & SLIs)", "desc": "Defining 99.9% availability targets, calculating Error Budgets, and burn rate alert policies."},
                {"topic": "Chaos Engineering & Disaster Recovery", "desc": "Simulating network latency with Chaos Mesh, pod killing experiments, failover drills, and post-mortem blameless culture."}
            ]
        }

    # 19. Distributed Computing & Apache Spark
    if any(k in wt for k in ["spark", "distributed computing", "pyspark"]):
        return {
            "basic": [
                {"topic": "Big Data Fundamentals & PySpark Basics", "desc": "Driver vs Executor architecture, SparkSession initialization, and loading CSV/JSON data."},
                {"topic": "PySpark DataFrames & SQL Transformations", "desc": "select, filter, groupBy, orderBy, withColumn, and running standard SQL queries on Spark views."}
            ],
            "intermediate": [
                {"topic": "Spark RDDs, Partitions & Shuffling", "desc": "Resilient Distributed Datasets, wide vs narrow transformations, repartition vs coalesce, and shuffle bottlenecks."},
                {"topic": "Columnar File Formats (Parquet & ORC)", "desc": "Snappy compression, predicate pushdown, columnar projection, and storage partition layouts."}
            ],
            "advanced": [
                {"topic": "Spark Memory Management & Tuning", "desc": "Executor memory fraction, storage vs execution memory, off-heap memory, and broadcast joins."},
                {"topic": "Spark Structured Streaming", "desc": "Real-time stream processing with watermarking, trigger intervals, sliding windows, and sink checkpointing."}
            ]
        }

    # 20. Cloud Warehouses (Snowflake & BigQuery)
    if any(k in wt for k in ["snowflake", "bigquery", "warehouse"]):
        return {
            "basic": [
                {"topic": "Modern Data Warehouse Concepts", "desc": "OLTP vs OLAP, row vs columnar databases, decoupled compute and storage, and data lakes."},
                {"topic": "Snowflake Architecture & Virtual Warehouses", "desc": "Sizes (XS to 4XL), auto-suspend, auto-resume, stages, and COPY INTO bulk data ingestion."}
            ],
            "intermediate": [
                {"topic": "Data Modeling in Snowflake (Star Schema)", "desc": "Dimension tables, Fact tables, surrogate keys, Slowly Changing Dimensions (SCD Type 1 & 2)."},
                {"topic": "Zero-Copy Cloning & Time Travel", "desc": "Querying historical data with AT/BEFORE timestamps, undropping tables, and instant zero-storage clones."}
            ],
            "advanced": [
                {"topic": "BigQuery Partitioning & Clustering", "desc": "Ingestion-time and column partitioning, clustering on high-cardinality keys, and slot reservation optimization."},
                {"topic": "Data Warehouse Cost & Performance Tuning", "desc": "Materialized views, query acceleration service, caching layers, and eliminating expensive Cartesian joins."}
            ]
        }

    # 21. Apache Airflow & Data Pipelines
    if any(k in wt for k in ["airflow", "pipeline orchestration"]):
        return {
            "basic": [
                {"topic": "Airflow Core Architecture & DAGs", "desc": "Webserver, Scheduler, Metadata Database, and writing Directed Acyclic Graph (DAG) python files."},
                {"topic": "Standard Operators & Tasks", "desc": "BashOperator, PythonOperator, task dependencies (>>), default_args, and execution schedules (cron)."}
            ],
            "intermediate": [
                {"topic": "TaskFlow API & XCom Data Sharing", "desc": "Using @dag and @task decorators, passing lightweight metadata via XComs, and custom connections."},
                {"topic": "Sensors, Hooks & SLA Notifications", "desc": "FileSensor, S3Hook, email/Slack alerts on task failure, and retry exponential backoffs."}
            ],
            "advanced": [
                {"topic": "Airflow Celery & Kubernetes Executors", "desc": "Distributed task execution across worker nodes, dynamic pod creation per task, and concurrency limits."},
                {"topic": "Idempotent Pipeline Design & Backfilling", "desc": "Writing pipelines that can be safely rerun without duplicating records, execution_date context, and backfill CLI."}
            ]
        }

    # 22. dbt (Data Build Tool) & Transformations
    if any(k in wt for k in ["dbt", "data transformation"]):
        return {
            "basic": [
                {"topic": "dbt Fundamentals & Project Setup", "desc": "dbt_project.yml, connection profiles, writing SELECT SQL models, and dbt run CLI."},
                {"topic": "Materialization Strategies", "desc": "Views, Tables, Ephemeral, and Incremental materializations and when to use each."}
            ],
            "intermediate": [
                {"topic": "Jinja Templating & dbt Macros", "desc": "ref() functions, source() declarations, reusable SQL loops, conditional expressions, and packages."},
                {"topic": "dbt Testing & Data Quality Assurance", "desc": "Schema tests (unique, not_null, accepted_values, relationships) and custom singular SQL tests."}
            ],
            "advanced": [
                {"topic": "Incremental Model Optimization & Snapshots", "desc": "is_incremental() logic, unique_key updates, and dbt snapshots for tracking historical SCD Type 2 changes."},
                {"topic": "dbt Docs, Lineage & CI Automation", "desc": "Generating data catalog documentation, interactive DAG dependency graph, and running dbt in GitHub Actions."}
            ]
        }

    # 23. Cybersecurity: Networking & Packets
    if any(k in wt for k in ["network protocols", "packet capture", "wireshark"]):
        return {
            "basic": [
                {"topic": "OSI & TCP/IP Protocol Stack", "desc": "7 layers vs 4 layers, MAC addresses, IPv4/IPv6 subnetting, CIDR notation, and ARP resolution."},
                {"topic": "Transport Protocols: TCP vs UDP", "desc": "TCP 3-way handshake (SYN, SYN-ACK, ACK), sequence numbers, window sizing, and UDP connectionless datagrams."}
            ],
            "intermediate": [
                {"topic": "Wireshark Packet Analysis & Filtering", "desc": "Display filters (tcp.port == 443, http.request), follow TCP stream, protocol dissection, and detecting unencrypted creds."},
                {"topic": "DNS, DHCP & HTTP/HTTPS Inspection", "desc": "DNS query lookups, DHCP DORA process, TLS 1.3 handshake, cipher suites, and SNI headers."}
            ],
            "advanced": [
                {"topic": "Detecting Malicious Network Patterns", "desc": "Identifying SYN flood scans, DNS tunneling, ARP poisoning (Ettercap), and rogue DHCP servers in PCAP dumps."},
                {"topic": "Automated Network Analysis with Scapy", "desc": "Crafting custom raw IP/TCP packets with Python Scapy, packet sniffing, and automated PCAP carving."}
            ]
        }

    # 24. Cybersecurity: Web Penetration Testing (OWASP)
    if any(k in wt for k in ["penetration testing", "owasp", "web application"]):
        return {
            "basic": [
                {"topic": "OWASP Top 10 Security Overview", "desc": "Common web security flaws: Broken Access Control, Cryptographic Failures, Injection, and Security Misconfiguration."},
                {"topic": "Intercepting Proxies with Burp Suite", "desc": "Configuring browser proxy certificates, intercepting HTTP requests, Repeater module, and analyzing responses."}
            ],
            "intermediate": [
                {"topic": "SQL Injection (SQLi) Exploitation & Defense", "desc": "In-band UNION SQLi, error-based, blind time-based SQLi with sqlmap, and parameterized query remediation."},
                {"topic": "Cross-Site Scripting (XSS) & CSRF", "desc": "Reflected, Stored, and DOM-based XSS, cookie stealing payloads, CSP headers, and CSRF anti-forgery tokens."}
            ],
            "advanced": [
                {"topic": "Server-Side Request Forgery (SSRF) & IDOR", "desc": "Targeting internal cloud metadata endpoints (169.254.169.254), bypassing filters, and Horizontal IDOR testing."},
                {"topic": "Automated Vulnerability Scanning & Reporting", "desc": "Running OWASP ZAP, Nikto, writing professional penetration test findings with CVSS scores and remediations."}
            ]
        }

    # 25. Cybersecurity: SIEM, Splunk & Incident Response
    if any(k in wt for k in ["siem", "splunk", "threat detection", "incident response", "forensics"]):
        return {
            "basic": [
                {"topic": "Security Operations Center (SOC) Foundations", "desc": "Role of Tier 1/2 analysts, event logs, log sources (Windows Event Logs, Linux syslog, firewall logs)."},
                {"topic": "Splunk Searching & Search Processing Language (SPL)", "desc": "Index, sourcetype, field extraction, stats, table, eval, and chart commands for log analysis."}
            ],
            "intermediate": [
                {"topic": "Writing Detection Rules & Correlation Searches", "desc": "Detecting brute-force login spikes, suspicious PowerShell executions, and pass-the-hash attempts."},
                {"topic": "Incident Response Frameworks (NIST & SANS)", "desc": "Preparation, Identification, Containment, Eradication, Recovery, and Lessons Learned (PICERL)."}
            ],
            "advanced": [
                {"topic": "Memory & Disk Forensics with Volatility", "desc": "Analyzing RAM dump images (vol.py), finding hidden rogue processes, socket connections, and injected DLLs."},
                {"topic": "MITRE ATT&CK Framework & Threat Hunting", "desc": "Mapping adversary tactics, techniques, and procedures (TTPs), threat hunting with Sigma rules, and YARA signatures."}
            ]
        }

    # 26. Systems / Embedded / C / Modern C++ / Rust
    if any(k in wt for k in ["c systems", "memory model", "modern c++", "raii", "rust", "rtos", "embedded"]):
        return {
            "basic": [
                {"topic": "C Memory Architecture & Pointer Arithmetic", "desc": "Stack vs Heap, pointer dereferencing, void pointers, malloc/calloc/free, and buffer overflow risks."},
                {"topic": "Bitwise Manipulation & Registers", "desc": "Bit masks, shifts (<<, >>), AND/OR/XOR bit operations, and setting hardware register flags."}
            ],
            "intermediate": [
                {"topic": "Modern C++ (C++17/20) & RAII", "desc": "Smart pointers (unique_ptr, shared_ptr), move semantics, rvalue references, templates, and Rule of 5."},
                {"topic": "POSIX Multithreading & Synchronization", "desc": "pthreads, std::thread, mutex locks, condition variables, atomic variables, and deadlocks."}
            ],
            "advanced": [
                {"topic": "Rust Concurrency & Borrow Checker", "desc": "Ownership model, lifetimes, compile-time race prevention, and safe systems programming without GC."},
                {"topic": "FreeRTOS Scheduling & Device Drivers", "desc": "Task priorities, preemptive context switching, semaphores, queues, and writing hardware UART/SPI drivers."}
            ]
        }

    # 27. Mobile App Engineering (Flutter, Kotlin, Swift)
    if any(k in wt for k in ["mobile", "dart", "kotlin", "swift", "declarative ui", "flutter"]):
        return {
            "basic": [
                {"topic": "Mobile Language Fundamentals", "desc": "Kotlin / Swift / Dart syntax, null safety, classes, async/await, and mobile development setup (Android Studio / Xcode)."},
                {"topic": "Mobile Layouts & Widget Hierarchy", "desc": "Stateless vs Stateful widgets, layout trees, flex columns/rows, screen navigation, and safe areas."}
            ],
            "intermediate": [
                {"topic": "Declarative UI & State Management", "desc": "Jetpack Compose / SwiftUI / Flutter Riverpod reactive state binding, view models, and component re-rendering."},
                {"topic": "Local Persistence & Offline-First Strategy", "desc": "Room DB / CoreData / Hive caching, repository pattern, and syncing data with REST APIs."}
            ],
            "advanced": [
                {"topic": "Hardware APIs, Push Notifications & Background Tasks", "desc": "Camera, GPS geolocation, Firebase Cloud Messaging (FCM), WorkManager, and background battery optimization."},
                {"topic": "Fastlane CI/CD & App Store Optimization (ASO)", "desc": "Automated code signing, keystores, provisioning profiles, Fastlane pipelines, and Play/App Store publishing."}
            ]
        }

    # 28. Fintech & Quantitative Engineering
    if any(k in wt for k in ["fintech", "quant", "limit order book", "microstructure", "monte carlo"]):
        return {
            "basic": [
                {"topic": "Financial Markets & Order Types", "desc": "Limit orders, market orders, bid-ask spread, order books, slippage, and market participants."},
                {"topic": "Time Series Financial Modeling with Pandas", "desc": "Historical price data, log returns, moving averages (SMA/EMA), volatility, and Sharpe ratio calculation."}
            ],
            "intermediate": [
                {"topic": "Algorithmic Strategy Backtesting", "desc": "Event-driven backtesting frameworks (Backtrader), avoiding look-ahead bias, transaction costs, and max drawdown."},
                {"topic": "High-Performance C++ for Finance", "desc": "Cache-friendly memory layouts, fixed-point arithmetic instead of floating point, and compiler flags (-O3)."}
            ],
            "advanced": [
                {"topic": "Building a Fast Limit Order Book (LOB) in C++", "desc": "Price-time priority matching engine, lock-free ring buffers, sub-microsecond latency, and FIX protocol."},
                {"topic": "Risk Management & Monte Carlo Options Pricing", "desc": "Black-Scholes analytical formula, stochastic differential equations, Monte Carlo price path simulations, and VaR."}
            ]
        }

    # 29. Game Development & 3D Real-Time Graphics
    if any(k in wt for k in ["game", "graphics", "unreal", "shaders", "opengl", "vulkan", "physics"]):
        return {
            "basic": [
                {"topic": "3D Mathematics for Games", "desc": "Vectors, dot products, cross products, transformation matrices, Euler angles, and Quaternions."},
                {"topic": "Game Engine Architecture & The Game Loop", "desc": "Input processing, update cycles, fixed delta time, rendering passes, and scene graph hierarchies."}
            ],
            "intermediate": [
                {"topic": "Unreal Engine 5 Gameplay Framework in C++", "desc": "Actors, Pawns, Character controllers, components, UPROPERTY/UFUNCTION macros, and Blueprints integration."},
                {"topic": "Physics Collisions & Spatial Partitioning", "desc": "Rigid body dynamics, bounding box collisions (AABB, OBB), raycasting, and Quadtrees / Octrees."}
            ],
            "advanced": [
                {"topic": "Custom Shaders & Physically-Based Rendering (PBR)", "desc": "HLSL / GLSL vertex and fragment shaders, lighting models (Cook-Torrance, Fresnel), and post-processing passes."},
                {"topic": "Multiplayer Networking & Client Prediction", "desc": "Server-authoritative replication, RPCs, client-side movement prediction, and entity interpolation."}
            ]
        }

    # 30. Technical Product Management (TPM)
    if any(k in wt for k in ["product", "prd", "agile", "discovery", "a/b test", "gtm"]):
        return {
            "basic": [
                {"topic": "Product Discovery & User Persona Research", "desc": "User interview techniques, customer journey mapping, Jobs-To-Be-Done (JTBD), and problem framing."},
                {"topic": "Writing High-Impact User Stories & PRDs", "desc": "Acceptance criteria, functional vs non-functional requirements, wireframing, and scope boundaries."}
            ],
            "intermediate": [
                {"topic": "Agile Sprint Execution & Backlog Prioritization", "desc": "RICE scoring framework (Reach, Impact, Confidence, Effort), MoSCoW method, and managing technical debt."},
                {"topic": "Data-Driven Decision Making with SQL", "desc": "Cohort retention curves, conversion funnels, churn calculation, and querying event analytics schemas."}
            ],
            "advanced": [
                {"topic": "Controlled A/B Experimentation Statistics", "desc": "Null hypothesis, calculating required sample sizes, statistical power (80%), avoiding p-hacking, and multi-arm bandits."},
                {"topic": "Go-to-Market (GTM) Strategy & Product Case Interviews", "desc": "Pricing models, feature rollouts, product design mock cases ('Design an alarm for blind users'), and executive viva pitch."}
            ]
        }

    # 31. Capstone, Showcase, Portfolio & Technical Viva
    if any(k in wt for k in ["capstone", "portfolio", "viva", "showcase"]):
        return {
            "basic": [
                {"topic": "Project Architecture & Repository Structure", "desc": "Clean GitHub documentation, README badges, system architecture diagrams, and reproducible setup scripts."},
                {"topic": "Comprehensive Code Cleanup & Formatting", "desc": "Eliminating hardcoded credentials, linting, code commenting, and modular component structuring."}
            ],
            "intermediate": [
                {"topic": "Production Cloud Deployment & Live URL", "desc": "Deploying the complete application to live hosting, setting up domain names, and testing end-to-end user flows."},
                {"topic": "Demo Video & Slide Deck Engineering", "desc": "Recording a crisp 3-minute video demo highlighting problem statement, tech stack, AI/ML features, and live metrics."}
            ],
            "advanced": [
                {"topic": "Architectural Justification & Trade-Off Defense", "desc": "Defending engineering choices (CAP theorem, database selection, latency vs cost, horizontal scaling)."},
                {"topic": "College Evaluator Viva & Mock Technical Rounds", "desc": "Handling deep technical cross-examination, explaining mathematical and algorithmic foundations, and STAR behavioral answers."}
            ]
        }

    # Default fallback engineering curriculum
    return {
        "basic": [
            {"topic": "Core Fundamentals & Syntax Mastery", "desc": "Language syntax rules, variables, control flow, functions, and standard libraries."},
            {"topic": "Clean Code & Version Control Workflow", "desc": "Git branching, clean commit messages, code formatting, and automated setup."}
        ],
        "intermediate": [
            {"topic": "Modular Architecture & Design Patterns", "desc": "Separation of concerns, factory and singleton patterns, and automated unit testing."},
            {"topic": "Data Persistence & API Communication", "desc": "Connecting with relational databases, writing optimized queries, and consuming external APIs."}
        ],
        "advanced": [
            {"topic": "Performance Optimization & Profiling", "desc": "Identifying memory leaks, CPU bottlenecks, database indexing, and caching layers."},
            {"topic": "Production Security & Scalability", "desc": "Rate limiting, authentication tokens, container deployment, and system observability."}
        ]
    }


def get_youtube_curated_for_week(week_title, career_id=""):
    """
    Returns 2-3 verified, famous YouTube playlists matching the milestone topic.
    """
    wt = week_title.lower()
    cid = (career_id or "").lower()

    # 1. Math / Linear Algebra / Calculus / Probability
    if any(k in wt for k in ["math", "linear algebra", "vector", "calculus", "probability", "stochastic"]):
        return [
            {
                "title": "Essence of Linear Algebra",
                "channel": "3Blue1Brown",
                "url": "https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab",
                "type": "Full Animated Series (16 Videos)",
                "badge": "World's Best Math Intuition"
            },
            {
                "title": "Linear Algebra for Machine Learning",
                "channel": "freeCodeCamp.org",
                "url": "https://www.youtube.com/watch?v=JnTa9XtvmfI",
                "type": "Complete College Masterclass",
                "badge": "Comprehensive Lecture"
            }
        ]

    # 2. DSA / Algorithms / Problem Solving
    if any(k in wt for k in ["algorithm", "dsa", "data structure", "complexity"]):
        return [
            {
                "title": "Striver's A2Z DSA Sheet - Complete Roadmap",
                "channel": "take U forward",
                "url": "https://www.youtube.com/playlist?list=PLgUwDviBIf0oF6QL8m22w1hIDC1vJ_BHz",
                "type": "Complete DSA Course (450+ Problems)",
                "badge": "Top Tech Placement Standard"
            },
            {
                "title": "Algorithms Analysis & Design",
                "channel": "Abdul Bari",
                "url": "https://www.youtube.com/playlist?list=PLDN4rrl48XKpZkf03iYFl-O29szjTrs_O",
                "type": "Classic Computer Science Theory",
                "badge": "University Exam Standard"
            }
        ]

    # 3. Classical Machine Learning & Scikit-Learn
    if any(k in wt for k in ["scikit", "classical machine learning", "feature engineering", "regression", "evaluation"]):
        return [
            {
                "title": "StatQuest Machine Learning Masterclass",
                "channel": "StatQuest with Josh Starmer",
                "url": "https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF",
                "type": "Step-by-Step Visual Algorithms",
                "badge": "Easiest Visual Explanation"
            },
            {
                "title": "Complete Machine Learning with Projects",
                "channel": "Krish Naik",
                "url": "https://www.youtube.com/playlist?list=PLZoTAELRMXVPBTrWtJkn3wVQxZkmTXGwe",
                "type": "Industry Project Bootcamp",
                "badge": "Hands-On Practical Code"
            }
        ]

    # 4. Neural Networks & Deep Learning
    if any(k in wt for k in ["neural", "backpropagation", "perceptron", "deep learning"]):
        return [
            {
                "title": "Neural Networks: Zero to Hero",
                "channel": "Andrej Karpathy",
                "url": "https://www.youtube.com/playlist?list=PLAqhIrjkxbuWI23v9cThsA9GvCAUhRvKZ",
                "type": "Coding Backprop & GPT from Scratch",
                "badge": "Genius-Tier Deep Learning"
            },
            {
                "title": "Neural Networks Explained Beautifully",
                "channel": "3Blue1Brown",
                "url": "https://www.youtube.com/playlist?list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi",
                "type": "Visual Math Intuition",
                "badge": "Top Rated Series"
            }
        ]

    # 5. Computer Vision & CNNs
    if any(k in wt for k in ["vision", "cnn", "image"]):
        return [
            {
                "title": "Computer Vision Course with OpenCV & Python",
                "channel": "freeCodeCamp.org",
                "url": "https://www.youtube.com/watch?v=oXlwWbU8l2o",
                "type": "Full Computer Vision Course",
                "badge": "Practical Vision Masterclass"
            },
            {
                "title": "Neural Networks: Zero to Hero (Vision & Deep Nets)",
                "channel": "Andrej Karpathy",
                "url": "https://www.youtube.com/playlist?list=PLAqhIrjkxbuWI23v9cThsA9GvCAUhRvKZ",
                "type": "Deep Neural Nets in PyTorch",
                "badge": "Top AI Research Series"
            }
        ]

    # 6. Transformers, GenAI, LLMs & RAG
    if any(k in wt for k in ["transformer", "genai", "llm", "rag", "langchain", "attention"]):
        return [
            {
                "title": "LangChain & Vector Databases for LLMs",
                "channel": "freeCodeCamp.org",
                "url": "https://www.youtube.com/watch?v=aywZrzNaKjs",
                "type": "Complete Enterprise RAG Guide",
                "badge": "Must Watch for GenAI"
            },
            {
                "title": "Build a GPT from Scratch with PyTorch",
                "channel": "Andrej Karpathy",
                "url": "https://www.youtube.com/watch?v=kCc8FmEb1nY",
                "type": "Transformers & Attention Mechanism",
                "badge": "Industry Milestone Video"
            }
        ]

    # 7. JavaScript / TypeScript / React / Frontend
    if any(k in wt for k in ["javascript", "typescript", "react", "frontend", "dom", "single page"]):
        return [
            {
                "title": "Chai aur Code: JavaScript & React Full Series",
                "channel": "Chai aur Code",
                "url": "https://www.youtube.com/playlist?list=PLu71SKxNbfoBuX3f4EOACle2y-tRC5Q37",
                "type": "In-Depth Web Architecture",
                "badge": "Top Rated by Students"
            },
            {
                "title": "Next.js Full Stack Project with React",
                "channel": "Dave Gray",
                "url": "https://www.youtube.com/playlist?list=PL0Zuz27SZ-6PCLz7VMP2QQdeKa83rshe5",
                "type": "Complete Next.js Server Components",
                "badge": "Modern Production Stack"
            }
        ]

    # 8. Microservices / Node / Backend / API
    if any(k in wt for k in ["microservices", "node", "fastapi", "backend", "api"]):
        return [
            {
                "title": "Node.js and Express.js Full Course",
                "channel": "freeCodeCamp.org",
                "url": "https://www.youtube.com/watch?v=Oe421EPjeBE",
                "type": "Complete Backend Masterclass",
                "badge": "Industry Standard"
            },
            {
                "title": "FastAPI Full Course for Beginners",
                "channel": "Amigoscode",
                "url": "https://www.youtube.com/watch?v=GN6ICac3OXY",
                "type": "Modern Python APIs",
                "badge": "High-Speed Microservices"
            }
        ]

    # 9. Database / SQL / Analytical Modeling
    if any(k in wt for k in ["sql", "database", "relational", "postgresql"]):
        return [
            {
                "title": "SQL for Data Analysis & Engineering",
                "channel": "Alex The Analyst",
                "url": "https://www.youtube.com/playlist?list=PLUaB-1hjhk8FE_XZ87vPPSfHqb6OcM0cF",
                "type": "Complete SQL Bootcamp",
                "badge": "Top Rated SQL Channel"
            },
            {
                "title": "PostgreSQL Full Course for Beginners",
                "channel": "freeCodeCamp.org",
                "url": "https://www.youtube.com/watch?v=qw--VYLpxG4",
                "type": "Enterprise Relational DB",
                "badge": "Production Database"
            }
        ]

    # 10. Caching, Redis, Kafka & Distributed Messaging
    if any(k in wt for k in ["caching", "redis", "message queues", "kafka", "streaming event"]):
        return [
            {
                "title": "Apache Kafka Crash Course",
                "channel": "Hussein Nasser",
                "url": "https://www.youtube.com/watch?v=R873BlNVUB4",
                "type": "Deep Architecture & Event Streaming",
                "badge": "Best Distributed Systems Teacher"
            },
            {
                "title": "Redis Crash Course with Real-World Projects",
                "channel": "Traversy Media",
                "url": "https://www.youtube.com/watch?v=jgpVdJB2sKQ",
                "type": "In-Memory Caching & Performance",
                "badge": "Practical Speed Optimization"
            }
        ]

    # 11. Linux, Shell Automation & Kernel
    if any(k in wt for k in ["linux", "shell automation", "posix", "kernel module"]):
        return [
            {
                "title": "Introduction to Linux - Full Course for Beginners",
                "channel": "freeCodeCamp.org",
                "url": "https://www.youtube.com/watch?v=sWbUDq4S6Y8",
                "type": "Command Line & Shell Automation",
                "badge": "Essential Systems Skill"
            },
            {
                "title": "C++ & Low-Level Systems Internals",
                "channel": "The Cherno",
                "url": "https://www.youtube.com/playlist?list=PLlrATfBNZ98dudnM48yfGUldqGD0S4FFb",
                "type": "Memory, C++ & Systems",
                "badge": "Deep Systems Intuition"
            }
        ]

    # 12. Docker, Kubernetes, Cloud & DevOps
    if any(k in wt for k in ["docker", "container", "kubernetes", "cluster", "aws", "gcp", "cloud architecture", "terraform", "continuous integration", "gitops", "observability", "sre", "chaos"]):
        return [
            {
                "title": "Docker & Kubernetes Complete Course",
                "channel": "TechWorld with Nana",
                "url": "https://www.youtube.com/playlist?list=PLy7NrYWoggjziYQIDorlXjTvvwweTYoNC",
                "type": "Beginner to Production Bootcamp",
                "badge": "Best DevOps Series on YouTube"
            },
            {
                "title": "Complete DevOps Bootcamp",
                "channel": "Kunal Kushwaha",
                "url": "https://www.youtube.com/playlist?list=PL9gnSGHSqcnoqBXdMwUTRod4Gi3eac2Ak",
                "type": "Hands-On Open Source & Cloud",
                "badge": "Massive Community Favorite"
            }
        ]

    # 13. Data Engineering (Spark, Airflow, Snowflake, dbt)
    if any(k in wt for k in ["spark", "distributed computing", "snowflake", "bigquery", "airflow", "pipeline orchestration", "dbt", "data transformation"]):
        return [
            {
                "title": "Data Analytics & SQL Engineering Bootcamp",
                "channel": "Alex The Analyst",
                "url": "https://www.youtube.com/playlist?list=PLUaB-1hjhk8FE_XZ87vPPSfHqb6OcM0cF",
                "type": "SQL, Warehousing & Pipelines",
                "badge": "Top Data Engineering Hub"
            },
            {
                "title": "Apache Kafka & Event Streaming Architecture",
                "channel": "Hussein Nasser",
                "url": "https://www.youtube.com/watch?v=R873BlNVUB4",
                "type": "Real-World Streaming Pipeline",
                "badge": "Hands-On Data Systems"
            }
        ]

    # 14. Cybersecurity & Ethical Hacking
    if any(k in wt for k in ["security", "penetration", "owasp", "network protocols", "packet capture", "wireshark", "siem", "splunk", "threat detection", "incident response", "forensics"]):
        return [
            {
                "title": "Full Ethical Hacking Course - Network Penetration Testing",
                "channel": "freeCodeCamp.org / The Cyber Mentor",
                "url": "https://www.youtube.com/watch?v=3Kq1MIfTWCE",
                "type": "Wireshark, Nmap & Cyber Security",
                "badge": "Best Visual Cyber Course"
            },
            {
                "title": "Ethical Hacking in 12 Hours - Full Course",
                "channel": "The Cyber Mentor",
                "url": "https://www.youtube.com/watch?v=fNzpcB7ODxQ",
                "type": "CTF Walkthroughs & OWASP Vulnerabilities",
                "badge": "Top Red-Team Course"
            }
        ]

    # 15. Systems, C++, Embedded & Rust
    if any(k in wt for k in ["c systems", "memory model", "modern c++", "raii", "rust", "rtos", "embedded"]):
        return [
            {
                "title": "C++ Series from Scratch to Advanced",
                "channel": "The Cherno",
                "url": "https://www.youtube.com/playlist?list=PLlrATfBNZ98dudnM48yfGUldqGD0S4FFb",
                "type": "100+ Deep Systems Lessons",
                "badge": "World's Best C++ Resource"
            },
            {
                "title": "Rust Programming Full Course",
                "channel": "freeCodeCamp.org",
                "url": "https://www.youtube.com/watch?v=BpPEoZW5IiY",
                "type": "Memory Safety & Concurrency",
                "badge": "Modern Systems Language"
            }
        ]

    # 16. Mobile Development (Flutter, Kotlin, Swift)
    if any(k in wt for k in ["mobile", "dart", "kotlin", "swift", "declarative ui", "flutter"]):
        return [
            {
                "title": "Flutter & Dart Complete Course (37 Hours)",
                "channel": "freeCodeCamp.org",
                "url": "https://www.youtube.com/watch?v=VPvVD8t02U8",
                "type": "Cross-Platform iOS & Android",
                "badge": "Complete App Bootcamp"
            },
            {
                "title": "React & Mobile UI Foundations",
                "channel": "freeCodeCamp.org",
                "url": "https://www.youtube.com/watch?v=bMknfKXIFA8",
                "type": "Declarative Component Architecture",
                "badge": "UI State Masterclass"
            }
        ]

    # 17. Fintech & Quantitative Finance
    if any(k in wt for k in ["fintech", "quant", "limit order book", "microstructure", "monte carlo"]):
        return [
            {
                "title": "Python for Financial Analysis & Algorithmic Trading",
                "channel": "freeCodeCamp.org",
                "url": "https://www.youtube.com/watch?v=xfzGZB4HhEE",
                "type": "Time Series, Returns & Trading Strategies",
                "badge": "Quant Finance Masterclass"
            },
            {
                "title": "High Performance Python & C++",
                "channel": "mCoding",
                "url": "https://www.youtube.com/playlist?list=PL-osiE80TeTskrapNbzXhwoFUiLCjGgY7",
                "type": "Ultra Low Latency Code Patterns",
                "badge": "Speed & Optimization"
            }
        ]

    # 18. Game Development & 3D Computer Graphics
    if any(k in wt for k in ["game", "graphics", "unreal", "shaders", "opengl", "vulkan", "physics"]):
        return [
            {
                "title": "Unreal Engine 5 - Full Course for Beginners",
                "channel": "freeCodeCamp.org",
                "url": "https://www.youtube.com/watch?v=6UlU_FsicK8",
                "type": "Complete UE5 & 3D Game Dev",
                "badge": "AAA Game Development"
            },
            {
                "title": "C++ Foundations for Game Engines",
                "channel": "The Cherno",
                "url": "https://www.youtube.com/playlist?list=PLlrATfBNZ98dudnM48yfGUldqGD0S4FFb",
                "type": "Systems & Graphics C++",
                "badge": "Legendary C++ Series"
            }
        ]

    # 19. Technical Product Management (TPM)
    if any(k in wt for k in ["product", "prd", "agile", "discovery", "a/b test", "gtm"]):
        return [
            {
                "title": "System Design & Architecture for Technical PMs",
                "channel": "Gaurav Sen",
                "url": "https://www.youtube.com/playlist?list=PLMCXHnjXnTnvo6alSjVkgxV-VH6EPyvoX",
                "type": "Technical Literacy & Trade-Offs",
                "badge": "FAANG PM Standard"
            },
            {
                "title": "SQL & Data Analytics for Product Decisions",
                "channel": "Alex The Analyst",
                "url": "https://www.youtube.com/playlist?list=PLUaB-1hjhk8FE_XZ87vPPSfHqb6OcM0cF",
                "type": "Funnel, Retention & Metrics",
                "badge": "Data-Driven PM"
            }
        ]

    # 20. Capstone, Showcase, Portfolio & Technical Viva
    if any(k in wt for k in ["capstone", "portfolio", "viva", "showcase"]):
        return [
            {
                "title": "System Design Primer & High-Scale Architecture",
                "channel": "Gaurav Sen",
                "url": "https://www.youtube.com/playlist?list=PLMCXHnjXnTnvo6alSjVkgxV-VH6EPyvoX",
                "type": "Distributed Systems Primer",
                "badge": "Senior Interview Essential"
            },
            {
                "title": "Distributed Architecture & Streaming Systems",
                "channel": "Hussein Nasser",
                "url": "https://www.youtube.com/watch?v=R873BlNVUB4",
                "type": "Defending Tech Choices to Architects",
                "badge": "Viva & Defense Masterclass"
            }
        ]

    # Fallback general tech playlists
    return [
        {
            "title": "System Design Primer & High-Scale Systems",
            "channel": "Gaurav Sen",
            "url": "https://www.youtube.com/playlist?list=PLMCXHnjXnTnvo6alSjVkgxV-VH6EPyvoX",
            "type": "Distributed Systems Primer",
            "badge": "Senior Interview Essential"
        },
        {
            "title": "Striver's A2Z DSA & Algorithmic Patterns",
            "channel": "take U forward",
            "url": "https://www.youtube.com/playlist?list=PLgUwDviBIf0oF6QL8m22w1hIDC1vJ_BHz",
            "type": "Coding Interview Blueprint",
            "badge": "Top Problem Solving"
        }
    ]


# ==============================================================================
# RESUME ATS & KEYWORD ANALYZER (Slide 9: Planned Future Enhancement)
# ==============================================================================
def analyze_resume_text(resume_text, target_role="AI, Machine Learning & LLM Engineer"):
    """
    Resume Analysis conforming to Slide 9 Future Scope.
    Computes ATS score, checks for active leadership verbs, metrics, and role keywords.
    """
    if not resume_text or len(resume_text.strip()) < 30:
        return {
            "score": 45,
            "ats_grade": "Needs Improvement",
            "action_verbs_count": 0,
            "found_verbs": [],
            "metrics_count": 0,
            "matched_keywords": [],
            "missing_keywords": ["Python", "SQL", "Git", "Docker", "Data Structures"],
            "strengths": ["Basic draft entered."],
            "critical_fixes": ["Please enter more detailed bullet points with tools, metrics, and outcomes."]
        }

    text_lower = resume_text.lower()
    action_verbs = [
        "engineered", "architected", "developed", "implemented", "optimized",
        "designed", "spearheaded", "accelerated", "automated", "streamlined",
        "orchestrated", "reduced", "increased", "deployed", "scaled", "trained"
    ]
    found_verbs = [v for v in action_verbs if v in text_lower]

    metrics_matches = re.findall(r'(\d+[\%x\+]|\$\d+|\d+\s*(?:users|ms|seconds|hours|team members|clients|downloads|samples|records|gb|tb))', text_lower)

    target_lower = target_role.lower()
    if "ai" in target_lower or "machine learning" in target_lower or "llm" in target_lower:
        expected_keywords = ["python", "pytorch", "tensorflow", "scikit-learn", "data structures", "docker", "sql", "transformers", "git", "rag"]
    elif "cloud" in target_lower or "devops" in target_lower or "sre" in target_lower:
        expected_keywords = ["aws", "docker", "kubernetes", "linux", "ci/cd", "terraform", "bash", "git", "prometheus"]
    elif "full" in target_lower or "web" in target_lower:
        expected_keywords = ["javascript", "react", "typescript", "node.js", "sql", "rest api", "git", "docker", "postgresql"]
    elif "data" in target_lower:
        expected_keywords = ["python", "sql", "spark", "kafka", "snowflake", "airflow", "data analysis", "docker"]
    elif "system" in target_lower or "embedded" in target_lower or "kernel" in target_lower:
        expected_keywords = ["c++", "rust", "linux", "gdb", "multithreading", "posix", "git", "operating systems"]
    elif "fintech" in target_lower or "quant" in target_lower:
        expected_keywords = ["c++", "python", "algorithms", "statistics", "sql", "time series", "multithreading"]
    elif "mobile" in target_lower:
        expected_keywords = ["flutter", "react native", "swift", "kotlin", "rest api", "sqlite", "git"]
    elif "game" in target_lower or "3d" in target_lower:
        expected_keywords = ["c++", "unreal engine", "unity", "shaders", "opengl", "physics", "linear algebra"]
    elif "product" in target_lower or "pm" in target_lower:
        expected_keywords = ["system architecture", "agile", "sql", "prd", "roadmapping", "a/b testing", "kpis"]
    else:
        expected_keywords = ["security", "linux", "network", "firewall", "wireshark", "python", "vulnerability"]

    matched_keywords = [kw for kw in expected_keywords if kw in text_lower]
    missing_keywords = [kw for kw in expected_keywords if kw not in text_lower]

    score = 42
    score += min(len(found_verbs) * 4, 25)
    score += min(len(metrics_matches) * 5, 20)
    score += min(len(matched_keywords) * 3, 20)
    if len(resume_text.split()) > 80:
        score += 8

    final_score = min(max(score, 45), 98)
    grade = "Outstanding" if final_score >= 88 else "Strong" if final_score >= 75 else "Average" if final_score >= 60 else "Needs Work"

    strengths = []
    if len(found_verbs) >= 3:
        strengths.append(f"Used {len(found_verbs)} strong technical action verbs ({', '.join(found_verbs[:3])}).")
    if len(metrics_matches) >= 2:
        strengths.append(f"Quantified project outcomes with {len(metrics_matches)} measurable metrics.")
    if len(matched_keywords) >= 4:
        strengths.append(f"Matches {len(matched_keywords)} critical industry keywords for {target_role}.")

    critical_fixes = []
    if len(metrics_matches) < 2:
        critical_fixes.append("Add measurable outcomes (e.g. 'Reduced latency by 35%' or 'Trained on 50,000 samples').")
    if len(missing_keywords) > 0:
        critical_fixes.append(f"Include essential industry keywords: {', '.join([k.upper() for k in missing_keywords[:4]])}.")

    return {
        "score": final_score,
        "ats_grade": grade,
        "action_verbs_count": len(found_verbs),
        "found_verbs": found_verbs,
        "metrics_count": len(metrics_matches),
        "matched_keywords": [k.title() for k in matched_keywords],
        "missing_keywords": [k.title() for k in missing_keywords],
        "strengths": strengths or ["Good foundational draft."],
        "critical_fixes": critical_fixes
    }

# ==============================================================================
# LEVEL-ADAPTIVE AI CHAT ASSISTANT (LOW TO PRO)
# ==============================================================================
def generate_ai_chat_response(user_message, mode="general", level="Intermediate", system_context=None):
    """
    Interactive AI Study & Career Assistant with FULL SYSTEM ACCESS:
    Reads live student profile, target role packages, mock test history, roadmap,
    tasks, placement tracker, and role-wise interview bank.
    """
    from career_data import ROLE_INTERVIEW_QUESTIONS
    ctx = system_context or {}
    prof = ctx.get("profile", {})
    roadmap_rows = ctx.get("roadmap", [])
    pending_tasks = ctx.get("pending_tasks", [])
    subjects = ctx.get("subjects", [])
    placements = ctx.get("placements", [])
    recent_mocks = ctx.get("recent_mocks", [])

    target_career = prof.get("target_career", "AI, Machine Learning & LLM Engineer")
    role_obj = get_role_package_by_title(target_career)
    target_pkg = prof.get("target_package") or role_obj.get("packages", {})

    gemini_key = os.environ.get("GEMINI_API_KEY")
    if gemini_key:
        try:
            import urllib.request
            url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={gemini_key}"
            headers = {"Content-Type": "application/json"}
            live_snapshot = json.dumps({
                "name": prof.get("full_name"),
                "level": level,
                "target_career": target_career,
                "match_pct": prof.get("career_match_pct"),
                "skill_gaps_count": prof.get("skill_gaps_count"),
                "job_security_score": prof.get("job_security_score"),
                "skills": prof.get("skills", []),
                "target_package": target_pkg,
                "mock_avg": prof.get("mock_avg"),
                "recent_mocks": recent_mocks,
                "pending_tasks": pending_tasks,
                "placements": placements,
                "roadmap_completed": sum(1 for r in roadmap_rows if r.get("completed") == 1),
                "roadmap_total": len(roadmap_rows)
            })
            system_instruction = (
                f"You are Aura, the premier AI Academic & Career Advisor in EduPulse AI with FULL ACCESS to the student's live workspace data: {live_snapshot}. "
                f"Always reference their actual stats, packages, mock scores, tasks, and roadmap when relevant. "
                f"Depth level: {level}. Format responses cleanly with markdown headers and actionable bullet points."
            )
            payload = {
                "contents": [
                    {"parts": [{"text": f"System Context: {system_instruction}\nMode: {mode}\nStudent Query: {user_message}"}]}
                ]
            }
            req = urllib.request.Request(url, data=json.dumps(payload).encode('utf-8'), headers=headers, method='POST')
            with urllib.request.urlopen(req, timeout=8) as response:
                result = json.loads(response.read().decode('utf-8'))
                return result["candidates"][0]["content"]["parts"][0]["text"]
        except Exception:
            pass

    msg_lower = user_message.lower()
    level_tag = f"[Beginner] **Beginner Track**" if level == "Beginner" else (f"[Pro] **Senior / Pro Track**" if level == "Pro" else f"[Intermediate] **Intermediate Track**")

    # 1. Full Live Profile / Status / Summary / Everything Briefing
    if prof and any(k in msg_lower for k in ["my profile", "my status", "summary", "full access", "my data", "readiness", "overview of my", "everything"]):
        done_w = sum(1 for r in roadmap_rows if r.get("completed") == 1)
        tot_w = len(roadmap_rows) or 8
        mock_str = f"{prof.get('mock_avg')}% across {prof.get('mock_tests_taken', 0)} tests" if prof.get("mock_avg") is not None else "No mock tests taken yet"
        next_week = next((r for r in roadmap_rows if r.get("completed") == 0), None)
        next_w_str = f"Week {next_week['week_number']}: {next_week['week_title']}" if next_week else "All 8 weeks completed!"
        return (
            f"### {level_tag}: Full System Intelligence Briefing for {prof.get('full_name', 'Student')}\n\n"
            f"- **Target Role**: {target_career} (**{prof.get('career_match_pct', 92)}% Match**, **{prof.get('skill_gaps_count', 4)} Skill Gaps**, Job Security **{prof.get('job_security_score', 96)}/100**)\n"
            f"- **Role Packages**: Intern `{target_pkg.get('intern_stipend_inr', 'N/A')}` | Fresher `{target_pkg.get('fresher_inr', 'N/A')}` | Mid `{target_pkg.get('mid_inr', 'N/A')}` | Senior `{target_pkg.get('senior_inr', 'N/A')}`\n"
            f"- **Mock Test Readiness**: {mock_str}\n"
            f"- **Study Roadmap Progress**: {done_w}/{tot_w} weeks completed (Next: *{next_w_str}*)\n"
            f"- **Pending Academic Tasks**: {len(pending_tasks)} upcoming | **Tracked Placements**: {len(placements)} companies\n\n"
            f"**Recommended Next Action**: Complete `{next_w_str}` and take a timed Mock Test in `/mock-test` to boost your estimated starting CTC!"
        )

    # 2. Role Packages, Salary, CTC, Compensation Queries
    if any(k in msg_lower for k in ["package", "salary", "ctc", "lpa", "stipend", "pay", "compensation"]):
        # Check if user asked about a specific role in the message
        matched_role = role_obj
        for cp in CAREER_PROFILES:
            if any(tok in msg_lower for tok in [cp["id"].replace("_", " "), cp["title"].lower().split()[0], cp["title"].lower().split(",")[0]]):
                if cp["id"] != "ai_ml_engineer" or any(w in msg_lower for w in ["ai", "ml", "llm"]):
                    matched_role = cp
                    break
        pkg = matched_role.get("packages", {})
        est = estimate_personal_package(
            matched_role,
            prof.get("career_match_pct", 85),
            marks_pct=prof.get("marks_percentage", 85.0),
            exp_level=level,
            mock_avg=prof.get("mock_avg")
        )
        recruiters = ", ".join(pkg.get("top_recruiters_india", [])[:5])
        return (
            f"### {level_tag}: Package Breakdown for {matched_role['title']}\n\n"
            f"- **Internship Stipend**: {pkg.get('intern_stipend_inr')} ({pkg.get('intern_stipend_usd')})\n"
            f"- **Fresher (0-1 Yr)**: {pkg.get('fresher_inr')} ({pkg.get('fresher_usd')})\n"
            f"- **Mid-Level (2-4 Yrs)**: {pkg.get('mid_inr')} ({pkg.get('mid_usd')})\n"
            f"- **Senior / FAANG (5+ Yrs)**: {pkg.get('senior_inr')} ({pkg.get('senior_usd')})\n"
            f"- **Your Personalized Estimated Offer**: **{est['estimated_inr_str']}** (*{est['readiness_verdict']}* — {est['readiness_pct']}% readiness)\n"
            f"- **Perks & Top Recruiters**: {pkg.get('perk_highlights')} | Hiring: {recruiters}\n\n"
            "Open **Job Assessment & Packages** (`/job-assessment`) to compare all 10 roles side by side!"
        )

    # 3. Mock Test, Score, Weak Topics Queries
    if any(k in msg_lower for k in ["mock", "score", "quiz", "weak topic", "accuracy"]):
        if recent_mocks:
            latest = recent_mocks[0]
            weak = ", ".join(latest.get("weak_topics") or []) or "None! Great accuracy."
            return (
                f"### {level_tag}: Your Mock Test Analytics\n\n"
                f"- **Overall Mock Average**: **{prof.get('mock_avg', latest['score_pct'])}%** across **{prof.get('mock_tests_taken', len(recent_mocks))}** completed tests.\n"
                f"- **Latest Test**: {latest['role_title']} — **{latest['score_pct']}%** (*{latest['grade']}*)\n"
                f"- **Topics to Revise**: {weak}\n\n"
                "Head to **Mock Test Arena** (`/mock-test`) to challenge yourself on `Pro` difficulty or review your detailed answer explanations!"
            )
        return (
            f"### {level_tag}: Mock Test Arena Ready\n\n"
            "You haven't taken a timed mock test yet! Open **Mock Test Arena** (`/mock-test`) to practice 100+ curated MCQs across all 10 tech roles and Core CS (DSA, OS, DBMS, CN, System Design)."
        )

    # 4. Pending Tasks, Placements, Companies, Study Progress
    if any(k in msg_lower for k in ["task", "pending", "placement", "company", "companies", "application", "offer", "subject", "streak"]):
        task_lines = "\n".join([f"- **{t['title']}** ({t['subject']} • Priority: {t['priority']} • Due: {t['due_date']})" for t in pending_tasks]) or "- All tasks completed! 🎉"
        plc_lines = "\n".join([f"- **{p['company_name']}** — {p['role_title']} (`{p['package_lpa']}`) • Stage: **{p['stage']}**" for p in placements]) or "- No companies tracked yet in `/placements`."
        return (
            f"### {level_tag}: Live Tasks & Placement Pipeline\n\n"
            f"**Upcoming Study Tasks (Streak: {prof.get('study_streak', 0)} days):**\n{task_lines}\n\n"
            f"**Tracked Placement Applications (`/placements`):**\n{plc_lines}\n\n"
            "You can update interview stages in **Placement Tracker** or log a 25-min Pomodoro session in **Progress & Focus**!"
        )

    # Dynamic Programming
    if "dynamic programming" in msg_lower or "dp" in msg_lower:
        if level == "Beginner":
            return (
                f"### {level_tag}: Dynamic Programming Explained Simply\n\n"
                "Think of Dynamic Programming like writing down answers in a notebook so you never have to recalculate them!\n\n"
                "**The Quick Analogy:**\n"
                "- If I ask you: *What is 1 + 1 + 1 + 1 + 1?* You count and say **5**.\n"
                "- Now if I write another *+ 1* at the end, what is the answer? You immediately answer **6**! You didn't recount the first 5 because you **remembered** the previous result. That is Dynamic Programming (Memoization)!\n\n"
                "**How to start today:**\n"
                "1. Start with the *Fibonacci sequence* using a Python list `memo = {}`.\n"
                "2. Solve LeetCode #70: *Climbing Stairs*  --  it uses this exact same idea!"
            )
        elif level == "Pro":
            return (
                f"### {level_tag}: Advanced DP & State Space Compaction\n\n"
                "In senior Google/Meta L5 interviews, DP mastery requires **State Representation & Space Optimization**:\n\n"
                "1. **Bitmasking DP**: Compress visited subsets into bitfields `dp[mask][u]` with $O(2^N \\cdot N^2)$ bounds (TSP / Assignment problems).\n"
                "2. **State Machine DP**: Multi-interleaved states (e.g. Buy/Sell Stock with Cooldowns: `hold`, `sold`, `rest`).\n"
                "3. **Space Compaction**: Reducing 2D tables $O(N \\times M)$ to 1D rolling buffers $O(M)$ for LCS & Knapsack variants.\n"
                "4. **Monotonic Queue Optimization**: Slashing transition steps from $O(N)$ to amortized $O(1)$ in window-constrained DP."
            )
        else:
            return (
                f"### {level_tag}: Dynamic Programming 4-Step Blueprint\n\n"
                "DP solves problems with overlapping subproblems and optimal substructure.\n\n"
                "**Systematic 4-Step Method:**\n"
                "1. **Define State**: What uniquely identifies step `i`? (e.g. `dp[i]` = min coins for sum `i`).\n"
                "2. **Base Case**: The simplest subproblem (`dp[0] = 0`).\n"
                "3. **Recurrence Relation**: Transition rule `dp[i] = min(dp[i - c] + 1)` for coin `c`.\n"
                "4. **Tabulation vs Memoization**: Bottom-up loops prevent call-stack overflow in production."
            )

    # Job Security & Tech Industry Careers
    if "job security" in msg_lower or "future" in msg_lower or "ai safe" in msg_lower or "replace" in msg_lower:
        return (
            f"### {level_tag}: How to Future-Proof Your Tech Career Against AI\n\n"
            "Will AI take developer jobs? **AI won't replace software engineers, but software engineers who leverage AI and master systems architecture will replace those who only write basic syntax.**\n\n"
            "**The Top 3 Most AI-Resilient Fields in 2026-2030:**\n"
            "1. **Low-Level Systems & Kernel / GPU Engineers (97% Job Security)**: Pointer arithmetic, bare-metal hardware drivers, and CUDA memory management cannot be guessed by generative models.\n"
            "2. **AI / LLM Infrastructure Engineers (96% Job Security)**: Companies need engineers who understand how to train, fine-tune, deploy, and scale models with low-latency inference.\n"
            "3. **Cloud Architects & Site Reliability Engineers (95% Job Security)**: Live multi-region failovers, high availability, and infrastructure outages require human operational judgment."
        )

    # How Project Works / Architecture / Workflow
    if any(k in msg_lower for k in ["kaise work", "how it work", "how does this work", "project work", "workflow", "overview", "kya hai"]):
        return (
            f"### {level_tag}: Complete Project Architecture & Working\n\n"
            "The **AI-Powered Student Career Study System** works through an end-to-end 5-step machine learning pipeline:\n\n"
            "1. **Student Profile & Skill Assessment (`/profile`)**:\n"
            "   - You enter your current technical skills, academic marks, and target career track.\n"
            "2. **ML Career Match & Job Security Index (`/careers`)**:\n"
            "   - The cosine-similarity scoring engine compares your skill vectors against industry benchmarks.\n"
            "   - It calculates your **Match % (e.g. 94%)**, identifies your **Skill Gaps**, and computes your **Future Job Security Score (e.g. 96/100)** against AI automation.\n"
            "3. **Dynamic 8-Week Study Roadmap (`/roadmap`)**:\n"
            "   - Generates a customized week-by-week curriculum tailored to close your identified skill gaps.\n"
            "   - Each week provides a **3-tier syllabus** (Basic -> Intermediate -> Advanced) with verified **YouTube Playlists** (Striver, NeetCode, Andrew Ng, etc.).\n"
            "   - Checking off milestones dynamically reduces your skill gaps on the dashboard!\n"
            "4. **Productivity & Focus Hub (`/progress`)**:\n"
            "   - 25-minute Pomodoro study timer with white noise audio and study habit analytics.\n"
            "5. **Printable Diagnostic Report (`/report`)**:\n"
            "   - One-click generated PDF/print report ready to show to college guides and evaluators!"
        )

    # Syllabus, Curriculum & Roadmap
    if any(k in msg_lower for k in ["syllabus", "curriculum", "roadmap", "week", "schedule", "start", "milestone", "plan"]):
        if level == "Beginner":
            return (
                f"### {level_tag}: 4-Week Starter Foundations Syllabus\n\n"
                "- **Week 1: Core Fundamentals**: Python variables, data types, conditionals, loops, and functions.\n"
                "- **Week 2: Data Structures**: Lists, dictionaries, tuples, sets, and basic string manipulation.\n"
                "- **Week 3: Object-Oriented Code & APIs**: Classes, inheritance, JSON handling, and consuming REST APIs.\n"
                "- **Week 4: First Capstone Project**: Build a real CLI tool or web data tracker deployed on GitHub.\n\n"
                "*For your complete week-by-week syllabus with YouTube video links, open the **Study Roadmap** tab from the left sidebar!*"
            )
        elif level == "Pro":
            return (
                f"### {level_tag}: Senior Placement & System Design Roadmap\n\n"
                "- **Weeks 1-2**: Distributed Caching (Redis), Consistent Hashing, and Rate Limiting algorithms.\n"
                "- **Weeks 3-4**: Database Sharding, Replication Lag mitigation, and Write-Heavy Kafka pipelines.\n"
                "- **Weeks 5-6**: MLOps & LLM Fine-Tuning: LoRA, QLoRA, vLLM inference server, and vector DB indexing.\n"
                "- **Weeks 7-8**: Mock Senior Behavioral (STAR framework) and architectural trade-off evaluations.\n\n"
                "*Click the **Master Syllabus Explorer** under the **Study Roadmap** tab to inspect all 10 industry tracks!*"
            )
        else:
            return (
                f"### {level_tag}: 8-Week Core Engineering Syllabus\n\n"
                "Here is your progressive curriculum to close target skill gaps:\n\n"
                "- **Weeks 1-2: Mathematical & Algorithmic Foundations**: Linear algebra, vector spaces, Big-O analysis, and Two-Pointer / Sliding Window patterns.\n"
                "- **Weeks 3-4: Core Frameworks & Model Pipelines**: Scikit-Learn pipelines, feature scaling, neural network backpropagation, and PyTorch tensors.\n"
                "- **Weeks 5-6: Advanced Architectures & Systems**: Computer Vision (CNNs/YOLO), Transformers, Self-Attention, and RAG vector databases.\n"
                "- **Weeks 7-8: Production Deployment & Capstone Showcase**: Docker containerization, FastAPI REST endpoints, cloud hosting, and viva defense.\n\n"
                "*Head over to the **Study Roadmap** tab to see expandable Basic -> Intermediate -> Advanced topics and direct YouTube playlist links!*"
            )

    # Interviews & Role-Wise Questions
    if any(k in msg_lower for k in ["interview", "viva", "question", "internship", "resume", "hr", "star"]):
        qs = ROLE_INTERVIEW_QUESTIONS.get(role_obj["id"], [])
        q_preview = "\n".join([f"{idx+1}. **[{q['round']}]** {q['question']}\n   - *Model Key Point*: {q['answer'][:150]}..." for idx, q in enumerate(qs[:3])])
        return (
            f"### {level_tag}: Role Interview Prep for {role_obj['title']}\n\n"
            f"**Top Role-Specific Interview Questions:**\n{q_preview}\n\n"
            "**Resume & HR Tip (Google X-Y-Z Formula):**\n"
            "- *'Accomplished [X] as measured by [Y] by doing [Z]'* — e.g. *'Reduced API latency by 38% using Redis caching in Docker.'*\n\n"
            "Open **Viva & Interview Guide** (`/viva-guide`) for all 10 role question sets, HR STAR templates, and 22 project defense Q&As!"
        )

    # General fallback
    return (
        f"### {level_tag}: Advisor Insights\n\n"
        f"You asked: *\"{user_message.strip()}\"*\n\n"
        f"As a **{level}** student, here are 3 recommended action steps today:\n\n"
        "1. **Targeted Study Block**: Head to the **Progress** tab and run a 25-minute Pomodoro focus session.\n"
        "2. **Check Your Roadmap**: Mark off your current milestone under the **Roadmap** tab to see your skill gaps decrease.\n"
        "3. **Explore the Resource Vault**: Check out the **Resources** tab for verified free tutorials and official documentation curated for your level."
    )


# ==============================================================================
# ROLE PACKAGES, PERSONAL CTC ESTIMATOR & ALL-JOB ASSESSMENT
# ==============================================================================
def get_role_package_by_title(title_or_id):
    """Finds a career profile and its structured packages by ID or title."""
    q = (title_or_id or "").strip().lower()
    for c in CAREER_PROFILES:
        if c["id"].lower() == q or c["title"].lower() == q or q in c["title"].lower():
            return c
    return CAREER_PROFILES[0]


def estimate_personal_package(career, match_pct, marks_pct=85.0, exp_level="Intermediate", mock_avg=None, project_count=3):
    """
    Estimates a student's personalized starting package band and placement readiness
    for a given career role based on ML match %, academic marks, experience, and mock tests.
    """
    pkg = career.get("packages", {})
    fmin = float(pkg.get("fresher_min_lpa", 8.0))
    fmax = float(pkg.get("fresher_max_lpa", 15.0))
    umin = int(pkg.get("fresher_min_usd", 95))
    umax = int(pkg.get("fresher_max_usd", 130))

    # Readiness factor (0.0 to 1.0)
    readiness = (match_pct * 0.50) + (min(float(marks_pct), 98.0) * 0.20)
    exp_bonus = {"Beginner": 4.0, "Intermediate": 12.0, "Pro": 20.0}.get(exp_level, 12.0)
    proj_bonus = min(int(project_count) * 2.5, 10.0)
    mock_bonus = ((float(mock_avg) / 100.0) * 12.0) if mock_avg is not None else 6.0

    readiness_pct = int(min(max(round(readiness + exp_bonus + proj_bonus + mock_bonus - 10), 42), 98))
    factor = (readiness_pct - 40) / 60.0
    factor = min(max(factor, 0.05), 1.0)

    est_lpa_low = round(fmin + (fmax - fmin) * max(factor - 0.15, 0.0), 1)
    est_lpa_high = round(fmin + (fmax - fmin) * min(factor + 0.15, 1.0), 1)
    if est_lpa_high <= est_lpa_low:
        est_lpa_high = round(est_lpa_low + 2.0, 1)

    est_usd_low = int(round(umin + (umax - umin) * max(factor - 0.15, 0.0)))
    est_usd_high = int(round(umin + (umax - umin) * min(factor + 0.15, 1.0)))
    if est_usd_high <= est_usd_low:
        est_usd_high = est_usd_low + 10

    if readiness_pct >= 80:
        verdict = "Placement Ready"
        badge_tone = "emerald"
    elif readiness_pct >= 65:
        verdict = "Strong Contender"
        badge_tone = "gold"
    else:
        verdict = "Upskill Recommended"
        badge_tone = "amber"

    return {
        "readiness_pct": readiness_pct,
        "readiness_verdict": verdict,
        "badge_tone": badge_tone,
        "estimated_lpa_min": est_lpa_low,
        "estimated_lpa_max": est_lpa_high,
        "estimated_inr_str": f"INR {est_lpa_low} - {est_lpa_high} LPA",
        "estimated_usd_str": f"${est_usd_low}K - ${est_usd_high}K"
    }


def analyze_all_jobs_with_packages(profile_data, mock_avg=None):
    """
    Runs ML matching across all 10 roles and attaches full role packages +
    personalized starting package estimates for each role.
    """
    matches = analyze_career_match(profile_data)
    marks = float(profile_data.get("marks_percentage", 85.0) or 85.0)
    exp_level = profile_data.get("experience_level", "Intermediate")
    project_count = int(profile_data.get("project_count", 3) or 3)

    for m in matches:
        career = m["profile"]
        m["packages"] = career.get("packages", {})
        m["personal_estimate"] = estimate_personal_package(
            career,
            m["match_percentage"],
            marks_pct=marks,
            exp_level=exp_level,
            mock_avg=mock_avg,
            project_count=project_count
        )

    return matches


# ==============================================================================
# INTERACTIVE MOCK TEST GENERATOR & EVALUATOR
# ==============================================================================
_MOCK_QUESTION_MAP = {q["id"]: q for q in MOCK_TEST_QUESTIONS}


def get_mock_test_questions(role_id="all", difficulty="Mixed", count=10):
    """
    Selects a balanced set of technical MCQs for the requested role and difficulty.
    Combines role-specific questions with Core CS placement fundamentals.
    Returns sanitized questions (without correct_index/explanation) + full ids list.
    """
    role_id = (role_id or "all").strip()
    difficulty = (difficulty or "Mixed").strip()
    count = max(5, min(int(count or 10), 20))

    if role_id == "all":
        pool = list(MOCK_TEST_QUESTIONS)
    else:
        role_specific = [q for q in MOCK_TEST_QUESTIONS if q["role_id"] == role_id]
        core_cs = [q for q in MOCK_TEST_QUESTIONS if q["role_id"] == "core_cs"]
        if difficulty != "Mixed":
            rs_diff = [q for q in role_specific if q["difficulty"].lower() == difficulty.lower()]
            cs_diff = [q for q in core_cs if q["difficulty"].lower() == difficulty.lower()]
            pool = rs_diff + cs_diff
            if len(pool) < count:
                extra = [q for q in (role_specific + core_cs) if q not in pool]
                pool.extend(extra)
        else:
            pool = role_specific + core_cs

    if role_id == "all" and difficulty != "Mixed":
        filtered = [q for q in pool if q["difficulty"].lower() == difficulty.lower()]
        if len(filtered) >= count:
            pool = filtered
        else:
            rest = [q for q in pool if q not in filtered]
            random.shuffle(rest)
            pool = filtered + rest[:count - len(filtered)]

    # Prioritize role-specific questions first when a specific role is selected
    if role_id != "all":
        role_qs = [q for q in pool if q["role_id"] == role_id]
        other_qs = [q for q in pool if q["role_id"] != role_id]
        random.shuffle(role_qs)
        random.shuffle(other_qs)
        selected = (role_qs + other_qs)[:count]
    else:
        random.shuffle(pool)
        selected = pool[:count]

    sanitized = [
        {
            "id": q["id"],
            "role_id": q["role_id"],
            "topic": q["topic"],
            "difficulty": q["difficulty"],
            "question": q["question"],
            "options": q["options"]
        }
        for q in selected
    ]
    return sanitized


def evaluate_mock_test(question_ids, user_answers):
    """
    Evaluates submitted MCQ answers against the question bank.
    `user_answers` is a dict mapping question_id -> selected option index (int or None).
    """
    total = len(question_ids)
    if total == 0:
        return {
            "total_questions": 0,
            "correct_count": 0,
            "score_pct": 0,
            "grade": "N/A",
            "topic_breakdown": [],
            "weak_topics": [],
            "details": []
        }

    correct_count = 0
    topic_stats = {}
    details = []

    for qid in question_ids:
        q = _MOCK_QUESTION_MAP.get(qid)
        if not q:
            continue
        selected = user_answers.get(qid)
        try:
            selected_idx = int(selected) if selected is not None and selected != "" else None
        except (ValueError, TypeError):
            selected_idx = None

        is_correct = (selected_idx == q["correct_index"])
        if is_correct:
            correct_count += 1

        topic = q["topic"]
        if topic not in topic_stats:
            topic_stats[topic] = {"topic": topic, "total": 0, "correct": 0}
        topic_stats[topic]["total"] += 1
        if is_correct:
            topic_stats[topic]["correct"] += 1

        details.append({
            "id": q["id"],
            "topic": topic,
            "difficulty": q["difficulty"],
            "question": q["question"],
            "options": q["options"],
            "selected_index": selected_idx,
            "correct_index": q["correct_index"],
            "is_correct": is_correct,
            "explanation": q["explanation"]
        })

    score_pct = int(round((correct_count / max(len(details), 1)) * 100))
    if score_pct >= 90:
        grade = "A+ (FAANG Ready)"
    elif score_pct >= 75:
        grade = "A (Strong Placement Fit)"
    elif score_pct >= 60:
        grade = "B (Solid Foundation)"
    elif score_pct >= 40:
        grade = "C (Needs Targeted Practice)"
    else:
        grade = "D (Revise Fundamentals)"

    topic_breakdown = []
    weak_topics = []
    for t in topic_stats.values():
        pct = int(round((t["correct"] / t["total"]) * 100))
        t["pct"] = pct
        topic_breakdown.append(t)
        if pct < 60:
            weak_topics.append(t["topic"])

    return {
        "total_questions": len(details),
        "correct_count": correct_count,
        "score_pct": score_pct,
        "grade": grade,
        "topic_breakdown": topic_breakdown,
        "weak_topics": weak_topics,
        "details": details
    }

