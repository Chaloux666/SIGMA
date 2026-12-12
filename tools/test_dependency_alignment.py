import unittest
from tools.verify_dependency_alignment import validate

PYPROJECT = """[build-system]
requires = ["setuptools==80.9.0"]
[project]
dependencies = ["numpy==2.2.6"]
"""
REQ = "numpy==2.2.6\n"
HASH = "a" * 64
LOCK = "numpy==2.2.6 --hash=sha256:" + HASH + "\nsetuptools==80.9.0 --hash=sha256:" + HASH + "\n"

class DependencyAlignmentTests(unittest.TestCase):
    def test_consistent_pins(self):
        self.assertEqual(validate(PYPROJECT, REQ, LOCK), [])
    def test_detects_metadata_upgrade_without_lock(self):
        self.assertTrue(validate(PYPROJECT.replace("numpy==2.2.6", "numpy==2.5.5"), REQ, LOCK))
    def test_detects_requirements_upgrade_without_metadata(self):
        self.assertTrue(validate(PYPROJECT, REQ.replace("2.2.6", "2.5.5"), LOCK))
    def test_detects_lock_upgrade_without_metadata(self):
        self.assertTrue(validate(PYPROJECT, REQ, LOCK.replace("numpy==2.2.6", "numpy==2.5.5")))
    def test_rejects_missing_hash(self):
        self.assertTrue(validate(PYPROJECT, REQ, LOCK.replace("--hash=sha256:" + HASH, "", 1)))
    def test_rejects_duplicate_lock(self):
        self.assertTrue(validate(PYPROJECT, REQ, LOCK + "numpy==2.2.6 --hash=sha256:" + HASH + "\n"))
    def test_rejects_unpinned_metadata(self):
        self.assertTrue(validate(PYPROJECT.replace("numpy==2.2.6", "numpy>=2.2"), REQ, LOCK))

class PlatformAlignmentTests(unittest.TestCase):
    def test_other_platforms_may_use_different_wheel_hashes(self):
        platform = "numpy==2.2.6 --hash=sha256:" + "b"*64 + " --hash=sha256:" + "c"*64
        self.assertEqual(validate(PYPROJECT, REQ, LOCK, platform), [])

    def test_platform_lock_must_contain_only_matching_numpy(self):
        correct = LOCK.splitlines()[0]
        for lock in ("", correct.replace("2.2.6", "2.5.5"), LOCK, correct + "\n" + correct):
            with self.subTest(lock=lock):
                self.assertTrue(validate(PYPROJECT, REQ, LOCK, lock))

    def test_every_hash_field_is_checked(self):
        correct = LOCK.splitlines()[0]
        for lock in (REQ, correct + " extra", correct.replace("--hash", "x--hash"),
                     correct + " --hash=sha256:abcdef"):
            with self.subTest(lock=lock):
                self.assertTrue(validate(PYPROJECT, REQ, LOCK, lock))

    def test_missing_metadata_is_rejected(self):
        for data in ("", "project = 3", "build-system = 0"):
            self.assertTrue(validate(data, "", ""))


if __name__ == "__main__":
    unittest.main()
