#!/usr/bin/env python3
"""
File: src/ui/dialogs/progress_dialog.py

Progress Dialog for long-running operations (delete, archive, export)
"""

from PyQt6.QtWidgets import QDialog, QVBoxLayout, QLabel, QProgressBar, QPushButton
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt, pyqtSignal

from ..design_tokens import colors, Typography, Spacing


class ProgressDialog(QDialog):
    """Progress dialog for file operations."""

    cancelled = pyqtSignal()

    def __init__(
        self,
        title: str,
        message: str,
        total: int = 100,
        parent=None
    ):
        """
        Initialize progress dialog.

        Args:
            title: Dialog title
            message: Operation message
            total: Total items to process
            parent: Parent widget
        """
        super().__init__(parent)
        self.setWindowTitle(title)
        self.setMinimumWidth(400)
        self.setModal(True)
        self.setWindowFlags(Qt.WindowType.Dialog | Qt.WindowType.WindowTitleHint)

        self.total = total
        self._init_ui(title, message)

    def _init_ui(self, title: str, message: str) -> None:
        """Initialize UI."""
        layout = QVBoxLayout()
        layout.setSpacing(Spacing.sp_3)
        layout.setContentsMargins(Spacing.sp_4, Spacing.sp_4, Spacing.sp_4, Spacing.sp_4)

        # Title
        title_label = QLabel(title)
        title_font = QFont(Typography.family_display, Typography.size_section)
        title_font.setBold(True)
        title_label.setFont(title_font)
        title_label.setStyleSheet(f"color: {colors().text_primary};")
        layout.addWidget(title_label)

        # Message
        self.message_label = QLabel(message)
        msg_font = QFont(Typography.family_body, Typography.size_body)
        self.message_label.setFont(msg_font)
        self.message_label.setStyleSheet(f"color: {colors().text_secondary};")
        self.message_label.setWordWrap(True)
        layout.addWidget(self.message_label)

        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setMinimum(0)
        self.progress_bar.setMaximum(self.total)
        self.progress_bar.setValue(0)
        self.progress_bar.setStyleSheet(self._get_progress_style())
        layout.addWidget(self.progress_bar)

        # Status label (shows current item)
        self.status_label = QLabel("Starting...")
        status_font = QFont(Typography.family_body, Typography.size_label)
        self.status_label.setFont(status_font)
        self.status_label.setStyleSheet(f"color: {colors().text_secondary};")
        layout.addWidget(self.status_label)

        # Cancel button
        cancel_btn = QPushButton("Cancel")
        cancel_btn.setMinimumWidth(100)
        cancel_btn.setStyleSheet(self._get_button_style())
        cancel_btn.clicked.connect(self._on_cancel)
        layout.addWidget(cancel_btn)

        self.setLayout(layout)

    def _get_progress_style(self) -> str:
        """Get progress bar stylesheet."""
        return f"""
            QProgressBar {{
                border: 1px solid {colors().surface_border};
                border-radius: 4px;
                background-color: {colors().surface_overlay};
                text-align: center;
                height: 24px;
            }}
            QProgressBar::chunk {{
                background-color: #00d4ff;
                border-radius: 2px;
            }}
        """

    def _get_button_style(self) -> str:
        """Get button stylesheet."""
        return f"""
            QPushButton {{
                background-color: {colors().surface_raised};
                color: {colors().text_primary};
                border: 1px solid {colors().surface_border};
                border-radius: 4px;
                padding: {Spacing.sp_2}px {Spacing.sp_3}px;
            }}
            QPushButton:hover {{
                background-color: {colors().surface_hover};
            }}
            QPushButton:pressed {{
                background-color: {colors().surface_active};
            }}
        """

    def set_progress(self, current: int, total: int = None, message: str = None) -> None:
        """
        Update progress.

        Args:
            current: Current item number
            total: Total items (optional, updates max)
            message: Status message (optional)
        """
        if total is not None:
            self.progress_bar.setMaximum(total)
            self.total = total

        self.progress_bar.setValue(current)

        if message:
            self.status_label.setText(message)
        else:
            self.status_label.setText(f"Processing {current} of {self.total}...")

    def set_message(self, message: str) -> None:
        """Update main message."""
        self.message_label.setText(message)

    def _on_cancel(self) -> None:
        """Handle cancel button click."""
        self.cancelled.emit()
        self.reject()

    def closeEvent(self, event):
        """Handle close event."""
        self.cancelled.emit()
        super().closeEvent(event)
