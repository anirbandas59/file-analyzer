#!/usr/bin/env python3
"""
File: src/ui/pages/large_files_page.py

Large Files Page
Display files larger than a threshold with ring visualization
"""

from PyQt6.QtWidgets import QVBoxLayout, QHBoxLayout, QLabel, QSpinBox, QSlider
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt

from .base_page import BasePage
from ..design_tokens import Typography, Spacing, colors


class LargeFilesPage(BasePage):
    """Large files page with visualization and filtering."""

    def __init__(self):
        """Initialize large files page."""
        super().__init__(
            title="Large Files",
            subtitle="Files exceeding size threshold"
        )

    def _init_ui(self) -> None:
        """Override to add content."""
        super()._init_ui()

        # Initialize state
        self._all_files = []
        self._file_rows = []

        # Threshold control
        threshold_layout = QHBoxLayout()

        threshold_label = QLabel("Size Threshold:")
        threshold_label.setFont(QFont(Typography.family_body, Typography.size_small))
        threshold_label.setStyleSheet(f"color: {colors().text_primary};")
        threshold_layout.addWidget(threshold_label)

        slider = QSlider(Qt.Orientation.Horizontal)
        slider.setMinimum(10)
        slider.setMaximum(1000)
        slider.setValue(100)
        threshold_layout.addWidget(slider)

        self.threshold_spinbox = QSpinBox()
        self.threshold_spinbox.setMinimum(10)
        self.threshold_spinbox.setMaximum(1000)
        self.threshold_spinbox.setValue(100)
        self.threshold_spinbox.setSuffix(" MB")
        threshold_layout.addWidget(self.threshold_spinbox)

        # Connect slider and spinbox
        slider.sliderMoved.connect(self.threshold_spinbox.setValue)
        self.threshold_spinbox.valueChanged.connect(slider.setValue)
        self.threshold_spinbox.valueChanged.connect(self._on_threshold_changed)

        self.content_layout.addLayout(threshold_layout, 0)

        # Create layout for file list
        self._files_layout = QVBoxLayout()
        self._files_layout.setSpacing(Spacing.sp_3)
        self.content_layout.addLayout(self._files_layout, 1)

        # Mock large files list (will be replaced with real data)
        large_files = [
            ("backup.iso", "4.7 GB"),
            ("video_archive.mp4", "2.1 GB"),
            ("system_image.img", "1.8 GB"),
            ("database_dump.db", "1.2 GB"),
            ("project_files.zip", "987 MB"),
        ]

        for filename, size in large_files:
            self._add_file_row(filename, size)

        self._files_layout.addStretch(1)

    def _add_file_row(self, filename: str, size: str) -> None:
        """Add a file row to the list."""
        file_layout = QHBoxLayout()

        name_label = QLabel(f"📦 {filename}")
        name_label.setFont(QFont(Typography.family_body, Typography.size_small))
        name_label.setStyleSheet(f"color: {colors().text_primary};")
        file_layout.addWidget(name_label)

        size_label = QLabel(size)
        size_label.setFont(QFont(Typography.family_mono, Typography.size_small))
        size_label.setStyleSheet(f"color: {colors().accent_primary};")
        file_layout.addWidget(size_label, 1, Qt.AlignmentFlag.AlignRight)

        self._files_layout.insertLayout(len(self._file_rows), file_layout)
        self._file_rows.append(file_layout)

    def _on_threshold_changed(self, value: int) -> None:
        """Handle threshold spinbox change."""
        self._rebuild_list(value)

    def update_files(self, files: list) -> None:
        """Update page with real file data from scan."""
        self._all_files = files
        self._rebuild_list(self.threshold_spinbox.value())

    def _rebuild_list(self, threshold_mb: int) -> None:
        """Rebuild file list based on threshold."""
        from ..utils.file_utils import format_size

        # Clear existing file rows
        while len(self._file_rows) > 0:
            row = self._file_rows.pop()
            for i in reversed(range(row.count())):
                widget = row.itemAt(i).widget()
                if widget:
                    widget.deleteLater()

        # Filter and sort files
        threshold_bytes = threshold_mb * 1024 * 1024
        large_files = sorted(
            [f for f in self._all_files if f.get("size", 0) >= threshold_bytes],
            key=lambda f: f.get("size", 0),
            reverse=True
        )

        # Add top 100 files
        for f in large_files[:100]:
            self._add_file_row(f.get("name", ""), format_size(f.get("size", 0)))
