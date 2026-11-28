"""
Ugesh Kannan - Job Search Agent Configuration
"""

PROFILE = {
    "name": "Ugesh Kannan",
    "location": "Tamil Nadu, India",
    "preferred_locations": [
        "Chennai",
        "Coimbatore",
        "Bangalore",
        "Bengaluru",
        "Hyderabad",
        "Pune",
        "Remote"
    ],
    "education": "Bachelor of Computer Applications (BCA)",
    "current_experience": {
        "title": "Team Leader",
        "domain": "Telecom Backend Operations",
        "years": "0-3 Years"
    },
    "technical_skills": [
        "SQL", "MySQL", "Power BI", "DAX", "Excel", "Advanced Excel", "Python",
        "Data Analytics", "Data Visualization", "Dashboard Development",
        "Data Cleaning", "Data Transformation", "Business Analysis",
        "Reporting", "KPI Monitoring", "Process Improvement"
    ],
    "domain_experience": [
        "Telecom Operations", "Backend Operations", "MIS Reporting",
        "Team Management", "Customer Operations", "Operational Analytics"
    ],
    "target_primary_roles": [
        "Data Analyst", "Business Analyst", "MIS Analyst", "Reporting Analyst",
        "Operations Analyst", "BI Analyst", "Power BI Developer"
    ],
    "target_secondary_roles": [
        "Junior Data Analyst", "Associate Data Analyst", "Management Information Analyst",
        "Analytics Associate", "Data Reporting Executive"
    ],
    "experience_bracket": "0-3 Years (Entry / Associate / Junior Level)"
}

SCORING_WEIGHTS = {
    "skills_match": 40.0,
    "experience_match": 25.0,
    "role_relevance": 15.0,
    "location_preference": 5.0,
    "education_match": 5.0,
    "domain_relevance": 10.0,
    "min_threshold": 80.0,
    "high_priority_threshold": 90.0
}
