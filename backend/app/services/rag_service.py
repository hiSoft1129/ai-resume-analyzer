from app.services.vector_store import search_similar


def retrieve_context(
    db,
    job_embedding
):

    chunks = search_similar(
        db,
        job_embedding
    )


    context = "\n\n".join(
        c.content
        for c in chunks
    )


    return context