# Learning Roadmap & Project Ideas — 2025

## Current Learning Goals

### In Progress
- [ ] Oracle Cloud Infrastructure Professional certification (target: March 2025)
- [ ] LangChain — building LLM-powered applications
- [ ] Docker & Kubernetes basics (Udemy course — 40% done)

### Planned (Q2 2025)
- [ ] FastAPI (migrate some Flask projects)
- [ ] React advanced patterns (hooks, context, performance)
- [ ] System design — read "Designing Data Intensive Applications"

### Nice to Have
- [ ] Go (Golang) — high performance microservices
- [ ] Terraform — infrastructure as code
- [ ] Apache Kafka — event streaming


---

## Project Ideas

### AI / LLM Projects

1. Personal Knowledge Base with RAG
   - Upload your notes, PDFs, books
   - Ask questions in natural language, get answers with citations
   - Stack: Python, FastAPI, Claude API, ChromaDB, React
   - Difficulty: Medium

2. Meeting Transcription + Summarizer
   - Record meeting audio → transcribe with Whisper API
   - Summarize with Claude: key decisions, action items, owners
   - Export to Notion or email
   - Stack: Python, OpenAI Whisper, Anthropic Claude, Notion API
   - Difficulty: Medium

3. Resume Analyzer & Job Matcher
   - Upload resume (PDF) and job description
   - LLM analyzes match percentage, missing skills, suggestions
   - Stack: Python, Flask, Claude API, pdfplumber
   - Difficulty: Easy

4. Code Review Bot
   - GitHub webhook triggers on new PR
   - Claude reviews code: bugs, style, security issues
   - Posts comments on GitHub PR automatically
   - Stack: Python, Flask, Claude API, GitHub API
   - Difficulty: Medium-Hard

5. Local File Search Engine (DONE!)
   - Full-text search across local documents
   - TF-IDF ranking, boolean queries, multi-format support
   - Stack: Python, Flask, inverted index
   - Status: Complete and deployed

### Data / Backend Projects

6. API Rate Limiter Library
   - Python package for rate limiting Flask/FastAPI routes
   - Backends: in-memory, Redis, database
   - Publish to PyPI
   - Difficulty: Medium

7. Database Query Optimizer Visualizer
   - Input: slow SQL query
   - Output: visual EXPLAIN PLAN with optimization suggestions
   - Great for Oracle/PostgreSQL
   - Difficulty: Hard

8. CSV/Excel Data Cleaner
   - Upload messy CSV/Excel
   - Auto-detect issues: duplicates, nulls, type mismatches
   - One-click fixes + download cleaned file
   - Stack: Python, pandas, Flask, React
   - Difficulty: Easy-Medium

### Utility / Automation

9. Smart Expense Tracker
   - Upload bank statement PDF → auto-categorize transactions
   - LLM-powered categorization (no manual tagging)
   - Charts and monthly reports
   - Stack: Python, Claude API, pdfplumber, React, Chart.js
   - Difficulty: Medium

10. Daily Standup Bot
    - Pull tasks from JIRA/Trello for each team member
    - Draft standup update automatically
    - Post to Slack/Teams channel
    - Stack: Python, JIRA API, Slack API, Claude API
    - Difficulty: Easy


---

## Resources

### Books
- Designing Data-Intensive Applications — Martin Kleppmann (must read)
- Clean Code — Robert C. Martin
- The Pragmatic Programmer
- Python Cookbook — David Beazley

### Courses / Platforms
- Udemy — Python, Docker, System Design
- Coursera — ML Specialization (Andrew Ng)
- OCI Learning (free): mylearn.oracle.com
- Fast.ai — practical deep learning (free)
- CS50 Harvard — free, great fundamentals

### YouTube Channels
- Fireship — short, high quality tech content
- Arjun Verma — System design (Hindi/English)
- TechWithTim — Python projects
- NetworkChuck — Networking / Linux

### Blogs / Newsletters
- roadmap.sh — structured learning paths
- ByteByteGo — system design
- Real Python — python.realPython.com
- HuggingFace blog — AI/ML

### Communities
- r/learnpython, r/MachineLearning
- Discord: Python, AI Practitioners
- Dev.to, Hashnode for writing technical blogs


---

## Skills Confidence Tracker

| Skill           | Level       | Last Used   | Next Step          |
|-----------------|-------------|-------------|--------------------|
| Python          | Advanced    | Daily       | Teach others       |
| Flask           | Advanced    | Daily       | Learn FastAPI      |
| Oracle DB / SQL | Intermediate| Weekly      | OCI Pro cert       |
| JavaScript      | Intermediate| Weekly      | React advanced     |
| React           | Beginner    | Monthly     | Build 2 projects   |
| Docker          | Beginner    | Rarely      | Containerize apps  |
| LLM / AI APIs   | Beginner    | Monthly     | Build RAG project  |
| System Design   | Beginner    | Never       | Read DDIA book     |
| Git             | Intermediate| Daily       | Git internals      |
| Linux           | Intermediate| Daily       | Shell scripting    |


---

## Side Project Rules (for myself)

1. Build one thing at a time. No context switching.
2. Ship something working in 2 weeks, no matter how small.
3. Every project must go on GitHub (even if incomplete).
4. Write a README before writing code.
5. No perfectionism — done is better than perfect.
6. If it takes more than 1 hour to set up, simplify the scope.
