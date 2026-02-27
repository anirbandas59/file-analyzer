#!/usr/bin/env python3
"""Page components for the File Analyzer UI."""

from .base_page import BasePage
from .files_page import FilesPage
from .large_files_page import LargeFilesPage
from .duplicates_page import DuplicatesPage
from .age_analysis_page import AgeAnalysisPage
from .charts_page import ChartsPage
from .export_page import ExportPage

__all__ = [
    "BasePage",
    "FilesPage",
    "LargeFilesPage",
    "DuplicatesPage",
    "AgeAnalysisPage",
    "ChartsPage",
    "ExportPage",
]
