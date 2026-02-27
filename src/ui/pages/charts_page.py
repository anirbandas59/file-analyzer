#!/usr/bin/env python3
"""
File: src/ui/pages/charts_page.py

Charts Page
Display visualizations of file distribution (pie, bar, treemap, age)
"""

from PyQt6.QtWidgets import QVBoxLayout, QHBoxLayout, QLabel, QGridLayout
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt

from .base_page import BasePage
from ..design_tokens import Typography, Spacing, colors


class ChartPlaceholder(QLabel):
    """Placeholder widget for charts."""

    def __init__(self, title: str, size: str = ""):
        """Initialize chart placeholder."""
        super().__init__()
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        text = f"📊\n{title}"
        if size:
            text += f"\n({size})"
        self.setText(text)

        font = QFont(Typography.family_body, Typography.size_small)
        self.setFont(font)
        self.setStyleSheet(f"""
            QLabel {{
                background-color: {colors().surface_overlay};
                border: 2px dashed {colors().surface_border};
                border-radius: {Spacing.sp_3}px;
                color: {colors().text_secondary};
                padding: {Spacing.sp_4}px;
            }}
        """)


class ChartsPage(BasePage):
    """Charts page with file distribution visualizations."""

    def __init__(self):
        """Initialize charts page."""
        super().__init__(
            title="Charts & Visualizations",
            subtitle="File distribution analysis"
        )

    def _init_ui(self) -> None:
        """Override to add content."""
        super()._init_ui()

        # Top row: Pie chart + Bar chart
        top_layout = QHBoxLayout()
        top_layout.setSpacing(Spacing.sp_4)

        pie_chart = ChartPlaceholder("File Types Distribution", "By Count")
        pie_chart.setMinimumHeight(250)
        top_layout.addWidget(pie_chart, 1)

        bar_chart = ChartPlaceholder("Storage by Type", "By Size")
        bar_chart.setMinimumHeight(250)
        top_layout.addWidget(bar_chart, 1)

        self.content_layout.addLayout(top_layout, 1)

        # Bottom row: Treemap + Age distribution
        bottom_layout = QHBoxLayout()
        bottom_layout.setSpacing(Spacing.sp_4)

        treemap = ChartPlaceholder("File Size Treemap", "Hierarchical View")
        treemap.setMinimumHeight(250)
        bottom_layout.addWidget(treemap, 1)

        age_chart = ChartPlaceholder("Age Distribution", "Timeline View")
        age_chart.setMinimumHeight(250)
        bottom_layout.addWidget(age_chart, 1)

        self.content_layout.addLayout(bottom_layout, 1)
