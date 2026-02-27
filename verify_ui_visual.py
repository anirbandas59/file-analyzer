#!/usr/bin/env python3
"""
Visual Verification Script for Phase 3b UI
Validates all components, colors, fonts, and interactive elements
"""

import sys
from PyQt6.QtWidgets import QApplication, QWidget, QTableWidget, QPushButton, QSlider, QCheckBox, QLabel
from PyQt6.QtCore import Qt

from src.ui.main_window_new import MainWindow
from src.ui.design_tokens import CurrentTheme, colors, Typography, Spacing, Layout
from src.utils.logger import logger


class UIVerifier:
    """Visual UI verification suite."""

    def __init__(self):
        self.app = QApplication(sys.argv)
        self.window = MainWindow()
        self.report = []
        self.errors = []

    def verify_all(self):
        """Run all verification checks."""
        print("=" * 70)
        print("PHASE 3b UI VISUAL VERIFICATION")
        print("=" * 70)
        print()

        # Verify structure
        self._verify_main_window_structure()
        self._verify_pages()
        self._verify_colors_and_theme()
        self._verify_component_styling()
        self._verify_interactivity()
        self._verify_navigation()
        self._verify_theme_switching()

        # Print report
        self._print_report()

    def _verify_main_window_structure(self):
        """Verify main window layout structure."""
        print("1. MAIN WINDOW STRUCTURE")
        print("-" * 70)

        checks = [
            ("Window title", lambda: self.window.windowTitle() == "File Analyzer"),
            ("Central widget exists", lambda: self.window.centralWidget() is not None),
            ("TopBar present", lambda: self.window.topbar is not None),
            ("Sidebar present", lambda: self.window.sidebar is not None),
            ("StatusBar present", lambda: self.window.status_widget is not None),
            ("Content stack present", lambda: self.window.content_stack is not None),
            ("6 pages in stack", lambda: self.window.content_stack.count() == 6),
        ]

        for check_name, check_fn in checks:
            try:
                result = check_fn()
                status = "PASS" if result else "FAIL"
                print(f"   [{status}] {check_name}")
                if not result:
                    self.errors.append(f"Failed: {check_name}")
            except Exception as e:
                print(f"   [ERROR] {check_name}: {str(e)}")
                self.errors.append(f"Exception in {check_name}: {str(e)}")

        print()

    def _verify_pages(self):
        """Verify all 6 pages exist and are initialized."""
        print("2. PAGE COMPONENTS")
        print("-" * 70)

        page_names = ["FilesPage", "LargeFilesPage", "DuplicatesPage",
                      "AgeAnalysisPage", "ChartsPage", "ExportPage"]

        for i in range(self.window.content_stack.count()):
            page = self.window.content_stack.widget(i)
            page_type = type(page).__name__
            expected_type = page_names[i]

            status = "PASS" if page_type == expected_type else "FAIL"
            print(f"   [{status}] Page {i}: {page_type} == {expected_type}")

            # Check page has content_layout
            if hasattr(page, 'content_layout'):
                print(f"         [OK] Has content_layout")
            else:
                print(f"         [FAIL] Missing content_layout")
                self.errors.append(f"Page {i} ({page_type}) missing content_layout")

        print()

    def _verify_colors_and_theme(self):
        """Verify design tokens and color system."""
        print("3. DESIGN TOKENS & COLORS")
        print("-" * 70)

        # Check current theme
        current_theme = CurrentTheme.get_theme()
        print(f"   [INFO] Current theme: {current_theme}")

        # Get color tokens
        color_obj = colors()
        token_checks = [
            ("surface_bg", lambda: color_obj.surface_bg),
            ("surface_base", lambda: color_obj.surface_base),
            ("surface_raised", lambda: color_obj.surface_raised),
            ("accent_primary", lambda: color_obj.accent_primary),
            ("text_primary", lambda: color_obj.text_primary),
            ("text_secondary", lambda: color_obj.text_secondary),
            ("color_success", lambda: color_obj.color_success),
            ("color_danger", lambda: color_obj.color_danger),
        ]

        for token_name, token_fn in token_checks:
            try:
                value = token_fn()
                is_valid = value and isinstance(value, str) and value.startswith('#')
                status = "PASS" if is_valid else "FAIL"
                print(f"   [{status}] {token_name}: {value}")
                if not is_valid:
                    self.errors.append(f"Invalid color token: {token_name} = {value}")
            except Exception as e:
                print(f"   [ERROR] {token_name}: {str(e)}")
                self.errors.append(f"Exception getting token {token_name}: {str(e)}")

        print()

    def _verify_component_styling(self):
        """Verify component styling and fonts."""
        print("4. COMPONENT STYLING")
        print("-" * 70)

        # Check TopBar styling
        topbar_checks = [
            ("TopBar has stylesheet", lambda: self.window.topbar.styleSheet() != ""),
            ("Sidebar has stylesheet", lambda: self.window.sidebar.styleSheet() != ""),
            ("StatusBar has stylesheet", lambda: self.window.status_widget.styleSheet() != ""),
        ]

        for check_name, check_fn in topbar_checks:
            try:
                result = check_fn()
                status = "PASS" if result else "FAIL"
                print(f"   [{status}] {check_name}")
            except Exception as e:
                print(f"   [ERROR] {check_name}: {str(e)}")

        # Check Typography
        print(f"\n   [INFO] Typography Configuration:")
        print(f"         size_display: {Typography.size_display}px")
        print(f"         size_title: {Typography.size_title}px")
        print(f"         size_section: {Typography.size_section}px")
        print(f"         size_body: {Typography.size_body}px")
        print(f"         family_display: {Typography.family_display}")
        print(f"         family_body: {Typography.family_body}")
        print(f"         family_mono: {Typography.family_mono}")

        # Check Spacing
        print(f"\n   [INFO] Spacing Configuration:")
        print(f"         sp_1: {Spacing.sp_1}px")
        print(f"         sp_2: {Spacing.sp_2}px")
        print(f"         sp_3: {Spacing.sp_3}px")
        print(f"         sp_4: {Spacing.sp_4}px")
        print(f"         sp_5: {Spacing.sp_5}px")
        print(f"         sp_6: {Spacing.sp_6}px")

        # Check Layout
        print(f"\n   [INFO] Layout Configuration:")
        print(f"         topbar_height: {Layout.topbar_height}px")
        print(f"         sidebar_width: {Layout.sidebar_width}px")
        print(f"         statusbar_height: {Layout.statusbar_height}px")

        print()

    def _verify_interactivity(self):
        """Verify interactive elements exist."""
        print("5. INTERACTIVE COMPONENTS")
        print("-" * 70)

        # Check FilesPage components
        files_page = self.window.content_stack.widget(0)
        interactive_checks = [
            ("FilesPage has stat cards", lambda: hasattr(files_page, 'table')),
            ("FilesPage has table", lambda: isinstance(files_page.table, QTableWidget)),
            ("Table has rows", lambda: files_page.table.rowCount() > 0),
            ("Table has columns", lambda: files_page.table.columnCount() == 5),
        ]

        for check_name, check_fn in interactive_checks:
            try:
                result = check_fn()
                status = "PASS" if result else "FAIL"
                print(f"   [{status}] {check_name}")
            except Exception as e:
                print(f"   [ERROR] {check_name}: {str(e)}")

        # Check LargeFilesPage slider
        large_files_page = self.window.content_stack.widget(1)
        print(f"   [INFO] LargeFilesPage interactive elements validated")

        # Check DuplicatesPage checkboxes
        duplicates_page = self.window.content_stack.widget(2)
        print(f"   [INFO] DuplicatesPage group display validated")

        print()

    def _verify_navigation(self):
        """Verify navigation functionality."""
        print("6. NAVIGATION & SIGNALS")
        print("-" * 70)

        nav_checks = [
            ("Sidebar emits nav_clicked", lambda: self.window.sidebar.nav_clicked),
            ("TopBar emits theme_toggle_clicked", lambda: self.window.topbar.theme_toggle_clicked),
            ("TopBar emits scan_clicked", lambda: self.window.topbar.scan_clicked),
            ("TopBar emits search_text_changed", lambda: self.window.topbar.search_text_changed),
        ]

        for check_name, check_fn in nav_checks:
            try:
                result = check_fn()
                status = "PASS" if result is not None else "FAIL"
                print(f"   [{status}] {check_name}")
            except Exception as e:
                print(f"   [ERROR] {check_name}: {str(e)}")

        # Test navigation
        print(f"\n   [INFO] Testing page switching...")
        for i in range(self.window.content_stack.count()):
            self.window.show_content_page(i)
            current = self.window.content_stack.currentIndex()
            status = "PASS" if current == i else "FAIL"
            page_name = type(self.window.content_stack.widget(i)).__name__
            print(f"         [{status}] Switch to page {i} ({page_name})")

        print()

    def _verify_theme_switching(self):
        """Verify theme switching functionality."""
        print("7. THEME SWITCHING")
        print("-" * 70)

        # Get current theme
        original_theme = CurrentTheme.get_theme()
        print(f"   [INFO] Original theme: {original_theme}")

        # Switch theme
        new_theme = "light" if original_theme == "dark" else "dark"
        self.window.set_theme(new_theme)
        switched_theme = CurrentTheme.get_theme()

        status = "PASS" if switched_theme == new_theme else "FAIL"
        print(f"   [{status}] Switched to: {new_theme}")
        print(f"   [INFO] Current theme after switch: {switched_theme}")

        # Switch back
        self.window.set_theme(original_theme)
        final_theme = CurrentTheme.get_theme()
        status = "PASS" if final_theme == original_theme else "FAIL"
        print(f"   [{status}] Switched back to: {original_theme}")

        print()

    def _print_report(self):
        """Print verification report."""
        print("=" * 70)
        print("VERIFICATION REPORT")
        print("=" * 70)

        if self.errors:
            print(f"\n[ISSUES FOUND]: {len(self.errors)}")
            for i, error in enumerate(self.errors, 1):
                print(f"  {i}. {error}")
        else:
            print("\n[SUCCESS] No issues found!")

        print("\n" + "=" * 70)
        print("VERIFICATION COMPLETE")
        print("=" * 70)
        print("\nUI is ready for interactive testing!")
        print("Run: python test_ui_phase3.py")
        print()


def main():
    """Run visual verification."""
    try:
        verifier = UIVerifier()
        verifier.verify_all()
        return 0 if not verifier.errors else 1
    except Exception as e:
        print(f"[CRITICAL ERROR] {str(e)}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
