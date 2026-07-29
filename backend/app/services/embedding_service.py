from openai import OpenAI

client = OpenAI()

def create_embedding(text):
    result = client.embeddings.create(
        model='text-embedding-3-small',
        input=text
    )
    return result.data[0].embedding
