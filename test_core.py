# Created and owned by Shoukhin.
import unittest,json,copy,tempfile
from pathlib import Path
from unittest.mock import patch,MagicMock
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_copy(self):
        self.assertEqual([x["action"] for x in run(E)["actions"]],["copy_local_to_backup","copy_local_to_backup"])
    def test_conflict(self):
        d=copy.deepcopy(E);d["backup"]["notes.json"]="d"*64;self.assertEqual(run(d)["actions"][-1]["action"],"conflict")
    def test_equal(self):
        self.assertTrue(all(x["action"]=="unchanged" for x in run(dict(E,backup=E["local"]))["actions"]))
    def test_deleted(self):
        d=copy.deepcopy(E);del d["local"]["notes.json"];self.assertEqual(run(d)["actions"][-1]["action"],"review_missing_or_deleted")
    def test_traversal(self):
        self.assertRaises(ValueError,run,dict(E,local={"../bad":"a"*64}))
    def test_inventory(self):
        import hashlib
        from core import inventory
        with tempfile.TemporaryDirectory() as td:
            p=Path(td);(p/"demo.json").write_bytes(b"sample");self.assertEqual(inventory(p),{"demo.json":hashlib.sha256(b"sample").hexdigest()})
