import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(dotenv_path=Path(__file__).parent / ".env")

from tools import (
    init_client, search_jobs, extract_job_details,
    analyze_skills, estimate_salary,
    match_resume_to_jobs, generate_cover_letter
)

api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise ValueError("GOOGLE_API_KEY not found in .env")

init_client(api_key)


def run_job_search(query, resume_text=None):
    results = {}

    search_results = search_jobs(query)
    results["raw"] = search_results

    job_details = extract_job_details(search_results, query)
    results["jobs"] = job_details

    skills = analyze_skills(job_details, query)
    results["skills"] = skills

    salary = estimate_salary(query)
    results["salary"] = salary

    if resume_text:
        match = match_resume_to_jobs(resume_text, job_details, query)
        results["resume_match"] = match

    return results


def run_cover_letter(resume_text, job_details, query):
    return generate_cover_letter(resume_text, job_details, query)