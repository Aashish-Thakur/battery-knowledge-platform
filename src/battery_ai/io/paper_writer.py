from __future__ import annotations

from pathlib import Path

from battery_ai.schema.paper import Paper


class PaperWriter:
    """
    Write a processed Paper object to a JSON file.
    """

    @staticmethod
    def write(
        paper: Paper,
        output_path: str | Path,
    ) -> None:
        output_path = Path(output_path)

        output_path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        output_path.write_text(
            paper.model_dump_json(indent=2),
            encoding="utf-8",
        )