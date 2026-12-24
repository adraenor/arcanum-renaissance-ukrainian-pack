"""Synthetic regression tests for exact interface-key replacement."""
import copy
import json
from pathlib import Path
import tempfile
import unittest

from proofread import apply_proofreading, digest, revise

RAW = "# comment\r\nKey \tOld\r\n\nOther\tKeep\n# tail\n".encode()
AFTER = RAW.replace(b"Key \tOld", "Key \tНове".encode())


def entry():
    return {"key": "Key ", "before_sha256": digest("Old"), "after": "Нове",
            "after_sha256": digest("Нове")}


class ProofreadTests(unittest.TestCase):
    def test_exact_key_order_and_separators(self):
        self.assertEqual(revise(RAW, [entry()]), AFTER)

    def test_missing_and_duplicate_source_keys(self):
        with self.assertRaisesRegex(ValueError, "Missing proofreading keys"):
            revise(b"Else\tOld\n", [entry()])
        for raw in (RAW + b"Key \tOther\n", RAW + b"Other\tDuplicate\n"):
            with self.assertRaisesRegex(ValueError, "Invalid or duplicate interface key"):
                revise(raw, [entry()])

    def test_before_and_after_hashes(self):
        with self.assertRaisesRegex(ValueError, "Proofreading value has changed"):
            revise(RAW.replace(b"\tOld", b"\tChanged"), [entry()])
        spec = dict(entry(), after_sha256="0" * 64)
        with self.assertRaisesRegex(ValueError, "Invalid or duplicate proofreading override"):
            revise(RAW, [spec])

    def test_duplicate_override_and_invalid_after(self):
        with self.assertRaisesRegex(ValueError, "Invalid or duplicate proofreading override"):
            revise(RAW, [entry(), copy.copy(entry())])
        for new in ("New\tcolumn", "New\nline", "New\0value", "e\u0301"):
            spec = dict(entry(), after=new, after_sha256=digest(new))
            with self.assertRaisesRegex(ValueError, "Invalid or duplicate proofreading override"):
                revise(RAW, [spec])

    def test_whole_layer_validated_before_writes(self):
        with tempfile.TemporaryDirectory() as work:
            root = Path(work)
            interface = root / "interface.tsv"
            interface.write_bytes(RAW)
            source = root / "proofread.json"
            missing = dict(entry(), key="Absent")
            source.write_text(json.dumps([entry(), missing]))
            with self.assertRaisesRegex(ValueError, "Missing proofreading keys"):
                apply_proofreading(root, source)
            self.assertEqual(interface.read_bytes(), RAW)
            source.write_text('[{"key":"one","key":"two"}]')
            with self.assertRaisesRegex(ValueError, "Duplicate proofreading member"):
                apply_proofreading(root, source)
            self.assertEqual(interface.read_bytes(), RAW)
            source.write_text(json.dumps([entry()]))
            apply_proofreading(root, source)
            self.assertEqual(interface.read_bytes(), AFTER)


if __name__ == "__main__":
    unittest.main()
