import logging
import threading
import time

from datatypes.record import ChunkedContext, IngestionContext
from datatypes.trait import Chunkable
from exception import MissingContextError

logger = logging.getLogger(__name__)


class DumbChunker(Chunkable):
    def chunk(self, ctx: IngestionContext) -> ChunkedContext:
        logger.info("Chunking in thread: %s", threading.current_thread().name)
        if "parsed" not in ctx:
            raise MissingContextError(
                "Parsed content not found in context. Please ensure that the parser has been executed before chunking."
            )
        parsed = ctx["parsed"]

        context = parsed["content"]

        chunks = [c for c in context.split("\n") if c.strip() != ""]

        time.sleep(0.5)

        # raise NotImplementedError(
        #     "This is a dumb chunker that splits text by newlines. Please implement a proper chunking strategy."
        # )

        return {
            "chunks": [
                {
                    "text": c,
                }
                for c in chunks
            ]
        }
