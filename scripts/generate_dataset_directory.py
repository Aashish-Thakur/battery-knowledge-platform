import argparse
import logging
from pathlib import Path

from battery_ai.app import BatteryAIApplication

from generate_dataset import process_pdf, format_duration
from time import perf_counter

def main() -> None:

    batch_start = perf_counter()

    parser = argparse.ArgumentParser(
        description="Generate instruction datasets from all PDFs in a directory.",
    )

    parser.add_argument(
        "input_directory",
        type=Path,
        help="Directory containing PDF files.",
    )

    args = parser.parse_args()

    input_directory = args.input_directory
    print(args.input_directory)
    print(input_directory.exists())
    print(input_directory.is_dir())

    logging.basicConfig(
        level=logging.INFO,
        format="%(levelname)s: %(message)s",
    )
    logging.getLogger("httpx").setLevel(logging.WARNING)

    logger = logging.getLogger(__name__)

    if not input_directory.is_dir():
        raise ValueError(
            f"(input_directory) is not a directory"
        )

    pdf_files = sorted(
        input_directory.glob("*.pdf")
    )

    if not pdf_files:
        logger.warning(
            "No PDF files found in %s",
            input_directory,
        )
        return

    logger.info(
        "Found %d PDFs",
        len(pdf_files)
    )

    app = BatteryAIApplication()

    success = 0
    failed = 0

    total = len(pdf_files)

    for index, pdf_path in enumerate(pdf_files, start=1):

        logger.info(
            "[%d/%d] Processing: %s",
            index,
            total,
            pdf_path.name,
        )

        if process_pdf(app, pdf_path):
            success += 1
        else:
            logger.info("Processing failed")
            failed += 1

    batch_elapsed = perf_counter() - batch_start
    av_per_paper = batch_elapsed/success
    throughput = success*3600/batch_elapsed

    
    logger.info("Batch processing complete")
    logger.info("Succeeded: %d", success)
    logger.info("Failed: %d", failed)
    logger.info("Total time: %s", format_duration(batch_elapsed))
    logger.info("Average time per paper: %s", format_duration(av_per_paper))
    logger.info("Throughput: %.2f papers/hour", Throughput)


if __name__ == "__main__":
    main()






