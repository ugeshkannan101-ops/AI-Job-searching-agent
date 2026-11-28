"""
Daily Job Search, Scoring & Excel Generator for Ugesh Kannan
"""
import os
import sys
import datetime
import re
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

# Add parent directory to path to load config
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

from config import PROFILE, SCORING_WEIGHTS

def generate_daily_tracker(jobs_list, output_dir=None):
    if output_dir is None:
        output_dir = parent_dir
    os.makedirs(output_dir, exist_ok=True)

    today_str = datetime.date.today().strftime("%Y-%m-%d")
    file_name = f"Ugesh_Kannan_Daily_Job_Tracker_{today_str}.xlsx"
    output_path = os.path.join(output_dir, file_name)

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
        left=Side(style='thin', color='D9D9D9'),
        right=Side(style='thin', color='D9D9D9'),
        top=Side(style='thin', color='D9D9D9'),
        bottom=Side(style='thin', color='D9D9D9')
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

    for row_idx, job in enumerate(jobs_list[:20], start=2):
        row_data = [
            today_str,
            job.get("job_title", ""),
            job.get("company", ""),
            job.get("location", ""),
            job.get("work_mode", ""),
            f"{job.get('match_score', 0)}%",
            job.get("experience_required", ""),
            job.get("salary", "Competitive"),
            job.get("required_skills", ""),
            job.get("missing_skills", ""),
            job.get("recruiter_name", "Not Publicly Available"),
            job.get("recruiter_email", "Not Publicly Available"),
            job.get("recruiter_linkedin", "Not Publicly Available"),
            job.get("company_career_page", ""),
            job.get("application_link", ""),
            job.get("source_portal", ""),
            job.get("remarks", "")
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
                score_val = float(job.get("match_score", 0))
                if score_val >= 95.0:
                    cell.fill = score_95_fill
                    cell.font = score_95_font
                else:
                    cell.fill = score_90_fill
                    cell.font = score_90_font
            elif c_idx in [13, 14, 15]:
                val = str(cell.value)
                if val.startswith("http"):
                    cell.font = link_font
                    cell.hyperlink = val

    column_widths = {
        "A": 14, "B": 32, "C": 20, "D": 16, "E": 20, "F": 13, "G": 18,
        "H": 22, "I": 42, "J": 26, "K": 26, "L": 22, "M": 32, "N": 32,
        "O": 38, "P": 25, "Q": 45
    }
    for col_letter, width in column_widths.items():
        ws.column_dimensions[col_letter].width = width

    ws.freeze_panes = "A2"
    wb.save(output_path)
    print(f"Generated Excel tracker at: {output_path}")
    return output_path

if __name__ == "__main__":
    print("Daily crawler initialized for candidate:", PROFILE["name"])
