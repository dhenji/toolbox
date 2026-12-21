import re
import sys
from argparse import ArgumentParser, Namespace
from os.path import exists
from pathlib import Path

from toolbox.shared.exceptions import (
    DirectoryNotExistError,
    FileAlreadyExistError,
    NotDirectoryError,
    ToolError,
)

FILE_PATTERN: re.Pattern[str] = re.compile(r"^(\d{3,})-")


def find_files(folder: Path) -> list[Path]:
    return [f for f in folder.iterdir() if f.is_file()]


def highest_file_number(files: list[Path]) -> int:
    return max(
        (
            int(match.group(1))
            for file in files
            if (match := FILE_PATTERN.match(file.name))
        ),
        default=0,
    )


def select_unnumbered_files(files: list[Path]) -> list[Path] | None:
    new_files = sorted(
        (f for f in files if not FILE_PATTERN.match(f.name)),
        key=lambda f: f.name.casefold(),
    )

    return new_files or None


def generate_new_filenames(
    new_files: list[Path], *, folder: Path, highest_file_number: int
) -> list[tuple[Path, Path]]:
    """
    Generate sequentially numbered filenames for new files.

    Args: new_files: Files to rename. highest_file_number: Highest existing file number. folder: Destination folder for the renamed files.

    Returns: A list of (original_path, new_path) tuples representing the proposed filename changes.
    """

    changes: list[tuple[Path, Path]] = []

    for number, file in enumerate(new_files, start=highest_file_number + 1):
        new_name = f"{number:03d}-{file.name}"
        changes.append((file, folder / new_name))

    return changes


def preview_changes(changes: list[tuple[Path, Path]]) -> None:
    print("Proposed changes:")

    for old, new in changes:
        print(f"{old.name} -> {new.name}")


def check_file_conflicts(files: list[Path]) -> None:
    conflicts = [file for file in files if file.exists()]

    if conflicts:
        raise FileAlreadyExistError("Destination filename already exists.")


def rename_files(changes: list[tuple[Path, Path]]) -> None:
    for old, new in changes:
        old.rename(new)
        print("Rename:", new.name)


def parse_args() -> Namespace:
    parser = ArgumentParser(
        prog="filesort",
        description="Sequentially number files in a directory.",
        epilog="Example: filesort <directory>",
    )

    parser.add_argument(
        "directory", type=Path, help="Directory containing files to sort."
    )

    parser.add_argument(
        "-a",
        "--apply",
        action="store_true",
        help="Apply the proposed filename changes.",
    )

    return parser.parse_args()


def main() -> None:
    args: Namespace = parse_args()

    folder: Path = args.directory.expanduser().resolve()

    if not folder.exists():
        raise DirectoryNotExistError(f"Directory does not exist: {folder}")

    if not folder.is_dir():
        raise NotDirectoryError(f"Not a directory: {folder}")

    files: list[Path] = find_files(folder)
    highest: int = highest_file_number(files)
    new_files: list[Path] | None = select_unnumbered_files(files)

    if new_files is None:
        print("Nothing to sort.")
        return

    changes: list[tuple[Path, Path]] = generate_new_filenames(
        new_files, folder=folder, highest_file_number=highest
    )

    preview_changes(changes)

    if not args.apply:
        print("\nPreview only. No files were changed.")
        return

    check_file_conflicts([new for _, new in changes])
    rename_files(changes)

    print("\nFileSort completed!")


if __name__ == "__main__":
    try:
        main()
    except ToolError as err:
        print(f"Error [{err.code}]: {err}")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\nOperation cancelled.")
        sys.exit(130)
    except Exception as err:
        print(f"Unexpected error: {err}")
        sys.exit(1)
