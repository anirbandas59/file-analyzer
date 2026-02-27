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

        spinbox = QSpinBox()
        spinbox.setMinimum(10)
        spinbox.setMaximum(1000)
        spinbox.setValue(100)
        spinbox.setSuffix(" MB")
        threshold_layout.addWidget(spinbox)

        # Connect slider and spinbox
        slider.sliderMoved.connect(spinbox.setValue)
        spinbox.valueChanged.connect(slider.setValue)

        self.content_layout.addLayout(threshold_layout, 0)

        # Mock large files list
        large_files = [
            ("backup.iso", "4.7 GB"),
            ("video_archive.mp4", "2.1 GB"),
            ("system_image.img", "1.8 GB"),
            ("database_dump.db", "1.2 GB"),
            ("project_files.zip", "987 MB"),
        ]

        for filename, size in large_files:
            file_layout = QHBoxLayout()

            name_label = QLabel(f"📦 {filename}")
            name_label.setFont(QFont(Typography.family_body, Typography.size_small))
            name_label.setStyleSheet(f"color: {colors().text_primary};")
            file_layout.addWidget(name_label)

            size_label = QLabel(size)
            size_label.setFont(QFont(Typography.family_mono, Typography.size_small))
            size_label.setStyleSheet(f"color: {colors().accent_primary};")
            file_layout.addWidget(size_label, 1, Qt.AlignmentFlag.AlignRight)

            self.content_layout.addLayout(file_layout, 0)

        self.content_layout.addStretch(1)
