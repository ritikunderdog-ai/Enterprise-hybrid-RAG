import pytest
from app.ingestion.chunker import RecursiveChunker


def test_invalid_overlap_raises_error():
    with pytest.raises(ValueError):
        RecursiveChunker(chunk_size=100, chunk_overlap=100)


def test_chunking_splits_and_preserves_metadata():
    chunker = RecursiveChunker(chunk_size=120, chunk_overlap=20)
    sample_pages = [
        {
            "source_file": "HR Policy.pdf",
            "page_number": 3,
            "text": (
                "Employees are entitled to 24 days of paid annual leave per calendar year.\n\n"
                "Leave requests must be submitted at least 7 days in advance through the HR portal.\n\n"
                "Unused leave up to 10 days can be carried forward to the next year."
            ),
        }
    ]

    chunks = chunker.chunk_pages(sample_pages)

    assert len(chunks) >= 2
    assert chunks[0].chunk_id == "hr_policy_p3_c0"
    assert chunks[1].chunk_id == "hr_policy_p3_c1"
    assert chunks[0].source_file == "HR Policy.pdf"
    assert chunks[0].page_number == 3
    # Verify overlap exists from first chunk's tail inside second chunk
    assert chunks[0].text[-15:] in chunks[1].text


def test_skips_short_noise_chunks():
    chunker = RecursiveChunker(chunk_size=200, chunk_overlap=20)
    sample_pages = [
        {
            "source_file": "notes.pdf",
            "page_number": 1,
            "text": "Hi",
        }
    ]
    chunks = chunker.chunk_pages(sample_pages)
    assert chunks == []