class ToolError(Exception):
    def __init__(self, code: str, message: str | None = None) -> None:
        super().__init__(message)
        self.code = code


class FileAlreadyExistError(ToolError):
    def __init__(self, message: str | None = None) -> None:
        super().__init__("file_already_exist", message)


class DirectoryNotExistError(ToolError):
    def __init__(self, message: str | None = None) -> None:
        super().__init__("directory_not_exist", message)


class NotDirectoryError(ToolError):
    def __init__(self, message: str | None = None) -> None:
        super().__init__("not_directory", message)
