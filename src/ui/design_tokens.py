#!/usr/bin/env python3
"""
File: src/ui/design_tokens.py

Design System Tokens for File Analyzer
Provides PyQt6 color constants, spacing, and stylesheet generation.
Supports dark and light themes via token swapping.
"""

from PyQt6.QtGui import QColor
from dataclasses import dataclass
from typing import Dict


@dataclass
class ColorTokens:
    """Color tokens for a single theme."""

    # Surfaces
    surface_bg: str           # App background
    surface_base: str         # Base surface (panels, cards)
    surface_raised: str       # Slightly raised
    surface_overlay: str      # Modal/overlay background
    surface_hover: str        # Hover state
    surface_active: str       # Active/pressed state
    surface_border: str       # Default border
    surface_border_subtle: str  # Subtle border

    # Accent (primary interactive color)
    accent_primary: str       # Main accent (cyan/teal)
    accent_primary_dim: str   # Accent background dim
    accent_primary_glow: str  # Accent glow effect
    accent_primary_dark: str  # Darker accent

    # Semantic colors
    color_success: str        # Green
    color_success_dim: str
    color_warning: str        # Amber
    color_warning_dim: str
    color_danger: str         # Red
    color_danger_dim: str
    color_info: str           # Purple
    color_info_dim: str
    color_orange: str         # Secondary orange
    color_orange_dim: str

    # Text
    text_primary: str         # Main text
    text_secondary: str       # Secondary text
    text_muted: str           # Muted/disabled text
    text_link: str            # Link color

    # Shadows
    shadow_sm: str            # Small shadow
    shadow_md: str            # Medium shadow
    shadow_lg: str            # Large shadow
    shadow_glow: str          # Glow shadow


class DarkTheme:
    """Dark theme token set."""

    tokens = ColorTokens(
        # Surfaces
        surface_bg="#0d1117",
        surface_base="#161b22",
        surface_raised="#1c2128",
        surface_overlay="#212830",
        surface_hover="#262e38",
        surface_active="#2d3748",
        surface_border="#30363d",
        surface_border_subtle="#21262d",

        # Accent
        accent_primary="#00d4ff",
        accent_primary_dim="rgba(0, 212, 255, 0.12)",
        accent_primary_glow="rgba(0, 212, 255, 0.25)",
        accent_primary_dark="#0091b5",

        # Semantic
        color_success="#39d353",
        color_success_dim="rgba(57, 211, 83, 0.12)",
        color_warning="#f0a500",
        color_warning_dim="rgba(240, 165, 0, 0.12)",
        color_danger="#ff4757",
        color_danger_dim="rgba(255, 71, 87, 0.12)",
        color_info="#a78bfa",
        color_info_dim="rgba(167, 139, 250, 0.12)",
        color_orange="#ff7043",
        color_orange_dim="rgba(255, 112, 67, 0.12)",

        # Text
        text_primary="#e6edf3",
        text_secondary="#7d8590",
        text_muted="#484f58",
        text_link="#00d4ff",

        # Shadows
        shadow_sm="0 1px 3px rgba(0,0,0,0.4)",
        shadow_md="0 4px 16px rgba(0,0,0,0.5)",
        shadow_lg="0 8px 32px rgba(0,0,0,0.6)",
        shadow_glow="0 0 24px rgba(0, 212, 255, 0.2)",
    )


class LightTheme:
    """Light theme token set."""

    tokens = ColorTokens(
        # Surfaces
        surface_bg="#f3f4f6",
        surface_base="#ffffff",
        surface_raised="#f9fafb",
        surface_overlay="#f3f4f6",
        surface_hover="#e5e7eb",
        surface_active="#d1d5db",
        surface_border="#e5e7eb",
        surface_border_subtle="#f3f4f6",

        # Accent (teal replaces cyan)
        accent_primary="#0891b2",
        accent_primary_dim="rgba(8, 145, 178, 0.08)",
        accent_primary_glow="rgba(8, 145, 178, 0.15)",
        accent_primary_dark="#0571a6",

        # Semantic (same across themes)
        color_success="#39d353",
        color_success_dim="rgba(57, 211, 83, 0.12)",
        color_warning="#f0a500",
        color_warning_dim="rgba(240, 165, 0, 0.12)",
        color_danger="#ff4757",
        color_danger_dim="rgba(255, 71, 87, 0.12)",
        color_info="#a78bfa",
        color_info_dim="rgba(167, 139, 250, 0.12)",
        color_orange="#ff7043",
        color_orange_dim="rgba(255, 112, 67, 0.12)",

        # Text
        text_primary="#111827",
        text_secondary="#4b5563",
        text_muted="#9ca3af",
        text_link="#0891b2",

        # Shadows (lighter)
        shadow_sm="0 1px 3px rgba(0,0,0,0.08)",
        shadow_md="0 4px 16px rgba(0,0,0,0.1)",
        shadow_lg="0 8px 32px rgba(0,0,0,0.12)",
        shadow_glow="0 0 24px rgba(8, 145, 178, 0.15)",
    )


class Spacing:
    """Spacing scale constants."""
    sp_1 = 4
    sp_2 = 8
    sp_3 = 12
    sp_4 = 16
    sp_5 = 20
    sp_6 = 24
    sp_8 = 32
    sp_10 = 40


class BorderRadius:
    """Border radius constants."""
    sm = 4
    md = 8
    lg = 12
    xl = 16
    full = 9999


class Typography:
    """Typography constants."""
    # Font sizes
    size_display = 20      # Page titles (Syne, bold)
    size_title = 18        # Modal titles
    size_section = 15      # Section titles
    size_body = 14         # Body text
    size_label = 13        # Labels
    size_small = 12        # Small text
    size_tiny = 10         # Tiny/caps
    size_mono = 11         # Monospace default

    # Font weights
    weight_normal = 400
    weight_medium = 500
    weight_semibold = 600
    weight_bold = 700

    # Font families (system defaults - map web fonts to system)
    family_display = "Segoe UI"      # Bold modern (replaces Syne)
    family_body = "Segoe UI"         # Clean readable (replaces DM Sans)
    family_mono = "Consolas"         # Monospace (replaces IBM Plex Mono)


class Transitions:
    """Transition timing constants."""
    ease_out = "0.16, 1, 0.3, 1"  # cubic-bezier
    dur_fast = 120                  # milliseconds
    dur_med = 220
    dur_slow = 380


class Layout:
    """Layout dimension constants."""
    topbar_height = 56              # pixels
    sidebar_width = 220
    statusbar_height = 36

    # Min/max widths
    search_max_width = 400
    modal_width = 440

    # Icon sizes
    app_icon_size = 32
    nav_icon_size = 18
    small_icon_size = 16


class CurrentTheme:
    """Global theme state and accessor."""

    _current_theme = "dark"
    _themes = {
        "dark": DarkTheme.tokens,
        "light": LightTheme.tokens,
    }

    @classmethod
    def set_theme(cls, theme_name: str) -> None:
        """Switch to a theme ('dark' or 'light')."""
        if theme_name in cls._themes:
            cls._current_theme = theme_name
        else:
            raise ValueError(f"Unknown theme: {theme_name}. Must be 'dark' or 'light'")

    @classmethod
    def get_theme(cls) -> str:
        """Get current theme name."""
        return cls._current_theme

    @classmethod
    def colors(cls) -> ColorTokens:
        """Get current theme's color tokens."""
        return cls._themes[cls._current_theme]

    @classmethod
    def color(cls, token_name: str) -> str:
        """Get a specific color token by name."""
        tokens = cls.colors()
        if hasattr(tokens, token_name):
            return getattr(tokens, token_name)
        raise AttributeError(f"Unknown color token: {token_name}")

    @classmethod
    def qcolor(cls, token_name: str) -> QColor:
        """Get a color token as QColor object."""
        color_str = cls.color(token_name)
        # Handle both hex (#RRGGBB) and rgba() formats
        if color_str.startswith("rgb"):
            # Parse rgba format - simplified, works for our use case
            # Format: "rgba(r, g, b, a)"
            parts = color_str.replace("rgba(", "").replace(")", "").split(",")
            r = int(parts[0].strip())
            g = int(parts[1].strip())
            b = int(parts[2].strip())
            a = int(float(parts[3].strip()) * 255)
            return QColor(r, g, b, a)
        else:
            # Hex format
            return QColor(color_str)


# Convenience shortcuts for current theme colors
def colors() -> ColorTokens:
    """Get current theme colors."""
    return CurrentTheme.colors()


def color(token_name: str) -> str:
    """Get color token as string."""
    return CurrentTheme.color(token_name)


def qcolor(token_name: str) -> QColor:
    """Get color token as QColor."""
    return CurrentTheme.qcolor(token_name)


def set_theme(theme_name: str) -> None:
    """Switch theme."""
    CurrentTheme.set_theme(theme_name)


def get_theme() -> str:
    """Get current theme name."""
    return CurrentTheme.get_theme()
