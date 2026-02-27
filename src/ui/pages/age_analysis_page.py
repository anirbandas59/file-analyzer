#!/usr/bin/env python3
"""
File: src/ui/pages/age_analysis_page.py

Age Analysis Page
Categorize files by age (recent, active, stale, archive, old)
"""

from PyQt6.QtWidgets import QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QTreeWidget, QTreeWidgetItem
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt

from .base_page import BasePage
from ..design_tokens import Typography, Spacing, colors
from ..stylesheet_generator import StylesheetGenerator


class AgeAnalysisPage(BasePage):
    """Age analysis page with file categories."""

    def __init__(self):
        """Initialize age analysis page."""
        super().__init__(
            title="Age Analysis",
            subtitle="Files categorized by modification date"
        )

    def _init_ui(self) -> None:
        """Override to add content."""
        super()._init_ui()

        # Age categories
        categories = [
            {
                "name": "Recent (< 30 days)",
                "emoji": "🟢",
                "count": 2847,
                "size": "125.3 GB",
                "files": ["project.zip", "document.pdf", "video.mp4"]
            },
            {
                "name": "Active (30-90 days)",
                "emoji": "🟡",
                "count": 1245,
                "size": "89.2 GB",
                "files": ["archive.tar.gz", "backup.iso", "data.db"]
            },
            {
                "name": "Stale (90-180 days)",
                "emoji": "🟠",
                "count": 542,
                "size": "78.6 GB",
                "files": ["old_project.zip", "previous_backup.iso"]
            },
            {
                "name": "Archive (180-365 days)",
                "emoji": "🔴",
                "count": 234,
                "size": "156.2 GB",
                "files": ["legacy_data.tar.gz", "2023_archive.zip"]
            },
            {
                "name": "Old (> 1 year)",
                "emoji": "⚫",
                "count": 89,
                "size": "38.1 GB",
                "files": ["2020_backup.iso", "historical_data.db"]
            },
        ]

        for category in categories:
            self._add_category_widget(category)

        self.content_layout.addStretch(1)

    def _add_category_widget(self, category: dict) -> None:
        """Add age category widget."""
        cat_layout = QVBoxLayout()
        cat_layout.setSpacing(Spacing.sp_2)

        # Category header
        header_layout = QHBoxLayout()

        title_label = QLabel(f"{category['emoji']} {category['name']}")
        title_font = QFont(Typography.family_body, Typography.size_small, QFont.Weight.Bold)
        title_label.setFont(title_font)
        title_label.setStyleSheet(f"color: {colors().text_primary};")
        header_layout.addWidget(title_label)

        header_layout.addStretch(1)

        count_label = QLabel(f"{category['count']:,} files")
        count_font = QFont(Typography.family_mono, Typography.size_small)
        count_label.setFont(count_font)
        count_label.setStyleSheet(f"color: {colors().text_secondary};")
        header_layout.addWidget(count_label)

        size_label = QLabel(f"{category['size']}")
        size_font = QFont(Typography.family_mono, Typography.size_small)
        size_label.setFont(size_font)
        size_label.setStyleSheet(f"color: {colors().accent_primary};")
        header_layout.addWidget(size_label)

        archive_btn = QPushButton("Archive")
        archive_btn.setMaximumWidth(80)
        archive_btn.setStyleSheet(StylesheetGenerator.button_icon())
        header_layout.addWidget(archive_btn)

        cat_layout.addLayout(header_layout)

        # Sample files
        for filename in category["files"]:
            file_layout = QHBoxLayout()
            file_label = QLabel(f"  └─ {filename}")
            file_label.setFont(QFont(Typography.family_body, Typography.size_small))
            file_label.setStyleSheet(f"color: {colors().text_secondary};")
            file_layout.addWidget(file_label)
            cat_layout.addLayout(file_layout)

        self.content_layout.addLayout(cat_layout, 0)
