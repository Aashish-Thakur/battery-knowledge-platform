from battery_ai.schema.metadata import DocumentMetadata
from battery_ai.schema.paper import Paper


def create_paper(
    chunks: list[Chunk],
) -> Paper:
    return Paper(
        paper_id="paper_001",
        metadata=DocumentMetadata(),
        chunks=chunks,
    )

