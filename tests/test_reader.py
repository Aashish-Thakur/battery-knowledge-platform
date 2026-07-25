from pathlib import Path

from battery_ai.ingestion.readers.pymupdf_reader import PyMuPDFReader


reader = PyMuPDFReader()

pdf_path = Path("data/raw/sample_paper_1.pdf")


paper = reader.read(pdf_path)

print(f"Paper ID: {paper.paper_id}")
print(f"Number of sections: {len(paper.sections)}")
print(f"Number of chunks: {len(paper.chunks)}")


print("\nFirst section:\n")

print(paper.sections[0].heading)
print(paper.sections[0].text[:500])


output_path = Path("data/processed/sample_paper_1.json")

assert len(paper.sections) > 0
assert paper.metadata.pdf_filename == pdf_path.name
assert paper.paper_id == pdf_path.stem
assert len(paper.chunks) == 0

output_path.write_text(
    paper.model_dump_json(indent=2),
    encoding="utf-8",
)