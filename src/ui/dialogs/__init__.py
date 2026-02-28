#!/usr/bin/env python3
"""
File: src/ui/dialogs/__init__.py

Dialog components module
"""

from .confirmation_dialog import ConfirmationDialog
from .progress_dialog import ProgressDialog

__all__ = [
    "ConfirmationDialog",
    "ProgressDialog",
]
