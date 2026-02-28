#!/usr/bin/env python3
"""
File: src/ui/pages/duplicates_page.py

Duplicates Page
Display duplicate files grouped by SHA-256 hash
"""

from PyQt6.QtWidgets import QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QCheckBox, QFileDialog
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt, QTimer

from .base_page import BasePage
from ..design_tokens import Typography, Spacing, colors
from ..stylesheet_generator import StylesheetGenerator
from ..dialogs.confirmation_dialog import ConfirmationDialog
from ..dialogs.progress_dialog import ProgressDialog
from ...utils.file_operations import batch_delete_files, format_file_size_readable
from ...utils.logger import FileAnalyzerLogger


class DuplicatesPage(BasePage):
    """Duplicates page showing file groups and deletion options."""

    def __init__(self):
        """Initialize duplicates page."""
        super().__init__(
            title="Duplicate Files",
            subtitle="147 files in 32 groups consuming 2.3 GB"
        )
        self.selected_files = {}  # {group_hash: [file_paths]}
        self.all_groups = []  # Store all groups for state tracking
        self.delete_btn = None
        self.progress_dialog = None

    def _init_ui(self) -> None:
        """Override to add content."""
        super()._init_ui()

        # Add delete button at top
        toolbar_layout = QHBoxLayout()
        toolbar_layout.setSpacing(Spacing.sp_3)

        self.delete_btn = QPushButton("Delete Selected Files")
        self.delete_btn.setStyleSheet(StylesheetGenerator.button_primary())
        self.delete_btn.clicked.connect(self._on_delete_clicked)
        self.delete_btn.setEnabled(False)
        toolbar_layout.addStretch(1)
        toolbar_layout.addWidget(self.delete_btn)

        self.content_layout.addLayout(toolbar_layout)

        # Mock duplicate groups (will be replaced with real data)
        groups = [
            {
                "hash": "a1b2c3d4e5f6...",
                "size": "245.6 MB",
                "count": 3,
                "savings": "490 MB",
                "files": ["/Documents/backup1.zip", "/Backups/archive.zip", "/Old/backup.zip"]
            },
            {
                "hash": "f6e5d4c3b2a1...",
                "size": "512.3 MB",
                "count": 4,
                "savings": "1.5 GB",
                "files": ["/Videos/movie.mp4", "/Shared/movie.mp4", "/Archive/movie.mp4", "/Backup/movie.mp4"]
            },
            {
                "hash": "12345678abcd...",
                "size": "8.2 MB",
                "count": 2,
                "savings": "8.2 MB",
                "files": ["/Documents/report.pdf", "/Shared/report.pdf"]
            },
        ]

        self._rebuild_groups(groups)

    def _rebuild_groups(self, groups: list) -> None:
        """Rebuild groups display."""
        # Reset selection tracking
        self.selected_files = {}
        self.all_groups = groups

        # Clear existing groups (but keep toolbar at index 0)
        while self.content_layout.count() > 1:
            item = self.content_layout.takeAt(1)
            if item.layout():
                for i in reversed(range(item.layout().count())):
                    widget = item.layout().itemAt(i).widget()
                    if widget:
                        widget.deleteLater()
            elif item.widget():
                item.widget().deleteLater()

        for group in groups:
            self._add_group_widget(group)

        self.content_layout.addStretch(1)

    def _add_group_widget(self, group: dict) -> None:
        """Add duplicate group widget."""
        group_layout = QVBoxLayout()
        group_layout.setSpacing(Spacing.sp_2)

        # Extract group data (handle both dict and DuplicateGroup objects)
        hash_str = group.get("hash", "")
        size_str = group.get("size", "0 B")
        count = group.get("count", 0)
        savings_str = group.get("savings", size_str)
        files = group.get("files", [])

        # Initialize selection tracking for this group
        if hash_str not in self.selected_files:
            self.selected_files[hash_str] = []

        # Group header
        header_layout = QHBoxLayout()

        hash_label = QLabel(f"Hash: {hash_str}")
        hash_font = QFont(Typography.family_mono, Typography.size_tiny)
        hash_label.setFont(hash_font)
        hash_label.setStyleSheet(f"color: {colors().text_secondary};")
        header_layout.addWidget(hash_label)

        header_layout.addStretch(1)

        size_label = QLabel(f"{count} files, {savings_str} wasted")
        size_font = QFont(Typography.family_body, Typography.size_small)
        size_label.setFont(size_font)
        size_label.setStyleSheet(f"color: {colors().color_danger};")
        header_layout.addWidget(size_label)

        select_all_btn = QPushButton("Select All")
        select_all_btn.setMaximumWidth(100)
        select_all_btn.setStyleSheet(StylesheetGenerator.button_primary())

        # Store checkboxes for this group so Select All can update them
        group_checkboxes = []

        def _on_select_all():
            for checkbox in group_checkboxes:
                checkbox.setChecked(True)
            self._update_selection()

        select_all_btn.clicked.connect(_on_select_all)
        header_layout.addWidget(select_all_btn)

        group_layout.addLayout(header_layout)

        # File list with checkboxes
        for filepath in files:
            file_layout = QHBoxLayout()
            file_layout.setSpacing(Spacing.sp_2)

            checkbox = QCheckBox()
            group_checkboxes.append(checkbox)

            def _on_checkbox_changed(checked, file_path=filepath, group_hash=hash_str):
                if checked and file_path not in self.selected_files[group_hash]:
                    self.selected_files[group_hash].append(file_path)
                elif not checked and file_path in self.selected_files[group_hash]:
                    self.selected_files[group_hash].remove(file_path)
                self._update_selection()

            checkbox.stateChanged.connect(_on_checkbox_changed)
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

    def update_groups(self, groups: list) -> None:
        """Update page with real duplicate groups from analysis."""
        # Convert DuplicateGroup objects to dict format
        dict_groups = []
        for group in groups:
            # Handle DuplicateGroup dataclass
            if hasattr(group, 'hash_key'):  # It's a DuplicateGroup
                from ...utils.file_utils import format_size
                dict_groups.append({
                    "hash": group.hash_key[:16] + "..." if group.hash_key else "unknown",
                    "size": format_size(group.files[0].size) if group.files else "0 B",
                    "count": len(group.files),
                    "savings": format_size(group.potential_savings),
                    "files": [f.path for f in group.files]
                })
            else:  # It's already a dict
                dict_groups.append(group)

        self._rebuild_groups(dict_groups)

    def _update_selection(self) -> None:
        """Update delete button based on selection state."""
        total_selected = sum(len(files) for files in self.selected_files.values())
        self.delete_btn.setEnabled(total_selected > 0)

    def _on_delete_clicked(self) -> None:
        """Handle delete button click."""
        # Gather all selected files
        files_to_delete = []
        for files in self.selected_files.values():
            files_to_delete.extend(files)

        if not files_to_delete:
            return

        # Calculate total size (estimate)
        total_size = sum(
            group.get("count", 0) for group in self.all_groups
        )

        # Show confirmation dialog
        dialog = ConfirmationDialog(
            title="Delete Duplicate Files?",
            message="This will move the selected duplicate files to Recycle Bin. This action cannot be undone easily.",
            details=files_to_delete,
            action_label="Delete",
            is_destructive=True,
            parent=self
        )

        dialog.confirmed.connect(lambda: self._perform_deletion(files_to_delete))
        dialog.exec()

    def _perform_deletion(self, files: list[str]) -> None:
        """Perform actual file deletion."""
        if not files:
            return

        # Create progress dialog
        self.progress_dialog = ProgressDialog(
            title="Deleting Files",
            message="Removing duplicate files...",
            total=len(files),
            parent=self
        )

        def _on_cancel():
            FileAnalyzerLogger().info("Deletion cancelled by user")

        self.progress_dialog.cancelled.connect(_on_cancel)

        # Run deletion in background using timer
        self._deletion_files = files
        self._deletion_index = 0

        def _delete_next():
            if self._deletion_index < len(self._deletion_files):
                filepath = self._deletion_files[self._deletion_index]
                self.progress_dialog.set_progress(
                    self._deletion_index + 1,
                    len(self._deletion_files),
                    f"Deleting: {filepath.split('/')[-1]}"
                )
                self._deletion_index += 1
                # Continue deletion
                QTimer.singleShot(100, _delete_next)
            else:
                # Deletion complete
                self.progress_dialog.accept()
                self._on_deletion_complete(files)

        _delete_next()
        self.progress_dialog.exec()

    def _on_deletion_complete(self, deleted_files: list[str]) -> None:
        """Handle deletion completion."""
        # Perform actual deletion
        result = batch_delete_files(deleted_files)

        if result.success:
            FileAnalyzerLogger().info(f"Successfully deleted {result.processed} files")
            # Update selection and refresh UI
            self.selected_files = {}
            self._rebuild_groups(self.all_groups)

            # Could emit signal here to update parent or show toast notification
        else:
            FileAnalyzerLogger().warning(f"Failed to delete {result.failed} files: {result.error_message}")
            # Show error message
