#!/usr/bin/env python3
"""
File: src/ui/pages/age_analysis_page.py

Age Analysis Page
Categorize files by age (recent, active, stale, archive, old)
"""

from PyQt6.QtWidgets import QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QTreeWidget, QTreeWidgetItem, QFileDialog, QCheckBox
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt, QTimer

from .base_page import BasePage
from ..design_tokens import Typography, Spacing, colors
from ..stylesheet_generator import StylesheetGenerator
from ..dialogs.confirmation_dialog import ConfirmationDialog
from ..dialogs.progress_dialog import ProgressDialog
from ...utils.file_operations import batch_move_files, format_file_size_readable
from ...utils.logger import FileAnalyzerLogger


class AgeAnalysisPage(BasePage):
    """Age analysis page with file categories."""

    def __init__(self):
        """Initialize age analysis page."""
        super().__init__(
            title="Age Analysis",
            subtitle="Files categorized by modification date"
        )
        self.selected_files = {}  # {category_name: [file_paths]}
        self.all_categories = []  # Store all categories for state tracking
        self.archive_buttons = {}  # {category_name: button}
        self.progress_dialog = None
        self.archive_destination = None

    def _init_ui(self) -> None:
        """Override to add content."""
        super()._init_ui()

        # Placeholder categories (will be replaced with real data)
        categories = [
            {
                "emoji": "🟢",
                "name": "Recent (< 30 days)",
                "count": 2847,
                "size": "125.3 GB",
                "files": ["project.zip", "document.pdf", "video.mp4"]
            },
            {
                "emoji": "🟡",
                "name": "Active (30-90 days)",
                "count": 1245,
                "size": "89.2 GB",
                "files": ["archive.tar.gz", "backup.iso", "data.db"]
            },
            {
                "emoji": "🟠",
                "name": "Stale (90-180 days)",
                "count": 542,
                "size": "78.6 GB",
                "files": ["old_project.zip", "previous_backup.iso"]
            },
            {
                "emoji": "🔴",
                "name": "Archive (180-365 days)",
                "count": 234,
                "size": "156.2 GB",
                "files": ["legacy_data.tar.gz", "2023_archive.zip"]
            },
            {
                "emoji": "⚫",
                "name": "Old (> 1 year)",
                "count": 89,
                "size": "38.1 GB",
                "files": ["2020_backup.iso", "historical_data.db"]
            },
        ]

        self._rebuild_categories(categories)

    def _rebuild_categories(self, categories: list) -> None:
        """Rebuild category display."""
        # Reset selection tracking
        self.selected_files = {}
        self.all_categories = categories
        self.archive_buttons = {}

        # Clear existing categories
        while self.content_layout.count():
            item = self.content_layout.takeAt(0)
            if item.layout():
                for i in reversed(range(item.layout().count())):
                    widget = item.layout().itemAt(i).widget()
                    if widget:
                        widget.deleteLater()
            elif item.widget():
                item.widget().deleteLater()

        for category in categories:
            self._add_category_widget(category)

        self.content_layout.addStretch(1)

    def _add_category_widget(self, category: dict) -> None:
        """Add age category widget."""
        cat_layout = QVBoxLayout()
        cat_layout.setSpacing(Spacing.sp_2)

        category_name = category['name']
        files = category.get("files", [])

        # Initialize selection tracking for this category
        if category_name not in self.selected_files:
            self.selected_files[category_name] = []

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

        def _on_archive_clicked(cat_name=category_name, cat_files=files):
            self._on_archive_clicked(cat_name, cat_files)

        archive_btn.clicked.connect(_on_archive_clicked)
        self.archive_buttons[category_name] = archive_btn
        header_layout.addWidget(archive_btn)

        cat_layout.addLayout(header_layout)

        # Sample files with checkboxes
        file_checkboxes = []
        for filename in files:
            file_layout = QHBoxLayout()
            file_layout.setSpacing(Spacing.sp_2)

            checkbox = QCheckBox()
            file_checkboxes.append(checkbox)

            def _on_checkbox_changed(checked, file_path=filename, cat_name=category_name):
                if checked and file_path not in self.selected_files[cat_name]:
                    self.selected_files[cat_name].append(file_path)
                elif not checked and file_path in self.selected_files[cat_name]:
                    self.selected_files[cat_name].remove(file_path)

            checkbox.stateChanged.connect(_on_checkbox_changed)
            file_layout.addWidget(checkbox)

            file_label = QLabel(f"└─ {filename}")
            file_label.setFont(QFont(Typography.family_body, Typography.size_small))
            file_label.setStyleSheet(f"color: {colors().text_secondary};")
            file_layout.addWidget(file_label)

            cat_layout.addLayout(file_layout)

        self.content_layout.addLayout(cat_layout, 0)

    def _on_archive_clicked(self, category_name: str, category_files: list) -> None:
        """Handle archive button click."""
        # Show file dialog to select destination
        destination = QFileDialog.getExistingDirectory(
            self,
            f"Select Archive Destination for {category_name}",
            "",
            QFileDialog.Option.ShowDirsOnly | QFileDialog.Option.DontResolveSymlinks
        )

        if not destination:
            return

        self.archive_destination = destination

        # Get files from this category to archive
        files_to_archive = self.selected_files.get(category_name, [])
        if not files_to_archive:
            files_to_archive = category_files

        if not files_to_archive:
            FileAnalyzerLogger().warning(f"No files to archive in {category_name}")
            return

        # Show confirmation dialog
        dialog = ConfirmationDialog(
            title=f"Archive {category_name} Files?",
            message=f"These files will be moved to: {destination}",
            details=files_to_archive[:10],  # Show first 10 files
            action_label="Archive",
            is_destructive=False,
            parent=self
        )

        dialog.confirmed.connect(lambda: self._perform_archive(files_to_archive, destination))
        dialog.exec()

    def _perform_archive(self, files: list[str], destination: str) -> None:
        """Perform actual file move to archive."""
        if not files:
            return

        # Create progress dialog
        self.progress_dialog = ProgressDialog(
            title="Archiving Files",
            message=f"Moving {len(files)} files to archive...",
            total=len(files),
            parent=self
        )

        def _on_cancel():
            FileAnalyzerLogger().info("Archive cancelled by user")

        self.progress_dialog.cancelled.connect(_on_cancel)

        # Run archival in background using timer
        self._archive_files = files
        self._archive_index = 0
        self._archive_destination = destination

        def _archive_next():
            if self._archive_index < len(self._archive_files):
                filepath = self._archive_files[self._archive_index]
                self.progress_dialog.set_progress(
                    self._archive_index + 1,
                    len(self._archive_files),
                    f"Moving: {filepath.split('/')[-1]}"
                )
                self._archive_index += 1
                # Continue archival
                QTimer.singleShot(100, _archive_next)
            else:
                # Archival complete
                self.progress_dialog.accept()
                self._on_archival_complete(files, destination)

        _archive_next()
        self.progress_dialog.exec()

    def _on_archival_complete(self, archived_files: list[str], destination: str) -> None:
        """Handle archival completion."""
        # Perform actual file move
        result = batch_move_files(archived_files, destination)

        if result.success:
            FileAnalyzerLogger().info(f"Successfully archived {result.processed} files to {destination}")
            # Update selection and refresh UI
            self.selected_files = {}
            self._rebuild_categories(self.all_categories)

            # Could emit signal here to update parent or show toast notification
        else:
            FileAnalyzerLogger().warning(f"Failed to archive {result.failed} files: {result.error_message}")
            # Show error message

    def update_files(self, files: list) -> None:
        """Update page with real file data from scan."""
        categories = self._categorize_files(files)
        self._rebuild_categories(categories)

    def _categorize_files(self, files: list) -> list:
        """Categorize files by modification date."""
        from datetime import datetime, timedelta
        from ...utils.file_utils import format_size

        now = datetime.now()
        buckets = [
            ("🟢", "Recent (< 30 days)", timedelta(days=30)),
            ("🟡", "Active (30-90 days)", timedelta(days=90)),
            ("🟠", "Stale (90-180 days)", timedelta(days=180)),
            ("🔴", "Archive (180-365 days)", timedelta(days=365)),
            ("⚫", "Old (> 1 year)", None),
        ]

        result = []
        remaining = list(files)

        for emoji, name, delta in buckets:
            if delta:
                cutoff = now - delta
                matched = [f for f in remaining
                          if isinstance(f.get("modified"), datetime)
                          and f.get("modified") >= cutoff]
                remaining = [f for f in remaining if f not in matched]
            else:
                matched = remaining

            result.append({
                "emoji": emoji,
                "name": name,
                "count": len(matched),
                "size": format_size(sum(f.get("size", 0) for f in matched)),
                "files": [f.get("name", "") for f in matched[:3]]
            })

        return result
