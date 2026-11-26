"""
Role-Wise Compensation Packages & Technical Mock Test Question Bank
for AI-Powered Student Career Study System.
Covers all 10 tech industry roles + Core CS Placement Fundamentals.
"""

ROLE_PACKAGES = {
    "ai_ml_engineer": {
        "intern_stipend_inr": "INR 45K - 1.2L / mo",
        "intern_stipend_usd": "$6,500 - $9,500 / mo",
        "fresher_inr": "INR 10 - 18 LPA",
        "fresher_min_lpa": 10.0,
        "fresher_max_lpa": 18.0,
        "mid_inr": "INR 20 - 34 LPA",
        "mid_min_lpa": 20.0,
        "mid_max_lpa": 34.0,
        "senior_inr": "INR 38 - 70+ LPA",
        "senior_min_lpa": 38.0,
        "senior_max_lpa": 70.0,
        "fresher_usd": "$115K - $145K",
        "fresher_min_usd": 115,
        "fresher_max_usd": 145,
        "mid_usd": "$150K - $195K",
        "mid_min_usd": 150,
        "mid_max_usd": 195,
        "senior_usd": "$210K - $320K+",
        "senior_min_usd": 210,
        "senior_max_usd": 320,
        "perk_highlights": "RSUs / ESOPs + Research Bonus + GPU Compute Credits",
        "top_recruiters_india": ["Google DeepMind India", "Microsoft IDC", "Nvidia", "Flipkart AI", "Sarvam AI", "Amazon"]
    },
    "fullstack_engineer": {
        "intern_stipend_inr": "INR 35K - 95K / mo",
        "intern_stipend_usd": "$5,500 - $8,500 / mo",
        "fresher_inr": "INR 8 - 15 LPA",
        "fresher_min_lpa": 8.0,
        "fresher_max_lpa": 15.0,
        "mid_inr": "INR 16 - 28 LPA",
        "mid_min_lpa": 16.0,
        "mid_max_lpa": 28.0,
        "senior_inr": "INR 30 - 55+ LPA",
        "senior_min_lpa": 30.0,
        "senior_max_lpa": 55.0,
        "fresher_usd": "$95K - $130K",
        "fresher_min_usd": 95,
        "fresher_max_usd": 130,
        "mid_usd": "$130K - $170K",
        "mid_min_usd": 130,
        "mid_max_usd": 170,
        "senior_usd": "$175K - $250K+",
        "senior_min_usd": 175,
        "senior_max_usd": 250,
        "perk_highlights": "Joining Bonus + Stock Options + Hybrid/Remote Flexibility",
        "top_recruiters_india": ["Atlassian", "Razorpay", "Swiggy", "Microsoft", "Amazon", "CRED"]
    },
    "cloud_devops_engineer": {
        "intern_stipend_inr": "INR 35K - 90K / mo",
        "intern_stipend_usd": "$5,500 - $8,500 / mo",
        "fresher_inr": "INR 8.5 - 16 LPA",
        "fresher_min_lpa": 8.5,
        "fresher_max_lpa": 16.0,
        "mid_inr": "INR 18 - 32 LPA",
        "mid_min_lpa": 18.0,
        "mid_max_lpa": 32.0,
        "senior_inr": "INR 34 - 62+ LPA",
        "senior_min_lpa": 34.0,
        "senior_max_lpa": 62.0,
        "fresher_usd": "$105K - $135K",
        "fresher_min_usd": 105,
        "fresher_max_usd": 135,
        "mid_usd": "$140K - $180K",
        "mid_min_usd": 140,
        "mid_max_usd": 180,
        "senior_usd": "$185K - $270K+",
        "senior_min_usd": 185,
        "senior_max_usd": 270,
        "perk_highlights": "On-Call Allowance + Certification Sponsorship + RSUs",
        "top_recruiters_india": ["AWS India", "Google Cloud", "Cloudflare", "Zomato", "PhonePe", "Harness"]
    },
    "data_engineer": {
        "intern_stipend_inr": "INR 35K - 95K / mo",
        "intern_stipend_usd": "$5,800 - $8,800 / mo",
        "fresher_inr": "INR 8.5 - 15.5 LPA",
        "fresher_min_lpa": 8.5,
        "fresher_max_lpa": 15.5,
        "mid_inr": "INR 17 - 30 LPA",
        "mid_min_lpa": 17.0,
        "mid_max_lpa": 30.0,
        "senior_inr": "INR 32 - 58+ LPA",
        "senior_min_lpa": 32.0,
        "senior_max_lpa": 58.0,
        "fresher_usd": "$100K - $135K",
        "fresher_min_usd": 100,
        "fresher_max_usd": 135,
        "mid_usd": "$135K - $175K",
        "mid_min_usd": 135,
        "mid_max_usd": 175,
        "senior_usd": "$180K - $260K+",
        "senior_min_usd": 180,
        "senior_max_usd": 260,
        "perk_highlights": "Performance Bonus (12-18%) + Equity + Cloud Training Budget",
        "top_recruiters_india": ["Databricks", "Snowflake", "Uber India", "Walmart Global Tech", "Meesho", "Visa"]
    },
    "cybersecurity_analyst": {
        "intern_stipend_inr": "INR 30K - 85K / mo",
        "intern_stipend_usd": "$5,200 - $8,200 / mo",
        "fresher_inr": "INR 7.5 - 14.5 LPA",
        "fresher_min_lpa": 7.5,
        "fresher_max_lpa": 14.5,
        "mid_inr": "INR 16 - 28 LPA",
        "mid_min_lpa": 16.0,
        "mid_max_lpa": 28.0,
        "senior_inr": "INR 30 - 55+ LPA",
        "senior_min_lpa": 30.0,
        "senior_max_lpa": 55.0,
        "fresher_usd": "$95K - $128K",
        "fresher_min_usd": 95,
        "fresher_max_usd": 128,
        "mid_usd": "$130K - $168K",
        "mid_min_usd": 130,
        "mid_max_usd": 168,
        "senior_usd": "$175K - $250K+",
        "senior_min_usd": 175,
        "senior_max_usd": 250,
        "perk_highlights": "Bug Bounty Bonuses + OSCP/CEH Exam Reimbursement + RSUs",
        "top_recruiters_india": ["CrowdStrike", "Palo Alto Networks", "Cisco", "Microsoft Security", "Razorpay Sec", "Paytm"]
    },
    "systems_embedded_engineer": {
        "intern_stipend_inr": "INR 45K - 1.1L / mo",
        "intern_stipend_usd": "$6,500 - $9,500 / mo",
        "fresher_inr": "INR 11 - 20 LPA",
        "fresher_min_lpa": 11.0,
        "fresher_max_lpa": 20.0,
        "mid_inr": "INR 22 - 36 LPA",
        "mid_min_lpa": 22.0,
        "mid_max_lpa": 36.0,
        "senior_inr": "INR 40 - 72+ LPA",
        "senior_min_lpa": 40.0,
        "senior_max_lpa": 72.0,
        "fresher_usd": "$115K - $148K",
        "fresher_min_usd": 115,
        "fresher_max_usd": 148,
        "mid_usd": "$150K - $195K",
        "mid_min_usd": 150,
        "mid_max_usd": 195,
        "senior_usd": "$205K - $310K+",
        "senior_min_usd": 205,
        "senior_max_usd": 310,
        "perk_highlights": "Patent Filing Bonuses + High Stock Grants + Hardware Lab Access",
        "top_recruiters_india": ["Nvidia", "Qualcomm", "Apple India", "AMD", "Intel", "Texas Instruments"]
    },
    "mobile_engineer": {
        "intern_stipend_inr": "INR 30K - 85K / mo",
        "intern_stipend_usd": "$5,200 - $8,200 / mo",
        "fresher_inr": "INR 7.5 - 14 LPA",
        "fresher_min_lpa": 7.5,
        "fresher_max_lpa": 14.0,
        "mid_inr": "INR 15 - 26 LPA",
        "mid_min_lpa": 15.0,
        "mid_max_lpa": 26.0,
        "senior_inr": "INR 28 - 50+ LPA",
        "senior_min_lpa": 28.0,
        "senior_max_lpa": 50.0,
        "fresher_usd": "$92K - $125K",
        "fresher_min_usd": 92,
        "fresher_max_usd": 125,
        "mid_usd": "$125K - $160K",
        "mid_min_usd": 125,
        "mid_max_usd": 160,
        "senior_usd": "$165K - $235K+",
        "senior_min_usd": 165,
        "senior_max_usd": 235,
        "perk_highlights": "Latest Flagship Devices + ESOPs + Flexible Hybrid Policy",
        "top_recruiters_india": ["Uber", "Swiggy", "Zomato", "Dream11", "PhonePe", "Flipkart"]
    },
    "fintech_quant_engineer": {
        "intern_stipend_inr": "INR 1.0L - 2.5L / mo",
        "intern_stipend_usd": "$10,000 - $16,000 / mo",
        "fresher_inr": "INR 18 - 35 LPA",
        "fresher_min_lpa": 18.0,
        "fresher_max_lpa": 35.0,
        "mid_inr": "INR 32 - 60 LPA",
        "mid_min_lpa": 32.0,
        "mid_max_lpa": 60.0,
        "senior_inr": "INR 60 - 1.2Cr+ LPA",
        "senior_min_lpa": 60.0,
        "senior_max_lpa": 120.0,
        "fresher_usd": "$145K - $210K",
        "fresher_min_usd": 145,
        "fresher_max_usd": 210,
        "mid_usd": "$200K - $290K",
        "mid_min_usd": 200,
        "mid_max_usd": 290,
        "senior_usd": "$280K - $450K+",
        "senior_min_usd": 280,
        "senior_max_usd": 450,
        "perk_highlights": "50-100% Performance Bonus + Relocation + Elite Sign-On",
        "top_recruiters_india": ["Tower Research", "Graviton", "Quadeye", "Goldman Sachs", "JP Morgan Quant", "DE Shaw"]
    },
    "technical_product_manager": {
        "intern_stipend_inr": "INR 40K - 1.0L / mo",
        "intern_stipend_usd": "$6,000 - $9,000 / mo",
        "fresher_inr": "INR 12 - 20 LPA",
        "fresher_min_lpa": 12.0,
        "fresher_max_lpa": 20.0,
        "mid_inr": "INR 22 - 36 LPA",
        "mid_min_lpa": 22.0,
        "mid_max_lpa": 36.0,
        "senior_inr": "INR 38 - 68+ LPA",
        "senior_min_lpa": 38.0,
        "senior_max_lpa": 68.0,
        "fresher_usd": "$108K - $140K",
        "fresher_min_usd": 108,
        "fresher_max_usd": 140,
        "mid_usd": "$145K - $185K",
        "mid_min_usd": 145,
        "mid_max_usd": 185,
        "senior_usd": "$195K - $285K+",
        "senior_min_usd": 195,
        "senior_max_usd": 285,
        "perk_highlights": "Leadership Bonus + Stock Grants + Executive Mentorship",
        "top_recruiters_india": ["Google APM", "Flipkart APM", "Microsoft PM", "Razorpay", "Meesho", "LinkedIn"]
    },
    "game_3d_graphics_engineer": {
        "intern_stipend_inr": "INR 30K - 85K / mo",
        "intern_stipend_usd": "$5,500 - $8,500 / mo",
        "fresher_inr": "INR 8 - 15 LPA",
        "fresher_min_lpa": 8.0,
        "fresher_max_lpa": 15.0,
        "mid_inr": "INR 16 - 28 LPA",
        "mid_min_lpa": 16.0,
        "mid_max_lpa": 28.0,
        "senior_inr": "INR 30 - 54+ LPA",
        "senior_min_lpa": 30.0,
        "senior_max_lpa": 54.0,
        "fresher_usd": "$95K - $128K",
        "fresher_min_usd": 95,
        "fresher_max_usd": 128,
        "mid_usd": "$130K - $170K",
        "mid_min_usd": 130,
        "mid_max_usd": 170,
        "senior_usd": "$175K - $245K+",
        "senior_min_usd": 175,
        "senior_max_usd": 245,
        "perk_highlights": "Royalty / Title Launch Bonus + High-End Workstation + ESOPs",
        "top_recruiters_india": ["Rockstar India", "Ubisoft India", "Zynga", "EA Hyderabad", "Nvidia Graphics", "MPL"]
    }
}


MOCK_TEST_QUESTIONS = [
    # --- AI / ML Engineer (8) ---
    {
        "id": "ai_1", "role_id": "ai_ml_engineer", "topic": "Machine Learning Basics", "difficulty": "Beginner",
        "question": "Which metric is best suited for evaluating a binary classifier on a heavily imbalanced fraud detection dataset (99% negative, 1% positive)?",
        "options": ["Accuracy", "Precision-Recall AUC (PR-AUC) & F1-Score", "Mean Squared Error (MSE)", "R-Squared"],
        "correct_index": 1,
        "explanation": "On imbalanced datasets, predicting all negatives gives 99% accuracy while missing all fraud cases. PR-AUC and F1-Score capture precision and recall on the minority class."
    },
    {
        "id": "ai_2", "role_id": "ai_ml_engineer", "topic": "Deep Learning", "difficulty": "Beginner",
        "question": "Why is the ReLU activation function f(x) = max(0, x) preferred over Sigmoid in hidden layers of deep neural networks?",
        "options": ["It outputs probabilities between 0 and 1", "It prevents vanishing gradients for positive activations and is computationally fast", "It guarantees zero dead neurons", "It eliminates the need for bias terms"],
        "correct_index": 1,
        "explanation": "Sigmoid saturates at large magnitudes (gradient near 0), causing vanishing gradients. ReLU has a constant gradient of 1 for x > 0 and requires only a threshold check."
    },
    {
        "id": "ai_3", "role_id": "ai_ml_engineer", "topic": "Transformers & LLMs", "difficulty": "Intermediate",
        "question": "In Scaled Dot-Product Attention: softmax((Q·K^T) / sqrt(d_k)) · V, why do we divide by sqrt(d_k)?",
        "options": ["To reduce memory usage of the KV cache", "To prevent large dot products from pushing softmax into regions with tiny gradients", "To normalize token sequence length", "To make attention causal for decoding"],
        "correct_index": 1,
        "explanation": "As dimension d_k grows, dot product variance scales by d_k. Dividing by sqrt(d_k) keeps variance at 1 so softmax does not saturate."
    },
    {
        "id": "ai_4", "role_id": "ai_ml_engineer", "topic": "RAG & Vector Search", "difficulty": "Intermediate",
        "question": "Which technique directly reduces LLM hallucinations when answering questions over private enterprise documents?",
        "options": ["Increasing temperature to 1.5", "Retrieval-Augmented Generation (RAG) with grounded citations and hybrid search", "Removing system prompts", "Using greedy decoding only"],
        "correct_index": 1,
        "explanation": "RAG retrieves verified context chunks from a vector/keyword index and constrains the LLM to answer using retrieved evidence."
    },
    {
        "id": "ai_5", "role_id": "ai_ml_engineer", "topic": "Optimization & Training", "difficulty": "Intermediate",
        "question": "What problem does Dropout solve during neural network training?",
        "options": ["Slow disk I/O during data loading", "Overfitting by preventing neuron co-adaptation", "Exploding gradients in RNNs", "Class imbalance in labels"],
        "correct_index": 1,
        "explanation": "Dropout randomly zeroes a fraction of activations during training, forcing redundant representations and acting as regularizer/ensemble."
    },
    {
        "id": "ai_6", "role_id": "ai_ml_engineer", "topic": "LLM Fine-Tuning", "difficulty": "Pro",
        "question": "How does LoRA (Low-Rank Adaptation) reduce GPU memory when fine-tuning a 7B parameter LLM?",
        "options": ["It deletes 90% of attention heads permanently", "It freezes base weights and trains small low-rank decomposition matrices A and B (W + BA)", "It trains only on CPU RAM", "It replaces transformers with linear regression"],
        "correct_index": 1,
        "explanation": "LoRA freezes pretrained weights W and injects trainable rank-r matrices B·A (r << d), cutting trainable parameters and optimizer state memory dramatically."
    },
    {
        "id": "ai_7", "role_id": "ai_ml_engineer", "topic": "MLOps & Serving", "difficulty": "Pro",
        "question": "What does PagedAttention in vLLM optimize during high-throughput LLM inference?",
        "options": ["Training dataset tokenization", "Non-contiguous KV-cache memory allocation to eliminate fragmentation and increase batch size", "Weight quantization to INT1", "Gradient checkpointing during pretraining"],
        "correct_index": 1,
        "explanation": "PagedAttention partitions the KV cache into fixed-size memory blocks mapped like OS virtual memory pages, preventing memory waste."
    },
    {
        "id": "ai_8", "role_id": "ai_ml_engineer", "topic": "Classical ML", "difficulty": "Intermediate",
        "question": "In Gradient Boosted Decision Trees (XGBoost), what does each subsequent tree fit?",
        "options": ["Randomly sampled independent labels", "The negative gradient (pseudo-residuals) of the loss function from previous trees", "A completely different target column", "Only the misclassified validation rows"],
        "correct_index": 1,
        "explanation": "Gradient boosting sequentially adds weak learners trained to predict the negative gradient of the loss with respect to current predictions."
    },

    # --- Full Stack Cloud Engineer (8) ---
    {
        "id": "fs_1", "role_id": "fullstack_engineer", "topic": "JavaScript Internals", "difficulty": "Beginner",
        "question": "In JavaScript's Event Loop, which queue has higher priority after the call stack empties?",
        "options": ["Macrotask queue (setTimeout)", "Microtask queue (Promise.then / queueMicrotask)", "Rendering animation frames", "Network I/O polling"],
        "correct_index": 1,
        "explanation": "The Event Loop drains the entire Microtask queue (Promises) before picking the next Macrotask (setTimeout, setInterval)."
    },
    {
        "id": "fs_2", "role_id": "fullstack_engineer", "topic": "HTTP & REST APIs", "difficulty": "Beginner",
        "question": "Which HTTP status code should a REST API return when a resource is successfully created via POST?",
        "options": ["200 OK", "201 Created", "204 No Content", "301 Moved Permanently"],
        "correct_index": 1,
        "explanation": "201 Created indicates the request succeeded and led to creation of one or more new resources."
    },
    {
        "id": "fs_3", "role_id": "fullstack_engineer", "topic": "React & Frontend", "difficulty": "Intermediate",
        "question": "Why should list items in React have a stable, unique `key` prop instead of using the array index when items reorder?",
        "options": ["Keys style the DOM elements", "React's reconciliation uses keys to match elements across renders and avoid corrupted component state", "Array indexes throw syntax errors in JSX", "Keys encrypt props in the browser"],
        "correct_index": 1,
        "explanation": "Using array index as key causes React to reuse component state for the wrong item if the list is sorted, filtered, or prepended."
    },
    {
        "id": "fs_4", "role_id": "fullstack_engineer", "topic": "Web Security", "difficulty": "Intermediate",
        "question": "What is the safest way to store a JWT/session token in a web browser to defend against XSS theft?",
        "options": ["localStorage", "sessionStorage", "HttpOnly, Secure, SameSite Cookie", "URL query parameter"],
        "correct_index": 2,
        "explanation": "HttpOnly cookies cannot be read by JavaScript (`document.cookie`), protecting tokens from XSS scripts, while SameSite mitigates CSRF."
    },
    {
        "id": "fs_5", "role_id": "fullstack_engineer", "topic": "Caching & Redis", "difficulty": "Intermediate",
        "question": "In the Cache-Aside pattern, what happens on a cache miss?",
        "options": ["The cache server queries the database automatically", "The application reads from the DB, writes the result to the cache with a TTL, and returns it", "The request returns 404 immediately", "The database is bypassed permanently"],
        "correct_index": 1,
        "explanation": "In Cache-Aside (lazy loading), the app checks Redis first; on a miss, it fetches from DB, populates Redis with TTL, and responds."
    },
    {
        "id": "fs_6", "role_id": "fullstack_engineer", "topic": "Database Indexing", "difficulty": "Pro",
        "question": "Given a composite B-Tree index on `(user_id, created_at)`, which query CANNOT efficiently use this index?",
        "options": ["WHERE user_id = 42", "WHERE user_id = 42 AND created_at > '2026-01-01'", "WHERE created_at > '2026-01-01'", "WHERE user_id = 42 ORDER BY created_at DESC"],
        "correct_index": 2,
        "explanation": "B-Tree composite indexes follow the leftmost prefix rule; filtering only on the second column `created_at` cannot seek the index root."
    },
    {
        "id": "fs_7", "role_id": "fullstack_engineer", "topic": "System Design", "difficulty": "Pro",
        "question": "Which algorithm is ideal for building a distributed rate limiter in Redis that prevents burst spikes at window boundaries?",
        "options": ["Fixed Window Counter", "Sliding Window Log / Token Bucket via Lua script", "Bubble Sort", "Round-Robin DNS"],
        "correct_index": 1,
        "explanation": "Fixed windows allow 2x traffic spikes across minute boundaries; Token Bucket or Sliding Window enforced atomically via Redis Lua avoids bursts."
    },
    {
        "id": "fs_8", "role_id": "fullstack_engineer", "topic": "API Design", "difficulty": "Intermediate",
        "question": "How do you make a payment API endpoint idempotent against client network retries?",
        "options": ["Use GET instead of POST", "Require a client-generated Idempotency-Key header stored atomically with the transaction state", "Increase request timeout to 10 minutes", "Disable retries on frontend"],
        "correct_index": 1,
        "explanation": "Storing an Idempotency-Key in DB/Redis lets the server return the cached outcome for duplicate retries without double-charging."
    },

    # --- Cloud & DevOps Engineer (8) ---
    {
        "id": "cd_1", "role_id": "cloud_devops_engineer", "topic": "Docker & Containers", "difficulty": "Beginner",
        "question": "What is the main advantage of a multi-stage Dockerfile?",
        "options": ["It runs multiple OS kernels inside one container", "It keeps final production images tiny and secure by discarding build tools and compilers", "It bypasses Linux namespaces", "It automatically provisions AWS RDS"],
        "correct_index": 1,
        "explanation": "Multi-stage builds compile binaries in a builder stage and copy only the runtime artifact into a minimal base image like distroless/alpine."
    },
    {
        "id": "cd_2", "role_id": "cloud_devops_engineer", "topic": "Linux & Networking", "difficulty": "Beginner",
        "question": "Which Linux command displays active listening TCP/UDP ports and socket connections?",
        "options": ["chmod -R", "ss -tulnp (or netstat -tulnp)", "df -h", "grep -v"],
        "correct_index": 1,
        "explanation": "`ss -tulnp` inspects listening TCP/UDP sockets along with process PIDs."
    },
    {
        "id": "cd_3", "role_id": "cloud_devops_engineer", "topic": "Kubernetes", "difficulty": "Intermediate",
        "question": "In Kubernetes, what is the difference between a Readiness Probe and a Liveness Probe?",
        "options": ["Readiness restarts the pod; Liveness adds it to Service endpoints", "Readiness controls whether a Pod receives Service traffic; Liveness restarts the container if it is stuck/deadlocked", "Both do the exact same thing", "Liveness only checks disk space"],
        "correct_index": 1,
        "explanation": "Failing Readiness removes the pod IP from Service endpoints temporarily; failing Liveness triggers kubelet to restart the container."
    },
    {
        "id": "cd_4", "role_id": "cloud_devops_engineer", "topic": "Terraform / IaC", "difficulty": "Intermediate",
        "question": "Why should Terraform state (`terraform.tfstate`) be stored in a remote backend like S3 with DynamoDB locking in teams?",
        "options": ["To make HCL syntax shorter", "To share state centrally and prevent concurrent `apply` runs from corrupting cloud resources", "To avoid needing IAM permissions", "To run containers faster"],
        "correct_index": 1,
        "explanation": "Remote state + state locking guarantees only one engineer/CI pipeline modifies infrastructure state at a time."
    },
    {
        "id": "cd_5", "role_id": "cloud_devops_engineer", "topic": "AWS Architecture", "difficulty": "Intermediate",
        "question": "How do EC2 instances inside a private VPC subnet download OS patches from the internet without being directly reachable from outside?",
        "options": ["Attach a public IP directly", "Route outbound traffic through a NAT Gateway placed in a public subnet", "Delete all Security Groups", "Use Route53 health checks"],
        "correct_index": 1,
        "explanation": "A NAT Gateway allows private subnet instances to initiate outbound internet connections while blocking unsolicited inbound connections."
    },
    {
        "id": "cd_6", "role_id": "cloud_devops_engineer", "topic": "SRE & Observability", "difficulty": "Pro",
        "question": "If an API service has a 99.9% monthly availability SLO, roughly how much error budget (downtime) exists in a 30-day month?",
        "options": ["7.2 hours", "43.2 minutes", "4.3 minutes", "24 hours"],
        "correct_index": 1,
        "explanation": "0.1% of 30 days (43,200 minutes) equals 43.2 minutes of allowable error budget."
    },
    {
        "id": "cd_7", "role_id": "cloud_devops_engineer", "topic": "Container Security", "difficulty": "Pro",
        "question": "Which Linux kernel features isolate container filesystems/PIDs and restrict CPU/RAM limits respectively?",
        "options": ["iptables and cron", "Namespaces (isolation) and cgroups (resource limits)", "systemd and SELinux only", "swap and initrd"],
        "correct_index": 1,
        "explanation": "Linux Namespaces isolate views (PID, net, mnt), while control groups (cgroups) enforce CPU, memory, and I/O quotas."
    },
    {
        "id": "cd_8", "role_id": "cloud_devops_engineer", "topic": "CI/CD & GitOps", "difficulty": "Intermediate",
        "question": "What characterizes a Blue-Green deployment strategy?",
        "options": ["Deploying code directly onto live servers via FTP", "Running two identical production environments and switching router traffic instantaneously after verification", "Deploying only on weekends", "Restarting all pods simultaneously with downtime"],
        "correct_index": 1,
        "explanation": "Blue-Green keeps an idle identical environment for validation and enables instant zero-downtime cutover and rollback."
    },

    # --- Data Engineer (8) ---
    {
        "id": "de_1", "role_id": "data_engineer", "topic": "SQL & Analytics", "difficulty": "Beginner",
        "question": "What is the difference between `RANK()` and `DENSE_RANK()` in SQL window functions when two rows tie for 1st place?",
        "options": ["RANK skips 2 (gives 1,1,3); DENSE_RANK does not skip (gives 1,1,2)", "DENSE_RANK skips 2; RANK does not", "Both assign unique sequential numbers", "RANK only works with GROUP BY"],
        "correct_index": 0,
        "explanation": "RANK() leaves gaps after ties (1,1,3), whereas DENSE_RANK() assigns consecutive integers (1,1,2)."
    },
    {
        "id": "de_2", "role_id": "data_engineer", "topic": "Storage Formats", "difficulty": "Beginner",
        "question": "Why is Apache Parquet vastly faster than CSV for analytical warehouse queries (`SELECT AVG(price)`)?",
        "options": ["Parquet stores data row-by-row as plain text", "Parquet is columnar, enabling column pruning, predicate pushdown, and high compression", "Parquet disables schema enforcement", "CSV cannot store numbers"],
        "correct_index": 1,
        "explanation": "Columnar layout lets engines read only the `price` column bytes and skip row groups using min/max statistics."
    },
    {
        "id": "de_3", "role_id": "data_engineer", "topic": "Apache Spark", "difficulty": "Intermediate",
        "question": "In Apache Spark, which type of transformation triggers a costly network Shuffle across executors?",
        "options": ["map() and filter()", "groupByKey() and repartition()", "select() and withColumn()", "limit(10) on local partition"],
        "correct_index": 1,
        "explanation": "Wide transformations like `groupByKey`, `join` (non-broadcast), and `repartition` require redistributing keys across network partitions."
    },
    {
        "id": "de_4", "role_id": "data_engineer", "topic": "Apache Kafka", "difficulty": "Intermediate",
        "question": "How does Apache Kafka guarantee strict ordering of events for a specific `user_id`?",
        "options": ["By using random partitions", "By using `user_id` as the message key so all events for that user go to the same partition", "By setting replication factor to 1", "By running consumers in batch mode only"],
        "correct_index": 1,
        "explanation": "Kafka guarantees ordering strictly within a single partition; hashing the same key routes related events to the same partition."
    },
    {
        "id": "de_5", "role_id": "data_engineer", "topic": "Data Modeling", "difficulty": "Intermediate",
        "question": "In a Kimball Star Schema, what do Fact tables store compared to Dimension tables?",
        "options": ["Fact tables store descriptive text; Dimension tables store transactions", "Fact tables store quantitative metrics/events and foreign keys; Dimension tables store descriptive attributes", "Both store identical schemas", "Fact tables never have timestamps"],
        "correct_index": 1,
        "explanation": "Fact tables capture measurable events (sales amount, clicks), while Dimensions hold context (user, product, date)."
    },
    {
        "id": "de_6", "role_id": "data_engineer", "topic": "Spark Optimization", "difficulty": "Pro",
        "question": "When joining a 500 GB events table with a 20 MB countries lookup table in Spark, which join strategy avoids shuffling the 500 GB table?",
        "options": ["Sort-Merge Join", "Broadcast Hash Join", "Cartesian Cross Join", "Shuffle Hash Join"],
        "correct_index": 1,
        "explanation": "Broadcast Hash Join copies the small 20 MB table to every executor so the 500 GB table is joined locally without shuffling."
    },
    {
        "id": "de_7", "role_id": "data_engineer", "topic": "Airflow & Orchestration", "difficulty": "Intermediate",
        "question": "Why should Apache Airflow DAG tasks be designed to be idempotent?",
        "options": ["So tasks run without Python", "So re-running or backfilling a failed date partition produces the exact same clean output without duplicates", "To skip unit tests", "To disable retries"],
        "correct_index": 1,
        "explanation": "Idempotent tasks (e.g., overwrite partition or MERGE) prevent duplicate rows when retries or backfills occur."
    },
    {
        "id": "de_8", "role_id": "data_engineer", "topic": "Lakehouse & Iceberg", "difficulty": "Pro",
        "question": "What problem do open table formats like Delta Lake and Apache Iceberg solve over raw Parquet files on S3?",
        "options": ["They replace SQL with HTML", "ACID transactions, time travel, schema evolution, and atomic snapshot isolation on object storage", "They convert S3 into a relational MySQL instance", "They eliminate the need for compute engines"],
        "correct_index": 1,
        "explanation": "Delta/Iceberg maintain metadata transaction logs on top of Parquet so concurrent readers/writers get ACID guarantees."
    },

    # --- Cybersecurity Analyst (8) ---
    {
        "id": "cs_1", "role_id": "cybersecurity_analyst", "topic": "OWASP Top 10", "difficulty": "Beginner",
        "question": "What is the primary defense against SQL Injection (SQLi) vulnerabilities?",
        "options": ["Hiding error messages with CSS", "Parameterized Queries / Prepared Statements", "Base64 encoding SQL strings", "Switching from HTTP to FTP"],
        "correct_index": 1,
        "explanation": "Prepared statements bind user input strictly as data values rather than executable SQL syntax."
    },
    {
        "id": "cs_2", "role_id": "cybersecurity_analyst", "topic": "Cryptography", "difficulty": "Beginner",
        "question": "Why should user passwords be stored with bcrypt or Argon2 instead of plain SHA-256?",
        "options": ["SHA-256 is encrypted symmetrically", "bcrypt/Argon2 use per-user salts and adaptive work factors (memory/CPU hard) to resist GPU brute-force", "SHA-256 outputs variable lengths", "bcrypt is reversible"],
        "correct_index": 1,
        "explanation": "Fast hashes like SHA-256 can be cracked at billions of guesses/sec on GPUs; salted slow KDFs like Argon2id/bcrypt thwart rainbow tables and brute force."
    },
    {
        "id": "cs_3", "role_id": "cybersecurity_analyst", "topic": "Web AppSec", "difficulty": "Intermediate",
        "question": "Which HTTP header/policy strictly restricts which domains can execute JavaScript on your site to mitigate XSS?",
        "options": ["Access-Control-Allow-Origin", "Content-Security-Policy (CSP)", "X-Powered-By", "Cache-Control"],
        "correct_index": 1,
        "explanation": "CSP (`script-src 'self'`) instructs browsers to block unauthorized inline scripts and untrusted external JS sources."
    },
    {
        "id": "cs_4", "role_id": "cybersecurity_analyst", "topic": "Network Security", "difficulty": "Intermediate",
        "question": "During a TCP 3-way handshake, what is the exact packet flag sequence?",
        "options": ["ACK -> SYN -> FIN", "SYN -> SYN-ACK -> ACK", "RST -> SYN -> ACK", "FIN -> ACK -> SYN"],
        "correct_index": 1,
        "explanation": "Client sends SYN, server replies SYN-ACK, client confirms with ACK to establish the TCP connection."
    },
    {
        "id": "cs_5", "role_id": "cybersecurity_analyst", "topic": "AppSec Exploitation", "difficulty": "Intermediate",
        "question": "What is Server-Side Request Forgery (SSRF)?",
        "options": ["Tricking a user's browser into clicking a button", "Abusing a server endpoint to make requests to internal cloud metadata (e.g., 169.254.169.254) or private services", "Overloading CPU with regex", "Guessing weak SSH passwords"],
        "correct_index": 1,
        "explanation": "SSRF coerces a backend server to fetch attacker-chosen URLs, potentially exposing internal network services or IAM metadata."
    },
    {
        "id": "cs_6", "role_id": "cybersecurity_analyst", "topic": "TLS & PKI", "difficulty": "Pro",
        "question": "Why does TLS 1.3 prefer Ephemeral Diffie-Hellman (ECDHE) for key exchange?",
        "options": ["It skips server certificates", "It provides Perfect Forward Secrecy (PFS) so past recorded traffic cannot be decrypted even if the server's private key leaks later", "It removes symmetric encryption", "It uses MD5 signatures"],
        "correct_index": 1,
        "explanation": "Ephemeral session keys are discarded after the connection ends, ensuring compromised long-term keys cannot decrypt historical sessions."
    },
    {
        "id": "cs_7", "role_id": "cybersecurity_analyst", "topic": "SIEM & Incident Response", "difficulty": "Pro",
        "question": "In Incident Response (NIST SP 800-61), what immediately follows Detection & Analysis?",
        "options": ["Lessons Learned", "Containment, Eradication, and Recovery", "Public Press Release", "Preparation"],
        "correct_index": 1,
        "explanation": "Once an intrusion is detected and scoped, responders contain the blast radius, eradicate persistence, recover systems, and then document lessons learned."
    },
    {
        "id": "cs_8", "role_id": "cybersecurity_analyst", "topic": "Linux Hardening", "difficulty": "Beginner",
        "question": "What does the Principle of Least Privilege mean in IAM and Linux administration?",
        "options": ["Give every developer root access for speed", "Grant users and services only the minimum permissions strictly required to perform their task", "Disable all user accounts", "Store sudo passwords in plaintext"],
        "correct_index": 1,
        "explanation": "Least privilege minimizes damage if an account or service token is compromised."
    },

    # --- Low-Level Systems / Embedded Engineer (8) ---
    {
        "id": "sys_1", "role_id": "systems_embedded_engineer", "topic": "C Memory Model", "difficulty": "Beginner",
        "question": "Where are local non-static variables inside a C function stored in memory?",
        "options": ["Heap segment", "Call Stack", "Read-only .rodata segment", "BSS segment"],
        "correct_index": 1,
        "explanation": "Local automatic variables live in the function's stack frame and are popped when the function returns."
    },
    {
        "id": "sys_2", "role_id": "systems_embedded_engineer", "topic": "Modern C++", "difficulty": "Intermediate",
        "question": "What does RAII (Resource Acquisition Is Initialization) guarantee in C++?",
        "options": ["Manual `free()` calls everywhere", "Resources (memory, mutexes, file handles) are tied to object lifetimes and automatically released in destructors", "Garbage collection pauses", "Zero stack usage"],
        "correct_index": 1,
        "explanation": "RAII (e.g., `std::unique_ptr`, `std::lock_guard`) guarantees cleanup even when exceptions or early returns occur."
    },
    {
        "id": "sys_3", "role_id": "systems_embedded_engineer", "topic": "OS Internals", "difficulty": "Intermediate",
        "question": "What is a TLB (Translation Lookaside Buffer) in CPU memory management?",
        "options": ["A disk cache for log files", "A fast hardware cache storing recent virtual-to-physical page table translations", "A network packet buffer", "A compiler optimization flag"],
        "correct_index": 1,
        "explanation": "The TLB accelerates virtual memory translation by avoiding multi-level page table walks on every memory access."
    },
    {
        "id": "sys_4", "role_id": "systems_embedded_engineer", "topic": "Concurrency & Deadlocks", "difficulty": "Intermediate",
        "question": "Which simple lock-ordering discipline prevents circular-wait deadlocks when acquiring Mutex A and Mutex B?",
        "options": ["Acquire locks in random order", "Always acquire mutexes in a consistent global order (e.g., A before B across all threads)", "Use `sleep(1)` inside critical sections", "Disable all mutexes"],
        "correct_index": 1,
        "explanation": "Enforcing a strict global lock hierarchy breaks the circular-wait Coffman condition, preventing deadlock."
    },
    {
        "id": "sys_5", "role_id": "systems_embedded_engineer", "topic": "Rust Ownership", "difficulty": "Intermediate",
        "question": "How does Rust prevent data races at compile time?",
        "options": ["Via a runtime garbage collector", "Its borrow checker enforces either multiple immutable references (`&T`) OR one mutable reference (`&mut T`), never both simultaneously", "By running single-threaded only", "By copying every struct on every line"],
        "correct_index": 1,
        "explanation": "Rust's aliasing XOR mutability rule statically prevents unsynchronized concurrent writes."
    },
    {
        "id": "sys_6", "role_id": "systems_embedded_engineer", "topic": "Embedded / RTOS", "difficulty": "Pro",
        "question": "What is Priority Inversion in an RTOS, and how is it mitigated?",
        "options": ["When a high-priority task waits on a lock held by a low-priority task preempted by a medium-priority task; mitigated via Priority Inheritance", "When CPU clock drops to 0 Hz", "When RAM overflows into ROM", "Using polling instead of interrupts"],
        "correct_index": 0,
        "explanation": "Priority Inheritance temporarily boosts the lock-holding low-priority task to the waiting high-priority task's level so it finishes and releases the lock."
    },
    {
        "id": "sys_7", "role_id": "systems_embedded_engineer", "topic": "CPU Architecture", "difficulty": "Pro",
        "question": "What causes 'False Sharing' in multi-core C++/Rust programs?",
        "options": ["Two processes sharing a TCP port", "Two threads on different cores modifying independent variables that reside on the same 64-byte CPU cache line", "Using virtual functions", "Stack overflow"],
        "correct_index": 1,
        "explanation": "MESI cache coherence invalidates the entire 64B cache line across cores on every write; padding/aligning (`alignas(64)`) eliminates false sharing."
    },
    {
        "id": "sys_8", "role_id": "systems_embedded_engineer", "topic": "Embedded C", "difficulty": "Beginner",
        "question": "Why must memory-mapped hardware status registers in C be declared with the `volatile` keyword?",
        "options": ["To make the variable thread-safe across CPU cores", "To prevent the compiler from caching or optimizing away reads/writes that hardware can change externally", "To allocate it on the heap", "To convert it to float"],
        "correct_index": 1,
        "explanation": "`volatile` tells the compiler every read/write must hit the actual memory address because hardware/ISRs can alter it outside normal program flow."
    },

    # --- Mobile Engineer (6) ---
    {
        "id": "mob_1", "role_id": "mobile_engineer", "topic": "Mobile Architecture", "difficulty": "Beginner",
        "question": "Why should network calls and heavy JSON parsing NEVER run on the Android/iOS Main (UI) thread?",
        "options": ["Main thread has no internet permission", "Blocking the UI thread causes dropped frames (<60fps) and ANR (Application Not Responding) crashes", "Main thread cannot access variables", "It drains battery only on Wi-Fi"],
        "correct_index": 1,
        "explanation": "UI rendering occurs every 16.6ms (60fps); blocking the main thread freezes touch input and triggers OS ANR watchdogs."
    },
    {
        "id": "mob_2", "role_id": "mobile_engineer", "topic": "Flutter & Declarative UI", "difficulty": "Beginner",
        "question": "In Flutter, what is the core difference between `StatelessWidget` and `StatefulWidget`?",
        "options": ["StatelessWidget cannot take constructor arguments", "StatefulWidget holds a mutable `State` object that persists across rebuilds and updates via `setState()`", "StatefulWidget runs on native C++ only", "StatelessWidget cannot render buttons"],
        "correct_index": 1,
        "explanation": "Widgets are immutable descriptions, while `State` preserves mutable state across tree rebuilds."
    },
    {
        "id": "mob_3", "role_id": "mobile_engineer", "topic": "Offline-First Sync", "difficulty": "Intermediate",
        "question": "What is the best pattern for building an offline-first mobile app?",
        "options": ["Show an error screen whenever offline", "Write locally to SQLite/Room first as Single Source of Truth and sync to REST APIs via background workers", "Store all data in RAM arrays", "Disable caching"],
        "correct_index": 1,
        "explanation": "Local DB as Single Source of Truth gives instant UI reads and resilient background sync when connectivity returns."
    },
    {
        "id": "mob_4", "role_id": "mobile_engineer", "topic": "Memory Management", "difficulty": "Intermediate",
        "question": "In iOS Swift (ARC), how do you prevent a retain cycle inside a closure capturing `self`?",
        "options": ["Use `[strong self]`", "Use `[weak self]` or `[unowned self]` capture list", "Convert class to enum", "Call `deinit()` manually"],
        "correct_index": 1,
        "explanation": "Strong reference cycles prevent ARC reference counts from hitting zero; `[weak self]` breaks the cycle."
    },
    {
        "id": "mob_5", "role_id": "mobile_engineer", "topic": "Performance", "difficulty": "Pro",
        "question": "Why should large scrollable feeds use `RecyclerView` / `ListView.builder` / `FlatList` instead of rendering all items in a Column?",
        "options": ["They automatically translate text", "They virtualize and recycle only visible viewport items, keeping memory O(1) instead of O(N)", "They disable scrolling physics", "They bypass GPU rendering"],
        "correct_index": 1,
        "explanation": "View recycling creates only enough widget/view instances to fill the screen plus a small buffer."
    },
    {
        "id": "mob_6", "role_id": "mobile_engineer", "topic": "Security", "difficulty": "Intermediate",
        "question": "Where should sensitive OAuth refresh tokens be stored on mobile devices?",
        "options": ["Plain SharedPreferences / UserDefaults", "Android Keystore (EncryptedSharedPreferences) / iOS Keychain", "Hardcoded in `strings.xml`", "Public external SD card"],
        "correct_index": 1,
        "explanation": "Keychain and Android Keystore hardware-back sensitive secrets with OS-level encryption."
    },

    # --- FinTech / Quant Engineer (6) ---
    {
        "id": "fq_1", "role_id": "fintech_quant_engineer", "topic": "Probability & EV", "difficulty": "Beginner",
        "question": "You roll a fair 6-sided die and win $X equal to the face value. What is the expected value E[X]?",
        "options": ["3.0", "3.5", "4.0", "2.5"],
        "correct_index": 1,
        "explanation": "(1+2+3+4+5+6)/6 = 21/6 = 3.5."
    },
    {
        "id": "fq_2", "role_id": "fintech_quant_engineer", "topic": "Market Microstructure", "difficulty": "Intermediate",
        "question": "In a Limit Order Book (LOB), which matching rule is standard on major electronic exchanges like NASDAQ/NSE?",
        "options": ["Random Match", "Price-Time Priority (FIFO at best price level)", "LIFO (Last-In First-Out)", "Size-Only Priority"],
        "correct_index": 1,
        "explanation": "Orders at the best aggressive price match first; ties at the same price level are filled in FIFO time order."
    },
    {
        "id": "fq_3", "role_id": "fintech_quant_engineer", "topic": "Low-Latency C++", "difficulty": "Pro",
        "question": "Why do ultra-low latency trading hot paths avoid `new`/`malloc` and virtual functions?",
        "options": ["They don't compile on Linux", "Heap allocation locks/fragmentation and vtable pointer chasing cause unpredictable microsecond latency spikes and cache misses", "C++ forbids `new` in main()", "Stack memory is slower than heap"],
        "correct_index": 1,
        "explanation": "Hot paths pre-allocate object pools/ring buffers and use templates/CRTP to achieve deterministic nanosecond latency."
    },
    {
        "id": "fq_4", "role_id": "fintech_quant_engineer", "topic": "Quantitative Finance", "difficulty": "Intermediate",
        "question": "What does the Sharpe Ratio measure for a trading strategy?",
        "options": ["Total gross profit ignoring risk", "Excess return per unit of volatility (standard deviation)", "Maximum latency in microseconds", "Number of daily trades"],
        "correct_index": 1,
        "explanation": "Sharpe = (R_p - R_f) / sigma_p, measuring risk-adjusted return."
    },
    {
        "id": "fq_5", "role_id": "fintech_quant_engineer", "topic": "Lock-Free Concurrency", "difficulty": "Pro",
        "question": "In a Single-Producer Single-Consumer (SPSC) lock-free ring buffer, what prevents tearing between head/tail indices?",
        "options": ["Global `pthread_mutex_lock`", "Atomic acquire-release (`std::memory_order_acquire`/`release`) operations on head and tail indices", "Using `sleep(0)`", "Disabling compiler optimization"],
        "correct_index": 1,
        "explanation": "Acquire-release atomics establish happens-before ordering so the consumer never reads partially written slot data."
    },
    {
        "id": "fq_6", "role_id": "fintech_quant_engineer", "topic": "Risk Management", "difficulty": "Intermediate",
        "question": "What does '1-Day 99% Value at Risk (VaR) = $2M' mean?",
        "options": ["Maximum possible loss is $2M", "There is only a 1% probability of losing more than $2M over a 1-day horizon under normal conditions", "Average daily profit is $2M", "Portfolio value is $2M"],
        "correct_index": 1,
        "explanation": "VaR estimates a loss threshold at a given confidence level (99%) over a specified timeframe."
    },

    # --- Technical Product Manager (6) ---
    {
        "id": "pm_1", "role_id": "technical_product_manager", "topic": "Prioritization", "difficulty": "Beginner",
        "question": "In the RICE prioritization framework, what does the formula calculate?",
        "options": ["(Revenue × Cost) / Time", "(Reach × Impact × Confidence) / Effort", "(Risk × Effort) / Reach", "(Users + Bugs) / Sprints"],
        "correct_index": 1,
        "explanation": "RICE scores initiatives by estimated users reached, impact, confidence %, divided by engineering effort."
    },
    {
        "id": "pm_2", "role_id": "technical_product_manager", "topic": "Experimentation & A/B Testing", "difficulty": "Intermediate",
        "question": "Why is 'peeking' and stopping an A/B test early as soon as p < 0.05 a serious mistake?",
        "options": ["It saves server cost", "It dramatically inflates false-positive rates (Type I error); tests must run to predetermined sample size", "It increases conversion automatically", "It violates GDPR"],
        "correct_index": 1,
        "explanation": "Repeated significance testing without sequential correction inflates false positives far above 5%."
    },
    {
        "id": "pm_3", "role_id": "technical_product_manager", "topic": "Product Metrics", "difficulty": "Intermediate",
        "question": "For a study-planner app, which is a strong North Star Metric rather than a Vanity Metric?",
        "options": ["Total app downloads", "Weekly Active Learners completing >= 3 roadmap milestones", "Total page impressions", "Registered emails without login"],
        "correct_index": 1,
        "explanation": "A North Star Metric captures sustained core value delivered to users, not raw top-of-funnel signups."
    },
    {
        "id": "pm_4", "role_id": "technical_product_manager", "topic": "Technical Trade-offs", "difficulty": "Pro",
        "question": "According to the CAP theorem, during a network partition between two data centers, a distributed store must choose between:",
        "options": ["Speed and Security", "Consistency (CP) and Availability (AP)", "SQL and JSON", "Cost and Latency only"],
        "correct_index": 1,
        "explanation": "When a network Partition occurs, a system either rejects writes/reads to stay Consistent or serves potentially stale data to stay Available."
    },
    {
        "id": "pm_5", "role_id": "technical_product_manager", "topic": "Product Discovery", "difficulty": "Beginner",
        "question": "What is the primary purpose of a PRD (Product Requirements Document)?",
        "options": ["Writing production C++ code", "Aligning engineering, design, and business on the problem, user stories, metrics, and scope before building", "Replacing QA testing", "Marketing press releases"],
        "correct_index": 1,
        "explanation": "A clear PRD defines the 'what' and 'why' with measurable success criteria and edge cases."
    },
    {
        "id": "pm_6", "role_id": "technical_product_manager", "topic": "Funnel Analytics", "difficulty": "Intermediate",
        "question": "If 10,000 users visit signup, 4,000 start onboarding, and 1,000 complete their first goal, where is the biggest percentage drop-off?",
        "options": ["Signup -> Onboarding (60% drop)", "Onboarding -> First Goal (75% drop)", "Both are equal", "Cannot be computed"],
        "correct_index": 1,
        "explanation": "4,000 to 1,000 is a 75% relative drop (3,000 lost out of 4,000), higher than the 60% initial drop."
    },

    # --- Game / 3D Graphics Engineer (6) ---
    {
        "id": "gm_1", "role_id": "game_3d_graphics_engineer", "topic": "3D Math", "difficulty": "Beginner",
        "question": "In 3D graphics, if the dot product of a surface normal vector N and light direction vector L is negative (N · L < 0), what does it mean?",
        "options": ["The light hits the surface perpendicularly", "The surface faces away from the light source (angle > 90 degrees)", "The vectors are parallel in the same direction", "The texture is corrupt"],
        "correct_index": 1,
        "explanation": "A · B = |A||B|cos(theta); negative cosine indicates theta > 90 degrees, meaning the surface faces away from the light."
    },
    {
        "id": "gm_2", "role_id": "game_3d_graphics_engineer", "topic": "3D Rotations", "difficulty": "Intermediate",
        "question": "Why are Quaternions preferred over Euler angles (Pitch, Yaw, Roll) for 3D character and camera interpolation?",
        "options": ["Quaternions use 2 numbers", "Quaternions avoid Gimbal Lock and support smooth SLERP interpolation", "Euler angles cannot rotate around Y", "GPUs only parse quaternions in HTML"],
        "correct_index": 1,
        "explanation": "Euler angles suffer from Gimbal Lock when two axes align; unit quaternions represent SO(3) rotations smoothly without singularities."
    },
    {
        "id": "gm_3", "role_id": "game_3d_graphics_engineer", "topic": "Rendering Pipeline", "difficulty": "Intermediate",
        "question": "What does Back-Face Culling do in a 3D rasterization pipeline?",
        "options": ["Blurs distant objects", "Discards triangles facing away from the camera before fragment shading to double performance", "Adds shadows", "Compresses audio"],
        "correct_index": 1,
        "explanation": "Closed 3D meshes have back-facing triangles occluded by front faces; culling them via winding order saves ~50% fragment work."
    },
    {
        "id": "gm_4", "role_id": "game_3d_graphics_engineer", "topic": "Spatial Partitioning", "difficulty": "Pro",
        "question": "Which spatial data structure accelerates ray tracing and broad-phase collision checks by wrapping primitives in hierarchical bounding boxes?",
        "options": ["Hash Table", "BVH (Bounding Volume Hierarchy)", "Linked List", "Min-Heap"],
        "correct_index": 1,
        "explanation": "BVH organizes triangles/objects into nested AABBs so rays skip entire subtrees in O(log N) time."
    },
    {
        "id": "gm_5", "role_id": "game_3d_graphics_engineer", "topic": "Optimization", "difficulty": "Intermediate",
        "question": "How does GPU Instancing dramatically boost FPS when rendering 10,000 trees in a forest?",
        "options": ["By disabling Z-buffering", "By drawing all 10,000 copies in a single GPU draw call using per-instance transform buffers", "By converting 3D models to 2D GIFs", "By running shaders on CPU"],
        "correct_index": 1,
        "explanation": "Draw call overhead is a major CPU-GPU bottleneck; instancing batches identical meshes with different transforms into one call."
    },
    {
        "id": "gm_6", "role_id": "game_3d_graphics_engineer", "topic": "PBR Shading", "difficulty": "Beginner",
        "question": "In Physically Based Rendering (PBR), which three core texture maps typically define surface appearance?",
        "options": ["MP3, WAV, OGG", "Albedo (Base Color), Metallic, and Roughness", "SQL, CSV, JSON", "Vertex, Index, UV only"],
        "correct_index": 1,
        "explanation": "PBR workflows combine Albedo, Metallic, Roughness (plus Normal maps) for physically plausible light response."
    },

    # --- Core CS Placement Fundamentals (16 - shared across all roles & general test) ---
    {
        "id": "csf_1", "role_id": "core_cs", "topic": "Data Structures & Algorithms", "difficulty": "Beginner",
        "question": "What is the worst-case time complexity of searching for an element in a balanced Binary Search Tree (AVL / Red-Black Tree) of N nodes?",
        "options": ["O(1)", "O(log N)", "O(N)", "O(N log N)"],
        "correct_index": 1,
        "explanation": "Balanced BST height is guaranteed to be O(log N), so search traverses at most O(log N) levels."
    },
    {
        "id": "csf_2", "role_id": "core_cs", "topic": "Data Structures & Algorithms", "difficulty": "Beginner",
        "question": "Which data structure is used internally to perform Breadth-First Search (BFS) on a graph?",
        "options": ["Stack", "Queue (FIFO)", "Priority Queue only", "Trie"],
        "correct_index": 1,
        "explanation": "BFS explores vertices level by level using a First-In-First-Out Queue."
    },
    {
        "id": "csf_3", "role_id": "core_cs", "topic": "Data Structures & Algorithms", "difficulty": "Intermediate",
        "question": "What is the time complexity of finding the Kth largest element in an unsorted array of N numbers using a Min-Heap of size K?",
        "options": ["O(N^2)", "O(N log K)", "O(K log N)", "O(N)"],
        "correct_index": 1,
        "explanation": "Maintaining a Min-Heap of size K while scanning N elements costs O(log K) per element, totaling O(N log K)."
    },
    {
        "id": "csf_4", "role_id": "core_cs", "topic": "Data Structures & Algorithms", "difficulty": "Intermediate",
        "question": "Why can Dijkstra's shortest-path algorithm fail when a graph contains negative edge weights?",
        "options": ["It runs in O(1)", "Once a vertex is popped as finalized, a later negative edge could create a shorter path to it", "Queues cannot store negative numbers", "It only works on trees"],
        "correct_index": 1,
        "explanation": "Dijkstra assumes path costs never decrease as edges are added; Bellman-Ford handles negative weights."
    },
    {
        "id": "csf_5", "role_id": "core_cs", "topic": "Data Structures & Algorithms", "difficulty": "Pro",
        "question": "Which pattern solves the 'Longest Increasing Subsequence (LIS)' problem in O(N log N) time?",
        "options": ["Greedy + Binary Search (Patience Sorting)", "Brute-force recursion", "BFS traversal", "Floyd-Warshall"],
        "correct_index": 0,
        "explanation": "Maintaining an array of smallest tail values for each subsequence length and updating with binary search (`lower_bound`) gives O(N log N)."
    },
    {
        "id": "csf_6", "role_id": "core_cs", "topic": "DBMS & SQL", "difficulty": "Beginner",
        "question": "Which ACID property guarantees that once a database transaction commits, its changes survive power loss or crashes?",
        "options": ["Atomicity", "Consistency", "Isolation", "Durability"],
        "correct_index": 3,
        "explanation": "Durability ensures committed data is persisted to non-volatile storage (via WAL/redo logs)."
    },
    {
        "id": "csf_7", "role_id": "core_cs", "topic": "DBMS & SQL", "difficulty": "Intermediate",
        "question": "What is the difference between `WHERE` and `HAVING` in SQL?",
        "options": ["`WHERE` filters rows before grouping; `HAVING` filters grouped aggregates after `GROUP BY`", "They are identical", "`HAVING` runs before `FROM`", "`WHERE` only works on numeric columns"],
        "correct_index": 0,
        "explanation": "`WHERE` filters individual rows prior to aggregation, while `HAVING` filters groups created by `GROUP BY`."
    },
    {
        "id": "csf_8", "role_id": "core_cs", "topic": "Operating Systems", "difficulty": "Beginner",
        "question": "What is the fundamental difference between a Process and a Thread?",
        "options": ["Threads have separate virtual address spaces; Processes share memory", "Processes have isolated virtual memory spaces; Threads within a process share heap/code memory", "Threads cannot run on multi-core CPUs", "Processes are always faster to create than threads"],
        "correct_index": 1,
        "explanation": "Processes isolate address spaces and OS resources; threads share the process heap/globals while keeping private stacks and registers."
    },
    {
        "id": "csf_9", "role_id": "core_cs", "topic": "Operating Systems", "difficulty": "Intermediate",
        "question": "What is 'Thrashing' in an Operating System?",
        "options": ["Fast SSD garbage collection", "Excessive page faults where the CPU spends more time swapping pages to disk than executing instructions", "A fast context switch", "CPU overclocking"],
        "correct_index": 1,
        "explanation": "When working sets exceed physical RAM, constant page-in/page-out disk I/O stalls CPU utilization."
    },
    {
        "id": "csf_10", "role_id": "core_cs", "topic": "Computer Networks", "difficulty": "Beginner",
        "question": "At which OSI layer do Routers operate to forward IP packets across networks?",
        "options": ["Layer 1 (Physical)", "Layer 2 (Data Link)", "Layer 3 (Network)", "Layer 7 (Application)"],
        "correct_index": 2,
        "explanation": "Routers inspect IP addresses at Layer 3 (Network layer), whereas switches operate at Layer 2 using MAC addresses."
    },
    {
        "id": "csf_11", "role_id": "core_cs", "topic": "Computer Networks", "difficulty": "Intermediate",
        "question": "Why is HTTP/2 significantly faster than HTTP/1.1 for loading modern web pages?",
        "options": ["It removes TCP completely", "It supports binary framing and multiplexing multiple requests/responses over a single TCP connection", "It disables TLS encryption", "It increases cookie limits to 1 GB"],
        "correct_index": 1,
        "explanation": "HTTP/2 multiplexing eliminates HTTP/1.1 application-level head-of-line blocking across concurrent assets."
    },
    {
        "id": "csf_12", "role_id": "core_cs", "topic": "OOP & Design", "difficulty": "Beginner",
        "question": "Which SOLID principle states that classes should be open for extension but closed for modification?",
        "options": ["Single Responsibility Principle", "Open-Closed Principle", "Liskov Substitution Principle", "Dependency Inversion Principle"],
        "correct_index": 1,
        "explanation": "The Open-Closed Principle encourages extending behavior via interfaces/polymorphism rather than editing tested core code."
    },
    {
        "id": "csf_13", "role_id": "core_cs", "topic": "Git & Engineering", "difficulty": "Beginner",
        "question": "What is the key difference between `git merge` and `git rebase`?",
        "options": ["`git rebase` deletes remote branches", "`git merge` preserves branching history with a merge commit; `git rebase` replays commits linearly onto a new base", "They produce identical commit hashes", "`git merge` only works offline"],
        "correct_index": 1,
        "explanation": "Rebase creates a clean linear commit history by rewriting commit parents, while merge keeps true branch topology."
    },
    {
        "id": "csf_14", "role_id": "core_cs", "topic": "System Design", "difficulty": "Pro",
        "question": "Why does Consistent Hashing dramatically improve distributed caches (like Redis Cluster or Dynamo) when nodes scale up or down?",
        "options": ["It encrypts keys with RSA", "Only ~K/N keys need to be remapped when a node is added/removed instead of rehashing nearly all keys", "It removes network latency", "It stores all keys on one master node"],
        "correct_index": 1,
        "explanation": "Consistent hashing maps both nodes and keys onto a hash ring, minimizing cache misses during cluster resizing."
    },
    {
        "id": "csf_15", "role_id": "core_cs", "topic": "Data Structures & Algorithms", "difficulty": "Pro",
        "question": "To achieve O(1) time for both `get()` and `put()` in an LRU Cache, which combination of data structures is used?",
        "options": ["Array + Binary Search", "Hash Map + Doubly Linked List", "Stack + Queue", "Min-Heap + Trie"],
        "correct_index": 1,
        "explanation": "The Hash Map provides O(1) key lookup to list nodes, and the Doubly Linked List allows O(1) move-to-front and tail eviction."
    },
    {
        "id": "csf_16", "role_id": "core_cs", "topic": "DBMS & SQL", "difficulty": "Pro",
        "question": "What phenomenon occurs when Transaction A reads a range of rows twice and sees newly inserted rows committed by Transaction B in between?",
        "options": ["Dirty Read", "Phantom Read", "Deadlock", "Lost Update"],
        "correct_index": 1,
        "explanation": "Phantom reads happen when new rows matching a WHERE predicate appear mid-transaction; prevented by Serializable or MVCC/gap locks."
    }
]


ROLE_INTERVIEW_QUESTIONS = {
    "ai_ml_engineer": [
        {
            "round": "Core ML Theory",
            "question": "Explain Bias-Variance Tradeoff and how you diagnose & fix Overfitting vs Underfitting.",
            "answer": "High Bias (Underfitting) means the model is too simple and performs poorly on both train and validation sets (fix: more features, deeper model, lower regularization). High Variance (Overfitting) means train accuracy is high but validation accuracy drops (fix: more data, Dropout, L1/L2 weight decay, Early Stopping, Data Augmentation).",
            "tip": "Always quote training vs validation loss curves in your answer."
        },
        {
            "round": "Deep Learning & LLMs",
            "question": "How does Self-Attention work in Transformers, and why do we scale by sqrt(d_k)?",
            "answer": "Each token projects into Query (Q), Key (K), and Value (V). Attention scores are computed as softmax((Q * K^T) / sqrt(d_k)) * V. Dividing by sqrt(d_k) keeps dot-product variance near 1 so softmax does not enter tiny-gradient saturation zones.",
            "tip": "Mention Multi-Head Attention lets the model attend to syntax, semantics, and long-range context simultaneously."
        },
        {
            "round": "GenAI / RAG Architecture",
            "question": "How would you design an Enterprise RAG pipeline to minimize hallucinations?",
            "answer": "1) Chunk documents with semantic overlap (400-600 tokens). 2) Use Hybrid Search (Dense Embeddings + BM25 keyword search) + Cross-Encoder Reranking. 3) Enforce strict system prompts requiring inline source citations and fallback ('I don't know' when cosine similarity < threshold). 4) Evaluate with RAGAS (Faithfulness & Context Recall).",
            "tip": "Directly connects to Hero Project #1 on your profile."
        },
        {
            "round": "DSA / Coding Round",
            "question": "Which DSA patterns are most frequently asked in AI/ML Engineer coding interviews?",
            "answer": "Graphs (BFS/DFS, Topological Sort for DAG pipelines), Dynamic Programming (Edit Distance, Word Break), Priority Queues / Top-K Frequent Elements (for beam search & vector ranking), and Binary Search on answers.",
            "tip": "Always state time and space complexity upfront before coding."
        },
        {
            "round": "MLOps & Production",
            "question": "How do you detect Data Drift vs Concept Drift in a deployed ML model?",
            "answer": "Data Drift occurs when input feature distribution P(X) shifts (monitored via PSI, KS-test, or KL Divergence). Concept Drift occurs when the relationship P(Y|X) changes (detected by tracking live precision/recall/business KPIs and triggering automated retraining pipelines).",
            "tip": "Mention shadow deployments and canary rollouts for safe model updates."
        }
    ],
    "fullstack_engineer": [
        {
            "round": "JavaScript & Browser Internals",
            "question": "Explain the JavaScript Event Loop, Call Stack, Microtasks vs Macrotasks.",
            "answer": "JS executes synchronous code on a single-threaded Call Stack. Async callbacks go to queues: Microtasks (Promise.then, queueMicrotask) and Macrotasks (setTimeout, I/O). After every stack execution, the Event Loop drains the entire Microtask queue before picking one Macrotask.",
            "tip": "Be ready to predict console.log order in mixed Promise + setTimeout snippets."
        },
        {
            "round": "Frontend / React",
            "question": "How does React Reconciliation (Virtual DOM Diffing) work, and how do you optimize slow renders?",
            "answer": "React compares the previous and next Virtual DOM trees in O(N) using component types and unique keys. To prevent wasted re-renders: use stable keys (never array index on dynamic lists), React.memo, useMemo/useCallback for expensive objects/handlers, code-splitting (React.lazy), and list virtualization.",
            "tip": "Explain why mutating state directly breaks shallow comparison."
        },
        {
            "round": "Backend & Security",
            "question": "Compare Session Cookies vs JWT, and how do you protect against XSS and CSRF?",
            "answer": "Sessions store state in Redis/DB and send a session ID cookie (easy instant revocation). JWTs are stateless signed tokens (good for microservices, harder to revoke before expiry without blocklists). Store tokens in HttpOnly + Secure + SameSite=Lax/Strict cookies to prevent XSS JavaScript theft and CSRF.",
            "tip": "Mention parameterized queries for SQLi and CSP headers for XSS."
        },
        {
            "round": "Database & Caching",
            "question": "How do B-Tree composite indexes work, and how do you prevent Cache Stampede in Redis?",
            "answer": "A composite index on (A, B) follows the leftmost prefix rule: queries on A or (A, B) use the index, while queries on B alone cannot seek it. To prevent Cache Stampede when a hot key expires: use Mutex/Distributed Lock on rebuild, probabilistic early expiration, or stale-while-revalidate.",
            "tip": "Mention EXPLAIN ANALYZE to inspect sequential vs index scans."
        },
        {
            "round": "System Design",
            "question": "Design a distributed Rate Limiter for a public API.",
            "answer": "Place it at the API Gateway backed by Redis. Use the Token Bucket or Sliding Window Counter algorithm implemented via an atomic Redis Lua script so concurrent requests don't cause race conditions. Return HTTP 429 Too Many Requests with Retry-After headers.",
            "tip": "Explain per-user vs per-IP keys and graceful fail-open if Redis is unreachable."
        }
    ],
    "cloud_devops_engineer": [
        {
            "round": "Containers & Docker",
            "question": "How do Docker containers achieve isolation without a full guest OS, and how do you shrink image size?",
            "answer": "Containers share the host Linux kernel using Namespaces (PID, Net, Mount, IPC isolation) and cgroups (CPU/RAM limits). Shrink images using multi-stage Dockerfiles, slim/distroless/alpine base images, .dockerignore, and combining RUN layers.",
            "tip": "Mention running containers as non-root users for security."
        },
        {
            "round": "Kubernetes Architecture",
            "question": "Explain what happens step-by-step when you run `kubectl apply` to create a Deployment.",
            "answer": "API Server authenticates and persists the spec to etcd -> Deployment Controller creates a ReplicaSet -> ReplicaSet Controller creates Pod objects -> kube-scheduler binds Pods to healthy Nodes based on CPU/RAM/affinity -> kubelet on the Node pulls images via containerd, configures CNI networking, and starts containers.",
            "tip": "Distinguish Liveness Probe (restarts stuck container) vs Readiness Probe (controls Service traffic)."
        },
        {
            "round": "Networking & Troubleshooting",
            "question": "A production website is returning 502 Bad Gateway behind an Nginx/ALB load balancer. How do you debug it?",
            "answer": "1) Check upstream backend process status and health checks. 2) Inspect `ss -tulnp` to verify the app listens on the expected port/interface (0.0.0.0 vs 127.0.0.1). 3) Check Nginx/ALB error logs for connection refused or upstream timeout. 4) Verify Security Groups, firewall rules, and pod OOMKills (`kubectl describe pod`).",
            "tip": "Structured layered debugging (DNS -> LB -> Network -> Process -> Logs) impresses SRE interviewers."
        },
        {
            "round": "Terraform & IaC",
            "question": "How do you manage Terraform state safely in a team and handle State Drift?",
            "answer": "Store `terraform.tfstate` in a remote encrypted backend (AWS S3 + DynamoDB state locking) so concurrent applies cannot corrupt infrastructure. Use `terraform plan` in CI/CD PRs to detect manual console drift and import/reconcile changes declaratively.",
            "tip": "Never commit `.tfstate` or secrets to Git."
        },
        {
            "round": "SRE & Reliability",
            "question": "Define SLA, SLO, SLI, and Error Budget with a concrete example.",
            "answer": "SLI is the metric (e.g., 99.95% requests < 200ms). SLO is the internal target (99.9% monthly uptime = 43.2 min downtime). SLA is the legal customer contract with penalties (99.5%). Error Budget = 100% - SLO; if exhausted by outages, feature launches freeze in favor of reliability fixes.",
            "tip": "Mention Blue-Green vs Canary deployments for safe rollouts."
        }
    ],
    "data_engineer": [
        {
            "round": "SQL Mastery",
            "question": "Explain the difference between ROW_NUMBER(), RANK(), and DENSE_RANK(), and how to find the 2nd highest salary per department.",
            "answer": "For ties [100, 100, 90]: ROW_NUMBER gives 1,2,3; RANK gives 1,1,3; DENSE_RANK gives 1,1,2. Use a CTE with `DENSE_RANK() OVER (PARTITION BY dept_id ORDER BY salary DESC) AS rnk` and filter `WHERE rnk = 2`.",
            "tip": "Know window frame clauses (`ROWS BETWEEN 6 PRECEDING AND CURRENT ROW`) for rolling averages."
        },
        {
            "round": "Storage & File Formats",
            "question": "Why are Apache Parquet / ORC preferred over JSON/CSV in Big Data lakes?",
            "answer": "Parquet is a columnar binary format. Queries reading 3 out of 100 columns skip 97% of disk I/O (column pruning), exploit min/max row-group statistics (predicate pushdown), and achieve 5-10x better compression due to homogeneous column types.",
            "tip": "Explain how Delta Lake / Apache Iceberg add ACID transactions on top of Parquet."
        },
        {
            "round": "Apache Spark Internals",
            "question": "How do you fix Data Skew and Out-Of-Memory (OOM) errors during a Spark Join?",
            "answer": "1) If one table is small (<100MB), use Broadcast Hash Join (`broadcast(small_df)`) to eliminate shuffling. 2) Enable Adaptive Query Execution (AQE) skew join optimization. 3) Manually salt skewed keys (append random 0..N suffix) before joining. 4) Avoid `collect()` on large datasets.",
            "tip": "Distinguish Narrow transformations (map/filter) vs Wide transformations (groupBy/join causing shuffle)."
        },
        {
            "round": "Streaming & Kafka",
            "question": "How does Kafka guarantee message ordering and achieve high throughput?",
            "answer": "Ordering is guaranteed strictly within a single Partition; setting `user_id` as the message key routes all events for that user to the same partition. Throughput comes from sequential disk I/O (page cache), zero-copy `sendfile()`, batch compression, and horizontal consumer groups.",
            "tip": "Mention At-Least-Once vs Exactly-Once semantics with idempotent producers."
        },
        {
            "round": "Data Modeling & ETL",
            "question": "Compare Star Schema vs Snowflake Schema, and explain Slowly Changing Dimensions (SCD Type 2).",
            "answer": "Star Schema has denormalized dimension tables (fewer joins, faster BI queries); Snowflake normalizes dimensions (less redundancy). SCD Type 2 preserves full historical changes by inserting a new row with `effective_from`, `effective_to`, and `is_current` flags.",
            "tip": "Mention idempotent Airflow DAGs using `MERGE` or partition overwrite."
        }
    ],
    "cybersecurity_analyst": [
        {
            "round": "OWASP Top 10",
            "question": "Compare SQL Injection, XSS, CSRF, and SSRF, and explain the exact fix for each.",
            "answer": "SQLi injects DB commands (fix: Parameterized Queries). XSS executes malicious JS in victim browser (fix: output encoding + strict Content-Security-Policy + HttpOnly cookies). CSRF tricks authenticated browsers into unwanted actions (fix: SameSite cookies + CSRF tokens). SSRF forces server to fetch internal URLs like cloud metadata (fix: URL allowlisting + block private IP ranges).",
            "tip": "Always pair the attack vector with its architectural remediation."
        },
        {
            "round": "Cryptography & Auth",
            "question": "Why use Argon2id/bcrypt for passwords instead of SHA-256, and how does TLS 1.3 ensure Perfect Forward Secrecy?",
            "answer": "SHA-256 is fast on GPUs (billions of hashes/sec), whereas Argon2id/bcrypt use per-user salts and memory/CPU-hard work factors. TLS 1.3 mandates Ephemeral Diffie-Hellman (ECDHE) session keys discarded after each session, so a leaked server private key cannot decrypt past traffic.",
            "tip": "Explain symmetric (AES-GCM for bulk data) vs asymmetric (RSA/ECDSA for handshake identity)."
        },
        {
            "round": "Network Security",
            "question": "Walk through a TCP 3-Way Handshake and how you detect a SYN Flood or Port Scan in Wireshark.",
            "answer": "Client sends SYN -> Server replies SYN-ACK -> Client sends ACK. A SYN Flood shows massive inbound SYNs from spoofed IPs leaving half-open connections (mitigate with SYN cookies). A port scan shows rapid sequential SYNs across ports followed by RST/ICMP unreachable.",
            "tip": "Mention `nmap -sS` (stealth SYN scan) vs `-sT` (full connect scan)."
        },
        {
            "round": "SOC & Incident Response",
            "question": "An employee clicked a phishing link and suspicious PowerShell activity appears in Splunk. What are your IR steps?",
            "answer": "Follow NIST PICERL: 1) Identification: Correlate endpoint process tree, DNS queries, and proxy logs. 2) Containment: Network-isolate the host via EDR, revoke user tokens/sessions, block C2 IP/domain. 3) Eradication: Remove persistence (scheduled tasks, registry run keys) and reimage if needed. 4) Recovery & Lessons Learned.",
            "tip": "Never power off a compromised machine immediately if volatile RAM forensics are needed."
        },
        {
            "round": "API & Cloud Security",
            "question": "What is IDOR / BOLA in REST APIs and how do you prevent it?",
            "answer": "Broken Object Level Authorization (IDOR) occurs when an endpoint like `/api/orders/105` trusts the client-supplied ID without checking if the logged-in user owns order 105. Fix by enforcing server-side ownership checks (`WHERE id = ? AND user_id = session_user_id`) on every request.",
            "tip": "Mention UUIDs alone do NOT fix IDOR—server authorization checks are mandatory."
        }
    ],
    "systems_embedded_engineer": [
        {
            "round": "C & Memory Model",
            "question": "Explain Stack vs Heap memory, struct padding/alignment, and the `volatile` keyword.",
            "answer": "Stack holds local frames (fast LIFO pointer bump, auto-freed); Heap holds dynamic `malloc`/`new` allocations (flexible lifetime, fragmentation risk). Compilers insert padding bytes so fields align to word boundaries for fast CPU loads. `volatile` prevents compiler optimizations from caching hardware register reads/writes.",
            "tip": "Note: `volatile` does NOT make multi-threaded variables atomic—use `std::atomic` for concurrency."
        },
        {
            "round": "Modern C++",
            "question": "Explain RAII, Move Semantics (`std::move`), and `unique_ptr` vs `shared_ptr`.",
            "answer": "RAII binds resource ownership (memory, mutex, file descriptor) to object lifetimes so destructors release them deterministically. Move semantics transfer internal pointers from temporary rvalues without deep copying. `unique_ptr` has zero-overhead exclusive ownership; `shared_ptr` uses an atomic reference count control block.",
            "tip": "Mention `weak_ptr` to break cyclic `shared_ptr` references."
        },
        {
            "round": "OS Internals",
            "question": "Explain Virtual Memory, Page Faults, and the role of the TLB.",
            "answer": "Virtual memory maps process virtual addresses to physical RAM frames via page tables, providing process isolation. A Page Fault occurs when an accessed page isn't in RAM (OS loads it from disk or allocates a frame). The TLB is a fast CPU hardware cache of recent virtual-to-physical translations.",
            "tip": "Explain Thrashing when working set exceeds physical RAM."
        },
        {
            "round": "Concurrency & Kernel",
            "question": "What are the 4 Coffman conditions for Deadlock, and how do Spinlocks differ from Mutexes?",
            "answer": "Deadlock requires Mutual Exclusion, Hold-and-Wait, No Preemption, and Circular Wait (broken via global lock ordering). A Mutex puts waiting threads to sleep (context switch overhead, good for longer waits), while a Spinlock busy-waits in a loop (used in kernel/ISRs for nanosecond critical sections).",
            "tip": "Never sleep or acquire a blocking mutex inside an Interrupt Service Routine (ISR)."
        },
        {
            "round": "Rust & Performance",
            "question": "How does Rust prevent data races at compile time, and what is False Sharing?",
            "answer": "Rust's borrow checker enforces aliasing XOR mutability: either multiple `&T` readers OR one `&mut T` writer, preventing concurrent unsynchronized writes at compile time. False Sharing occurs when two CPU cores write to separate variables on the same 64B cache line, causing cache-line ping-pong; fix with `alignas(64)`.",
            "tip": "Relate cache locality to AoS vs SoA (Array of Structs vs Struct of Arrays)."
        }
    ],
    "mobile_engineer": [
        {
            "round": "Lifecycle & Threading",
            "question": "Explain Android Activity/Fragment lifecycle or iOS ViewController lifecycle, and why network calls must stay off the UI thread.",
            "answer": "UI renders at 60-120fps (every 8-16ms). Running blocking I/O on the Main thread drops frames and triggers OS ANR (Application Not Responding) watchdog crashes. Offload work to Kotlin Coroutines (`Dispatchers.IO`), Swift `async/await` actors, or Dart Isolates.",
            "tip": "Explain how configuration changes (screen rotation) interact with ViewModel state."
        },
        {
            "round": "State & Architecture",
            "question": "Compare MVVM vs MVI / BLoC in mobile apps, and how does Flutter rebuild UI efficiently?",
            "answer": "MVVM separates Views from ViewModels exposing observable state streams (`StateFlow` / `Riverpod` / `BLoC`). Flutter uses three trees (Widget, Element, RenderObject): Widgets are lightweight immutable configs, while Elements reuse RenderObjects so only dirty subtrees repaint.",
            "tip": "Emphasize unidirectional data flow for predictable debugging."
        },
        {
            "round": "Offline-First Sync",
            "question": "How do you architect an Offline-First mobile app with conflict resolution?",
            "answer": "Use local SQLite (Room / Drift / CoreData) as the Single Source of Truth for UI reads. Queue mutations in an outbox table with timestamps/version vectors, sync via background workers (WorkManager / BGTaskScheduler) when online, and resolve conflicts via Last-Write-Wins or server-side merge.",
            "tip": "Mention optimistic UI updates with rollback on server rejection."
        },
        {
            "round": "Memory & Performance",
            "question": "How do you detect and fix memory leaks and list jank in mobile apps?",
            "answer": "In Swift ARC, use `[weak self]` inside closures to break retain cycles. In Android, avoid storing Activity `Context` in static singletons/long-lived listeners (profile with LeakCanary / Android Profiler). For large feeds, use `RecyclerView` / `ListView.builder` view recycling.",
            "tip": "Mention image downsampling/caching (Coil, Glide, Kingfisher) to avoid OOM bitmaps."
        },
        {
            "round": "Mobile Security",
            "question": "How do you secure user tokens and prevent MITM attacks in a FinTech mobile app?",
            "answer": "Store tokens in hardware-backed Android Keystore (`EncryptedSharedPreferences`) or iOS Keychain—never plain SharedPreferences. Enforce HTTPS with TLS Certificate Pinning, enable ProGuard/R8 code obfuscation, and check root/jailbreak integrity via Play Integrity / App Attest.",
            "tip": "Always pair client checks with server-side token validation."
        }
    ],
    "fintech_quant_engineer": [
        {
            "round": "Probability & Brainteasers",
            "question": "You flip a fair coin until you see two consecutive Heads (HH). What is the expected number of flips?",
            "answer": "Let E be expected flips from start. Flip 1: 50% Tails -> 1 + E; 50% Heads -> look at Flip 2: 50% Heads (done in 2) or 50% Tails (reset to 2 + E). So E = 0.5(1+E) + 0.25(2) + 0.25(2+E) => E = 1.5 + 0.75E => 0.25E = 1.5 => E = 6 flips.",
            "tip": "Define clean Markov states (Start, Seen-H, Done) for any sequence expectation problem."
        },
        {
            "round": "Market Microstructure",
            "question": "Explain a Limit Order Book (LOB) and how you design an O(1) price-time priority matching engine.",
            "answer": "An LOB tracks Buy (Bids, max-heap/ordered map) and Sell (Asks, min-heap/ordered map) limit orders. At each price level, maintain a doubly-linked list for FIFO time priority plus a Hash Map from `order_id -> node pointer` so cancellations and fills execute in O(1) time.",
            "tip": "Explain Market Order vs Limit Order vs IOC/FOK order types."
        },
        {
            "round": "Low-Latency C++",
            "question": "How do you optimize a C++ trading hot path from milliseconds down to sub-microsecond latency?",
            "answer": "Eliminate heap allocations (`malloc`/`new`) using pre-allocated object pools; avoid virtual functions (use CRTP/templates); use contiguous flat arrays (`std::vector`) instead of pointer-chasing linked nodes; pin threads to isolated CPU cores (`taskset`/`pthread_setaffinity_np`); use kernel-bypass NICs and lock-free SPSC ring buffers.",
            "tip": "Know CPU L1/L2 cache line size (64B) and branch prediction hints (`[[likely]]`)."
        },
        {
            "round": "Lock-Free Concurrency",
            "question": "How does a lock-free SPSC Ring Buffer work without mutexes?",
            "answer": "A single producer updates `write_idx` and a single consumer updates `read_idx` in a power-of-2 circular array. Using C++ `std::atomic` with `memory_order_release` on writes and `memory_order_acquire` on reads guarantees memory visibility without OS locks or kernel syscalls.",
            "tip": "Pad `read_idx` and `write_idx` to separate 64B cache lines to avoid False Sharing."
        },
        {
            "round": "Quant Finance & Risk",
            "question": "What are common pitfalls when backtesting an algorithmic trading strategy?",
            "answer": "1) Look-ahead bias (using future bar close prices or full-sample normalization). 2) Survivorship bias (testing only on stocks still listed today). 3) Ignoring slippage, bid-ask spread, and exchange fees. 4) Overfitting parameters on in-sample data without walk-forward validation.",
            "tip": "Know Sharpe Ratio, Sortino Ratio, Maximum Drawdown, and 99% VaR."
        }
    ],
    "technical_product_manager": [
        {
            "round": "Product Design",
            "question": "How would you improve this AI Student Career Study System to 10x student placement outcomes?",
            "answer": "1) Goal & User Segment: Final-year students preparing for placements. 2) Pain Points: Resume shortlisting, interview anxiety, inconsistent practice. 3) Solutions: Auto-sync GitHub/LeetCode progress, AI Voice Mock Interviews, and Peer/Alumni Referral matching. 4) Prioritize via RICE score and track Weekly Active Placement-Ready Learners.",
            "tip": "Structure every product design answer as: Clarify -> User Persona -> Pain Points -> Solutions -> Prioritization -> Metrics."
        },
        {
            "round": "Metrics & Execution",
            "question": "Define a North Star Metric, Guardrail Metrics, and how you diagnose a sudden 20% drop in Daily Active Users.",
            "answer": "North Star captures core value (e.g., 'Mock Tests + Roadmap Milestones Completed per Week'). Guardrails ensure quality (e.g., page latency, crash rate, churn). To debug a 20% DAU drop: segment by platform (iOS/Android/Web), geography, acquisition channel, recent code deploys, and check funnel step-by-step.",
            "tip": "Always distinguish internal bugs/releases from external seasonality or competitor launches."
        },
        {
            "round": "Experimentation (A/B Testing)",
            "question": "Your A/B test on a new onboarding flow shows +5% signup lift (p=0.03) after 2 days. Should you ship it immediately?",
            "answer": "No! Stopping early ('peeking') inflates false-positive Type I errors. Verify required sample size & statistical power (80%) upfront, run for at least 1-2 full weekly cycles to remove novelty & weekday/weekend effects, and check downstream retention and guardrail metrics.",
            "tip": "Watch for Simpson's Paradox and novelty bias."
        },
        {
            "round": "Technical Literacy for PMs",
            "question": "Engineering says migrating from SQLite/monolith to microservices will take 6 weeks. How do you evaluate that trade-off?",
            "answer": "Challenge the problem vs scope: What bottleneck exists today (concurrency, team independence, latency)? Can a quick win (read replicas, Redis caching, indexing) buy 6 months of runway while shipping revenue/student-facing features now? Align on ROI, risk, and phased rollout.",
            "tip": "Great TPMs speak both business ROI and engineering trade-offs (latency, cost, tech debt)."
        },
        {
            "round": "Estimation (Fermi)",
            "question": "Estimate the daily cloud storage needed for an EdTech platform hosting mock test & study logs for 1 million students.",
            "answer": "Assume 1M total users, 20% DAU = 200K active/day. Each takes 1 mock test/log (~5 KB JSON) + 2 chat messages (~2 KB) = ~7 KB/user/day. 200K * 7 KB = 1.4 GB/day (~511 GB/year), plus 3x replication = ~1.5 TB/year. Very inexpensive in S3/PostgreSQL!",
            "tip": "Show clear assumptions, round numbers cleanly, and sanity-check the final order of magnitude."
        }
    ],
    "game_3d_graphics_engineer": [
        {
            "round": "3D Linear Algebra",
            "question": "Explain Dot Product vs Cross Product in gameplay programming, and why Quaternions beat Euler Angles.",
            "answer": "Dot Product (`A . B = |A||B|cos(theta)`) checks field-of-view cones, back-face lighting, and forward/behind checks. Cross Product (`A x B`) gives a perpendicular surface normal or left/right turn direction. Quaternions avoid Gimbal Lock (losing a degree of freedom when two axes align) and allow smooth SLERP rotation.",
            "tip": "Always normalize direction vectors before taking dot products."
        },
        {
            "round": "Rendering Pipeline",
            "question": "Walk through the GPU Graphics Pipeline from 3D vertex buffers to screen pixels.",
            "answer": "Vertex Data -> Vertex Shader (MVP matrix transforms Model->World->View->Clip space) -> Primitive Assembly & Clipping -> Back-Face Culling -> Rasterization (triangles to fragments) -> Fragment/Pixel Shader (PBR lighting, textures, shadows) -> Depth/Stencil Z-Test & Alpha Blending -> Framebuffer.",
            "tip": "Mention Deferred Rendering vs Forward+ for scenes with hundreds of dynamic lights."
        },
        {
            "round": "Physics & Spatial Partitioning",
            "question": "How do you avoid O(N^2) collision checks for 10,000 moving objects, and what is Fixed Delta Time?",
            "answer": "Use a two-phase pipeline: Broad-Phase spatial partitioning (BVH, Octree, or Uniform Grid) narrows pairs to nearby AABBs in O(N log N), then Narrow-Phase (SAT / GJK) tests exact shapes. Run physics in a fixed timestep (e.g., 60Hz `dt = 0.0166s`) decoupled from variable render FPS so simulations stay deterministic.",
            "tip": "Explain tunneling at high velocities and Continuous Collision Detection (CCD)."
        },
        {
            "round": "Performance & Profiling",
            "question": "A scene drops from 120fps to 30fps. How do you determine if it's CPU-bound or GPU-bound?",
            "answer": "Profile with RenderDoc / Unreal Insights: if lowering screen resolution increases FPS, you are GPU fragment/fill-rate bound (fix: reduce overdraw, optimize shaders, use LODs). If FPS stays flat, you are CPU/draw-call bound (fix: GPU Instancing, static batching, object pooling, multithreaded culling).",
            "tip": "Remember: 60fps = 16.6ms total frame budget; 120fps = 8.3ms."
        },
        {
            "round": "Multiplayer Networking",
            "question": "How do fast-paced multiplayer games feel responsive despite 80ms network ping?",
            "answer": "Combine Server-Authoritative validation (prevents cheating) with Client-Side Prediction (apply local movement immediately without waiting for RTT), Server Reconciliation (correct mispredictions smoothly), and Entity Interpolation (render remote players slightly in the past between snapshots).",
            "tip": "Mention Lag Compensation (server rewinds hitboxes) for FPS hit detection."
        }
    ]
}


HR_BEHAVIORAL_QUESTIONS = [
    {
        "tag": "Opening Pitch",
        "question": "Tell me about yourself (30–60 Second Placement Intro).",
        "answer": "I am a Computer Science & Engineering student with a strong foundation in Python, Data Structures, SQL, and AI/ML. Recently, I engineered the AI-Powered Student Career Study System—a full-stack Flask & SQLite platform featuring Cosine Similarity career matching across 10 tech roles, role-wise CTC package estimation, a 100+ question timed Mock Test Arena, and an 8-week dynamic study roadmap. I love turning real student pain points into scalable, measurable software and am excited to contribute to your engineering team."
    },
    {
        "tag": "Project Deep Dive",
        "question": "Explain your project in an interview without sounding generic.",
        "answer": "Lead with Impact + Architecture: 'Traditional career guidance is static. I built a full-stack career intelligence platform using Python/Flask, SQLite, Tailwind CSS, and Chart.js. First, authenticated users take an All-Role Job Assessment where a feature-vector Cosine Similarity engine scores 10 tech roles, identifies skill gaps, and calculates personalized Fresher-to-Senior CTC packages. Next, students validate skills in a timed Mock Test Arena (100+ MCQs with topic analytics), track applications in a Placement Pipeline, and follow an adaptive 8-week roadmap with embedded video masterclasses.'"
    },
    {
        "tag": "Technical Ownership (STAR)",
        "question": "Tell me about a tough bug you solved and what you learned.",
        "answer": "Situation & Task: During development, submitting the Job Assessment caused intermittent `sqlite3.OperationalError: database is locked` failures, and several external video links returned 404s. Action: I traced the SQLite lock to a nested write connection inside `update_weekly_roadmap_for_career` running before the parent transaction committed, added `PRAGMA busy_timeout=30000` with clean commit-before-rebuild ordering, and wrote an automated YouTube oEmbed validator + in-app embed player modal. Result: Zero DB locks under E2E tests and 100% verified playable video courses."
    },
    {
        "tag": "Teamwork & Deadlines",
        "question": "How do you handle tight deadlines or conflicting technical opinions?",
        "answer": "I break large deliverables into an MVP vs nice-to-have scope, align early on measurable trade-offs (latency, maintainability, delivery speed), and validate disagreements with small prototypes or benchmarks rather than opinions—just like comparing SQLite WAL simplicity for fast local deployment vs PostgreSQL for multi-instance cloud scaling."
    },
    {
        "tag": "Smart Questions to Ask",
        "question": "Do you have any questions for us? (Ask these at the end of your interview!)",
        "answer": "1) 'What does success look like for an engineer in this role during the first 90 days?' 2) 'What is the toughest scaling or architectural challenge your team is tackling right now?' 3) 'How does the team balance shipping new features with technical reliability and testing?'"
    }
]

