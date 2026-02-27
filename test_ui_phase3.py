#!/usr/bin/env python3
"""
Test script for Phase 3 UI rebuild
Tests: TopBar + Sidebar + 6 Pages + StatusBar
All pages with dummy data and interactive components
"""

import sys
from PyQt6.QtWidgets import QApplication

from src.ui.main_window_new import MainWindow
from src.utils.logger import logger


def main():
    """Run the Phase 3 UI test."""
    try:
        logger.info("=" * 60)
        logger.info("Starting Phase 3 UI Test - Complete Implementation")
        logger.info("=" * 60)

        # Create Qt application
        app = QApplication(sys.argv)
        app.setApplicationName("File Analyzer - Phase 3b Complete")
        app.setStyle("Fusion")

        # Create and show main window
        logger.info("Creating MainWindow...")
        window = MainWindow()
        window.resize(1400, 900)

        page_info = [
            "📄 Files - Stat cards, filter chips, file table",
            "📦 Large Files - Threshold control, file list",
            "🔄 Duplicates - SHA-256 groups, batch selection",
            "📅 Age Analysis - 5 categories (Recent/Active/Stale/Archive/Old)",
            "📊 Charts - 4 visualizations (Pie/Bar/Treemap/Age)",
            "💾 Export - CSV/JSON/HTML formats with options",
        ]

        logger.info(f"✓ MainWindow created with {window.content_stack.count()} pages:")
        for i, info in enumerate(page_info):
            logger.info(f"  {i} - {info}")

        window.show()

        logger.info("")
        logger.info("🎨 UI Ready! Test the following:")
        logger.info("  • Click sidebar items to switch pages")
        logger.info("  • Toggle theme with button in top-right")
        logger.info("  • Interact with filter chips, checkboxes, buttons")
        logger.info("  • Observe stat cards, tables, and visualizations")
        logger.info("")

        # Run event loop
        exit_code = app.exec()
        logger.info(f"✓ Application exited with code: {exit_code}")
        return exit_code

    except Exception as e:
        logger.critical("✗ Fatal error in Phase 3 test", str(e), exc_info=True)
        return 1


if __name__ == "__main__":
    sys.exit(main())
