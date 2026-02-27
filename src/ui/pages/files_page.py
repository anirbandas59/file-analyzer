#!/usr/bin/env python3
"""
File: src/ui/pages/files_page.py

Files Page
Main content page showing all files with stat cards, filters, and table
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QTableWidget, QTableWidgetItem, QScrollArea
)
from PyQt6.QtGui import QFont, QColor
from PyQt6.QtCore import Qt

from .base_page import BasePage
from ..design_tokens import Typography, Spacing, Layout, colors
from ..stylesheet_generator import StylesheetGenerator


class StatCard(QWidget):
    """Stat card component for displaying file statistics."""

    def __init__(self, label: str, value: str, subtext: str = ""):
        """Initialize stat card."""
        super().__init__()
        self.label = label
        self.value = value
        self.subtext = subtext
        self._init_ui()

    def _init_ui(self) -> None:
        """Initialize stat card UI."""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(Spacing.sp_3, Spacing.sp_3, Spacing.sp_3, Spacing.sp_3)
        layout.setSpacing(Spacing.sp_2)

        # Label (small, muted)
        label_widget = QLabel(self.label.upper())
        label_font = QFont(Typography.family_body, Typography.size_tiny)
        label_widget.setFont(label_font)
        label_widget.setStyleSheet(f"color: {colors().text_secondary};")
        layout.addWidget(label_widget)

        # Value (large, cyan, monospace)
        self.value_label = QLabel(self.value)
        value_font = QFont(Typography.family_mono, Typography.size_title, QFont.Weight.Bold)
        self.value_label.setFont(value_font)
        self.value_label.setStyleSheet(f"color: {colors().accent_primary};")
        layout.addWidget(self.value_label)

        # Subtext (optional)
        if self.subtext:
            subtext_widget = QLabel(self.subtext)
            subtext_font = QFont(Typography.family_body, Typography.size_tiny)
            subtext_widget.setFont(subtext_font)
            subtext_widget.setStyleSheet(f"color: {colors().text_secondary};")
            layout.addWidget(subtext_widget)

        # Card background
        self.setStyleSheet(f"""
            StatCard {{
                background-color: {colors().surface_raised};
                border: 1px solid {colors().surface_border};
                border-radius: {Spacing.sp_3}px;
            }}
        """)

    def set_value(self, text: str) -> None:
        """Update the value display."""
        self.value_label.setText(text)


class FilesPage(BasePage):
    """Main files page with stat cards, filters, and file table."""

    def __init__(self):
        """Initialize files page."""
        super().__init__(title="All Files", subtitle="Browse and manage all files in your system")

    def _init_ui(self) -> None:
        """Override to add content after base page init."""
        super()._init_ui()

        # Stat cards (4-column layout)
        stats_layout = QHBoxLayout()
        stats_layout.setSpacing(Spacing.sp_4)

        self._stat_cards = [
            StatCard("Total Files", "12,547", "+245 today"),
            StatCard("Total Size", "487.3 GB", "↑ 12.4 GB"),
            StatCard("Directories", "1,284", ""),
            StatCard("Largest File", "2.1 GB", "video.mp4"),
        ]

        for card in self._stat_cards:
            stats_layout.addWidget(card)

        self.content_layout.addLayout(stats_layout, 0)

        # Filter chips toolbar
        filter_layout = QHBoxLayout()
        filter_layout.setSpacing(Spacing.sp_2)

        filter_labels = ["All Types", "Documents", "Media", "Archives", "System"]
        for label in filter_labels:
            chip = self._create_filter_chip(label)
            filter_layout.addWidget(chip)

        filter_layout.addStretch(1)
        self.content_layout.addLayout(filter_layout, 0)

        # File table (dummy data)
        self.table = self._create_file_table()
        self.content_layout.addWidget(self.table, 1)

    def _create_filter_chip(self, label: str) -> QPushButton:
        """Create a filter chip button."""
        chip = QPushButton(label)
        chip.setMaximumHeight(32)
        chip.setStyleSheet(f"""
            QPushButton {{
                background-color: {colors().surface_overlay};
                color: {colors().text_primary};
                border: 1px solid {colors().surface_border};
                border-radius: {Spacing.sp_3}px;
                padding: {Spacing.sp_2}px {Spacing.sp_3}px;
                font-size: {Typography.size_small}px;
            }}
            QPushButton:hover {{
                background-color: {colors().surface_hover};
            }}
            QPushButton:pressed {{
                background-color: {colors().accent_primary};
                color: #000000;
            }}
        """)
        return chip

    def _create_file_table(self) -> QTableWidget:
        """Create file table with dummy data."""
        table = QTableWidget()
        table.setColumnCount(5)
        table.setHorizontalHeaderLabels(["Name", "Size", "Type", "Modified", "Path"])
        table.setRowCount(10)

        # Dummy data
        files_data = [
            ("project.zip", "245.6 MB", "Archive", "2 days ago", "/Documents/"),
            ("photo.jpg", "3.2 MB", "Image", "1 week ago", "/Pictures/"),
            ("video.mp4", "2.1 GB", "Video", "3 days ago", "/Videos/"),
            ("document.pdf", "1.5 MB", "Document", "5 days ago", "/Documents/"),
            ("backup.iso", "4.7 GB", "Disk", "2 weeks ago", "/Backups/"),
            ("archive.tar.gz", "512.3 MB", "Archive", "1 month ago", "/Archives/"),
            ("presentation.pptx", "45.8 MB", "Document", "10 days ago", "/Documents/"),
            ("spreadsheet.xlsx", "8.2 MB", "Document", "3 weeks ago", "/Documents/"),
            ("image.png", "12.4 MB", "Image", "2 weeks ago", "/Pictures/"),
            ("database.db", "156.7 MB", "Database", "Today", "/Data/"),
        ]

        for row, (name, size, file_type, modified, path) in enumerate(files_data):
            table.setItem(row, 0, QTableWidgetItem(name))
            table.setItem(row, 1, QTableWidgetItem(size))
            table.setItem(row, 2, QTableWidgetItem(file_type))
            table.setItem(row, 3, QTableWidgetItem(modified))
            table.setItem(row, 4, QTableWidgetItem(path))

        # Style table
        table.setStyleSheet(f"""
            QTableWidget {{
                background-color: {colors().surface_base};
                alternate-background-color: {colors().surface_overlay};
                gridline-color: {colors().surface_border};
                color: {colors().text_primary};
                border: none;
            }}
            QHeaderView::section {{
                background-color: {colors().surface_raised};
                color: {colors().text_secondary};
                padding: {Spacing.sp_2}px;
                border: none;
                border-bottom: 1px solid {colors().surface_border};
            }}
        """)
        table.setAlternatingRowColors(True)
        table.resizeColumnsToContents()

        return table

    def update_files(self, files: list, total_size: int) -> None:
        """Update page with real file data from scan."""
        from ..utils.file_utils import format_size

        # Update stat cards
        self._stat_cards[0].set_value(f"{len(files):,}")
        self._stat_cards[1].set_value(format_size(total_size))

        # Count unique directories
        dirs = len({f.get("path", "").rsplit("/", 1)[0] for f in files if f.get("path")})
        self._stat_cards[2].set_value(f"{dirs:,}")

        # Find largest file
        largest = max(files, key=lambda f: f.get("size", 0), default=None)
        self._stat_cards[3].set_value(format_size(largest.get("size", 0)) if largest else "0 B")

        # Update table with file data (first 500 rows for performance)
        self._populate_table(files[:500])

    def _populate_table(self, files: list) -> None:
        """Populate file table with data."""
        from datetime import datetime
        from ..utils.file_utils import format_size

        self.table.setRowCount(len(files))
        for row, f in enumerate(files):
            self.table.setItem(row, 0, QTableWidgetItem(f.get("name", "")))
            self.table.setItem(row, 1, QTableWidgetItem(format_size(f.get("size", 0))))
            self.table.setItem(row, 2, QTableWidgetItem(f.get("type", "")))

            # Format modified date
            mod = f.get("modified")
            if isinstance(mod, datetime):
                mod_str = mod.strftime("%Y-%m-%d")
            else:
                mod_str = str(mod) if mod else ""
            self.table.setItem(row, 3, QTableWidgetItem(mod_str))

            self.table.setItem(row, 4, QTableWidgetItem(f.get("path", "")))
