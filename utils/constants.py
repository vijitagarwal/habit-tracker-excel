"""
Shared constants used throughout the project.
"""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

ASSETS = PROJECT_ROOT / "assets"

OUTPUT = PROJECT_ROOT / "output"

ICONS = ASSETS / "icons"

IMAGES = ASSETS / "images"

FONTS = ASSETS / "fonts"

DEFAULT_FONT = "Aptos"

TITLE_FONT_SIZE = 22

HEADER_FONT_SIZE = 14

BODY_FONT_SIZE = 11

SMALL_FONT_SIZE = 9

ROW_HEIGHT = 24

CARD_PADDING = 12