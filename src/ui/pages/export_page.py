#!/usr/bin/env python3
"""
File: src/ui/pages/export_page.py

Export Page
Export file analysis data in multiple formats
"""

from PyQt6.QtWidgets import QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QSpinBox
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt

from .base_page import BasePage
from ..design_tokens import Typography, Spacing, colors
from ..stylesheet_generator import StylesheetGenerator


class ExportOptionCard(QPushButton):
    """Export format option card."""

    def __init__(self, title: str, description: str, icon: str):
        """Initialize export option card."""
        super().__init__()
        self.setMinimumHeight(120)
        self.setCursor(Qt.CursorShape.PointingHandCursor)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(Spacing.sp_4, Spacing.sp_4, Spacing.sp_4, Spacing.sp_4)
        layout.setSpacing(Spacing.sp_2)

        icon_label = QLabel(icon)
        icon_font = QFont(Typography.family_body, 32)
        icon_label.setFont(icon_font)
        layout.addWidget(icon_label)

        title_label = QLabel(title)
        title_font = QFont(Typography.family_body, Typography.size_small, QFont.Weight.Bold)
        title_label.setFont(title_font)
        title_label.setStyleSheet(f"color: {colors().text_primary};")
        layout.addWidget(title_label)

        desc_label = QLabel(description)
        desc_font = QFont(Typography.family_body, Typography.size_tiny)
        desc_label.setFont(desc_font)
        desc_label.setStyleSheet(f"color: {colors().text_secondary};")
        layout.addWidget(desc_label)

        layout.addStretch(1)

        self.setStyleSheet(f"""
            QPushButton {{
                background-color: {colors().surface_raised};
                border: 2px solid {colors().surface_border};
                border-radius: {Spacing.sp_4}px;
                color: {colors().text_primary};
                text-align: left;
                padding: {Spacing.sp_3}px;
            }}
            QPushButton:hover {{
                background-color: {colors().surface_overlay};
                border-color: {colors().accent_primary};
            }}
            QPushButton:pressed {{
                background-color: {colors().accent_primary_dim};
            }}
        """)


class ExportPage(BasePage):
    """Export page for data export in multiple formats."""

    def __init__(self):
        """Initialize export page."""
        super().__init__(
            title="Export Analysis",
            subtitle="Export file analysis data in various formats"
        )

    def _init_ui(self) -> None:
        """Override to add content."""
        super()._init_ui()

        # Export format section
        format_label = QLabel("Select Export Format")
        format_font = QFont(Typography.family_body, Typography.size_small, QFont.Weight.Bold)
        format_label.setFont(format_font)
        format_label.setStyleSheet(f"color: {colors().text_primary};")
        self.content_layout.addWidget(format_label, 0)

        # Export format grid
        formats_layout = QHBoxLayout()
        formats_layout.setSpacing(Spacing.sp_4)

        formats = [
            ("CSV", "Spreadsheet format for Excel/Sheets", "📊"),
            ("JSON", "Structured data format", "🔧"),
            ("HTML", "Interactive report", "🌐"),
        ]

        for title, desc, icon in formats:
            card = ExportOptionCard(title, desc, icon)
            formats_layout.addWidget(card)

        self.content_layout.addLayout(formats_layout, 0)

        # Export options section
        options_label = QLabel("Export Options")
        options_font = QFont(Typography.family_body, Typography.size_small, QFont.Weight.Bold)
        options_label.setFont(options_font)
        options_label.setStyleSheet(f"color: {colors().text_primary};")
        self.content_layout.addWidget(options_label, 0)

        # Options
        options_layout = QVBoxLayout()
        options_layout.setSpacing(Spacing.sp_3)

        opt_items = [
            "Include file hashes (SHA-256)",
            "Include file paths",
            "Include timestamps",
            "Include MIME types",
        ]

        for opt_text in opt_items:
            opt_layout = QHBoxLayout()
            checkbox = QPushButton("☐")
            checkbox.setMaximumWidth(24)
            checkbox.setStyleSheet("border: none; color: " + colors().text_primary + ";")
            opt_layout.addWidget(checkbox)

            label = QLabel(opt_text)
            label.setFont(QFont(Typography.family_body, Typography.size_small))
            label.setStyleSheet(f"color: {colors().text_primary};")
            opt_layout.addWidget(label)

            options_layout.addLayout(opt_layout)

        self.content_layout.addLayout(options_layout, 0)

        # Export button
        export_btn_layout = QHBoxLayout()
        export_btn_layout.addStretch(1)

        export_btn = QPushButton("Export Now")
        export_btn.setMinimumWidth(150)
        export_btn.setStyleSheet(StylesheetGenerator.button_primary())
        export_btn_layout.addWidget(export_btn)

        self.content_layout.addLayout(export_btn_layout, 0)
        self.content_layout.addStretch(1)
