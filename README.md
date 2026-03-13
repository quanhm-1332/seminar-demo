# Seminar Demo: Simple Temporal Ingestion Workflow

This project is a small demo that shows how to use **Temporal** to run a file ingestion workflow.

It reads a local file (`.pdf` or `.docx`), then executes 3 activities through Temporal:

1. Parse file content
2. Split content into chunks
3. Mine simple knowledge from chunks

The workflow and activities run in a single worker process for easy local testing.

## Project Structure (high level)

- `main.py`: CLI entrypoint to run ingestion
- `workflows/`: Temporal workflow definitions
- `activities/`: Temporal activities (parser/chunker/miner)
- `modules/`: simple demo implementations (`dumb` chunker/miner, PDF/DOCX parser)
- `temporal_config.toml`: Temporal client connection config

## Prerequisites

- Python `>= 3.13`
- `uv` installed
- A running Temporal server (local or remote)

## Setup

Install dependencies:

```bash
uv sync
```

## Configure Temporal target host

Open `temporal_config.toml` and update the Temporal destination address.

```toml
[profile.default]
address = "localhost:7233"
namespace = "default"
```

- Replace `address` with your destination Temporal host, for example:
  - `address = "10.0.0.15:7233"`
  - `address = "temporal.my-company.internal:7233"`

## Run the demo

Run ingestion with a local file path:

```bash
uv run main.py t --path /absolute/path/to/file.pdf
```

or:

```bash
uv run main.py --path /absolute/path/to/file.docx
```

On success, the workflow result is printed to the terminal.
