#!/usr/bin/env python3
"""
File: src/ui/pages/base_page.py

Base Page Class
Common layout for all pages: header section + content area
"""

from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt

from ..design_tokens import Typography, Spacing, colors
from ..stylesheet_generator import StylesheetGenerator


class BasePage(QWidget):
    """Base page class with common header layout."""

    def __init__(self, title: str = "", subtitle: str = ""):
        """
        Initialize base page.

        Args:
            title: Page title (e.g., "All Files")
            subtitle: Optional subtitle
        """
        super().__init__()
        self.title = title
        self.subtitle = subtitle
        self._init_ui()
        self._apply_stylesheet()

    def _init_ui(self) -> None:
        """Initialize page UI structure."""
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(Spacing.sp_6, Spacing.sp_6, Spacing.sp_6, Spacing.sp_5)
        main_layout.setSpacing(Spacing.sp_4)

        # Header section
        header_layout = QVBoxLayout()
        header_layout.setSpacing(Spacing.sp_2)

        # Title
        title_label = QLabel(self.title)
        title_font = QFont(Typography.family_display, Typography.size_display, QFont.Weight.Bold)
        title_label.setFont(title_font)
        title_label.setStyleSheet(f"color: {colors().text_primary};")
        header_layout.addWidget(title_label)

        # Subtitle
        if self.subtitle:
            subtitle_label = QLabel(self.subtitle)
            subtitle_font = QFont(Typography.family_body, Typography.size_small)
            subtitle_label.setFont(subtitle_font)
            subtitle_label.setStyleSheet(f"color: {colors().text_secondary};")
            header_layout.addWidget(subtitle_label)

        main_layout.addLayout(header_layout, 0)

        # Divider
        divider = QWidget()
        divider.setFixedHeight(1)
        divider.setStyleSheet(f"background-color: {colors().surface_border};")
        main_layout.addWidget(divider, 0)

        # Content area (to be populated by subclasses)
        self.content_layout = QVBoxLayout()
        self.content_layout.setSpacing(Spacing.sp_4)
        main_layout.addLayout(self.content_layout, 1)

    def _apply_stylesheet(self) -> None:
        """Apply page stylesheet."""
        stylesheet = StylesheetGenerator.generate_global_stylesheet()
        self.setStyleSheet(stylesheet)

    def update_theme(self) -> None:
        """Update page theme (called when theme changes)."""
        self._apply_stylesheet()
