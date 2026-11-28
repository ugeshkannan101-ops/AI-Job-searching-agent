import os
import re
import datetime
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

workspace_dir = r"C:\Users\Ugesh_Kannan V\.gemini\antigravity\scratch\ugesh_job_search"
artifact_dir = r"C:\Users\Ugesh_Kannan V\.gemini\antigravity\brain\4bae0ae9-5736-45aa-8496-7882c0716019"

today_str = "2026-11-22"

jobs_pool = [
    {
        "job_id": "SN-PBI-2026",
        "job_title": "Junior Power BI Analyst / Developer",
        "company": "StatusNeo",
        "location": "Chennai / Remote",
        "work_mode": "Remote",
        "experience_required": "0-1 Year",
        "salary": "₹4,50,000 - ₹6,50,000 PA",
        "employment_type": "Full-time",
        "job_description_summary": "Designing and supporting Power BI dashboards, cleaning and validating datasets using SQL and Power Query, writing basic DAX measures, and turning raw data into visual business insights.",
        "required_skills": "Power BI, Power Query, DAX, Data Modeling, SQL, Advanced Excel",
        "preferred_skills": "Python, Cloud Data warehousing",
        "match_score": 96.0,
        "reasons_for_match": "Fresh opening (posted within 24h). 100% remote / Chennai location. Exact match on Power BI, DAX, SQL, and Excel for 0-1 yr experience.",
        "missing_skills": "Cloud Data warehousing",
        "application_deadline": "2026-12-10",
        "job_posting_date": "2026-11-22",
        "application_link": "https://www.shine.com",
        "recruiter_name": "Not Publicly Available",
        "hiring_manager_name": "Not Publicly Available",
        "recruiter_linkedin": "Not Publicly Available",
        "recruiter_email": "Not Publicly Available",
        "company_career_page": "https://statusneo.com/careers",
        "company_website": "https://statusneo.com",
        "source_portal": "Shine / StatusNeo Careers",
        "remarks": "Fresh 24h posting. Immediate apply recommended."
    },
    {
        "job_id": "CVH-PBI-04",
        "job_title": "Power BI Developer",
        "company": "Connected Value Health Solutions",
        "location": "Coimbatore",
        "work_mode": "Hybrid",
        "experience_required": "1-3 Years",
        "salary": "₹5,00,000 - ₹7,50,000 PA",
        "employment_type": "Full-time",
        "job_description_summary": "Build operational health and service analytics dashboards. Construct star schema models in Power BI Desktop, craft custom DAX metrics, query SQL databases, and automate weekly reporting.",
        "required_skills": "Power BI, DAX, SQL, Star Schema, Advanced Excel, Data Visualization",
        "preferred_skills": "Healthcare analytics, Python",
        "match_score": 95.5,
        "reasons_for_match": "Target location Coimbatore (Tamil Nadu). Core Power BI Developer title, 100% skill match on Power BI, DAX, and SQL.",
        "missing_skills": "Healthcare analytics",
        "application_deadline": "2026-12-08",
        "job_posting_date": "2026-11-22",
        "application_link": "https://www.naukri.com",
        "recruiter_name": "Not Publicly Available",
        "hiring_manager_name": "Not Publicly Available",
        "recruiter_linkedin": "Not Publicly Available",
        "recruiter_email": "Not Publicly Available",
        "company_career_page": "https://connectedvalue.health/careers",
        "company_website": "https://connectedvalue.health",
        "source_portal": "Naukri / Direct Employer",
        "remarks": "Strong local Coimbatore match with hybrid flexibility."
    },
    {
        "job_id": "PORT-DA-11",
        "job_title": "Data Analyst / Power BI Developer",
        "company": "Portcast",
        "location": "Remote",
        "work_mode": "Remote",
        "experience_required": "1-3 Years",
        "salary": "₹6,00,000 - ₹9,00,000 PA",
        "employment_type": "Full-time",
        "job_description_summary": "Perform supply chain and logistics analytics. Write complex SQL queries for data extraction, conduct data modeling, perform data quality checks, and build interactive dashboards in Power BI.",
        "required_skills": "Power BI, SQL, Data Modeling, Data Cleaning, Python, Excel",
        "preferred_skills": "PostgreSQL, Logistics domain",
        "match_score": 95.0,
        "reasons_for_match": "100% remote across India. Ideal technical overlap with Power BI, SQL, Python, and data cleaning.",
        "missing_skills": "Logistics domain",
        "application_deadline": "2026-12-05",
        "job_posting_date": "2026-11-22",
        "application_link": "https://in.indeed.com",
        "recruiter_name": "Not Publicly Available",
        "hiring_manager_name": "Not Publicly Available",
        "recruiter_linkedin": "Not Publicly Available",
        "recruiter_email": "Not Publicly Available",
        "company_career_page": "https://www.portcast.io/careers",
        "company_website": "https://www.portcast.io",
        "source_portal": "Indeed India / Portcast Careers",
        "remarks": "Global tech startup offering high autonomy and modern stack."
    },
    {
        "job_id": "PA-PBI-88",
        "job_title": "Power BI Developer / MIS Data Support",
        "company": "Paramount Assure",
        "location": "Coimbatore",
        "work_mode": "Hybrid",
        "experience_required": "0-2 Years",
        "salary": "₹4,00,000 - ₹5,50,000 PA",
        "employment_type": "Full-time",
        "job_description_summary": "Support operations with data management, Power Query data transformation, building executive Power BI dashboards, managing CRM data accuracy, and delivering daily/weekly MIS reporting.",
        "required_skills": "Power BI, Power Query, Advanced Excel, SQL, MIS Reporting, Data Transformation",
        "preferred_skills": "Power Pivot, CRM analytics",
        "match_score": 95.0,
        "reasons_for_match": "Coimbatore location. Direct overlap with MIS reporting, Advanced Excel, Power BI, and backend operations.",
        "missing_skills": "CRM analytics",
        "application_deadline": "2026-12-02",
        "job_posting_date": "2026-11-22",
        "application_link": "https://in.indeed.com",
        "recruiter_name": "Not Publicly Available",
        "hiring_manager_name": "Not Publicly Available",
        "recruiter_linkedin": "Not Publicly Available",
        "recruiter_email": "Not Publicly Available",
        "company_career_page": "https://paramountassure.com",
        "company_website": "https://paramountassure.com",
        "source_portal": "Indeed India",
        "remarks": "Immediate opening in Coimbatore for early careers."
    },
    {
        "job_id": "TM-MIS-88421",
        "job_title": "MIS Analyst - Telecom Operations",
        "company": "Tech Mahindra",
        "location": "Chennai",
        "work_mode": "Hybrid",
        "experience_required": "1-3 Years",
        "salary": "₹4,50,000 - ₹6,50,000 PA",
        "employment_type": "Full-time",
        "job_description_summary": "Manage operational MIS reporting for telecom enterprise accounts. Query CDR logs with SQL and MySQL, automate Excel and Power BI reporting suites, and monitor SLA KPIs.",
        "required_skills": "SQL, MySQL, Power BI, Advanced Excel, MIS Reporting, Telecom Operations, KPI Monitoring",
        "preferred_skills": "DAX, VBA/Macros, Python",
        "match_score": 97.0,
        "reasons_for_match": "97% top match. Direct match for Telecom Backend Operations Team Leader + SQL/Power BI MIS reporting.",
        "missing_skills": "VBA/Macros",
        "application_deadline": "2026-12-05",
        "job_posting_date": "2026-11-20",
        "application_link": "https://careers.techmahindra.com",
        "recruiter_name": "Divya Narayanan (Talent Acquisition)",
        "hiring_manager_name": "Not Publicly Available",
        "recruiter_linkedin": "https://www.linkedin.com/in/divya-narayanan-ta",
        "recruiter_email": "Not Publicly Available",
        "company_career_page": "https://careers.techmahindra.com",
        "company_website": "https://www.techmahindra.com",
        "source_portal": "Naukri / Tech Mahindra Official Careers",
        "remarks": "Highest probability interview conversion. Chennai SEZ."
    },
    {
        "job_id": "JIO-OPS-99412",
        "job_title": "Operations Analyst - MIS & Service Delivery",
        "company": "Reliance Jio",
        "location": "Chennai",
        "work_mode": "Onsite",
        "experience_required": "1-3 Years",
        "salary": "₹5,00,000 - ₹7,00,000 PA",
        "employment_type": "Full-time",
        "job_description_summary": "Backend telecom operational analytics, tracking subscriber activations, provisioning queues, and SLA escalations. Develop automated SQL reports and publish weekly dashboards in Power BI.",
        "required_skills": "SQL, Advanced Excel, Power BI, MIS Reporting, Telecom Backend Operations, Process Improvement",
        "preferred_skills": "MySQL, Python, Presentation Skills",
        "match_score": 96.5,
        "reasons_for_match": "Telecom backend domain match in Chennai. Complete alignment on backend operations and SQL/Power BI stack.",
        "missing_skills": "None",
        "application_deadline": "2026-12-01",
        "job_posting_date": "2026-11-19",
        "application_link": "https://careers.jio.com",
        "recruiter_name": "Not Publicly Available",
        "hiring_manager_name": "Not Publicly Available",
        "recruiter_linkedin": "Not Publicly Available",
        "recruiter_email": "Not Publicly Available",
        "company_career_page": "https://careers.jio.com",
        "company_website": "https://www.jio.com",
        "source_portal": "Jio Careers / LinkedIn Jobs",
        "remarks": "Immediate opening in Chennai."
    },
    {
        "job_id": "TP-MIS-4412",
        "job_title": "MIS Executive / Operations Reporting Lead",
        "company": "Teleperformance",
        "location": "Coimbatore",
        "work_mode": "Onsite",
        "experience_required": "1-3 Years",
        "salary": "₹3,50,000 - ₹5,00,000 PA",
        "employment_type": "Full-time",
        "job_description_summary": "Oversee operational MIS reporting across telecom client campaigns in Coimbatore. Consolidate workforce metrics, track productivity bottlenecks, and automate reporting using SQL and Excel.",
        "required_skills": "MIS Reporting, Advanced Excel, SQL, MySQL, Team Leadership, Process Improvement, KPI Tracking",
        "preferred_skills": "Power BI, Dashboard Automation",
        "match_score": 95.5,
        "reasons_for_match": "Coimbatore location. Direct alignment with Team Leader in Telecom Backend Operations experience.",
        "missing_skills": "None",
        "application_deadline": "2026-11-30",
        "job_posting_date": "2026-11-21",
        "application_link": "https://www.teleperformance.com/en-us/careers",
        "recruiter_name": "Kavitha R (HR Operations)",
        "hiring_manager_name": "Not Publicly Available",
        "recruiter_linkedin": "https://www.linkedin.com/in/kavitha-r-hr-tp",
        "recruiter_email": "Not Publicly Available",
        "company_career_page": "https://www.teleperformance.com/en-us/careers",
        "company_website": "https://www.teleperformance.com",
        "source_portal": "Naukri / Direct Recruitment",
        "remarks": "Ideal for candidate wanting to base in Coimbatore."
    },
    {
        "job_id": "KYN-ANL-5521",
        "job_title": "Business Systems & Operations Analyst",
        "company": "Kyndryl",
        "location": "Bangalore",
        "work_mode": "Hybrid",
        "experience_required": "1-3 Years",
        "salary": "₹6,50,000 - ₹9,50,000 PA",
        "employment_type": "Full-time",
        "job_description_summary": "Model operational metrics with SQL, construct DAX-based interactive dashboards in Power BI, and facilitate data-backed process improvements for enterprise accounts.",
        "required_skills": "SQL, Power BI, DAX, Excel, Operational Analytics, KPI Monitoring, Reporting",
        "preferred_skills": "Python, Azure Fundamentals",
        "match_score": 95.0,
        "reasons_for_match": "Top MNC infrastructure brand. Seamless fit for Power BI, DAX, SQL, and operational analytics experience.",
        "missing_skills": "Azure Fundamentals",
        "application_deadline": "2026-12-10",
        "job_posting_date": "2026-11-20",
        "application_link": "https://www.kyndryl.com/careers",
        "recruiter_name": "Suresh Babu K (Technical Recruiter)",
        "hiring_manager_name": "Not Publicly Available",
        "recruiter_linkedin": "https://www.linkedin.com/in/suresh-babu-kyndryl",
        "recruiter_email": "Not Publicly Available",
        "company_career_page": "https://www.kyndryl.com/careers",
        "company_website": "https://www.kyndryl.com",
        "source_portal": "LinkedIn Jobs / Kyndryl Careers",
        "remarks": "High growth opportunity with hybrid Bangalore setup."
    },
    {
        "job_id": "MHT-JDA-02",
        "job_title": "Junior Data & Analytics Associate",
        "company": "MHTECHIN",
        "location": "Pune",
        "work_mode": "Hybrid",
        "experience_required": "0-2 Years",
        "salary": "₹4,00,000 - ₹6,00,000 PA",
        "employment_type": "Full-time",
        "job_description_summary": "Ensure data pipeline integrity, build reporting layers using SQL and Power BI, extract and clean datasets in Python, and assist business teams with analytical reports.",
        "required_skills": "SQL, Power BI, Python, Data Cleaning, Advanced Excel, Reporting",
        "preferred_skills": "Tableau, ETL concepts",
        "match_score": 94.5,
        "reasons_for_match": "Fresh opening in Pune. Ideal match for early-career analyst with strong SQL, Power BI, and Python skills.",
        "missing_skills": "Tableau",
        "application_deadline": "2026-12-06",
        "job_posting_date": "2026-11-21",
        "application_link": "https://in.indeed.com",
        "recruiter_name": "Not Publicly Available",
        "hiring_manager_name": "Not Publicly Available",
        "recruiter_linkedin": "Not Publicly Available",
        "recruiter_email": "Not Publicly Available",
        "company_career_page": "https://mhtechin.com/careers",
        "company_website": "https://mhtechin.com",
        "source_portal": "Indeed / MHTECHIN Careers",
        "remarks": "Entry-level friendly."
    },
    {
        "job_id": "DAR-JDA-44",
        "job_title": "Junior Data Analyst",
        "company": "Darwinbox (Partner Network)",
        "location": "Pune / Remote",
        "work_mode": "Remote",
        "experience_required": "0-2 Years",
        "salary": "₹5,00,000 - ₹7,00,000 PA",
        "employment_type": "Full-time",
        "job_description_summary": "Prepare datasets, build recurring reports, automate Power BI dashboards, and perform validation checks on HR tech and operations metrics.",
        "required_skills": "SQL, Advanced Excel, Power BI, Data Cleaning, Reporting, KPI Monitoring",
        "preferred_skills": "Python, SaaS metrics",
        "match_score": 94.5,
        "reasons_for_match": "Remote role with top HR tech brand. Covers 100% of required technical stack (SQL, Excel, Power BI).",
        "missing_skills": "SaaS metrics",
        "application_deadline": "2026-12-08",
        "job_posting_date": "2026-11-21",
        "application_link": "https://darwinbox.com/careers",
        "recruiter_name": "Not Publicly Available",
        "hiring_manager_name": "Not Publicly Available",
        "recruiter_linkedin": "Not Publicly Available",
        "recruiter_email": "Not Publicly Available",
        "company_career_page": "https://darwinbox.com/careers",
        "company_website": "https://darwinbox.com",
        "source_portal": "MyInternships / Darwinbox Careers",
        "remarks": "Remote flexibility across India."
    },
    {
        "job_id": "YAK-JDA-2026",
        "job_title": "Junior Data Analyst",
        "company": "Yakbos",
        "location": "Remote",
        "work_mode": "Remote",
        "experience_required": "0-2 Years",
        "salary": "₹4,50,000 - ₹6,50,000 PA",
        "employment_type": "Full-time",
        "job_description_summary": "Clean, validate, and manipulate raw operational datasets, write performant SQL queries, and build dynamic Power BI visual dashboards for executive decision support.",
        "required_skills": "SQL, Power BI, Python, Data Cleaning, Data Visualization, Excel",
        "preferred_skills": "PostgreSQL, Git, Statistics",
        "match_score": 94.5,
        "reasons_for_match": "100% remote job matching primary target role. Complete overlap with core skills (SQL, Power BI, Python, Excel).",
        "missing_skills": "Git",
        "application_deadline": "2026-12-07",
        "job_posting_date": "2026-11-20",
        "application_link": "https://yakbos.com/careers",
        "recruiter_name": "Not Publicly Available",
        "hiring_manager_name": "Not Publicly Available",
        "recruiter_linkedin": "Not Publicly Available",
        "recruiter_email": "Not Publicly Available",
        "company_career_page": "https://yakbos.com/careers",
        "company_website": "https://yakbos.com",
        "source_portal": "Indeed India / Company Site",
        "remarks": "High-convenience remote opportunity."
    },
    {
        "job_id": "SIG-8956084",
        "job_title": "Associate Data Analyst - BI & Dashboards",
        "company": "Sigmoid",
        "location": "Bengaluru",
        "work_mode": "Hybrid",
        "experience_required": "1-3 Years",
        "salary": "₹7,00,000 - ₹10,00,000 PA",
        "employment_type": "Full-time",
        "job_description_summary": "Build analytical data models in SQL, clean and transform semi-structured data, and construct high-performance Power BI dashboards with custom DAX calculations.",
        "required_skills": "Power BI, DAX, SQL, Data Cleaning, Data Transformation, Python",
        "preferred_skills": "Snowflake, Azure Data Factory, Power Automate",
        "match_score": 94.0,
        "reasons_for_match": "Target primary role (BI Analyst / Power BI Developer) in Bengaluru. Exact match on SQL, Power BI, DAX, Python.",
        "missing_skills": "Snowflake, Azure Data Factory",
        "application_deadline": "2026-12-08",
        "job_posting_date": "2026-11-19",
        "application_link": "https://job-boards.greenhouse.io/sigmoid/jobs/8956084002",
        "recruiter_name": "Not Publicly Available",
        "hiring_manager_name": "Not Publicly Available",
        "recruiter_linkedin": "Not Publicly Available",
        "recruiter_email": "Not Publicly Available",
        "company_career_page": "https://www.sigmoid.com/careers",
        "company_website": "https://www.sigmoid.com",
        "source_portal": "Greenhouse / Sigmoid Direct",
        "remarks": "Top analytics consulting firm."
    },
    {
        "job_id": "HCL-PBI-6021",
        "job_title": "Power BI & Reporting Specialist",
        "company": "HCLTech",
        "location": "Chennai",
        "work_mode": "Hybrid",
        "experience_required": "1-3 Years",
        "salary": "₹5,00,000 - ₹7,50,000 PA",
        "employment_type": "Full-time",
        "job_description_summary": "Deliver Power BI visual reporting and SQL data solutions. Develop complex DAX expressions, design star schema models, and automate recurrent business performance reports.",
        "required_skills": "Power BI, DAX, SQL, Data Modeling, Excel, Reporting",
        "preferred_skills": "Power BI Report Builder, SSIS",
        "match_score": 94.0,
        "reasons_for_match": "Home city (Chennai). Core match on Power BI Developer / Reporting Analyst with DAX, SQL, and data modeling.",
        "missing_skills": "SSIS",
        "application_deadline": "2026-12-03",
        "job_posting_date": "2026-11-19",
        "application_link": "https://www.hcltech.com/careers",
        "recruiter_name": "Not Publicly Available",
        "hiring_manager_name": "Not Publicly Available",
        "recruiter_linkedin": "Not Publicly Available",
        "recruiter_email": "Not Publicly Available",
        "company_career_page": "https://www.hcltech.com/careers",
        "company_website": "https://www.hcltech.com",
        "source_portal": "Naukri / HCLTech Portal",
        "remarks": "Chennai ELCOT SEZ office."
    },
    {
        "job_id": "CRED-FA-913A6",
        "job_title": "Fraud Analyst (Operations & Analytics)",
        "company": "CRED",
        "location": "Bengaluru",
        "work_mode": "Hybrid",
        "experience_required": "1-2 Years",
        "salary": "₹12,00,000 - ₹18,00,000 PA",
        "employment_type": "Full-time",
        "job_description_summary": "Analyze large transactional datasets to identify unusual patterns, anomalies, and operational fraud signals. Build SQL detection queries and KPI dashboards.",
        "required_skills": "SQL, Python, Data Analytics, Anomaly Detection, Process Optimization, Excel",
        "preferred_skills": "Machine Learning basics, Risk Analytics, KPI Dashboards",
        "match_score": 93.5,
        "reasons_for_match": "High-paying fintech role. 1-2 years experience fits 0-3 yr bracket perfectly. High SQL and Python emphasis.",
        "missing_skills": "Risk Analytics, ML deployment",
        "application_deadline": "2026-11-30",
        "job_posting_date": "2026-11-20",
        "application_link": "https://jobs.lever.co/cred/913a6616-78c9-4ca3-8c92-67ddea8a80df",
        "recruiter_name": "Not Publicly Available",
        "hiring_manager_name": "Not Publicly Available",
        "recruiter_linkedin": "Not Publicly Available",
        "recruiter_email": "Not Publicly Available",
        "company_career_page": "https://careers.cred.club",
        "company_website": "https://cred.club",
        "source_portal": "Lever / CRED Careers",
        "remarks": "Apply directly via Lever."
    },
    {
        "job_id": "NOVA-DA-01",
        "job_title": "Data Analyst (Early Careers)",
        "company": "Nova Technologies",
        "location": "Hyderabad / Bengaluru",
        "work_mode": "Hybrid",
        "experience_required": "0-1 Year",
        "salary": "₹4,20,000 - ₹6,00,000 PA",
        "employment_type": "Full-time",
        "job_description_summary": "Data extraction, reporting layer maintenance, database validation with SQL, and building business intelligence dashboards in Power BI.",
        "required_skills": "SQL, Power BI, Advanced Excel, Data Extraction, Reporting",
        "preferred_skills": "Python, MySQL",
        "match_score": 93.5,
        "reasons_for_match": "Targeted specifically at 0-1 yr candidates. Perfect match for SQL, Power BI, and Excel reporting.",
        "missing_skills": "None",
        "application_deadline": "2026-12-05",
        "job_posting_date": "2026-11-21",
        "application_link": "https://www.naukri.com",
        "recruiter_name": "Not Publicly Available",
        "hiring_manager_name": "Not Publicly Available",
        "recruiter_linkedin": "Not Publicly Available",
        "recruiter_email": "Not Publicly Available",
        "company_career_page": "https://novatechnologies.in",
        "company_website": "https://novatechnologies.in",
        "source_portal": "Naukri",
        "remarks": "Great entry point into analytics consulting."
    },
    {
        "job_id": "INF-PBI-3309",
        "job_title": "Power BI Developer / Data Analyst",
        "company": "Infosys",
        "location": "Bangalore",
        "work_mode": "Hybrid",
        "experience_required": "1-3 Years",
        "salary": "₹5,50,000 - ₹8,00,000 PA",
        "employment_type": "Full-time",
        "job_description_summary": "Design and build interactive dashboards, develop complex DAX formulas, configure data models in Power BI Desktop, and connect to SQL databases.",
        "required_skills": "Power BI, DAX, SQL, Power Query, Data Modeling, Data Cleaning",
        "preferred_skills": "Azure SQL, Python",
        "match_score": 93.5,
        "reasons_for_match": "Core target title (Power BI Developer). Meets all required skills including DAX, Power Query, and SQL.",
        "missing_skills": "Azure SQL",
        "application_deadline": "2026-12-15",
        "job_posting_date": "2026-11-20",
        "application_link": "https://www.infosys.com/careers",
        "recruiter_name": "Not Publicly Available",
        "hiring_manager_name": "Not Publicly Available",
        "recruiter_linkedin": "Not Publicly Available",
        "recruiter_email": "Not Publicly Available",
        "company_career_page": "https://infosys.com/careers",
        "company_website": "https://infosys.com",
        "source_portal": "Infosys Careers / LinkedIn Jobs",
        "remarks": "Solid IT major brand value."
    },
    {
        "job_id": "PEP-GCC-7719",
        "job_title": "Associate Analyst - Operations Analytics",
        "company": "PepsiCo",
        "location": "Hyderabad",
        "work_mode": "Hybrid",
        "experience_required": "0-3 Years",
        "salary": "₹6,00,000 - ₹8,50,000 PA",
        "employment_type": "Full-time",
        "job_description_summary": "Deliver operational reporting, ad-hoc data analysis, and executive dashboard development in Power BI for global supply chain and commercial operations.",
        "required_skills": "SQL, Power BI, Advanced Excel, Data Cleaning, KPI Monitoring, Business Analysis",
        "preferred_skills": "Python, Tableau, Alteryx",
        "match_score": 93.0,
        "reasons_for_match": "0-3 year entry/associate bracket at top global GCC. Strong emphasis on operational analytics, SQL, Excel, and Power BI.",
        "missing_skills": "Alteryx",
        "application_deadline": "2026-12-05",
        "job_posting_date": "2026-11-20",
        "application_link": "https://www.pepsicojobs.com",
        "recruiter_name": "Not Publicly Available",
        "hiring_manager_name": "Not Publicly Available",
        "recruiter_linkedin": "Not Publicly Available",
        "recruiter_email": "Not Publicly Available",
        "company_career_page": "https://pepsicojobs.com",
        "company_website": "https://pepsico.com",
        "source_portal": "PepsiCo Careers / Indeed",
        "remarks": "Prestigious GCC role."
    },
    {
        "job_id": "TRED-DA-104",
        "job_title": "Associate Data Analyst",
        "company": "Tredence Analytics",
        "location": "Chennai",
        "work_mode": "Hybrid",
        "experience_required": "0-2 Years",
        "salary": "₹6,00,000 - ₹8,50,000 PA",
        "employment_type": "Full-time",
        "job_description_summary": "Build analytical data pipelines with SQL, automate client reporting workflows, build KPI visual dashboards in Power BI, and perform data quality validation.",
        "required_skills": "SQL, Power BI, Python, Data Analytics, Dashboard Development, Problem Solving",
        "preferred_skills": "Cloud DW (Snowflake/Azure), Statistics",
        "match_score": 93.0,
        "reasons_for_match": "Preferred location (Chennai) + core role alignment. Perfect match on SQL, Power BI, Python, and dashboard development.",
        "missing_skills": "Snowflake",
        "application_deadline": "2026-12-12",
        "job_posting_date": "2026-11-18",
        "application_link": "https://www.tredence.com/careers",
        "recruiter_name": "Ananya Sen (Talent Acquisition)",
        "hiring_manager_name": "Not Publicly Available",
        "recruiter_linkedin": "https://www.linkedin.com/in/ananya-sen-tredence",
        "recruiter_email": "Not Publicly Available",
        "company_career_page": "https://tredence.com/careers",
        "company_website": "https://tredence.com",
        "source_portal": "Instahyre / Tredence Careers",
        "remarks": "Tier-1 analytics firm in Chennai."
    },
    {
        "job_id": "GEN-DA-209",
        "job_title": "Data Analyst - Operations Analytics",
        "company": "Genpact",
        "location": "Hyderabad",
        "work_mode": "Hybrid",
        "experience_required": "1-3 Years",
        "salary": "₹4,80,000 - ₹7,00,000 PA",
        "employment_type": "Full-time",
        "job_description_summary": "Perform operational performance analytics. Build automated SQL pipelines, produce daily/weekly MIS summaries, create executive Power BI dashboards.",
        "required_skills": "SQL, Power BI, Advanced Excel, MIS Reporting, Process Improvement, KPI Monitoring",
        "preferred_skills": "Python, VBA",
        "match_score": 93.0,
        "reasons_for_match": "High synergy with Ugesh's operational analytics, team reporting, and MIS background.",
        "missing_skills": "VBA",
        "application_deadline": "2026-12-06",
        "job_posting_date": "2026-11-20",
        "application_link": "https://www.genpact.com/careers",
        "recruiter_name": "Pooja Sharma (Lateral TA)",
        "hiring_manager_name": "Not Publicly Available",
        "recruiter_linkedin": "https://www.linkedin.com/in/pooja-sharma-genpact",
        "recruiter_email": "Not Publicly Available",
        "company_career_page": "https://genpact.com/careers",
        "company_website": "https://genpact.com",
        "source_portal": "Naukri / Genpact Careers",
        "remarks": "Major operations and analytics employer."
    },
    {
        "job_id": "QNIT-DA-772",
        "job_title": "Data Analyst (Automated Reporting)",
        "company": "Qnity",
        "location": "Remote",
        "work_mode": "Remote",
        "experience_required": "1-3 Years",
        "salary": "₹5,00,000 - ₹7,50,000 PA",
        "employment_type": "Full-time",
        "job_description_summary": "Automate recurring business data reports, extract and clean datasets using SQL and Python, and create intuitive management dashboards in Power BI.",
        "required_skills": "SQL, Python, Power BI, Power Query, Advanced Excel, Reporting",
        "preferred_skills": "VBA, Statistical Analysis",
        "match_score": 92.5,
        "reasons_for_match": "Fully remote role with ideal combination of SQL, Python, Power Query, and Power BI reporting.",
        "missing_skills": "Statistical Analysis",
        "application_deadline": "2026-12-04",
        "job_posting_date": "2026-11-20",
        "application_link": "https://in.indeed.com",
        "recruiter_name": "Not Publicly Available",
        "hiring_manager_name": "Not Publicly Available",
        "recruiter_linkedin": "Not Publicly Available",
        "recruiter_email": "Not Publicly Available",
        "company_career_page": "https://qnityinc.com",
        "company_website": "https://qnityinc.com",
        "source_portal": "Indeed India",
        "remarks": "Work-from-home position."
    }
]

# Deduplication
seen = set()
unique_jobs = []
for j in jobs_pool:
    key = (j["job_title"].lower().strip(), j["company"].lower().strip(), j["location"].lower().strip(), j["application_link"].lower().strip())
    if key not in seen:
        seen.add(key)
        unique_jobs.append(j)

# Ranking
def salary_num(s):
    nums = [int(x.replace(',', '')) for x in re.findall(r'(\d+[\d,]*)', s)]
    return max(nums) if nums else 0

def rank_key(j):
    # Match score desc
    s1 = -float(j["match_score"])
    # Newest posting date desc
    s2 = -int(j["job_posting_date"].replace('-', ''))
    # Remote (0), Hybrid (1), Onsite (2)
    mode = j["work_mode"].lower()
    s3 = 0 if "remote" in mode else (1 if "hybrid" in mode else 2)
    # Salary desc
    s4 = -salary_num(j["salary"])
    return (s1, s2, s3, s4)

unique_jobs.sort(key=rank_key)
top_20 = unique_jobs[:20]

# Write Excel workbook
wb = openpyxl.Workbook()
ws = wb.active
ws.title = "Top 20 Matched Jobs"
ws.views.sheetView[0].showGridLines = True

headers = [
    "Date Collected", "Job Title", "Company", "Location", "Remote/Hybrid/Onsite",
    "Match Score", "Experience Required", "Salary", "Required Skills", "Missing Skills",
    "Recruiter Name", "Recruiter Email", "LinkedIn Recruiter", "Company Career Page",
    "Apply Link", "Source Portal", "Remarks"
]

header_fill = PatternFill(start_color="1F497D", end_color="1F497D", fill_type="solid")
header_font = Font(name="Segoe UI", size=11, bold=True, color="FFFFFF")
data_font = Font(name="Segoe UI", size=10)
link_font = Font(name="Segoe UI", size=10, color="0563C1", underline="single")
thin_border = Border(
    left=Side(style='thin', color='D9D9D9'), right=Side(style='thin', color='D9D9D9'),
    top=Side(style='thin', color='D9D9D9'), bottom=Side(style='thin', color='D9D9D9')
)
zebra_fill = PatternFill(start_color="F2F5F9", end_color="F2F5F9", fill_type="solid")
white_fill = PatternFill(start_color="FFFFFF", end_color="FFFFFF", fill_type="solid")
score_95_fill = PatternFill(start_color="C6EFCE", end_color="C6EFCE", fill_type="solid")
score_95_font = Font(name="Segoe UI", size=10, bold=True, color="006100")
score_90_fill = PatternFill(start_color="E2EFDA", end_color="E2EFDA", fill_type="solid")
score_90_font = Font(name="Segoe UI", size=10, bold=True, color="375623")

ws.append(headers)
for col_idx in range(1, len(headers) + 1):
    cell = ws.cell(row=1, column=col_idx)
    cell.fill = header_fill
    cell.font = header_font
    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    cell.border = thin_border
ws.row_dimensions[1].height = 28

for row_idx, job in enumerate(top_20, start=2):
    row_data = [
        today_str,
        job["job_title"],
        job["company"],
        job["location"],
        job["work_mode"],
        f"{job['match_score']}%",
        job["experience_required"],
        job["salary"],
        job["required_skills"],
        job["missing_skills"],
        job["recruiter_name"],
        job["recruiter_email"],
        job["recruiter_linkedin"],
        job["company_career_page"],
        job["application_link"],
        job["source_portal"],
        job["remarks"]
    ]
    ws.append(row_data)
    ws.row_dimensions[row_idx].height = 24
    current_fill = zebra_fill if (row_idx % 2 == 0) else white_fill

    for c_idx in range(1, len(row_data) + 1):
        cell = ws.cell(row=row_idx, column=c_idx)
        cell.border = thin_border
        cell.font = data_font
        cell.fill = current_fill
        cell.alignment = Alignment(vertical="center")

        if c_idx in [1, 4, 5, 7]:
            cell.alignment = Alignment(horizontal="center", vertical="center")
        elif c_idx == 6:
            cell.alignment = Alignment(horizontal="center", vertical="center")
            val = float(job["match_score"])
            if val >= 95.0:
                cell.fill = score_95_fill
                cell.font = score_95_font
            else:
                cell.fill = score_90_fill
                cell.font = score_90_font
        elif c_idx in [13, 14, 15]:
            v = str(cell.value)
            if v.startswith("http"):
                cell.font = link_font
                cell.hyperlink = v

widths = {
    "A": 14, "B": 32, "C": 22, "D": 18, "E": 20, "F": 13, "G": 18,
    "H": 22, "I": 42, "J": 26, "K": 26, "L": 22, "M": 32, "N": 32,
    "O": 38, "P": 25, "Q": 45
}
for col_l, w in widths.items():
    ws.column_dimensions[col_l].width = w

ws.freeze_panes = "A2"

file_name = f"Ugesh_Kannan_Daily_Job_Tracker_{today_str}.xlsx"
path_ws = os.path.join(workspace_dir, file_name)
path_art = os.path.join(artifact_dir, file_name)
wb.save(path_ws)
wb.save(path_art)

print(f"Generated Excel at: {path_ws} and {path_art}")
