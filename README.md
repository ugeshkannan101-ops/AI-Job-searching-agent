# Ugesh Kannan — AI Job Search Agent Workspace

An AI-driven job intelligence and career automation workspace built inside **Google Antigravity** to search, evaluate, rank, and track high-match job opportunities tailored exclusively for **Ugesh Kannan**.

---

## 📁 Workspace Architecture

```text
ugesh_job_search/
├── .agents/
│   └── rules/
│       └── job_agent.md         # Antigravity project rules & matching weights
├── scripts/
│   └── daily_crawler.py        # Python search, scoring & Excel generation pipeline
├── config.py                   # Profile settings, skills, and target locations
├── Ugesh_Kannan_Daily_Job_Tracker_2026-11-21.xlsx # Top 20 ranked job tracker
└── README.md                   # Workspace guide & documentation
```

---

## 🎯 Target Profile Summary

* **Candidate:** Ugesh Kannan
* **Location:** Tamil Nadu, India
* **Preferred Cities:** Chennai, Coimbatore, Bangalore, Hyderabad, Pune, Remote
* **Education:** Bachelor of Computer Applications (BCA)
* **Current Experience:** Team Leader in Telecom Backend Operations (MIS Reporting, Operational Analytics, KPI Monitoring)
* **Core Skills:** SQL, MySQL, Power BI, DAX, Advanced Excel, Python
* **Target Roles:** Data Analyst, Business Analyst, MIS Analyst, Reporting Analyst, Operations Analyst, BI Analyst, Power BI Developer
* **Experience Range:** 0–3 Years (Entry / Associate / Junior Level)

---

## 📊 Scoring Model (100% Total)

| Evaluation Pillar | Weight | Description |
| :--- | :---: | :--- |
| **Skills Match** | 40% | SQL, MySQL, Power BI, DAX, Excel, Python, Data Cleaning |
| **Experience Match** | 25% | 0–3 Years / Associate / Junior Bracket |
| **Role Relevance** | 15% | Data Analyst, BI Analyst, MIS Analyst, Power BI Developer |
| **Domain Relevance** | 10% | Telecom Operations, Backend MIS, Operational Analytics |
| **Location Match** | 5% | Chennai, Coimbatore, Bangalore, Hyderabad, Pune, Remote |
| **Education Match** | 5% | Bachelor of Computer Applications (BCA) |

*Threshold:* Only jobs scoring **≥ 80%** are retained; **≥ 90%** are prioritized.

---

## 🚀 How to Run in Antigravity

### 1. Set as Active Workspace
* In **Antigravity 2.0 (Desktop App)**: Click **Projects** in the left sidebar, choose **Open Folder**, and select:  
  `C:\Users\Ugesh_Kannan V\.gemini\antigravity\scratch\ugesh_job_search`
* In **Antigravity IDE**: Go to `File > Open Folder...` (`Ctrl + K, Ctrl + O`) and select this directory.
* In **Antigravity CLI**:
  ```powershell
  cd "C:\Users\Ugesh_Kannan V\.gemini\antigravity\scratch\ugesh_job_search"
  agy
  ```

### 2. Run Daily Crawler
```powershell
python scripts/daily_crawler.py
```
This automatically parses, deduplicates, scores, and updates your formatted Excel tracker.
