from dataclasses import dataclass

from docx import Document

from common.file import FileHandler
from datatypes.record import (
    IngestionContext,
    ParsedContext,
)
from datatypes.trait import Parsable


@dataclass(slots=True)
class DocxParser(
    Parsable,
):
    file_handler: FileHandler

    def parse(self, ctx: IngestionContext) -> ParsedContext:
        with self.file_handler.handle(ctx["source"]["uri"]) as file_obj:
            document = Document(file_obj)
            return {
                "content": "\n".join([para.text for para in document.paragraphs]),
                "parsed_units": [
                    {
                        "text": para.text,
                        "kind": "paragraph",
                    }
                    for para in document.paragraphs
                ],
            }
