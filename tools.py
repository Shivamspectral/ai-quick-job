import os
import requests
import fitz
from google import genai
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(dotenv_path=Path(__file__).parent / ".env")

client = None


def init_client(api_key):
    global client
    client = genai.Client(api_key=api_key)


def search_jobs(query):
    url = "https://google.serper.dev/search"
    headers = {"X-API-KEY": os.getenv("SERPER_API_KEY"), "Content-Type": "application/json"}
    payload = {"q": query + " jobs", "num": 8}
    response = requests.post(url, headers=headers, json=payload)
    data = response.json()
    results = []
    for item in data.get("organic", []):
        results.append({
            "title": item.get("title", ""),
            "link": item.get("link", ""),
            "snippet": item.get("snippet", ""),
            "source": item.get("displayLink", "")
        })
    return results


def extract_job_details(search_results, user_query):
    results_text = "\n\n".join([
        f"Title: {r['title']}\nSource: {r['source']}\nDetails: {r['snippet']}\nLink: {r['link']}"
        for r in search_results
    ])
    prompt = f"""You are a job search assistant. Based on these search results, extract and structure job information for: {user_query}

{results_text}

Return exactly 5 jobs. For each job use this exact format:

**[Job Title] at [Company]**
📍 Location | 🎓 Experience Level
📋 Requirements: skill1, skill2, skill3
🔗 Apply: [link]

---

Keep it clean and scannable. No extra commentary."""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    return response.text


def analyze_skills(job_details, user_query):
    prompt = f"""Analyze skills for "{user_query}" based on these job listings:

{job_details}

Format your response exactly like this:

✅ MUST HAVE
- skill 1
- skill 2
- skill 3

⭐ GOOD TO HAVE
- skill 1
- skill 2
- skill 3

🛠️ TOOLS & TECH
- tool 1
- tool 2
- tool 3

📚 HOW TO PREPARE
1. Step one
2. Step two
3. Step three

No extra commentary, just the formatted list."""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    return response.text


def estimate_salary(user_query):
    prompt = f"""Give salary info for: {user_query} in India

Format exactly like this:

💼 FRESHER (0-1 yr): ₹X – ₹Y LPA
📈 MID LEVEL (2-4 yrs): ₹X – ₹Y LPA
🚀 SENIOR (5+ yrs): ₹X – ₹Y LPA

🏢 TOP PAYING COMPANIES
- Company 1 — ₹X LPA avg
- Company 2 — ₹X LPA avg
- Company 3 — ₹X LPA avg

📊 WHAT AFFECTS YOUR SALARY
- Factor 1
- Factor 2
- Factor 3

No extra commentary, just the formatted output."""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    return response.text


def extract_resume_text(file_bytes):
    doc = fitz.open(stream=file_bytes, filetype="pdf")
    return "\n".join(page.get_text() for page in doc)


def match_resume_to_jobs(resume_text, job_details, user_query):
    prompt = f"""You are a career advisor. Compare this resume against the job requirements.

RESUME:
{resume_text}

JOB REQUIREMENTS for "{user_query}":
{job_details}

Format your response exactly like this:

🎯 OVERALL MATCH SCORE: XX%

✅ STRONG MATCHES
- strength 1
- strength 2
- strength 3

❌ SKILL GAPS
- missing skill 1
- missing skill 2
- missing skill 3

📝 RESUME IMPROVEMENTS
1. Improvement 1
2. Improvement 2
3. Improvement 3

🏆 APPLY TO THESE FIRST
1. Job title / company — reason why
2. Job title / company — reason why

No extra commentary, just the formatted output."""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    return response.text


def generate_cover_letter(resume_text, job_details, user_query):
    prompt = f"""Write a professional, compelling cover letter.

CANDIDATE RESUME:
{resume_text}

TARGET ROLE: {user_query}

JOB REQUIREMENTS:
{job_details}

Write a cover letter that:
- Opens with a strong hook (not "I am applying for...")
- Highlights 2-3 most relevant experiences from the resume
- Shows knowledge of what the role needs
- Ends with a confident call to action
- Is 3-4 paragraphs, professional but not robotic
- Feels personalized, not generic

Format it as a proper letter ready to send."""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    return response.text