#!/usr/bin/env python3
"""
File: src/utils/file_operations.py

File operation utilities with error handling (delete, move, archive)
"""

import os
import shutil
from pathlib import Path
from typing import NamedTuple

try:
    from send2trash import send2trash
    HAS_SEND2TRASH = True
except ImportError:
    HAS_SEND2TRASH = False


class OperationResult(NamedTuple):
    """Result of a file operation."""
    success: bool
    processed: int
    failed: int
    total: int
    error_message: str = ""
    failed_files: list[str] = []


class FileOperationError(Exception):
    """Exception raised during file operations."""
    pass


def safe_delete_file(filepath: str) -> tuple[bool, str]:
    """
    Delete a file safely (to Recycle Bin if possible).

    Args:
        filepath: Path to file to delete

    Returns:
        Tuple of (success, error_message)
    """
    try:
        path = Path(filepath)
        if not path.exists():
            return False, f"File not found: {filepath}"

        if not path.is_file():
            return False, f"Not a file: {filepath}"

        # Try send2trash first (safer, moves to Recycle Bin)
        if HAS_SEND2TRASH:
            try:
                send2trash(filepath)
                return True, ""
            except Exception as e:
                # Fall back to os.remove
                pass

        # Fallback: permanent delete
        os.remove(filepath)
        return True, ""

    except PermissionError:
        return False, f"Permission denied: {filepath}"
    except OSError as e:
        return False, f"Cannot delete: {filepath} - {str(e)}"
    except Exception as e:
        return False, f"Error deleting {filepath}: {str(e)}"


def safe_move_file(src: str, dst: str) -> tuple[bool, str]:
    """
    Move a file to destination directory.

    Args:
        src: Source file path
        dst: Destination directory path

    Returns:
        Tuple of (success, error_message)
    """
    try:
        src_path = Path(src)
        dst_path = Path(dst)

        if not src_path.exists():
            return False, f"Source not found: {src}"

        if not dst_path.exists():
            return False, f"Destination does not exist: {dst}"

        if not dst_path.is_dir():
            return False, f"Destination is not a directory: {dst}"

        # Create destination file path
        dest_file = dst_path / src_path.name

        # Handle file conflicts
        if dest_file.exists():
            # Add number suffix
            name = src_path.stem
            suffix = src_path.suffix
            counter = 1
            while dest_file.exists():
                dest_file = dst_path / f"{name}_{counter}{suffix}"
                counter += 1

        # Move file
        shutil.move(src, str(dest_file))
        return True, ""

    except PermissionError:
        return False, f"Permission denied: {src}"
    except shutil.Error as e:
        return False, f"Cannot move: {src} - {str(e)}"
    except Exception as e:
        return False, f"Error moving {src}: {str(e)}"


def batch_delete_files(files: list[str], callback=None) -> OperationResult:
    """
    Delete multiple files with error handling.

    Args:
        files: List of file paths to delete
        callback: Optional callback(current, total, filename) for progress

    Returns:
        OperationResult with summary
    """
    total = len(files)
    processed = 0
    failed = 0
    failed_files = []

    for i, filepath in enumerate(files):
        try:
            success, error = safe_delete_file(filepath)

            if success:
                processed += 1
            else:
                failed += 1
                failed_files.append(filepath)

            if callback:
                callback(i + 1, total, filepath)

        except Exception as e:
            failed += 1
            failed_files.append(filepath)
            if callback:
                callback(i + 1, total, filepath)

    error_msg = ""
    if failed > 0:
        error_msg = f"Failed to delete {failed} of {total} files"

    return OperationResult(
        success=failed == 0,
        processed=processed,
        failed=failed,
        total=total,
        error_message=error_msg,
        failed_files=failed_files
    )


def batch_move_files(files: list[str], destination: str, callback=None) -> OperationResult:
    """
    Move multiple files to destination with error handling.

    Args:
        files: List of file paths to move
        destination: Destination directory path
        callback: Optional callback(current, total, filename) for progress

    Returns:
        OperationResult with summary
    """
    total = len(files)
    processed = 0
    failed = 0
    failed_files = []

    # Ensure destination exists
    dst_path = Path(destination)
    if not dst_path.exists():
        try:
            dst_path.mkdir(parents=True, exist_ok=True)
        except Exception as e:
            return OperationResult(
                success=False,
                processed=0,
                failed=total,
                total=total,
                error_message=f"Cannot create destination: {str(e)}",
                failed_files=files
            )

    for i, filepath in enumerate(files):
        try:
            success, error = safe_move_file(filepath, destination)

            if success:
                processed += 1
            else:
                failed += 1
                failed_files.append(filepath)

            if callback:
                callback(i + 1, total, filepath)

        except Exception as e:
            failed += 1
            failed_files.append(filepath)
            if callback:
                callback(i + 1, total, filepath)

    error_msg = ""
    if failed > 0:
        error_msg = f"Failed to move {failed} of {total} files"

    return OperationResult(
        success=failed == 0,
        processed=processed,
        failed=failed,
        total=total,
        error_message=error_msg,
        failed_files=failed_files
    )


def format_file_size_readable(size_bytes: int) -> str:
    """
    Format file size in human-readable format.

    Args:
        size_bytes: Size in bytes

    Returns:
        Formatted size string (e.g., "1.5 GB")
    """
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if size_bytes < 1024:
            if unit == 'B':
                return f"{size_bytes} {unit}"
            return f"{size_bytes:.1f} {unit}"
        size_bytes /= 1024

    return f"{size_bytes:.1f} PB"
