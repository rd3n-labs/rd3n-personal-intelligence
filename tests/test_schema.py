"""Template records validate against spec/record.schema.json (skipped without jsonschema)."""
import json
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from mind.config import load_config  # noqa: E402
from mind.records import load_vault  # noqa: E402

try:
    import jsonschema
except ImportError:  # pragma: no cover
    jsonschema = None


@unittest.skipIf(jsonschema is None, "jsonschema not installed")
class Schema(unittest.TestCase):
    def test_template_records_match_schema(self):
        with open(os.path.join(ROOT, "spec", "record.schema.json"), encoding="utf-8") as f:
            schema = json.load(f)
        tpl = os.path.join(ROOT, "template")
        recs = [r for r in load_vault(tpl, load_config(tpl)) if not r.is_index]
        self.assertGreaterEqual(len(recs), 5)
        for r in recs:
            jsonschema.validate(r.header, schema)


if __name__ == "__main__":
    unittest.main()
