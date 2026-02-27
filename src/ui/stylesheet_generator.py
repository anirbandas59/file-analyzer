#!/usr/bin/env python3
"""
File: src/ui/stylesheet_generator.py

PyQt6 Stylesheet Generator
Converts design tokens to PyQt6-compatible stylesheets.
Handles theme switching by regenerating stylesheets.
"""

from .design_tokens import (
    CurrentTheme, Spacing, BorderRadius, Typography, Transitions, Layout, colors
)


class StylesheetGenerator:
    """Generates PyQt6 stylesheets from design tokens."""

    @staticmethod
    def generate_global_stylesheet() -> str:
        """Generate global stylesheet for the entire application."""
        c = colors()
        return f"""
            * {{
                margin: 0;
                padding: 0;
                border: none;
            }}

            QWidget {{
                background-color: {c.surface_bg};
                color: {c.text_primary};
                font-family: {Typography.family_body};
                font-size: {Typography.size_body}px;
            }}

            QMainWindow {{
                background-color: {c.surface_bg};
            }}

            QLabel {{
                color: {c.text_primary};
                background-color: transparent;
            }}

            QPushButton {{
                background-color: {c.surface_base};
                border: 1px solid {c.surface_border};
                border-radius: {BorderRadius.md}px;
                padding: {Spacing.sp_2}px {Spacing.sp_4}px;
                color: {c.text_primary};
                font-weight: {Typography.weight_semibold};
                font-size: {Typography.size_label}px;
            }}

            QPushButton:hover {{
                background-color: {c.surface_hover};
            }}

            QPushButton:pressed {{
                background-color: {c.surface_active};
            }}

            QLineEdit {{
                background-color: {c.surface_raised};
                border: 1px solid {c.surface_border};
                border-radius: {BorderRadius.md}px;
                padding: {Spacing.sp_2}px {Spacing.sp_4}px;
                color: {c.text_primary};
            }}

            QLineEdit:focus {{
                border: 1px solid {c.accent_primary};
                background-color: {c.surface_raised};
            }}

            QComboBox {{
                background-color: {c.surface_raised};
                border: 1px solid {c.surface_border};
                border-radius: {BorderRadius.md}px;
                padding: {Spacing.sp_2}px {Spacing.sp_4}px;
                color: {c.text_primary};
            }}

            QComboBox:focus {{
                border: 1px solid {c.accent_primary};
            }}

            QTableWidget {{
                background-color: {c.surface_base};
                gridline-color: {c.surface_border_subtle};
                alternate-background-color: {c.surface_raised};
            }}

            QTableWidget::item {{
                padding: {Spacing.sp_3}px;
                border: none;
            }}

            QHeaderView::section {{
                background-color: {c.surface_base};
                color: {c.text_muted};
                padding: {Spacing.sp_3}px;
                border: none;
                border-bottom: 1px solid {c.surface_border};
            }}

            QScrollBar:vertical {{
                background-color: {c.surface_bg};
                width: 6px;
                border: none;
            }}

            QScrollBar::handle:vertical {{
                background-color: {c.surface_border};
                border-radius: 3px;
                min-height: 20px;
            }}

            QScrollBar::handle:vertical:hover {{
                background-color: {c.text_muted};
            }}

            QStatusBar {{
                background-color: {c.surface_base};
                color: {c.text_secondary};
                border-top: 1px solid {c.surface_border};
            }}
        """

    @staticmethod
    def button_primary() -> str:
        """Generate primary button stylesheet."""
        c = colors()
        return f"""
            QPushButton {{
                background-color: {c.accent_primary};
                color: #000000;
                border: none;
                border-radius: {BorderRadius.md}px;
                padding: {Spacing.sp_2}px {Spacing.sp_4}px;
                font-weight: {Typography.weight_semibold};
                font-size: {Typography.size_label}px;
            }}

            QPushButton:hover {{
                background-color: {c.accent_primary};
                opacity: 0.9;
            }}

            QPushButton:pressed {{
                background-color: {c.accent_primary_dark};
            }}
        """

    @staticmethod
    def button_icon(width: int = 36, height: int = 36) -> str:
        """Generate icon button stylesheet."""
        c = colors()
        return f"""
            QPushButton {{
                background-color: {c.surface_raised};
                border: 1px solid {c.surface_border};
                border-radius: {BorderRadius.md}px;
                min-width: {width}px;
                min-height: {height}px;
                max-width: {width}px;
                max-height: {height}px;
                padding: 0px;
                color: {c.text_secondary};
            }}

            QPushButton:hover {{
                background-color: {c.surface_hover};
                color: {c.text_primary};
            }}

            QPushButton:pressed {{
                background-color: {c.surface_active};
                color: {c.text_primary};
            }}
        """

    @staticmethod
    def card() -> str:
        """Generate card container stylesheet."""
        c = colors()
        return f"""
            QWidget {{
                background-color: {c.surface_base};
                border: 1px solid {c.surface_border};
                border-radius: {BorderRadius.lg}px;
            }}
        """

    @staticmethod
    def topbar() -> str:
        """Generate topbar stylesheet."""
        c = colors()
        return f"""
            QWidget {{
                background-color: {c.surface_base};
                border-bottom: 1px solid {c.surface_border};
            }}
        """

    @staticmethod
    def sidebar() -> str:
        """Generate sidebar stylesheet."""
        c = colors()
        return f"""
            QWidget {{
                background-color: {c.surface_base};
                border-right: 1px solid {c.surface_border};
            }}
        """

    @staticmethod
    def statusbar() -> str:
        """Generate statusbar stylesheet."""
        c = colors()
        return f"""
            QStatusBar {{
                background-color: {c.surface_base};
                border-top: 1px solid {c.surface_border};
                color: {c.text_secondary};
            }}

            QStatusBar::item {{
                border: none;
            }}
        """

    @staticmethod
    def nav_item_normal() -> str:
        """Generate normal nav item stylesheet."""
        c = colors()
        return f"""
            QWidget {{
                background-color: transparent;
                color: {c.text_secondary};
                border: none;
                border-left: 2px solid transparent;
                padding: {Spacing.sp_2}px {Spacing.sp_5}px;
            }}

            QWidget:hover {{
                background-color: {c.surface_raised};
                color: {c.text_primary};
            }}
        """

    @staticmethod
    def nav_item_active() -> str:
        """Generate active nav item stylesheet."""
        c = colors()
        return f"""
            QWidget {{
                background-color: {c.accent_primary_dim};
                color: {c.accent_primary};
                border-left: 2px solid {c.accent_primary};
                padding: {Spacing.sp_2}px {Spacing.sp_5}px;
            }}
        """

    @staticmethod
    def stat_card(color_type: str = "cyan") -> str:
        """Generate stat card stylesheet with colored top stripe."""
        c = colors()
        colors_map = {
            "cyan": c.accent_primary,
            "green": c.color_success,
            "orange": c.color_warning,
            "red": c.color_danger,
        }
        stripe_color = colors_map.get(color_type, c.accent_primary)

        return f"""
            QWidget {{
                background-color: {c.surface_base};
                border: 1px solid {c.surface_border};
                border-radius: {BorderRadius.lg}px;
                padding: {Spacing.sp_5}px;
            }}

            QWidget:hover {{
                border-color: {stripe_color};
            }}
        """

    @staticmethod
    def chip() -> str:
        """Generate filter chip stylesheet."""
        c = colors()
        return f"""
            QPushButton {{
                background-color: transparent;
                border: 1px solid {c.surface_border};
                border-radius: {BorderRadius.full}px;
                padding: 4px 10px;
                color: {c.text_secondary};
                font-size: {Typography.size_small}px;
                font-weight: {Typography.weight_medium};
            }}

            QPushButton:hover {{
                border-color: {c.text_muted};
                color: {c.text_primary};
            }}

            QPushButton:checked {{
                background-color: {c.accent_primary_dim};
                border-color: {c.accent_primary};
                color: {c.accent_primary};
            }}
        """

    @staticmethod
    def badge(badge_type: str = "danger") -> str:
        """Generate badge stylesheet."""
        c = colors()
        colors_map = {
            "danger": (c.color_danger, "#ffffff"),
            "warning": (c.color_warning, "#000000"),
            "success": (c.color_success, "#ffffff"),
            "info": (c.color_info, "#ffffff"),
        }
        bg_color, text_color = colors_map.get(badge_type, (c.color_danger, "#ffffff"))

        return f"""
            QLabel {{
                background-color: {bg_color};
                color: {text_color};
                border-radius: {BorderRadius.full}px;
                padding: 2px 6px;
                font-size: {Typography.size_tiny}px;
                font-weight: {Typography.weight_bold};
            }}
        """


def get_stylesheet_for_widget(widget_type: str, **kwargs) -> str:
    """Get stylesheet for a specific widget type."""
    generator = StylesheetGenerator()
    method_name = widget_type.lower()

    if hasattr(generator, method_name):
        method = getattr(generator, method_name)
        return method(**kwargs)
    else:
        raise ValueError(f"Unknown widget type: {widget_type}")
