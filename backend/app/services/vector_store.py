from app.db.models import ResumeChunk


def save_chunk(
    db,
    resume_id,
    text,
    embedding
):

    chunk = ResumeChunk(
        resume_id=resume_id,
        content=text,
        embedding=embedding
    )


    db.add(chunk)
    db.commit()


    return chunk
def search_similar(
    db,
    query_embedding,
    limit=5
):

    results = (
        db.query(ResumeChunk)
        .order_by(
            ResumeChunk.embedding.cosine_distance(
                query_embedding
            )
        )
        .limit(limit)
        .all()
    )


    return results