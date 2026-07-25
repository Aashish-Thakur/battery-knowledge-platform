# Battery Knowledge Platform -- Dataset Generation Pipeline

## Overview

This project builds a reusable document-processing pipeline for battery
research papers. It extracts structured information from scientific PDFs
and generates high-quality instruction-tuning datasets suitable for
supervised fine-tuning (SFT) of large language models.

The pipeline is designed as shared infrastructure that will also support
a future battery-domain Retrieval-Augmented Generation (RAG) system,
allowing both projects to reuse the same document ingestion,
preprocessing, and chunking workflow.

\---

## Features

* PDF ingestion using PyMuPDF
* Text cleaning and normalization
* Metadata extraction
* Document structure detection
* Semantic chunking
* Task planning for dataset generation
* Prompt generation for LLMs
* LLM-based instruction generation
* Response parsing and validation
* JSON and JSONL dataset export
* Single-paper processing
* Batch processing of directories
* Logging and progress reporting
* Retry on parsing failures
* Automatic skipping of failed generation tasks

\---

## Design Principles

```

* Modular pipeline architecture
* Shared ingestion pipeline for multiple AI applications
* Strong typing with Pydantic
* Separation of orchestration from processing components
* Fault tolerance through retries and task-level failure isolation

```

## Project Architecture

``` text
PDF
 │
 ▼
Reader
 │
 ▼
Cleaner
 │
 ▼
Metadata Extraction
 │
 ▼
Structure Detection
 │
 ▼
Semantic Chunking
 │
 ▼
Task Planner
 │
 ▼
Prompt Builder
 │
 ▼
LLM
 │
 ▼
Response Parser
 │
 ▼
Validator
 │
 ▼
JSON / JSONL Dataset
```

\---

## Repository Structure

``` text
project/
├── src/
│   └── battery\_ai/
├── scripts/
├── config/
├── data/
│   ├── raw/
│   └── processed/
├── tests/
├── README.md
└── requirements.txt
```

\---

## Installation

### Clone the repository

``` bash
git clone <repository-url>
cd <repository-name>
```

### Create a virtual environment

``` bash
python -m venv .venv
```

### Activate the environment

Windows:

``` powershell
.venv\\Scripts\\Activate.ps1
```

Linux/macOS:

``` bash
source .venv/bin/activate
```

### Install dependencies

``` bash
pip install -r requirements.txt
```

### Install Ollama

Install Ollama and download the model configured in the project before
running dataset generation.

\---

## Running the Pipeline

### Generate a dataset from a single paper

``` bash
python scripts/generate\_dataset.py data/raw/paper.pdf
```

### Process an entire directory

``` bash
python scripts/generate\_dataset\_directory.py data/raw/
```

\---

## Output

Typical generated outputs include:

``` text
data/
└── processed/
    ├── papers/
    │   └── paper.json
    └── datasets/
        └── paper.jsonl
```

The JSON file stores the structured representation of the paper, while
the JSONL file contains instruction-tuning examples.

\---

## Example Workflow

1. Place one or more research papers into `data/raw/`.
2. Run the single-paper or batch generation script.
3. Inspect the generated structured paper representation.
4. Use the generated JSONL dataset for supervised fine-tuning or
downstream AI workflows.

\---

## Future Work

Planned improvements include:

* Multi-chunk question generation
* Greater question-type diversity
* Advanced parser repair
* Dataset quality scoring
* Duplicate detection and removal
* Evidence attribution
* Integration with the battery-domain RAG system

\---



