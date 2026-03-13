import datetime
from hashlib import sha256

from temporalio import workflow

from activities import (
    ChunkerActivity,
    KnowledgeMinerActivity,
    ParserActivity,
)
from datatypes.record import (
    IngestionContext,
    SourceDocument,
)


@workflow.defn
class IngestionWorkflow:
    @workflow.run
    async def run(self, source: SourceDocument) -> IngestionContext:
        # Example workflow logic
        ctx = IngestionContext(
            id=sha256(source["filename"].encode()).hexdigest(), source=source
        )
        parsed_ctx = await workflow.execute_activity_method(
            ParserActivity.parse,
            ctx,
            start_to_close_timeout=datetime.timedelta(minutes=2),
        )
        ctx["parsed"] = parsed_ctx
        chunked_ctx = await workflow.execute_activity_method(
            ChunkerActivity.chunk,
            ctx,
            start_to_close_timeout=datetime.timedelta(minutes=2),
        )
        ctx["chunked"] = chunked_ctx
        mined_ctx = await workflow.execute_activity_method(
            KnowledgeMinerActivity.mine,
            ctx,
            start_to_close_timeout=datetime.timedelta(minutes=2),
        )
        ctx["knowledge"] = mined_ctx
        return ctx
