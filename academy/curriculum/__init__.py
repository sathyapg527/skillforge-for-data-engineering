"""Public curriculum interface."""

from .class_sequence import CLASSES
from .screenshots import add_class_screenshots

add_class_screenshots(CLASSES)

__all__ = ["CLASSES"]
