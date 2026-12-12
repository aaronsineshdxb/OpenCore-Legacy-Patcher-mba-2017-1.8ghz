import tempfile
import unittest
from pathlib import Path

from opencore_legacy_patcher.support.validation import _is_framework_version_directory


class TestFrameworkVersionDirectory(unittest.TestCase):
    def test_existing_framework_version_directory_is_valid(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            source_directory = Path(temporary_directory) / "OpenCL.framework" / "Versions" / "A"
            source_directory.mkdir(parents=True)

            self.assertTrue(
                _is_framework_version_directory(
                    "/System/Library/Frameworks/OpenCL.framework/Versions",
                    str(source_directory),
                )
            )

    def test_non_framework_directory_is_not_valid(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            source_directory = Path(temporary_directory) / "A"
            source_directory.mkdir()

            self.assertFalse(
                _is_framework_version_directory(
                    "/System/Library/Extensions",
                    str(source_directory),
                )
            )

    def test_missing_framework_version_directory_is_not_valid(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            source_directory = Path(temporary_directory) / "OpenCL.framework" / "Versions" / "A"

            self.assertFalse(
                _is_framework_version_directory(
                    "/System/Library/Frameworks/OpenCL.framework/Versions",
                    str(source_directory),
                )
            )


if __name__ == "__main__":
    unittest.main()
