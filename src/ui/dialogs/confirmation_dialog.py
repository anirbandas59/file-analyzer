#!/usr/bin/env python3
"""
File: src/ui/dialogs/confirmation_dialog.py

Confirmation Dialog for destructive operations (delete, archive, etc.)
"""

from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QTextEdit
)
from PyQt6.QtGui import QFont, QPixmap
from PyQt6.QtCore import Qt, pyqtSignal

from ..design_tokens import colors, Typography, Spacing


class ConfirmationDialog(QDialog):
    """Confirmation dialog for destructive operations."""

    confirmed = pyqtSignal()
    cancelled = pyqtSignal()

    def __init__(
        self,
        title: str,
        message: str,
        details: list[str],
        action_label: str = "Delete",
        is_destructive: bool = True,
        parent=None
    ):
        """
        Initialize confirmation dialog.

        Args:
            title: Dialog title
            message: Main message text
            details: List of items to be deleted/archived
            action_label: Button label (Delete, Archive, etc.)
            is_destructive: If True, button is red; if False, blue
            parent: Parent widget
        """
        super().__init__(parent)
        self.setWindowTitle(title)
        self.setMinimumWidth(500)
        self.setModal(True)

        self.is_destructive = is_destructive
        self._init_ui(title, message, details, action_label)

    def _init_ui(self, title: str, message: str, details: list[str], action_label: str) -> None:
        """Initialize UI."""
        layout = QVBoxLayout()
        layout.setSpacing(Spacing.sp_4)
        layout.setContentsMargins(Spacing.sp_4, Spacing.sp_4, Spacing.sp_4, Spacing.sp_4)

        # Title
        title_label = QLabel(title)
        title_font = QFont(Typography.family_display, Typography.size_title)
        title_font.setBold(True)
        title_label.setFont(title_font)
        title_label.setStyleSheet(f"color: {colors().text_primary};")
        layout.addWidget(title_label)

        # Message
        msg_label = QLabel(message)
        msg_font = QFont(Typography.family_body, Typography.size_body)
        msg_label.setFont(msg_font)
        msg_label.setStyleSheet(f"color: {colors().text_secondary};")
        msg_label.setWordWrap(True)
        layout.addWidget(msg_label)

        # Details
        if details:
            details_label = QLabel(f"Items to {action_label.lower()}:")
            details_font = QFont(Typography.family_body, Typography.size_label)
            details_label.setFont(details_font)
            details_label.setStyleSheet(f"color: {colors().text_primary};")
            layout.addWidget(details_label)

            details_text = QTextEdit()
            details_text.setReadOnly(True)
            details_text.setPlainText("\n".join(details))
            details_text.setMaximumHeight(200)
            details_font = QFont(Typography.family_mono, Typography.size_tiny)
            details_text.setFont(details_font)
            details_text.setStyleSheet(
                f"""
                QTextEdit {{
                    background-color: {colors().surface_overlay};
                    border: 1px solid {colors().surface_border};
                    border-radius: 4px;
                    color: {colors().text_secondary};
                    padding: {Spacing.sp_2}px;
                }}
                """
            )
            layout.addWidget(details_text)

        layout.addStretch(1)

        # Buttons
        button_layout = QHBoxLayout()
        button_layout.setSpacing(Spacing.sp_3)

        cancel_btn = QPushButton("Cancel")
        cancel_btn.setMinimumWidth(100)
        cancel_btn.setStyleSheet(self._get_button_style(False))
        cancel_btn.clicked.connect(self._on_cancel)
        button_layout.addWidget(cancel_btn)

        action_btn = QPushButton(action_label)
        action_btn.setMinimumWidth(100)
        action_btn.setStyleSheet(self._get_button_style(True))
        action_btn.clicked.connect(self._on_confirm)
        button_layout.addWidget(action_btn)

        layout.addLayout(button_layout)

        self.setLayout(layout)

    def _get_button_style(self, is_action: bool) -> str:
        """Get button stylesheet."""
        if is_action and self.is_destructive:
            # Red for destructive actions
            return f"""
                QPushButton {{
                    background-color: #EF4444;
                    color: white;
                    border: none;
                    border-radius: 4px;
                    padding: {Spacing.sp_2}px {Spacing.sp_3}px;
                    font-weight: bold;
                }}
                QPushButton:hover {{
                    background-color: #DC2626;
                }}
                QPushButton:pressed {{
                    background-color: #B91C1C;
                }}
            """
        else:
            # Blue for secondary action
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

    def _on_confirm(self) -> None:
        """Handle confirm button click."""
        self.confirmed.emit()
        self.accept()

    def _on_cancel(self) -> None:
        """Handle cancel button click."""
        self.cancelled.emit()
        self.reject()
