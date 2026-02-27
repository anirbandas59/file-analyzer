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

        # Store chart references
        self._chart_labels = []

        # Top row: Pie chart + Bar chart
        top_layout = QHBoxLayout()
        top_layout.setSpacing(Spacing.sp_4)

        pie_chart = ChartPlaceholder("File Types Distribution", "By Count")
        pie_chart.setMinimumHeight(250)
        top_layout.addWidget(pie_chart, 1)
        self._chart_labels.append(pie_chart)

        bar_chart = ChartPlaceholder("Storage by Type", "By Size")
        bar_chart.setMinimumHeight(250)
        top_layout.addWidget(bar_chart, 1)
        self._chart_labels.append(bar_chart)

        self.content_layout.addLayout(top_layout, 1)

        # Bottom row: Treemap + Age distribution
        bottom_layout = QHBoxLayout()
        bottom_layout.setSpacing(Spacing.sp_4)

        treemap = ChartPlaceholder("File Size Treemap", "Hierarchical View")
        treemap.setMinimumHeight(250)
        bottom_layout.addWidget(treemap, 1)
        self._chart_labels.append(treemap)

        age_chart = ChartPlaceholder("Age Distribution", "Timeline View")
        age_chart.setMinimumHeight(250)
        bottom_layout.addWidget(age_chart, 1)
        self._chart_labels.append(age_chart)

        self.content_layout.addLayout(bottom_layout, 1)

    def update_charts(self, files: list) -> None:
        """Update charts with real file data."""
        from collections import Counter
        from ..utils.file_utils import format_size

        # File type distribution (by count)
        type_counts = Counter(f.get("type", "Unknown") for f in files)
        top5_types = type_counts.most_common(5)
        type_stats = "\n".join(f"{t}: {c:,}" for t, c in top5_types) if top5_types else "No data"
        self._update_chart(0, "File Types Distribution", type_stats)

        # Storage by type (by size)
        type_sizes = {}
        for f in files:
            ftype = f.get("type", "Unknown")
            type_sizes[ftype] = type_sizes.get(ftype, 0) + f.get("size", 0)
        top5_sizes = sorted(type_sizes.items(), key=lambda x: x[1], reverse=True)[:5]
        size_stats = "\n".join(f"{t}: {format_size(s)}" for t, s in top5_sizes) if top5_sizes else "No data"
        self._update_chart(1, "Storage by Type", size_stats)

        # Top files by size
        top_files = sorted(files, key=lambda f: f.get("size", 0), reverse=True)[:5]
        file_stats = "\n".join(f"{f.get('name', 'Unknown')}: {format_size(f.get('size', 0))}" for f in top_files) if top_files else "No data"
        self._update_chart(2, "Top Files by Size", file_stats)

        # File count summary
        total_files = len(files)
        total_size = sum(f.get("size", 0) for f in files)
        summary_stats = f"Total: {total_files:,} files\n{format_size(total_size)}\nAvg: {format_size(total_size // total_files) if total_files else '0 B'}"
        self._update_chart(3, "File Summary", summary_stats)

    def _update_chart(self, index: int, title: str, content: str) -> None:
        """Update a specific chart with text content."""
        if index < len(self._chart_labels):
            text = f"{title}\n\n{content}"
            self._chart_labels[index].setText(text)
            self._chart_labels[index].setFont(QFont(Typography.family_mono, 9))
