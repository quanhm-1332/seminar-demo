from collections.abc import Sequence
from contextlib import contextmanager
from dataclasses import dataclass, field
from typing import BinaryIO, Protocol


class FileHandle(Protocol):
    supported_schemes: Sequence[str]

    def handle(self, path: str) -> BinaryIO: ...
    def cleanup(self, file_obj: BinaryIO) -> None: ...
    def close(self) -> None: ...


class FileSystemHandler(FileHandle):
    supported_schemes = ("file",)

    def handle(self, path: str) -> BinaryIO:
        file_obj = open(path, "rb")
        return file_obj

    def cleanup(self, file_obj: BinaryIO) -> None:
        file_obj.close()

    def close(self) -> None:
        pass


@dataclass(slots=True, kw_only=True)
class FileHandler:
    handlers: dict[str, FileHandle] = field(default_factory=dict, init=False)

    def register_handler(self, handler: FileHandle) -> Sequence[str]:
        for scheme in handler.supported_schemes:
            self.handlers[scheme] = handler
        return handler.supported_schemes

    @contextmanager
    def handle(self, uri: str):
        scheme, path = uri.split("://", 1)
        handler = self.handlers.get(scheme)
        if not handler:
            raise ValueError(f"No handler registered for URI scheme: {scheme}")
        file_obj = handler.handle(path)
        try:
            yield file_obj
        finally:
            handler.cleanup(file_obj)

    def close(self) -> None:
        for handler in self.handlers.values():
            handler.close()
