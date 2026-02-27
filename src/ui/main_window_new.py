#!/usr/bin/env python3
"""
File: src/ui/main_window_new.py

New MainWindow Implementation - Phase 3
Implements the 3×2 grid layout:
  - Topbar (56px, full width)
  - Sidebar (220px) + Main Content (flex)
  - Statusbar (36px, full width)
"""

from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QSplitter,
    QStackedWidget, QStatusBar
)
from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QIcon

from ..utils.logger import logger
from ..utils.settings import settings
from .design_tokens import Layout, CurrentTheme
from .stylesheet_generator import StylesheetGenerator
from .components.topbar import TopBar
from .components.sidebar import Sidebar
from .components.statusbar import StatusBar as StatusBarWidget
from .pages import (
    FilesPage, LargeFilesPage, DuplicatesPage,
    AgeAnalysisPage, ChartsPage, ExportPage
)


class MainWindow(QMainWindow):
    """
    Main application window with grid layout:
    - Topbar at top
    - Sidebar (left) + Main content (right)
    - Statusbar at bottom
    """

    def __init__(self):
        super().__init__()
        logger.info("Initializing MainWindow (Phase 3)")

        # Window setup
        self.setWindowTitle("File Analyzer")
        self.setWindowIcon(QIcon(":/icons/app_icon.png"))  # TODO: Add icon

        # Load theme from settings
        saved_theme = settings.get_theme()
        CurrentTheme.set_theme(saved_theme)
        logger.info(f"Applied theme: {saved_theme}")

        # Apply global stylesheet
        self._apply_global_stylesheet()

        # Create central widget with main layout
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)

        main_layout = QVBoxLayout(self.central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # ====== TOP SECTION: TOPBAR ======
        self.topbar = TopBar()
        main_layout.addWidget(self.topbar, 0)

        # ====== MIDDLE SECTION: SIDEBAR + MAIN CONTENT ======
        middle_widget = QWidget()
        middle_layout = QHBoxLayout(middle_widget)
        middle_layout.setContentsMargins(0, 0, 0, 0)
        middle_layout.setSpacing(0)

        # Sidebar
        self.sidebar = Sidebar()
        self.sidebar.setFixedWidth(Layout.sidebar_width)
        middle_layout.addWidget(self.sidebar, 0)

        # Main content area (QStackedWidget for multiple pages)
        self.content_stack = QStackedWidget()
        middle_layout.addWidget(self.content_stack, 1)

        main_layout.addWidget(middle_widget, 1)

        # ====== BOTTOM SECTION: STATUSBAR ======
        self.status_widget = StatusBarWidget()
        main_layout.addWidget(self.status_widget, 0)

        # ====== CREATE ALL PAGES ======
        self._pages = [
            FilesPage(),
            LargeFilesPage(),
            DuplicatesPage(),
            AgeAnalysisPage(),
            ChartsPage(),
            ExportPage(),
        ]

        for page in self._pages:
            self.content_stack.addWidget(page)

        self.content_stack.setCurrentIndex(0)
        logger.info("All 6 pages loaded into content stack")

        # ====== CONNECT SIGNALS ======
        self.sidebar.nav_clicked.connect(self._on_nav_clicked)
        self.topbar.theme_toggle_clicked.connect(self._on_theme_toggle)
        self.topbar.scan_clicked.connect(self._on_scan_clicked)

        # Restore window geometry
        self._restore_window_geometry()

        logger.info("MainWindow initialization complete")

    def _apply_global_stylesheet(self) -> None:
        """Apply global stylesheet to the application."""
        generator = StylesheetGenerator()
        stylesheet = generator.generate_global_stylesheet()
        self.setStyleSheet(stylesheet)
        logger.debug("Global stylesheet applied")

    def _restore_window_geometry(self) -> None:
        """Restore window size and position from settings."""
        geometry = settings.get_window_geometry()
        self.resize(geometry["width"], geometry["height"])
        self.move(geometry["x"], geometry["y"])

        if geometry.get("maximized", False):
            self.showMaximized()
        else:
            self.show()

        logger.debug(f"Window geometry restored: {geometry}")

    def set_content_widget(self, page_index: int, widget: QWidget) -> None:
        """Add or update a content page in the stacked widget."""
        if page_index < self.content_stack.count():
            # Replace existing widget
            old_widget = self.content_stack.widget(page_index)
            if old_widget:
                self.content_stack.removeWidget(old_widget)
            self.content_stack.insertWidget(page_index, widget)
        else:
            # Add new widget
            self.content_stack.addWidget(widget)

    def show_content_page(self, page_index: int) -> None:
        """Show a specific content page."""
        if 0 <= page_index < self.content_stack.count():
            self.content_stack.setCurrentIndex(page_index)
            logger.debug(f"Content page switched to index {page_index}")

    def update_status(self, message: str) -> None:
        """Update status bar message."""
        self.status_widget.set_status(message)

    def set_theme(self, theme_name: str) -> None:
        """Switch theme (dark/light)."""
        logger.info(f"Switching theme to: {theme_name}")
        CurrentTheme.set_theme(theme_name)
        settings.set_theme(theme_name)
        settings.save()

        # Re-apply stylesheets to all components
        self._apply_global_stylesheet()
        self.topbar.update_theme()
        self.sidebar.update_theme()
        self.status_widget.update_theme()

        # Update theme for all pages
        for page in self._pages:
            page.update_theme()

        logger.info(f"Theme switched to: {theme_name}")

    def _on_nav_clicked(self, page_index: int) -> None:
        """Handle sidebar navigation click."""
        self.show_content_page(page_index)
        logger.debug(f"Navigated to page {page_index}")

    def _on_theme_toggle(self) -> None:
        """Handle theme toggle button click."""
        current_theme = settings.get_theme()
        new_theme = "light" if current_theme == "dark" else "dark"
        self.set_theme(new_theme)

    def _on_scan_clicked(self) -> None:
        """Handle scan button click."""
        from PyQt6.QtWidgets import QFileDialog
        from .file_table import ScannerThread

        path = QFileDialog.getExistingDirectory(self, "Select Directory to Scan")
        if not path:
            return

        logger.info(f"Starting scan of: {path}")
        self.status_widget.set_status("Scanning...", "scanning")
        self._scanner = ScannerThread(path, full_scan=True)
        self._scanner.files_ready.connect(self._on_files_ready)
        self._scanner.start()

    def _on_files_ready(self, files: list, total_size: int, scan_time: float) -> None:
        """Handle scan completion and update all UI components."""
        self._current_files = files
        logger.info(f"Scan complete: {len(files):,} files in {scan_time:.1f}s")

        # Update FilesPage (stat cards + table)
        files_page = self._pages[0]
        if hasattr(files_page, 'update_files'):
            files_page.update_files(files, total_size)

        # Update sidebar stats
        self.sidebar.update_stats(len(files), total_size, 0)

        # Update status bar
        self.status_widget.set_status(f"Ready — {len(files):,} files in {scan_time:.1f}s", "ready")

        logger.info("UI updated with scan results")

    def closeEvent(self, event):
        """Handle window close event - save geometry."""
        if not self.isMaximized():
            geo = self.geometry()
            settings.set_window_geometry(
                geo.width(), geo.height(),
                geo.x(), geo.y(),
                False
            )
        else:
            settings.set("window.maximized", True)
        settings.save()

        logger.info("Application closing")
        event.accept()
