"""
Premium Habit Tracker
Dark Theme

This module contains every visual constant used throughout the
application. Nothing outside this file should hardcode colors.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class ColorPalette:
    background: str = "0F172A"
    card: str = "1E293B"
    card_alt: str = "273449"
    border: str = "334155"

    primary: str = "3B82F6"
    success: str = "22C55E"
    warning: str = "F59E0B"
    danger: str = "EF4444"
    purple: str = "8B5CF6"

    text: str = "FFFFFF"
    text_secondary: str = "CBD5E1"
    text_muted: str = "94A3B8"

    grid: str = "334155"

    heatmap = [
        "1E293B",
        "14532D",
        "166534",
        "16A34A",
        "65A30D",
        "EAB308",
        "EA580C",
        "DC2626",
    ]


@dataclass(frozen=True)
class Typography:
    font: str = "Aptos"

    title: int = 24
    section: int = 16
    card_title: int = 13
    body: int = 11
    small: int = 9
    kpi: int = 26


@dataclass(frozen=True)
class Layout:
    card_height = 7
    card_width = 4

    row_height = 24

    dashboard_zoom = 90

    padding = 12


colors = ColorPalette()

typography = Typography()

layout = Layout()