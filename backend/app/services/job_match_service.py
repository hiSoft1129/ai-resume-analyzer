from openai import OpenAI
import json
import os


client = OpenAI(
    api_key=os.getenv(
        "OPENAI_API_KEY"
    )
)


def analyze_job_match(
    resume_context,
    job_description
):

    prompt = f"""
You are an expert ATS recruiter.

Analyze this resume against this job description.

Resume:

{resume_context}


Job Description:

{job_description}


Return ONLY JSON:

{{
    "match_score": 0-100,

    "matched_skills": [],

    "missing_skills": [],

    "experience_match": "",

    "strengths": [],

    "weaknesses": [],

    "recommendations": []
}}

"""


    response = client.chat.completions.create(

        model="gpt-5.5-mini",

        messages=[
            {
                "role":"user",
                "content":prompt
            }
        ],

        response_format={
            "type":"json_object"
        }
    )


    return json.loads(
        response.choices[0]
        .message
        .content
    )