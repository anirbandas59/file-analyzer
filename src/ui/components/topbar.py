#!/usr/bin/env python3
"""
File: src/ui/components/topbar.py

TopBar Component
56px height, full width
Contains: Logo, Search, Buttons, Theme Toggle, Scan Button
"""

from PyQt6.QtWidgets import (
    QWidget, QHBoxLayout, QLineEdit, QPushButton, QLabel
)
from PyQt6.QtCore import Qt, pyqtSignal, QSize
from PyQt6.QtGui import QIcon, QFont

from ..design_tokens import Layout, Typography, Spacing, colors
from ..stylesheet_generator import StylesheetGenerator


class TopBar(QWidget):
    """Top navigation bar (56px)."""

    theme_toggle_clicked = pyqtSignal()
    scan_clicked = pyqtSignal()
    search_text_changed = pyqtSignal(str)

    def __init__(self):
        super().__init__()
        self.setFixedHeight(Layout.topbar_height)
        self._init_ui()
        self._apply_stylesheet()

    def _init_ui(self) -> None:
        """Initialize UI components."""
        layout = QHBoxLayout(self)
        layout.setContentsMargins(Spacing.sp_5, 0, Spacing.sp_5, 0)
        layout.setSpacing(Spacing.sp_4)

        # ====== LEFT: App Logo ======
        logo_layout = QHBoxLayout()
        logo_layout.setContentsMargins(0, 0, 0, 0)
        logo_layout.setSpacing(Spacing.sp_3)

        # Logo icon (placeholder - cyan gradient square)
        self.logo_icon = QLabel()
        self.logo_icon.setFixedSize(Layout.app_icon_size, Layout.app_icon_size)
        # TODO: Create actual icon with gradient
        logo_layout.addWidget(self.logo_icon)

        # App name
        self.app_name = QLabel("FileAnalyzer")
        font = QFont(Typography.family_display, Typography.size_label)
        font.setWeight(Typography.weight_bold)
        self.app_name.setFont(font)
        logo_layout.addWidget(self.app_name)

        layout.addLayout(logo_layout, 0)

        # ====== CENTER: Search Input ======
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search files...")
        self.search_input.setMaximumWidth(Layout.search_max_width)
        self.search_input.setFixedHeight(Spacing.sp_6 + Spacing.sp_2)
        self.search_input.textChanged.connect(self.search_text_changed.emit)
        layout.addWidget(self.search_input, 0)

        # ====== RIGHT: Action Buttons ======
        # Spacer
        layout.addStretch(1)

        # Admin Badge
        self.admin_badge = QPushButton("ADMIN")
        self.admin_badge.setFixedHeight(Spacing.sp_5)
        self.admin_badge.setEnabled(False)  # Just for display
        layout.addWidget(self.admin_badge, 0)

        # Safe Mode Chip
        self.safe_mode_chip = QPushButton("✓ SAFE")
        self.safe_mode_chip.setFixedHeight(Spacing.sp_5)
        self.safe_mode_chip.setEnabled(False)  # Just for display
        layout.addWidget(self.safe_mode_chip, 0)

        # Notification button
        self.notification_btn = QPushButton("🔔")
        self.notification_btn.setStyleSheet(StylesheetGenerator.button_icon())
        layout.addWidget(self.notification_btn, 0)

        # Settings button
        self.settings_btn = QPushButton("⚙")
        self.settings_btn.setStyleSheet(StylesheetGenerator.button_icon())
        layout.addWidget(self.settings_btn, 0)

        # Theme toggle button
        self.theme_toggle_btn = QPushButton("☀")  # Sun icon for light theme
        self.theme_toggle_btn.setStyleSheet(StylesheetGenerator.button_icon())
        self.theme_toggle_btn.clicked.connect(self.theme_toggle_clicked.emit)
        layout.addWidget(self.theme_toggle_btn, 0)

        # Scan button (primary)
        self.scan_btn = QPushButton("Scan Directory")
        self.scan_btn.setStyleSheet(StylesheetGenerator.button_primary())
        self.scan_btn.setFixedHeight(Spacing.sp_6)
        self.scan_btn.clicked.connect(self.scan_clicked.emit)
        layout.addWidget(self.scan_btn, 0)

    def _apply_stylesheet(self) -> None:
        """Apply topbar stylesheet."""
        stylesheet = StylesheetGenerator.topbar()
        self.setStyleSheet(stylesheet)

    def update_theme(self) -> None:
        """Re-apply stylesheet when theme changes."""
        self._apply_stylesheet()

    def set_search_text(self, text: str) -> None:
        """Set search input text."""
        self.search_input.setText(text)

    def get_search_text(self) -> str:
        """Get search input text."""
        return self.search_input.text()

    def clear_search(self) -> None:
        """Clear search input."""
        self.search_input.clear()
