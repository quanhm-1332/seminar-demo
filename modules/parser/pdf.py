from dataclasses import dataclass
from io import BytesIO

import pdfplumber

from common.file import FileHandler
from datatypes.record import (
    IngestionContext,
    ParsedContext,
)
from datatypes.trait import Parsable


@dataclass(slots=True)
class PDFParser(
    Parsable,
):
    file_handler: FileHandler

    def parse(self, ctx: IngestionContext) -> ParsedContext:
        with self.file_handler.handle(ctx["source"]["uri"]) as file_obj:
            _buffer = BytesIO(file_obj.read())
            document = pdfplumber.open(_buffer)
            pages = document.pages[:10]  # Limit to first 10 pages for performance
            return {
                "content": "\n".join([para.extract_text() for para in pages]),
                "parsed_units": [
                    {
                        "text": para.extract_text(),
                        "kind": "paragraph",
                    }
                    for para in pages
                ],
            }
