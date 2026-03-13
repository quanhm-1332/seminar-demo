import asyncio
import logging
from concurrent.futures import ThreadPoolExecutor
from contextlib import AsyncExitStack
from pathlib import Path
from uuid import uuid4

import rich
import typer
from temporalio.client import Client
from temporalio.envconfig import ClientConfig
from temporalio.worker import Worker

from activities import (
    ChunkerActivity,
    KnowledgeMinerActivity,
    ParserActivity,
)
from common.file import FileHandler, FileSystemHandler
from modules.chunker.dumb import DumbChunker
from modules.knowledge_miner.dumb import DumbKnowledgeMiner
from modules.parser.docx import DocxParser
from modules.parser.pdf import PDFParser
from workflows import IngestionWorkflow


async def run(path: Path):
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(threadName)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    async with AsyncExitStack() as stack:
        executor = stack.enter_context(
            ThreadPoolExecutor(max_workers=10, thread_name_prefix="ingestion-worker")
        )
        asyncio.get_running_loop().set_default_executor(executor)

        file_handler = FileHandler()
        file_handler.register_handler(FileSystemHandler())

        docx_parser = DocxParser(file_handler=file_handler)
        pdf_parser = PDFParser(file_handler=file_handler)
        parser = ParserActivity(
            parsers={
                "docx": docx_parser,
                "pdf": pdf_parser,
            }
        )
        chunker = ChunkerActivity(chunker=DumbChunker())
        miner = KnowledgeMinerActivity(miner=DumbKnowledgeMiner())

        client_config = ClientConfig.load_client_connect_config(
            config_file="temporal_config.toml"
        )
        client = await Client.connect(**client_config)
        _ = await stack.enter_async_context(
            Worker(
                client,
                task_queue="ingestion-task-queue",
                workflows=[IngestionWorkflow],
                activities=[parser.parse, chunker.chunk, miner.mine],
                workflow_task_executor=executor,
                activity_executor=executor,
            )
        )

        result = await client.execute_workflow(
            IngestionWorkflow.run,
            {
                "filename": path.name,
                "uri": f"file://{path.resolve()}",
            },
            id=f"test-run-{str(uuid4())}",
            task_queue="ingestion-task-queue",
        )
        rich.print(result)


def main():
    app = typer.Typer()

    def _run(
        path: Path = typer.Option(
            ..., "-p", "--path", help="Path to the file to ingest"
        ),
    ):
        asyncio.run(run(path))

    app.command("ingest")(_run)
    app()


if __name__ == "__main__":
    main()
