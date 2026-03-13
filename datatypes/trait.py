from collections.abc import Sequence
from typing import Protocol

from .record import (
    BuilderContext,
    ChunkedContext,
    IngestionContext,
    KnowledgeGraphEdge,
    KnowledgeGraphNode,
    KnowledgeMiningContext,
    ParsedContext,
    Status,
)


class Parsable(Protocol):
    def parse(self, ctx: IngestionContext) -> ParsedContext: ...


class Chunkable(Protocol):
    def chunk(self, ctx: IngestionContext) -> ChunkedContext: ...


class KnowledgeMinable(Protocol):
    def mine(self, ctx: IngestionContext) -> KnowledgeMiningContext: ...


class KnowledgeGraphBuilder(Protocol):
    def build(self, ctx: IngestionContext) -> BuilderContext: ...


class AsyncParsable(Protocol):
    async def parse(self, ctx: IngestionContext) -> ParsedContext: ...


class AsyncChunkable(Protocol):
    async def chunk(self, ctx: IngestionContext) -> ChunkedContext: ...


class AsyncKnowledgeMinable(Protocol):
    async def mine(self, ctx: IngestionContext) -> KnowledgeMiningContext: ...


class AsyncKnowledgeGraphBuilder(Protocol):
    async def build(self, ctx: IngestionContext) -> BuilderContext: ...


class AsyncKnowledgeGraphRepository(Protocol):
    async def upsert_nodes(self, ingestion_id: str, nodes: list[KnowledgeGraphNode]) -> Sequence[int]: ...

    async def upsert_edges(self, ingestion_id: str, edges: list[KnowledgeGraphEdge]) -> Sequence[int]: ...

    async def create_ingestion_record(self, ingestion_id: str, scheme: str, status: Status) -> int: ...

    async def update_ingestion_status(self, ingestion_id: str, status: Status) -> int: ...
