from pathlib import Path

from battery_ai.app import BatteryAIApplication

from battery_ai.io.instruction_dataset_writer import (
    InstructionDatasetWriter,
)
from battery_ai.io.paper_writer import (
    PaperWriter,
)

import argparse

import logging

from time import perf_counter


def process_pdf(
    app: BatteryAIApplication,
    pdf_path: Path,
) -> bool:

    start = perf_counter()

    logging.basicConfig(
        level=logging.INFO,
        format="%(levelname)s: %(message)s"
    )
    logging.getLogger("httpx").setLevel(logging.WARNING)

    logger = logging.getLogger(__name__)

    status = "Finished"

    try:

        pdf_path = Path(pdf_path)

        stem = pdf_path.stem
        paper_output = Path("data/processed/papers") / f"{stem}.json"
        dataset_output = Path("data/processed/datasets") / f"{stem}.jsonl"




        
        logger.info(f"Processing {pdf_path.name}...")
        
        paper = app.process_pdf(pdf_path)

        examples = app.generate_dataset(paper)

        PaperWriter.write(
            paper,
            paper_output,
        )

        InstructionDatasetWriter.write(
            examples,
            dataset_output,
        )
            

        #logger.info(examples[0].model_dump_json(indent=2))

        logger.info(f"Saved processed paper to {paper_output}")

        logger.info(f"Saved instruction dataset to {dataset_output}")

        return True

    except Exception:
        logger.exception(
            "Failed to process %s",
            pdf_path.name,
        )
        status = "Failed"
        return False

    finally:
        elapsed = perf_counter() - start
        logger.info(
            "Elapsed time for %s: %s. Status: %s",
            pdf_path.name,
            format_duration(elapsed),
            status,
        )

    return True

def format_duration(seconds: float) -> str:
    if seconds < 60:
        return (
            f"{seconds} s"
        )

    elif round(seconds) < 3600:
        m = int(seconds//60)
        s = round(seconds%60)
        return (
            f"{m}m {s}s"
        )

    else:
        h = int(seconds//3600)
        m = int((seconds%3600)//60)
        s = round((seconds%3600)%60)
        return (
            f"{h}h {m}m {s}s" 
        )


def main() -> None:
    
    parser = argparse.ArgumentParser(
        description="Generate an instruction dataset from a research paper."
    )

    parser.add_argument(
        "pdf_path",
        type=Path,
        help="Path to the input PDF.",
    )

    args = parser.parse_args()

    app = BatteryAIApplication()

    success = process_pdf(
        app,
        args.pdf_path,
    )

    if not success:
        raise SystemExit(1)


if __name__ == "__main__":
    main()