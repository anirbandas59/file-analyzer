#!/usr/bin/env python3
"""
File: src/ui/pages/export_page.py

Export Page
Export file analysis data in multiple formats
"""

from PyQt6.QtWidgets import QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QCheckBox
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

        # Initialize state
        self._current_files = []
        self._format_cards = {}
        self._option_checkboxes = {}
        self.selected_format = "CSV"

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
            card.clicked.connect(lambda checked, fmt=title: self._on_format_selected(fmt))
            self._format_cards[title] = card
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
            ("hashes", "Include file hashes (SHA-256)"),
            ("paths", "Include file paths"),
            ("timestamps", "Include timestamps"),
            ("mimetypes", "Include MIME types"),
        ]

        for opt_key, opt_text in opt_items:
            opt_layout = QHBoxLayout()
            checkbox = QCheckBox()
            checkbox.setChecked(True)
            self._option_checkboxes[opt_key] = checkbox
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

        self.export_btn = QPushButton("Export Now")
        self.export_btn.setMinimumWidth(150)
        self.export_btn.setStyleSheet(StylesheetGenerator.button_primary())
        self.export_btn.clicked.connect(self._on_export_clicked)
        self.export_btn.setEnabled(False)
        export_btn_layout.addWidget(self.export_btn)

        self.content_layout.addLayout(export_btn_layout, 0)
        self.content_layout.addStretch(1)

    def _on_format_selected(self, format_name: str) -> None:
        """Handle format selection."""
        self.selected_format = format_name

    def _on_export_clicked(self) -> None:
        """Handle export button click."""
        from PyQt6.QtWidgets import QFileDialog
        import csv
        import json

        if not self._current_files:
            return

        ext_map = {"CSV": "csv", "JSON": "json", "HTML": "html"}
        ext = ext_map.get(self.selected_format, "csv")
        path, _ = QFileDialog.getSaveFileName(
            self, "Save Export", "", f"{self.selected_format} (*.{ext})"
        )
        if not path:
            return

        try:
            if self.selected_format == "CSV":
                self._export_csv(path)
            elif self.selected_format == "JSON":
                self._export_json(path)
            elif self.selected_format == "HTML":
                self._export_html(path)
        except Exception as e:
            from ...utils.logger import logger
            logger.error(f"Export failed: {str(e)}")

    def _export_csv(self, path: str) -> None:
        """Export data as CSV."""
        import csv
        from ...utils.file_utils import format_size

        with open(path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            headers = ['Name', 'Path', 'Size', 'Type', 'Modified']
            if self._option_checkboxes['hashes'].isChecked():
                headers.append('SHA-256')
            if self._option_checkboxes['mimetypes'].isChecked():
                headers.append('MIME Type')
            writer.writerow(headers)

            for file in self._current_files:
                row = [
                    file.get('name', ''),
                    file.get('path', ''),
                    format_size(file.get('size', 0)),
                    file.get('type', ''),
                    str(file.get('modified', ''))
                ]
                if self._option_checkboxes['hashes'].isChecked():
                    row.append(file.get('hash_sha256', 'N/A')[:16] + '...' if file.get('hash_sha256') else 'N/A')
                if self._option_checkboxes['mimetypes'].isChecked():
                    row.append(file.get('mime_type', 'N/A'))
                writer.writerow(row)

    def _export_json(self, path: str) -> None:
        """Export data as JSON."""
        import json

        data = {
            "export_format": "file_analysis",
            "file_count": len(self._current_files),
            "files": []
        }

        for file in self._current_files:
            file_entry = {
                'name': file.get('name', ''),
                'path': file.get('path', ''),
                'size': file.get('size', 0),
                'type': file.get('type', '')
            }
            if self._option_checkboxes['timestamps'].isChecked():
                file_entry['modified'] = str(file.get('modified', ''))
            if self._option_checkboxes['hashes'].isChecked():
                file_entry['hash_sha256'] = file.get('hash_sha256', 'N/A')
            data['files'].append(file_entry)

        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2)

    def _export_html(self, path: str) -> None:
        """Export data as HTML."""
        from ...utils.file_utils import format_size

        html = f"""
        <html>
        <head>
            <title>File Analysis Export</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 20px; }}
                table {{ border-collapse: collapse; width: 100%; }}
                th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
                th {{ background-color: #4CAF50; color: white; }}
                tr:nth-child(even) {{ background-color: #f2f2f2; }}
            </style>
        </head>
        <body>
            <h1>File Analysis Export</h1>
            <p>Total Files: {len(self._current_files):,}</p>
            <table>
                <tr>
                    <th>Name</th>
                    <th>Path</th>
                    <th>Size</th>
                    <th>Type</th>
                </tr>
        """

        for file in self._current_files:
            html += f"""
                <tr>
                    <td>{file.get('name', '')}</td>
                    <td>{file.get('path', '')}</td>
                    <td>{format_size(file.get('size', 0))}</td>
                    <td>{file.get('type', '')}</td>
                </tr>
            """

        html += """
            </table>
        </body>
        </html>
        """

        with open(path, 'w', encoding='utf-8') as f:
            f.write(html)

    def update_files(self, files: list) -> None:
        """Update page with real file data from scan."""
        self._current_files = files
        self.export_btn.setEnabled(bool(files))
