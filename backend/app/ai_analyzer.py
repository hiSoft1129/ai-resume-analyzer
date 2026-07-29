from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

def analyze_resume(text):
    response = client.chat.completions.create(
        model='gpt-5.5-mini',
        messages=[{'role':'user','content':f'Analyze this resume:\n{text}'}]
    )
    return response.choices[0].message.content
