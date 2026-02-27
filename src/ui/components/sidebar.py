#!/usr/bin/env python3
"""
File: src/ui/components/sidebar.py

Sidebar Component
220px width, left side
Contains: Navigation items (6 items with badges), divider, quick stats
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel, QScrollArea
)
from PyQt6.QtCore import Qt, pyqtSignal, QSize
from PyQt6.QtGui import QFont

from ..design_tokens import Layout, Typography, Spacing, colors
from ..stylesheet_generator import StylesheetGenerator


class NavItem(QPushButton):
    """Single navigation item button."""

    def __init__(self, icon: str, label: str, badge: str = ""):
        super().__init__()
        self.badge_text = badge
        self._init_ui(icon, label, badge)

    def _init_ui(self, icon: str, label: str, badge: str) -> None:
        """Initialize nav item UI."""
        # Layout for icon, label, badge
        layout = QHBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(Spacing.sp_3)

        # Icon
        icon_label = QLabel(icon)
        icon_label.setFixedSize(Layout.nav_icon_size, Layout.nav_icon_size)
        layout.addWidget(icon_label, 0)

        # Label
        label_widget = QLabel(label)
        label_widget.setFont(QFont(Typography.family_body, Typography.size_label, Typography.weight_semibold))
        layout.addWidget(label_widget, 1)

        # Badge (if present)
        if badge:
            badge_label = QLabel(badge)
            badge_label.setStyleSheet(StylesheetGenerator.badge("danger"))
            badge_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            layout.addWidget(badge_label, 0)

        self.setLayout(layout)
        self.setFixedHeight(Spacing.sp_6)
        self.setStyleSheet(StylesheetGenerator.nav_item_normal())

    def set_active(self, active: bool) -> None:
        """Set active state."""
        if active:
            self.setStyleSheet(StylesheetGenerator.nav_item_active())
        else:
            self.setStyleSheet(StylesheetGenerator.nav_item_normal())


class StatCard(QWidget):
    """Quick stat card for sidebar bottom."""

    def __init__(self, label: str, value: str, subtext: str = ""):
        super().__init__()
        self._init_ui(label, value, subtext)

    def _init_ui(self, label: str, value: str, subtext: str) -> None:
        """Initialize stat card UI."""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(Spacing.sp_3, Spacing.sp_3, Spacing.sp_3, Spacing.sp_3)
        layout.setSpacing(Spacing.sp_1)

        # Label
        label_widget = QLabel(label)
        label_widget.setFont(QFont(Typography.family_body, Typography.size_tiny, Typography.weight_semibold))
        label_widget.setStyleSheet(f"color: {colors().text_muted}; text-transform: uppercase;")
        layout.addWidget(label_widget)

        # Value
        self.value_label = QLabel(value)
        font = QFont(Typography.family_mono, 18, Typography.weight_semibold)
        self.value_label.setFont(font)
        self.value_label.setStyleSheet(f"color: {colors().accent_primary};")
        layout.addWidget(self.value_label)

        # Subtext (optional)
        if subtext:
            sub_widget = QLabel(subtext)
            sub_widget.setFont(QFont(Typography.family_body, Typography.size_tiny))
            sub_widget.setStyleSheet(f"color: {colors().text_muted};")
            layout.addWidget(sub_widget)

        # Card styling
        self.setStyleSheet(StylesheetGenerator.card())

    def set_value(self, text: str) -> None:
        """Update the value display."""
        self.value_label.setText(text)


class Sidebar(QWidget):
    """Left sidebar navigation (220px)."""

    nav_clicked = pyqtSignal(int)  # Emits nav item index

    def __init__(self):
        super().__init__()
        self.nav_items = []
        self.active_index = 0
        self._init_ui()
        self._apply_stylesheet()

    def _init_ui(self) -> None:
        """Initialize sidebar UI."""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, Spacing.sp_3, 0, Spacing.sp_3)
        layout.setSpacing(0)

        # ====== NAVIGATION SECTION ======
        # Section label
        nav_label = QLabel("NAVIGATION")
        nav_label.setFont(QFont(Typography.family_body, Typography.size_tiny, Typography.weight_semibold))
        nav_label.setStyleSheet(f"""
            color: {colors().text_muted};
            text-transform: uppercase;
            letter-spacing: 0.08em;
            padding: {Spacing.sp_4}px {Spacing.sp_5}px {Spacing.sp_2}px;
        """)
        layout.addWidget(nav_label, 0)

        # Nav items: All Files, Large Files, Duplicates, Age Analysis, Charts, Export
        nav_items_data = [
            ("📄", "All Files", ""),
            ("📦", "Large Files", "24"),
            ("🔄", "Duplicates", "147"),
            ("📅", "Age Analysis", ""),
            ("📊", "Charts", ""),
            ("💾", "Export", ""),
        ]

        for i, (icon, label, badge) in enumerate(nav_items_data):
            nav_item = NavItem(icon, label, badge)
            nav_item.clicked.connect(lambda checked, idx=i: self._on_nav_clicked(idx))
            self.nav_items.append(nav_item)
            layout.addWidget(nav_item, 0)

        # Set first item as active
        self.nav_items[0].set_active(True)

        # Divider
        divider = QWidget()
        divider.setFixedHeight(1)
        divider.setStyleSheet(f"background-color: {colors().surface_border};")
        layout.addWidget(divider, 0)
        layout.addSpacing(Spacing.sp_3)

        # ====== QUICK STATS SECTION ======
        # Stats label
        stats_label = QLabel("QUICK STATS")
        stats_label.setFont(QFont(Typography.family_body, Typography.size_tiny, Typography.weight_semibold))
        stats_label.setStyleSheet(f"""
            color: {colors().text_muted};
            text-transform: uppercase;
            letter-spacing: 0.06em;
            padding: {Spacing.sp_4}px {Spacing.sp_4}px {Spacing.sp_2}px;
        """)
        layout.addWidget(stats_label, 0)

        # Stat cards
        self.stat_total_files = StatCard("Total Files", "0")
        layout.addWidget(self.stat_total_files, 0)

        self.stat_total_size = StatCard("Total Size", "0 B")
        layout.addWidget(self.stat_total_size, 0)

        self.stat_dirs = StatCard("Directories", "0")
        layout.addWidget(self.stat_dirs, 0)

        # Spacer
        layout.addStretch(1)

    def _on_nav_clicked(self, index: int) -> None:
        """Handle nav item click."""
        # Update active state
        for i, item in enumerate(self.nav_items):
            item.set_active(i == index)

        self.active_index = index
        self.nav_clicked.emit(index)

    def _apply_stylesheet(self) -> None:
        """Apply sidebar stylesheet."""
        stylesheet = StylesheetGenerator.sidebar()
        self.setStyleSheet(stylesheet)

    def update_theme(self) -> None:
        """Re-apply stylesheet when theme changes."""
        self._apply_stylesheet()

    def update_stats(self, total_files: int, total_size: int, dirs: int) -> None:
        """Update quick stats display."""
        from ..utils.file_utils import format_size
        self.stat_total_files.set_value(f"{total_files:,}")
        self.stat_total_size.set_value(format_size(total_size))
        self.stat_dirs.set_value(f"{dirs:,}")
