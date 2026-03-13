from datatypes.record import (
    IngestionContext,
    KnowledgeMiningContext,
)
from datatypes.trait import KnowledgeMinable
from exception import MissingContextError


class DumbKnowledgeMiner(KnowledgeMinable):
    def mine(self, ctx: IngestionContext) -> KnowledgeMiningContext:
        if "chunked" not in ctx:
            raise MissingContextError(
                "Chunked content not found in context. Please ensure that the chunker has been executed before mining."
            )
        chunked = ctx["chunked"]

        chunks = chunked["chunks"]

        kws = [c["text"] for c in chunks if len(c["text"].split()) > 5]
        # This is a dumb miner that just counts the number of chunks and returns it as knowledge.
        return {
            "knowledge": {
                "keywords": kws,
                "_kind": "keyword",
            }
        }
