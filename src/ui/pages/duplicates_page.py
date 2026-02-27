#!/usr/bin/env python3
"""
File: src/ui/pages/duplicates_page.py

Duplicates Page
Display duplicate files grouped by SHA-256 hash
"""

from PyQt6.QtWidgets import QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QCheckBox
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt

from .base_page import BasePage
from ..design_tokens import Typography, Spacing, colors
from ..stylesheet_generator import StylesheetGenerator


class DuplicatesPage(BasePage):
    """Duplicates page showing file groups and deletion options."""

    def __init__(self):
        """Initialize duplicates page."""
        super().__init__(
            title="Duplicate Files",
            subtitle="147 files in 32 groups consuming 2.3 GB"
        )

    def _init_ui(self) -> None:
        """Override to add content."""
        super()._init_ui()

        # Mock duplicate groups
        groups = [
            {
                "hash": "a1b2c3d4e5f6...",
                "size": "245.6 MB",
                "count": 3,
                "files": ["/Documents/backup1.zip", "/Backups/archive.zip", "/Old/backup.zip"]
            },
            {
                "hash": "f6e5d4c3b2a1...",
                "size": "512.3 MB",
                "count": 4,
                "files": ["/Videos/movie.mp4", "/Shared/movie.mp4", "/Archive/movie.mp4", "/Backup/movie.mp4"]
            },
            {
                "hash": "12345678abcd...",
                "size": "8.2 MB",
                "count": 2,
                "files": ["/Documents/report.pdf", "/Shared/report.pdf"]
            },
        ]

        for group in groups:
            self._add_group_widget(group)

        self.content_layout.addStretch(1)

    def _add_group_widget(self, group: dict) -> None:
        """Add duplicate group widget."""
        group_layout = QVBoxLayout()
        group_layout.setSpacing(Spacing.sp_2)

        # Group header
        header_layout = QHBoxLayout()

        hash_label = QLabel(f"Hash: {group['hash']}")
        hash_font = QFont(Typography.family_mono, Typography.size_tiny)
        hash_label.setFont(hash_font)
        hash_label.setStyleSheet(f"color: {colors().text_secondary};")
        header_layout.addWidget(hash_label)

        header_layout.addStretch(1)

        size_label = QLabel(f"{group['size']} × {group['count']} = {group['size']} wasted")
        size_font = QFont(Typography.family_body, Typography.size_small)
        size_label.setFont(size_font)
        size_label.setStyleSheet(f"color: {colors().color_danger};")
        header_layout.addWidget(size_label)

        select_all_btn = QPushButton("Select All")
        select_all_btn.setMaximumWidth(100)
        select_all_btn.setStyleSheet(StylesheetGenerator.button_primary())
        header_layout.addWidget(select_all_btn)

        group_layout.addLayout(header_layout)

        # File list with checkboxes
        for filepath in group["files"]:
            file_layout = QHBoxLayout()
            file_layout.setSpacing(Spacing.sp_2)

            checkbox = QCheckBox()
            file_layout.addWidget(checkbox)

            file_label = QLabel(filepath)
            file_label.setFont(QFont(Typography.family_body, Typography.size_small))
            file_label.setStyleSheet(f"color: {colors().text_primary};")
            file_layout.addWidget(file_label)

            group_layout.addLayout(file_layout)

        # Divider
        divider = QPushButton()
        divider.setFixedHeight(1)
        divider.setStyleSheet(f"background-color: {colors().surface_border}; border: none;")
        divider.setEnabled(False)
        group_layout.addWidget(divider)

        self.content_layout.addLayout(group_layout, 0)
