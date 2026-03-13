import asyncio
from dataclasses import dataclass
import inspect
from typing import cast

from temporalio import activity

from datatypes.record import (
    BuilderContext,
    IngestionContext,
)
from datatypes.record import (
    ChunkedContext as ChunkedContext,
)
from datatypes.record import (
    KnowledgeMiningContext as KnowledgeMiningContext,
)
from datatypes.record import (
    ParsedContext as ParsedContext,
)
from datatypes.trait import (
    AsyncChunkable,
    AsyncKnowledgeGraphBuilder,
    AsyncKnowledgeMinable,
    AsyncParsable,
    Chunkable,
    KnowledgeGraphBuilder,
    KnowledgeMinable,
    Parsable,
)


@dataclass(slots=True)
class ParserActivity:
    parsers: dict[str, Parsable | AsyncParsable]

    @activity.defn
    async def parse(self, ctx: IngestionContext) -> ParsedContext:
        file_format = self._get_format(ctx["source"]["filename"])
        parser = self.parsers.get(file_format)
        if not parser:
            raise ValueError(f"No parser found for file format: {file_format}")
        if inspect.iscoroutinefunction(parser.parse):
            return await parser.parse(ctx)
        else:
            parser = cast(Parsable, parser)
            _loop = asyncio.get_running_loop()
            return await _loop.run_in_executor(None, parser.parse, ctx)

    def _get_format(self, filename: str) -> str:
        return filename.split(".")[-1].lower()


@dataclass(slots=True)
class ChunkerActivity:
    chunker: Chunkable | AsyncChunkable

    @activity.defn
    async def chunk(self, ctx: IngestionContext) -> ChunkedContext:
        if inspect.iscoroutinefunction(self.chunker.chunk):
            return await self.chunker.chunk(ctx)
        else:
            self.chunker = cast(Chunkable, self.chunker)
            _loop = asyncio.get_running_loop()
            return await _loop.run_in_executor(None, self.chunker.chunk, ctx)


@dataclass(slots=True)
class KnowledgeMinerActivity:
    miner: KnowledgeMinable | AsyncKnowledgeMinable

    @activity.defn
    async def mine(self, ctx: IngestionContext) -> KnowledgeMiningContext:
        if inspect.iscoroutinefunction(self.miner.mine):
            return await self.miner.mine(ctx)
        else:
            self.miner = cast(KnowledgeMinable, self.miner)
            _loop = asyncio.get_running_loop()
            return await _loop.run_in_executor(None, self.miner.mine, ctx)


@dataclass(slots=True)
class KnowledgeGraphBuilderActivity:
    builder: KnowledgeGraphBuilder | AsyncKnowledgeGraphBuilder

    @activity.defn
    async def build(self, ctx: IngestionContext) -> BuilderContext:
        if inspect.iscoroutinefunction(self.builder.build):
            return await self.builder.build(ctx)
        else:
            self.builder = cast(KnowledgeGraphBuilder, self.builder)
            _loop = asyncio.get_running_loop()
            return await _loop.run_in_executor(None, self.builder.build, ctx)
