from collections.abc import Mapping
from enum import IntEnum
from typing import Any, Literal, NotRequired, ReadOnly, Required, TypedDict


class Status(IntEnum):
    PENDING = 0
    IN_PROGRESS = 1
    COMPLETED = 2
    FAILED = 3


class SourceDocument(TypedDict):
    filename: str
    uri: str


class ParsedUnit(TypedDict):
    text: str
    kind: str


class ParsedContext(TypedDict):
    content: str
    parsed_units: list[ParsedUnit]


class Chunk(TypedDict):
    text: str


class ChunkedContext(TypedDict):
    chunks: list[Chunk]


class BuilderContext(TypedDict):
    build_id: str
    platform: str
    nodes: int
    edges: int


class Entity(TypedDict):
    _id: str
    name: str
    entity_type: str
    description: NotRequired[str]


class Relation(TypedDict):
    _id: str
    source: str
    target: str
    relation_type: str
    description: NotRequired[str]


class KeywordKnowledge(TypedDict):
    keywords: list[str]
    _kind: Literal["keyword"]


class KnowledgeGraph(TypedDict):
    entities: list[Entity]
    relations: list[Relation]
    _kind: Literal["knowledge_graph"]


Knowledge = KnowledgeGraph | KeywordKnowledge


class KnowledgeMiningContext(TypedDict):
    knowledge: Knowledge


class IngestionContext(TypedDict):
    id: str
    source: Required[ReadOnly[SourceDocument]]
    parsed: NotRequired[ParsedContext]
    chunked: NotRequired[ChunkedContext]
    knowledge: NotRequired[KnowledgeMiningContext]
    write_build: NotRequired[BuilderContext]
    read_builds: NotRequired[list[BuilderContext]]


class ActivityExecutionContext[InputT, StateT](TypedDict):
    inputs: Required[ReadOnly[InputT]]
    state: NotRequired[StateT]


class KnowledgeGraphNode(TypedDict):
    _id: str
    labels: list[str]
    properties: NotRequired[Mapping[str, Any]]


class KnowledgeGraphEdge(TypedDict):
    _id: str
    labels: list[str]
    source_id: str
    target_id: str
    properties: NotRequired[Mapping[str, Any]]
