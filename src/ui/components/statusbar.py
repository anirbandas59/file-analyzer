#!/usr/bin/env python3
"""
File: src/ui/components/statusbar.py

Status Bar Component
36px height, full width
Contains: Status indicator, stats (file count, size, directories), background indexing progress
"""

from PyQt6.QtWidgets import QWidget, QHBoxLayout, QLabel, QProgressBar
from PyQt6.QtCore import Qt, QTimer, QSize
from PyQt6.QtGui import QFont, QColor

from ..design_tokens import Layout, Typography, Spacing, colors
from ..stylesheet_generator import StylesheetGenerator


class StatusBar(QWidget):
    """Bottom status bar (36px)."""

    def __init__(self):
        super().__init__()
        self.setFixedHeight(Layout.statusbar_height)
        self._init_ui()
        self._apply_stylesheet()

        # Pulsing animation timer
        self.pulse_timer = QTimer()
        self.pulse_timer.timeout.connect(self._update_pulse)
        self.pulse_opacity = 1.0
        self.pulse_direction = -1

    def _init_ui(self) -> None:
        """Initialize status bar UI."""
        layout = QHBoxLayout(self)
        layout.setContentsMargins(Spacing.sp_5, 0, Spacing.sp_5, 0)
        layout.setSpacing(Spacing.sp_5)

        # Status indicator (pulsing dot)
        self.status_dot = QLabel("●")
        self.status_dot.setFixedSize(6, 6)
        self.status_dot.setFont(QFont(Typography.family_body, 10))
        self.status_dot.setStyleSheet(f"color: {colors().color_success};")
        layout.addWidget(self.status_dot, 0)

        # Status label
        self.status_label = QLabel("Ready")
        self.status_label.setFont(QFont(Typography.family_body, Typography.size_tiny))
        self.status_label.setStyleSheet(f"color: {colors().text_secondary};")
        layout.addWidget(self.status_label, 0)

        # Separator
        sep1 = QLabel("|")
        sep1.setStyleSheet(f"color: {colors().surface_border};")
        layout.addWidget(sep1, 0)

        # File count
        self.file_count_label = QLabel("Files: 0")
        self.file_count_label.setFont(QFont(Typography.family_mono, Typography.size_tiny))
        self.file_count_label.setStyleSheet(f"color: {colors().text_secondary};")
        layout.addWidget(self.file_count_label, 0)

        # Separator
        sep2 = QLabel("|")
        sep2.setStyleSheet(f"color: {colors().surface_border};")
        layout.addWidget(sep2, 0)

        # Total size
        self.size_label = QLabel("Size: 0 B")
        self.size_label.setFont(QFont(Typography.family_mono, Typography.size_tiny))
        self.size_label.setStyleSheet(f"color: {colors().text_secondary};")
        layout.addWidget(self.size_label, 0)

        # Separator
        sep3 = QLabel("|")
        sep3.setStyleSheet(f"color: {colors().surface_border};")
        layout.addWidget(sep3, 0)

        # Directory count
        self.dir_count_label = QLabel("Dirs: 0")
        self.dir_count_label.setFont(QFont(Typography.family_mono, Typography.size_tiny))
        self.dir_count_label.setStyleSheet(f"color: {colors().text_secondary};")
        layout.addWidget(self.dir_count_label, 0)

        # Right side: background indexing
        layout.addStretch(1)

        # Background indexing label
        self.indexing_label = QLabel("Background indexing")
        self.indexing_label.setFont(QFont(Typography.family_body, Typography.size_tiny))
        self.indexing_label.setStyleSheet(f"color: {colors().text_secondary};")
        layout.addWidget(self.indexing_label, 0)

        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setFixedSize(120, 3)
        self.progress_bar.setMinimum(0)
        self.progress_bar.setMaximum(100)
        self.progress_bar.setValue(0)
        self.progress_bar.setStyleSheet(f"""
            QProgressBar {{
                border: none;
                background-color: {colors().surface_overlay};
                border-radius: {Typography.size_tiny}px;
            }}
            QProgressBar::chunk {{
                background: linear-gradient(90deg, {colors().accent_primary}, #7c3aed);
                border-radius: {Typography.size_tiny}px;
            }}
        """)
        layout.addWidget(self.progress_bar, 0)

    def _apply_stylesheet(self) -> None:
        """Apply statusbar stylesheet."""
        stylesheet = StylesheetGenerator.statusbar()
        self.setStyleSheet(stylesheet)

    def _update_pulse(self) -> None:
        """Update pulsing animation."""
        # Pulse opacity between 0.5 and 1.0
        self.pulse_opacity += self.pulse_direction * 0.05
        if self.pulse_opacity >= 1.0:
            self.pulse_opacity = 1.0
            self.pulse_direction = -1
        elif self.pulse_opacity <= 0.5:
            self.pulse_opacity = 0.5
            self.pulse_direction = 1

        # TODO: Apply opacity to status dot

    def set_status(self, message: str, status_type: str = "ready") -> None:
        """Update status message and indicator."""
        self.status_label.setText(message)

        # Color based on status type
        color_map = {
            "ready": colors().color_success,
            "scanning": colors().accent_primary,
            "error": colors().color_danger,
            "warning": colors().color_warning,
        }
        color = color_map.get(status_type, colors().color_success)
        self.status_dot.setStyleSheet(f"color: {color};")

        # Start/stop pulsing based on status
        if status_type == "scanning":
            self.pulse_timer.start(100)
        else:
            self.pulse_timer.stop()
            self.pulse_opacity = 1.0

    def update_file_count(self, count: int) -> None:
        """Update file count display."""
        self.file_count_label.setText(f"Files: {count:,}")

    def update_total_size(self, size_bytes: int) -> None:
        """Update total size display."""
        # Format size
        if size_bytes == 0:
            size_str = "0 B"
        else:
            size_names = ["B", "KB", "MB", "GB", "TB"]
            i = 0
            size = float(size_bytes)
            while size >= 1024 and i < len(size_names) - 1:
                size /= 1024
                i += 1
            size_str = f"{size:.1f} {size_names[i]}"

        self.size_label.setText(f"Size: {size_str}")

    def update_dir_count(self, count: int) -> None:
        """Update directory count display."""
        self.dir_count_label.setText(f"Dirs: {count:,}")

    def update_progress(self, value: int) -> None:
        """Update background indexing progress (0-100)."""
        self.progress_bar.setValue(max(0, min(100, value)))

    def update_theme(self) -> None:
        """Re-apply stylesheet when theme changes."""
        self._apply_stylesheet()
