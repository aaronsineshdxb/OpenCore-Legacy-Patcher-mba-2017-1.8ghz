"""
enum.py: Compatibility enums
"""

from enum import Enum

try:
    from enum import StrEnum
except ImportError:
    class StrEnum(str, Enum):
        # Match enum.StrEnum (3.11+) semantics: str()/format() yield the value
        # rather than the member name ("Class.MEMBER")
        def __str__(self) -> str:
            return str(self.value)

        def __format__(self, format_spec: str) -> str:
            return str.__format__(self.value, format_spec)
