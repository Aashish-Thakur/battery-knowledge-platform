
from pathlib import Path



SIMPLE_PDF = "synthetic/simple.pdf"
STRUCTURED_PDF = "synthetic/structured.pdf"


def test_pipeline_processes_simple_pdf(pipeline, test_data_dir):
    paper = pipeline.process(test_data_dir / SIMPLE_PDF)

    assert paper is not None
    assert paper.metadata is not None
    assert len(paper.sections) > 0
    assert len(paper.chunks) > 0

def test_pipeline_extracts_title(pipeline, test_data_dir):
    paper = pipeline.process(test_data_dir / SIMPLE_PDF)

    assert paper.metadata.title == "Predicting the cost"

def test_pipeline_detects_sections(pipeline, test_data_dir):
    paper = pipeline.process(test_data_dir / STRUCTURED_PDF)

    headings = [section.heading for section in paper.sections]

    assert "Abstract" in headings
    assert "Introduction" in headings
    assert "Methods" in headings
    assert "Results" in headings
    assert "Conclusion" in headings

    assert len(paper.chunks) > 0

def test_pipeline_chunk_metadata(pipeline, test_data_dir):
    paper = pipeline.process(test_data_dir / STRUCTURED_PDF)

    for chunk in paper.chunks:
        print(chunk.page_start, chunk.page_end)
        assert chunk.section_heading is not None
        assert chunk.section_type is not None
        assert chunk.page_start >= 1
        assert chunk.page_end >= chunk.page_start