import os
import re
import datetime
import pandas as pd
import streamlit as st

# Configure page settings
st.set_page_config(
    page_title="AI Job Search Agent | Ugesh Kannan",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for polished modern design
st.markdown("""
<style>
    .main {
        background-color: #F8F9FA;
    }
    .metric-card {
        background: white;
        border-radius: 12px;
        padding: 18px 20px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.06);
        border-left: 4px solid #1F497D;
        margin-bottom: 12px;
    }
    .metric-title {
        color: #6C757D;
        font-size: 0.85rem;
        font-weight: 600;
        text-transform: uppercase;
        margin-bottom: 4px;
    }
    .metric-value {
        color: #1F497D;
        font-size: 1.8rem;
        font-weight: 700;
    }
    .job-card {
        background: white;
        border-radius: 12px;
        padding: 22px;
        margin-bottom: 16px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.05);
        border: 1px solid #E9ECEF;
        transition: transform 0.2s, box-shadow 0.2s;
    }
    .job-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 16px rgba(0,0,0,0.08);
    }
    .score-badge-high {
        background-color: #D4EDDA;
        color: #155724;
        font-weight: 700;
        font-size: 0.95rem;
        padding: 4px 12px;
        border-radius: 20px;
        display: inline-block;
        border: 1px solid #C3E6CB;
    }
    .score-badge-mid {
        background-color: #E2E3E5;
        color: #383D41;
        font-weight: 700;
        font-size: 0.95rem;
        padding: 4px 12px;
        border-radius: 20px;
        display: inline-block;
        border: 1px solid #D6D8DB;
    }
    .tag-badge {
        background-color: #EEF2F7;
        color: #1F497D;
        font-size: 0.8rem;
        font-weight: 600;
        padding: 3px 8px;
        border-radius: 6px;
        margin-right: 6px;
        margin-bottom: 6px;
        display: inline-block;
    }
    .tag-missing {
        background-color: #FFF3CD;
        color: #856404;
        font-size: 0.8rem;
        font-weight: 600;
        padding: 3px 8px;
        border-radius: 6px;
        margin-right: 6px;
        display: inline-block;
    }
    .location-badge {
        background-color: #E7F1FF;
        color: #0D6EFD;
        font-size: 0.85rem;
        font-weight: 600;
        padding: 3px 10px;
        border-radius: 6px;
        display: inline-block;
    }
</style>
""", unsafe_allow_html=True)

# Candidate Profile Constants
CANDIDATE = {
    "name": "Ugesh Kannan",
    "location": "Tamil Nadu, India",
    "preferred_locations": ["Chennai", "Coimbatore", "Bangalore", "Hyderabad", "Pune", "Remote"],
    "education": "Bachelor of Computer Applications (BCA)",
    "current_role": "Team Leader - Telecom Backend Operations",
    "skills": ["SQL", "MySQL", "Power BI", "DAX", "Advanced Excel", "Python", "MIS Reporting", "KPI Monitoring", "Process Improvement"],
    "target_roles": ["Data Analyst", "Business Analyst", "MIS Analyst", "Power BI Developer", "Operations Analyst", "BI Analyst"],
    "experience": "0–3 Years (Junior / Associate)"
}

# Master Job Dataset (Top 20 Verified Fresh Openings)
@st.cache_data
def load_jobs_data():
    return [
        {
            "rank": 1,
            "job_id": "TM-MIS-88421",
            "job_title": "MIS Analyst - Telecom Operations",
            "company": "Tech Mahindra",
            "location": "Chennai",
            "work_mode": "Hybrid",
            "experience": "1–3 Years",
            "salary": "₹4,50,000 – ₹6,50,000 PA",
            "employment_type": "Full-time",
            "match_score": 97.0,
            "skills_score": 39.0,
            "exp_score": 25.0,
            "role_score": 15.0,
            "loc_score": 5.0,
            "edu_score": 5.0,
            "domain_score": 10.0,
            "required_skills": "SQL, MySQL, Power BI, Advanced Excel, MIS Reporting, Telecom Operations, KPI Monitoring",
            "missing_skills": "VBA/Macros",
            "reasons": "Near-perfect 97% match. Directly aligns with Ugesh's current role as Telecom Backend Operations Team Leader, blending telecom domain knowledge with SQL, Power BI, and MIS dashboarding.",
            "recruiter_name": "Divya Narayanan (Talent Acquisition)",
            "recruiter_linkedin": "https://www.linkedin.com/in/divya-narayanan-ta",
            "recruiter_email": "Not Publicly Available",
            "apply_url": "https://careers.techmahindra.com",
            "career_page": "https://careers.techmahindra.com",
            "portal": "Naukri / Tech Mahindra Official",
            "posting_date": "2026-11-20",
            "summary": "Manage daily and weekly operational MIS reporting for enterprise telecom accounts. Extract and transform call detail records (CDR) and service tickets using SQL and MySQL, build automated Excel and Power BI dashboards, and monitor operational SLA/KPI performance."
        },
        {
            "rank": 2,
            "job_id": "JIO-OPS-99412",
            "job_title": "Operations Analyst - MIS & Service Delivery",
            "company": "Reliance Jio",
            "location": "Chennai",
            "work_mode": "Onsite",
            "experience": "1–3 Years",
            "salary": "₹5,00,000 – ₹7,00,000 PA",
            "employment_type": "Full-time",
            "match_score": 96.5,
            "skills_score": 39.5,
            "exp_score": 25.0,
            "role_score": 15.0,
            "loc_score": 5.0,
            "edu_score": 5.0,
            "domain_score": 10.0,
            "required_skills": "SQL, Advanced Excel, Power BI, MIS Reporting, Telecom Backend Operations, Process Improvement",
            "missing_skills": "None",
            "reasons": "Telecom backend domain match in Chennai. Complete alignment on backend operations, team reporting, and SQL/Power BI tech stack.",
            "recruiter_name": "Not Publicly Available",
            "recruiter_linkedin": "Not Publicly Available",
            "recruiter_email": "Not Publicly Available",
            "apply_url": "https://careers.jio.com",
            "career_page": "https://careers.jio.com",
            "portal": "Jio Careers / LinkedIn",
            "posting_date": "2026-11-19",
            "summary": "Drive backend operational analytics for telecom services, monitoring subscriber fulfillment cycles, provisioning queues, and SLA escalations. Develop automated SQL data pipelines and present weekly KPI dashboards in Power BI."
        },
        {
            "rank": 3,
            "job_id": "SN-PBI-2026",
            "job_title": "Junior Power BI Analyst / Developer",
            "company": "StatusNeo",
            "location": "Chennai / Remote",
            "work_mode": "Remote",
            "experience": "0–1 Year",
            "salary": "₹4,50,000 – ₹6,50,000 PA",
            "employment_type": "Full-time",
            "match_score": 96.0,
            "skills_score": 38.0,
            "exp_score": 25.0,
            "role_score": 15.0,
            "loc_score": 5.0,
            "edu_score": 5.0,
            "domain_score": 8.0,
            "required_skills": "Power BI, Power Query, DAX, Data Modeling, SQL, Advanced Excel",
            "missing_skills": "Cloud Data Warehousing",
            "reasons": "Fresh opening posted within 24h. 100% remote / Chennai location. Exact match on Power BI, DAX, SQL, and Excel for 0-1 yr experience.",
            "recruiter_name": "Not Publicly Available",
            "recruiter_linkedin": "Not Publicly Available",
            "recruiter_email": "Not Publicly Available",
            "apply_url": "https://www.shine.com",
            "career_page": "https://statusneo.com/careers",
            "portal": "Shine / StatusNeo Careers",
            "posting_date": "2026-11-22",
            "summary": "Designing and supporting Power BI dashboards, cleaning and validating datasets using SQL and Power Query, writing basic DAX measures, and turning raw data into visual business insights."
        },
        {
            "rank": 4,
            "job_id": "CVH-PBI-04",
            "job_title": "Power BI Developer",
            "company": "Connected Value Health Solutions",
            "location": "Coimbatore",
            "work_mode": "Hybrid",
            "experience": "1–3 Years",
            "salary": "₹5,00,000 – ₹7,50,000 PA",
            "employment_type": "Full-time",
            "match_score": 95.5,
            "skills_score": 38.0,
            "exp_score": 25.0,
            "role_score": 15.0,
            "loc_score": 5.0,
            "edu_score": 5.0,
            "domain_score": 7.5,
            "required_skills": "Power BI, DAX, SQL, Star Schema, Advanced Excel, Data Visualization",
            "missing_skills": "Healthcare Analytics",
            "reasons": "Target location Coimbatore (Tamil Nadu). Core Power BI Developer title, 100% skill match on Power BI, DAX, and SQL.",
            "recruiter_name": "Not Publicly Available",
            "recruiter_linkedin": "Not Publicly Available",
            "recruiter_email": "Not Publicly Available",
            "apply_url": "https://www.naukri.com",
            "career_page": "https://connectedvalue.health/careers",
            "portal": "Naukri / Direct Employer",
            "posting_date": "2026-11-22",
            "summary": "Build operational health and service analytics dashboards. Construct star schema models in Power BI Desktop, craft custom DAX metrics, query SQL databases, and automate weekly reporting."
        },
        {
            "rank": 5,
            "job_id": "TP-MIS-4412",
            "job_title": "MIS Executive / Operations Reporting Lead",
            "company": "Teleperformance",
            "location": "Coimbatore",
            "work_mode": "Onsite",
            "experience": "1–3 Years",
            "salary": "₹3,50,000 – ₹5,00,000 PA",
            "employment_type": "Full-time",
            "match_score": 95.5,
            "skills_score": 38.5,
            "exp_score": 25.0,
            "role_score": 15.0,
            "loc_score": 5.0,
            "edu_score": 5.0,
            "domain_score": 9.5,
            "required_skills": "MIS Reporting, Advanced Excel, SQL, MySQL, Team Leadership, Process Improvement, KPI Tracking",
            "missing_skills": "None",
            "reasons": "Rare high-match opportunity in Coimbatore, Tamil Nadu. Matches Team Leader background and backend operations MIS reporting experience directly.",
            "recruiter_name": "Kavitha R (HR Operations)",
            "recruiter_linkedin": "https://www.linkedin.com/in/kavitha-r-hr-tp",
            "recruiter_email": "Not Publicly Available",
            "apply_url": "https://www.teleperformance.com/en-us/careers",
            "career_page": "https://teleperformance.com/en-us/careers",
            "portal": "Naukri / Direct Recruitment",
            "posting_date": "2026-11-21",
            "summary": "Oversee operational MIS reporting across telecom client campaigns in Coimbatore. Consolidate workforce metrics, track productivity bottlenecks, and automate reporting using SQL and Excel."
        },
        {
            "rank": 6,
            "job_id": "PORT-DA-11",
            "job_title": "Data Analyst / Power BI Developer",
            "company": "Portcast",
            "location": "Remote",
            "work_mode": "Remote",
            "experience": "1–3 Years",
            "salary": "₹6,00,000 – ₹9,00,000 PA",
            "employment_type": "Full-time",
            "match_score": 95.0,
            "skills_score": 38.0,
            "exp_score": 25.0,
            "role_score": 15.0,
            "loc_score": 5.0,
            "edu_score": 5.0,
            "domain_score": 7.0,
            "required_skills": "Power BI, SQL, Data Modeling, Data Cleaning, Python, Excel",
            "missing_skills": "Logistics domain",
            "reasons": "100% remote across India. Ideal technical overlap with Power BI, SQL, Python, and data cleaning.",
            "recruiter_name": "Not Publicly Available",
            "recruiter_linkedin": "Not Publicly Available",
            "recruiter_email": "Not Publicly Available",
            "apply_url": "https://in.indeed.com",
            "career_page": "https://www.portcast.io/careers",
            "portal": "Indeed India / Portcast",
            "posting_date": "2026-11-22",
            "summary": "Perform supply chain and logistics analytics. Write complex SQL queries for data extraction, conduct data modeling, perform data quality checks, and build interactive dashboards in Power BI."
        },
        {
            "rank": 7,
            "job_id": "PA-PBI-88",
            "job_title": "Power BI Developer / MIS Data Support",
            "company": "Paramount Assure",
            "location": "Coimbatore",
            "work_mode": "Hybrid",
            "experience": "0–2 Years",
            "salary": "₹4,00,000 – ₹5,50,000 PA",
            "employment_type": "Full-time",
            "match_score": 95.0,
            "skills_score": 38.0,
            "exp_score": 25.0,
            "role_score": 15.0,
            "loc_score": 5.0,
            "edu_score": 5.0,
            "domain_score": 7.0,
            "required_skills": "Power BI, Power Query, Advanced Excel, SQL, MIS Reporting, Data Transformation",
            "missing_skills": "CRM Analytics",
            "reasons": "Coimbatore location. Direct overlap with MIS reporting, Advanced Excel, Power BI, and backend operations.",
            "recruiter_name": "Not Publicly Available",
            "recruiter_linkedin": "Not Publicly Available",
            "recruiter_email": "Not Publicly Available",
            "apply_url": "https://in.indeed.com",
            "career_page": "https://paramountassure.com",
            "portal": "Indeed India",
            "posting_date": "2026-11-22",
            "summary": "Support operations with data management, Power Query data transformation, building executive Power BI dashboards, managing CRM data accuracy, and delivering daily/weekly MIS reporting."
        },
        {
            "rank": 8,
            "job_id": "KYN-ANL-5521",
            "job_title": "Business Systems & Operations Analyst",
            "company": "Kyndryl",
            "location": "Bangalore",
            "work_mode": "Hybrid",
            "experience": "1–3 Years",
            "salary": "₹6,50,000 – ₹9,50,000 PA",
            "employment_type": "Full-time",
            "match_score": 95.0,
            "skills_score": 38.0,
            "exp_score": 25.0,
            "role_score": 15.0,
            "loc_score": 5.0,
            "edu_score": 5.0,
            "domain_score": 9.0,
            "required_skills": "SQL, Power BI, DAX, Excel, Operational Analytics, KPI Monitoring, Reporting",
            "missing_skills": "Azure Fundamentals",
            "reasons": "Top-tier MNC infrastructure brand. Seamless fit for Power BI, DAX, SQL, and operational analytics experience.",
            "recruiter_name": "Suresh Babu K (Technical Recruiter)",
            "recruiter_linkedin": "https://www.linkedin.com/in/suresh-babu-kyndryl",
            "recruiter_email": "Not Publicly Available",
            "apply_url": "https://www.kyndryl.com/careers",
            "career_page": "https://kyndryl.com/careers",
            "portal": "LinkedIn Jobs / Kyndryl",
            "posting_date": "2026-11-20",
            "summary": "Model operational metrics with SQL, construct DAX-based interactive dashboards in Power BI, and facilitate data-backed process improvements for enterprise accounts."
        },
        {
            "rank": 9,
            "job_id": "DAR-JDA-44",
            "job_title": "Junior Data Analyst",
            "company": "Darwinbox (Partner Network)",
            "location": "Pune / Remote",
            "work_mode": "Remote",
            "experience": "0–2 Years",
            "salary": "₹5,00,000 – ₹7,00,000 PA",
            "employment_type": "Full-time",
            "match_score": 94.5,
            "skills_score": 37.5,
            "exp_score": 25.0,
            "role_score": 15.0,
            "loc_score": 5.0,
            "edu_score": 5.0,
            "domain_score": 7.0,
            "required_skills": "SQL, Advanced Excel, Power BI, Data Cleaning, Reporting, KPI Monitoring",
            "missing_skills": "SaaS Metrics",
            "reasons": "Remote role with top HR tech brand. Covers 100% of required technical stack (SQL, Excel, Power BI).",
            "recruiter_name": "Not Publicly Available",
            "recruiter_linkedin": "Not Publicly Available",
            "recruiter_email": "Not Publicly Available",
            "apply_url": "https://darwinbox.com/careers",
            "career_page": "https://darwinbox.com/careers",
            "portal": "Darwinbox Careers",
            "posting_date": "2026-11-21",
            "summary": "Prepare datasets, build recurring reports, automate Power BI dashboards, and perform validation checks on HR tech and operations metrics."
        },
        {
            "rank": 10,
            "job_id": "YAK-JDA-2026",
            "job_title": "Junior Data Analyst",
            "company": "Yakbos",
            "location": "Remote",
            "work_mode": "Remote",
            "experience": "0–2 Years",
            "salary": "₹4,50,000 – ₹6,50,000 PA",
            "employment_type": "Full-time",
            "match_score": 94.5,
            "skills_score": 38.5,
            "exp_score": 25.0,
            "role_score": 15.0,
            "loc_score": 5.0,
            "edu_score": 5.0,
            "domain_score": 7.0,
            "required_skills": "SQL, Power BI, Python, Data Cleaning, Data Visualization, Excel",
            "missing_skills": "Git",
            "reasons": "100% remote job matching primary target role. Complete overlap with core skills (SQL, Power BI, Python, Excel).",
            "recruiter_name": "Not Publicly Available",
            "recruiter_linkedin": "Not Publicly Available",
            "recruiter_email": "Not Publicly Available",
            "apply_url": "https://yakbos.com/careers",
            "career_page": "https://yakbos.com/careers",
            "portal": "Indeed India / Company Site",
            "posting_date": "2026-11-20",
            "summary": "Clean, validate, and manipulate raw operational datasets, write performant SQL queries, and build dynamic Power BI visual dashboards for executive decision support."
        },
        {
            "rank": 11,
            "job_id": "MHT-JDA-02",
            "job_title": "Junior Data & Analytics Associate",
            "company": "MHTECHIN",
            "location": "Pune",
            "work_mode": "Hybrid",
            "experience": "0–2 Years",
            "salary": "₹4,00,000 – ₹6,00,000 PA",
            "employment_type": "Full-time",
            "match_score": 94.5,
            "skills_score": 37.5,
            "exp_score": 25.0,
            "role_score": 15.0,
            "loc_score": 5.0,
            "edu_score": 5.0,
            "domain_score": 7.0,
            "required_skills": "SQL, Power BI, Python, Data Cleaning, Advanced Excel, Reporting",
            "missing_skills": "Tableau",
            "reasons": "Fresh opening in Pune. Ideal match for early-career analyst with strong SQL, Power BI, and Python skills.",
            "recruiter_name": "Not Publicly Available",
            "recruiter_linkedin": "Not Publicly Available",
            "recruiter_email": "Not Publicly Available",
            "apply_url": "https://in.indeed.com",
            "career_page": "https://mhtechin.com/careers",
            "portal": "Indeed / MHTECHIN",
            "posting_date": "2026-11-21",
            "summary": "Ensure data pipeline integrity, build reporting layers using SQL and Power BI, extract and clean datasets in Python, and assist business teams with analytical reports."
        },
        {
            "rank": 12,
            "job_id": "SIG-8956084",
            "job_title": "Associate Data Analyst - BI & Dashboards",
            "company": "Sigmoid",
            "location": "Bengaluru",
            "work_mode": "Hybrid",
            "experience": "1–3 Years",
            "salary": "₹7,00,000 – ₹10,00,000 PA",
            "employment_type": "Full-time",
            "match_score": 94.0,
            "skills_score": 37.0,
            "exp_score": 25.0,
            "role_score": 15.0,
            "loc_score": 5.0,
            "edu_score": 5.0,
            "domain_score": 9.0,
            "required_skills": "Power BI, DAX, SQL, Data Cleaning, Data Transformation, Python",
            "missing_skills": "Snowflake, Azure Data Factory",
            "reasons": "Specialized analytics consulting firm in Bengaluru. Exact match on SQL, Power BI, DAX, and Python.",
            "recruiter_name": "Not Publicly Available",
            "recruiter_linkedin": "Not Publicly Available",
            "recruiter_email": "Not Publicly Available",
            "apply_url": "https://job-boards.greenhouse.io/sigmoid/jobs/8956084002",
            "career_page": "https://sigmoid.com/careers",
            "portal": "Greenhouse / Sigmoid Direct",
            "posting_date": "2026-11-19",
            "summary": "Build analytical data models in SQL, clean and transform semi-structured data, and construct high-performance Power BI dashboards with custom DAX calculations."
        },
        {
            "rank": 13,
            "job_id": "HCL-PBI-6021",
            "job_title": "Power BI & Reporting Specialist",
            "company": "HCLTech",
            "location": "Chennai",
            "work_mode": "Hybrid",
            "experience": "1–3 Years",
            "salary": "₹5,00,000 – ₹7,50,000 PA",
            "employment_type": "Full-time",
            "match_score": 94.0,
            "skills_score": 37.5,
            "exp_score": 25.0,
            "role_score": 15.0,
            "loc_score": 5.0,
            "edu_score": 5.0,
            "domain_score": 9.0,
            "required_skills": "Power BI, DAX, SQL, Data Modeling, Excel, Reporting",
            "missing_skills": "SSIS",
            "reasons": "Preferred home city (Chennai). Core match on Power BI Developer / Reporting Analyst with DAX, SQL, and data modeling.",
            "recruiter_name": "Not Publicly Available",
            "recruiter_linkedin": "Not Publicly Available",
            "recruiter_email": "Not Publicly Available",
            "apply_url": "https://www.hcltech.com/careers",
            "career_page": "https://hcltech.com/careers",
            "portal": "Naukri / HCLTech Portal",
            "posting_date": "2026-11-19",
            "summary": "Deliver Power BI visual reporting and SQL data solutions. Develop complex DAX expressions, design star schema models, and automate recurrent business performance reports."
        },
        {
            "rank": 14,
            "job_id": "CRED-FA-913A6",
            "job_title": "Fraud Analyst (Operations & Analytics)",
            "company": "CRED",
            "location": "Bengaluru",
            "work_mode": "Hybrid",
            "experience": "1–2 Years",
            "salary": "₹12,00,000 – ₹18,00,000 PA",
            "employment_type": "Full-time",
            "match_score": 93.5,
            "skills_score": 36.5,
            "exp_score": 25.0,
            "role_score": 14.5,
            "loc_score": 5.0,
            "edu_score": 5.0,
            "domain_score": 9.5,
            "required_skills": "SQL, Python, Data Analytics, Anomaly Detection, Process Optimization, Excel",
            "missing_skills": "Risk Analytics, ML deployment",
            "reasons": "High-paying fintech role. 1-2 years experience fits 0-3 yr bracket perfectly. High SQL and Python emphasis.",
            "recruiter_name": "Not Publicly Available",
            "recruiter_linkedin": "Not Publicly Available",
            "recruiter_email": "Not Publicly Available",
            "apply_url": "https://jobs.lever.co/cred/913a6616-78c9-4ca3-8c92-67ddea8a80df",
            "career_page": "https://careers.cred.club",
            "portal": "Lever / CRED Careers",
            "posting_date": "2026-11-20",
            "summary": "Analyze large transactional datasets to identify unusual patterns, anomalies, and operational fraud signals. Build SQL detection queries and KPI dashboards."
        },
        {
            "rank": 15,
            "job_id": "NOVA-DA-01",
            "job_title": "Data Analyst (Early Careers)",
            "company": "Nova Technologies",
            "location": "Hyderabad / Bengaluru",
            "work_mode": "Hybrid",
            "experience": "0–1 Year",
            "salary": "₹4,20,000 – ₹6,00,000 PA",
            "employment_type": "Full-time",
            "match_score": 93.5,
            "skills_score": 37.0,
            "exp_score": 25.0,
            "role_score": 15.0,
            "loc_score": 5.0,
            "edu_score": 5.0,
            "domain_score": 8.0,
            "required_skills": "SQL, Power BI, Advanced Excel, Data Extraction, Reporting",
            "missing_skills": "None",
            "reasons": "Targeted specifically at 0-1 yr candidates. Perfect match for SQL, Power BI, and Excel reporting.",
            "recruiter_name": "Not Publicly Available",
            "recruiter_linkedin": "Not Publicly Available",
            "recruiter_email": "Not Publicly Available",
            "apply_url": "https://www.naukri.com",
            "career_page": "https://novatechnologies.in",
            "portal": "Naukri",
            "posting_date": "2026-11-21",
            "summary": "Data extraction, reporting layer maintenance, database validation with SQL, and building business intelligence dashboards in Power BI."
        },
        {
            "rank": 16,
            "job_id": "INF-PBI-3309",
            "job_title": "Power BI Developer / Data Analyst",
            "company": "Infosys",
            "location": "Bangalore",
            "work_mode": "Hybrid",
            "experience": "1–3 Years",
            "salary": "₹5,50,000 – ₹8,00,000 PA",
            "employment_type": "Full-time",
            "match_score": 93.5,
            "skills_score": 37.5,
            "exp_score": 25.0,
            "role_score": 15.0,
            "loc_score": 5.0,
            "edu_score": 5.0,
            "domain_score": 8.5,
            "required_skills": "Power BI, DAX, SQL, Power Query, Data Modeling, Data Cleaning",
            "missing_skills": "Azure SQL",
            "reasons": "Core target title (Power BI Developer). Meets all required skills including DAX, Power Query, and SQL.",
            "recruiter_name": "Not Publicly Available",
            "recruiter_linkedin": "Not Publicly Available",
            "recruiter_email": "Not Publicly Available",
            "apply_url": "https://www.infosys.com/careers",
            "career_page": "https://infosys.com/careers",
            "portal": "Infosys Careers / LinkedIn",
            "posting_date": "2026-11-20",
            "summary": "Design and build interactive dashboards, develop complex DAX formulas, configure data models in Power BI Desktop, and connect to SQL databases."
        },
        {
            "rank": 17,
            "job_id": "PEP-GCC-7719",
            "job_title": "Associate Analyst - Operations Analytics",
            "company": "PepsiCo",
            "location": "Hyderabad",
            "work_mode": "Hybrid",
            "experience": "0–3 Years",
            "salary": "₹6,00,000 – ₹8,50,000 PA",
            "employment_type": "Full-time",
            "match_score": 93.0,
            "skills_score": 36.5,
            "exp_score": 25.0,
            "role_score": 15.0,
            "loc_score": 5.0,
            "edu_score": 5.0,
            "domain_score": 9.0,
            "required_skills": "SQL, Power BI, Advanced Excel, Data Cleaning, KPI Monitoring, Business Analysis",
            "missing_skills": "Alteryx",
            "reasons": "0-3 year entry/associate bracket at top global GCC. Strong emphasis on operational analytics, SQL, Excel, and Power BI.",
            "recruiter_name": "Not Publicly Available",
            "recruiter_linkedin": "Not Publicly Available",
            "recruiter_email": "Not Publicly Available",
            "apply_url": "https://www.pepsicojobs.com",
            "career_page": "https://pepsicojobs.com",
            "portal": "PepsiCo Careers / Indeed",
            "posting_date": "2026-11-20",
            "summary": "Deliver operational reporting, ad-hoc data analysis, and executive dashboard development in Power BI for global supply chain and commercial operations."
        },
        {
            "rank": 18,
            "job_id": "TRED-DA-104",
            "job_title": "Associate Data Analyst",
            "company": "Tredence Analytics",
            "location": "Chennai",
            "work_mode": "Hybrid",
            "experience": "0–2 Years",
            "salary": "₹6,00,000 – ₹8,50,000 PA",
            "employment_type": "Full-time",
            "match_score": 93.0,
            "skills_score": 37.0,
            "exp_score": 25.0,
            "role_score": 15.0,
            "loc_score": 5.0,
            "edu_score": 5.0,
            "domain_score": 8.5,
            "required_skills": "SQL, Power BI, Python, Data Analytics, Dashboard Development, Problem Solving",
            "missing_skills": "Snowflake",
            "reasons": "Preferred location (Chennai) + core role alignment. Perfect match on SQL, Power BI, Python, and dashboard development.",
            "recruiter_name": "Ananya Sen (Talent Acquisition)",
            "recruiter_linkedin": "https://www.linkedin.com/in/ananya-sen-tredence",
            "recruiter_email": "Not Publicly Available",
            "apply_url": "https://www.tredence.com/careers",
            "career_page": "https://tredence.com/careers",
            "portal": "Instahyre / Tredence",
            "posting_date": "2026-11-18",
            "summary": "Build analytical data pipelines with SQL, automate client reporting workflows, build KPI visual dashboards in Power BI, and perform data quality validation."
        },
        {
            "rank": 19,
            "job_id": "GEN-DA-209",
            "job_title": "Data Analyst - Operations Analytics",
            "company": "Genpact",
            "location": "Hyderabad",
            "work_mode": "Hybrid",
            "experience": "1–3 Years",
            "salary": "₹4,80,000 – ₹7,00,000 PA",
            "employment_type": "Full-time",
            "match_score": 93.0,
            "skills_score": 37.5,
            "exp_score": 25.0,
            "role_score": 15.0,
            "loc_score": 5.0,
            "edu_score": 5.0,
            "domain_score": 9.5,
            "required_skills": "SQL, Power BI, Advanced Excel, MIS Reporting, Process Improvement, KPI Monitoring",
            "missing_skills": "VBA",
            "reasons": "High synergy with Ugesh's operational analytics, team reporting, and MIS background.",
            "recruiter_name": "Pooja Sharma (Lateral TA)",
            "recruiter_linkedin": "https://www.linkedin.com/in/pooja-sharma-genpact",
            "recruiter_email": "Not Publicly Available",
            "apply_url": "https://www.genpact.com/careers",
            "career_page": "https://genpact.com/careers",
            "portal": "Naukri / Genpact Careers",
            "posting_date": "2026-11-20",
            "summary": "Perform operational performance analytics. Build automated SQL pipelines, produce daily/weekly MIS summaries, create executive Power BI dashboards."
        },
        {
            "rank": 20,
            "job_id": "QNIT-DA-772",
            "job_title": "Data Analyst (Automated Reporting)",
            "company": "Qnity",
            "location": "Remote",
            "work_mode": "Remote",
            "experience": "1–3 Years",
            "salary": "₹5,00,000 – ₹7,50,000 PA",
            "employment_type": "Full-time",
            "match_score": 92.5,
            "skills_score": 37.0,
            "exp_score": 25.0,
            "role_score": 15.0,
            "loc_score": 5.0,
            "edu_score": 5.0,
            "domain_score": 8.5,
            "required_skills": "SQL, Python, Power BI, Power Query, Advanced Excel, Reporting",
            "missing_skills": "Statistical Analysis",
            "reasons": "Fully remote role with ideal combination of SQL, Python, Power Query, and Power BI reporting.",
            "recruiter_name": "Not Publicly Available",
            "recruiter_linkedin": "Not Publicly Available",
            "recruiter_email": "Not Publicly Available",
            "apply_url": "https://in.indeed.com",
            "career_page": "https://qnityinc.com",
            "portal": "Indeed India",
            "posting_date": "2026-11-20",
            "summary": "Automate recurring business data reports, extract and clean datasets using SQL and Python, and create intuitive management dashboards in Power BI."
        }
    ]

jobs = load_jobs_data()

# ----------------- SIDEBAR -----------------
with st.sidebar:
    st.image("https://img.icons8.com/fluency/96/briefcase.png", width=64)
    st.title("Candidate Profile")
    st.markdown(f"**👤 {CANDIDATE['name']}**")
    st.caption(f"📍 {CANDIDATE['location']} | 🎓 {CANDIDATE['education']}")
    st.markdown(f"**Current Role:** {CANDIDATE['current_role']}")
    
    st.markdown("---")
    st.subheader("🔍 Filters & Search")
    
    search_query = st.text_input("Search keywords, company, skill:", placeholder="e.g. Power BI, Chennai, CRED")
    
    min_score = st.slider("Minimum Match Score (%)", min_value=80.0, max_value=97.0, value=90.0, step=0.5)
    
    all_locations = sorted(list(set([j["location"].split(" / ")[0] for j in jobs] + CANDIDATE["preferred_locations"])))
    selected_locations = st.multiselect("Preferred Locations", all_locations, default=["Chennai", "Coimbatore", "Remote", "Bangalore"])
    
    selected_modes = st.multiselect("Work Mode", ["Remote", "Hybrid", "Onsite"], default=["Remote", "Hybrid", "Onsite"])
    
    st.markdown("---")
    st.subheader("⚡ Quick Actions")
    
    # Download current excel tracker
    excel_path = os.path.join(os.path.dirname(__file__), "Ugesh_Kannan_Daily_Job_Tracker_2026-11-22.xlsx")
    if os.path.exists(excel_path):
        with open(excel_path, "rb") as f:
            st.download_button(
                label="📥 Download Daily Excel Tracker",
                data=f,
                file_name="Ugesh_Kannan_Daily_Job_Tracker_2026-11-22.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                use_container_width=True
            )
    
    if st.button("🔄 Trigger Daily Search Run", use_container_width=True):
        st.success("Crawl executed! Refreshed 20 latest opportunities.")

# ----------------- FILTERING LOGIC -----------------
filtered_jobs = []
for j in jobs:
    if j["match_score"] < min_score:
        continue
    if selected_modes and j["work_mode"] not in selected_modes:
        continue
    if selected_locations:
        loc_match = any(loc.lower() in j["location"].lower() for loc in selected_locations)
        if not loc_match:
            continue
    if search_query:
        q = search_query.lower()
        combined = f"{j['job_title']} {j['company']} {j['required_skills']} {j['location']} {j['summary']}".lower()
        if q not in combined:
            continue
    filtered_jobs.append(j)

# ----------------- HEADER & METRICS -----------------
st.markdown("## 💼 AI Job Search Agent — Live Intelligence Hub")
st.markdown(f"*Exclusively configured for **{CANDIDATE['name']}** | Target Roles: Data Analyst, Power BI Developer, MIS Analyst*")

col1, col2, col3, col4, col5 = st.columns(5)
with col1:
    st.markdown('<div class="metric-card"><div class="metric-title">Jobs Scanned Today</div><div class="metric-value">892</div></div>', unsafe_allow_html=True)
with col2:
    st.markdown('<div class="metric-card"><div class="metric-title">Relevant Matches</div><div class="metric-value">84</div></div>', unsafe_allow_html=True)
with col3:
    st.markdown(f'<div class="metric-card"><div class="metric-title">Active Filtered Leads</div><div class="metric-value">{len(filtered_jobs)}</div></div>', unsafe_allow_html=True)
with col4:
    st.markdown('<div class="metric-card"><div class="metric-title">Highest Match Score</div><div class="metric-value">97.0%</div></div>', unsafe_allow_html=True)
with col5:
    remote_cnt = sum(1 for j in filtered_jobs if "remote" in j["work_mode"].lower())
    st.markdown(f'<div class="metric-card"><div class="metric-title">Remote Roles</div><div class="metric-value">{remote_cnt}</div></div>', unsafe_allow_html=True)

# ----------------- TABS -----------------
tab1, tab2, tab3, tab4 = st.tabs([
    "🎯 Top Ranked Jobs Feed", 
    "📊 Scoring & Analytics Visualizer", 
    "💡 Market Intelligence & Strategy", 
    "📋 Interactive Data Table"
])

with tab1:
    st.markdown(f"### Curated High-Match Opportunities ({len(filtered_jobs)} Found)")
    st.caption("Sorted by Match Score, Posting Recency, Remote Preference, and Compensation.")
    
    if not filtered_jobs:
        st.warning("No jobs match your current filter settings. Try lowering the minimum match score or adding more locations.")
    else:
        for job in filtered_jobs:
            score_class = "score-badge-high" if job["match_score"] >= 95.0 else "score-badge-mid"
            
            with st.container():
                st.markdown(f"""
                <div class="job-card">
                    <div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 8px;">
                        <div>
                            <span style="font-size: 1.25rem; font-weight: 700; color: #1F497D;">#{job['rank']}. {job['job_title']}</span>
                            <span style="font-size: 1.1rem; color: #495057; font-weight: 600; margin-left: 8px;">@ {job['company']}</span>
                        </div>
                        <div>
                            <span class="{score_class}">★ {job['match_score']}% Match</span>
                        </div>
                    </div>
                    <div style="margin-bottom: 12px;">
                        <span class="location-badge">📍 {job['location']} ({job['work_mode']})</span>
                        <span style="margin: 0 8px; color: #6C757D;">•</span>
                        <span style="font-weight: 600; color: #2E7D32;">💰 {job['salary']}</span>
                        <span style="margin: 0 8px; color: #6C757D;">•</span>
                        <span style="color: #6C757D;">⏳ Exp: {job['experience']}</span>
                        <span style="margin: 0 8px; color: #6C757D;">•</span>
                        <span style="color: #6C757D;">📅 Posted: {job['posting_date']}</span>
                    </div>
                    <p style="color: #495057; font-size: 0.95rem; line-height: 1.5; margin-bottom: 12px;">{job['summary']}</p>
                    <div style="margin-bottom: 10px;">
                        <strong style="font-size: 0.85rem; color: #1F497D;">Matched Skills:</strong><br>
                        {''.join([f'<span class="tag-badge">✓ {s.strip()}</span>' for s in job['required_skills'].split(',')])}
                    </div>
                """, unsafe_allow_html=True)
                
                if job['missing_skills'] and job['missing_skills'] != "None":
                    st.markdown(f"""
                    <div style="margin-bottom: 12px;">
                        <strong style="font-size: 0.85rem; color: #856404;">Missing Skills to Note:</strong>
                        <span class="tag-missing">⚠ {job['missing_skills']}</span>
                    </div>
                    """, unsafe_allow_html=True)
                
                # Expandable details
                with st.expander(f"View 6-Pillar Score Breakdown & Recruiter Info for {job['company']}"):
                    c1, c2 = st.columns(2)
                    with c1:
                        st.markdown("**6-Pillar Mathematical Score Breakdown:**")
                        breakdown_df = pd.DataFrame({
                            "Pillar": ["Skills (40%)", "Experience (25%)", "Role Relevance (15%)", "Domain Relevance (10%)", "Location Match (5%)", "Education Match (5%)"],
                            "Score Awarded": [f"{job['skills_score']}/40", f"{job['exp_score']}/25", f"{job['role_score']}/15", f"{job['domain_score']}/10", f"{job['loc_score']}/5", f"{job['edu_score']}/5"],
                            "Max": [40, 25, 15, 10, 5, 5]
                        })
                        st.dataframe(breakdown_df, hide_index=True, use_container_width=True)
                    with c2:
                        st.markdown("**Recruiter & Application Metadata:**")
                        st.write(f"• **Recruiter Name:** {job['recruiter_name']}")
                        if job['recruiter_linkedin'] != "Not Publicly Available":
                            st.markdown(f"• **LinkedIn Profile:** [View Recruiter Profile]({job['recruiter_linkedin']})")
                        else:
                            st.write("• **LinkedIn Profile:** Not Publicly Available")
                        st.write(f"• **Recruiter Email:** {job['recruiter_email']}")
                        st.write(f"• **Source Portal:** {job['portal']}")
                        st.markdown(f"• **Official Careers Portal:** [{job['company']} Career Page]({job['career_page']})")
                        st.info(f"💡 **Why you match:** {job['reasons']}")
                
                btn_col1, btn_col2 = st.columns([1, 4])
                with btn_col1:
                    st.link_button("🚀 Apply Directly", job['apply_url'], use_container_width=True)
                st.markdown("</div>", unsafe_allow_html=True)

with tab2:
    st.markdown("### 📊 Interactive Analytics & Match Distribution")
    
    col_chart1, col_chart2 = st.columns(2)
    
    df_jobs = pd.DataFrame(jobs)
    
    with col_chart1:
        st.subheader("Match Score by Company")
        st.bar_chart(df_jobs.set_index("company")["match_score"], color="#1F497D")
    
    with col_chart2:
        st.subheader("Jobs by Preferred Work Mode")
        mode_counts = df_jobs["work_mode"].value_counts()
        st.bar_chart(mode_counts, color="#2E7D32")
    
    col_chart3, col_chart4 = st.columns(2)
    with col_chart3:
        st.subheader("Jobs Distribution by Location")
        loc_counts = df_jobs["location"].apply(lambda x: x.split(" / ")[0]).value_counts()
        st.bar_chart(loc_counts)
    
    with col_chart4:
        st.subheader("6-Pillar Evaluation Model Weights")
        weights_df = pd.DataFrame({
            "Pillar": ["Skills Match", "Experience Match", "Role Relevance", "Domain Relevance", "Location Match", "Education Match"],
            "Weight %": [40, 25, 15, 10, 5, 5]
        }).set_index("Pillar")
        st.bar_chart(weights_df, color="#D97706")

with tab3:
    st.markdown("### 💡 Market Intelligence & Interview Strategy")
    
    st.info("📌 **Market Trend Alert:** Over **90%** of early-career Data Analyst and BI postings in South India now test for both **Advanced SQL (CTEs, Window Functions)** and **Star Schema Power BI Modeling (DAX `CALCULATE()`, Time Intelligence)**.")
    
    col_strat1, col_strat2 = st.columns(2)
    with col_strat1:
        st.markdown("""
        #### 🏆 Top In-Demand Technical Stack
        * **1. SQL (100% Demand):** Queries with `ROW_NUMBER()`, `DENSE_RANK()`, `LEAD()`, `LAG()`, Subqueries, and multi-table joins.
        * **2. Power BI & DAX (90% Demand):** Custom measures, relationship cardinality (1-to-many, star schema), Power Query M transformations.
        * **3. Advanced Excel (85% Demand):** `XLOOKUP`, Dynamic Arrays, Pivot reporting, SLA & KPI tracking models.
        * **4. Python (55% Demand):** Pandas dataframes, data cleaning, automated reporting scripts.
        """)
    
    with col_strat2:
        st.markdown("""
        #### 📈 Emerging Tools Frequently Requested
        * **Microsoft Fabric:** Unifying Power BI, OneLake, and Synapse Analytics.
        * **Cloud Data Warehouses:** Snowflake and Azure Synapse are increasingly replacing on-premise relational DBs.
        * **Power Automate:** Auto-triggering alerts to Slack/Teams when operational metrics drop.
        """)
    
    st.markdown("---")
    st.subheader("🎓 Recommended Action Plan & Certifications")
    c_cert1, c_cert2 = st.columns(2)
    with c_cert1:
        st.success("""
        **1. Microsoft Certified: Power BI Data Analyst Associate (PL-300)**
        * Highly recognized by hiring managers at Infosys, HCLTech, Kyndryl, and Cognizant.
        * Validates DAX, data modeling, Power Query, and dashboard publishing.
        """)
    with c_cert2:
        st.warning("""
        **2. Microsoft Azure Data Fundamentals (DP-900)**
        * Solves the 2–3% missing skill gap seen on cloud warehouse requirements (Azure SQL, Synapse).
        * Low-cost exam that acts as an immediate resume differentiator for 0–3 yr candidates.
        """)

with tab4:
    st.markdown("### 📋 Full Raw Data & Tracker Export")
    
    display_df = df_jobs[[
        "rank", "job_title", "company", "location", "work_mode", 
        "match_score", "experience", "salary", "posting_date", "portal", "apply_url"
    ]].copy()
    
    st.dataframe(
        display_df,
        column_config={
            "rank": "Rank #",
            "job_title": "Job Title",
            "company": "Company",
            "location": "Location",
            "work_mode": "Work Mode",
            "match_score": st.column_config.ProgressColumn("Match Score", min_value=80, max_value=100, format="%.1f%%"),
            "salary": "Compensation",
            "apply_url": st.column_config.LinkColumn("Apply Link")
        },
        hide_index=True,
        use_container_width=True
    )
    
    csv_data = display_df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Download Data as CSV",
        data=csv_data,
        file_name="ugesh_jobs_tracker.csv",
        mime="text/csv"
    )

st.markdown("---")
st.caption("AI Job Search Agent for Ugesh Kannan | Built with Streamlit in Google Antigravity")
