from pathlib import Path

from battery_ai.ingestion.readers.pymupdf_reader import PyMuPDFReader
from battery_ai.ingestion.structure import StructureDetector
from battery_ai.ingestion.cleaner import DocumentCleaner
from battery_ai.ingestion.metadata import MetadataExtractor


reader = PyMuPDFReader()
detector = StructureDetector()
cleaner = DocumentCleaner()
extractor = MetadataExtractor()

input_dir = Path("data/raw")

output_dir = Path("data/processed")
output_dir.mkdir(parents=True, exist_ok=True)



# Loop through each item and process only if it is a file
for file in sorted(input_dir.glob("*.pdf")):
    if file.is_file():

        try:

            print("=================")
            print(f"Processing file: {file.name}")
            print("=================")

            paper = reader.read(file) 

            paper = cleaner.clean(paper)

            paper = extractor.extract(paper)

            paper = detector.detect(paper)

            print("Metadata:")
            print(f"Title: {paper.metadata.title}")
            print(f"Authors: {paper.metadata.authors}")
            print(f"DOI: {paper.metadata.doi}")
            print(f"Publication Year: {paper.metadata.publication_year}")
            print(f"Journal: {paper.metadata.journal}")

            print(f"Detected {len(paper.sections)} sections")

            
            for section in paper.sections:
                print("-----------------")
                print(f"Section {section.order}")
                print(f"Heading: {section.heading}")
                print(f"Type: {section.type}")
                print(f"Lines: {len(section.text.splitlines())}")
                preview_lines = section.text.splitlines()[:3]
                preview = "\n".join(preview_lines)
                print("preview:")
                print(preview)
                print()

            print("-----------------")

            output_path = output_dir / f"{file.stem}.json"

            output_path.write_text(
                paper.model_dump_json(indent=2),
                encoding="utf-8",
            )

            print(f"saved JSON to {output_path}")
            print(f"......Done processing file: {file.name}......")

        except Exception as e:
            print(f"Error processing file {file.name}")
            print(e)

print("All files processed.")




      
