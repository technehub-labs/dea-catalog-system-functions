import json
import subprocess
import tempfile
import unittest
from pathlib import Path
import yaml

ROOT=Path(__file__).resolve().parents[1]
SCRIPT=ROOT/"scripts/generate_documentation_scaffold.py"
class GeneratorTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(dir=ROOT/"entities")
        self.target=Path(self.tmp.name)/"entities/v1-alpha/domains/demo/functions/example"
        self.target.mkdir(parents=True)
        (self.target/"function.yaml").write_text('id: dea:information-system-function-example\nname: Example Function\nversion: "1.2.0"\n',encoding="utf-8")
    def tearDown(self): self.tmp.cleanup()
    def run_tool(self,apply=False):
        command=["python3",str(SCRIPT),"--target",str(self.target)]
        if apply: command.append("--apply")
        result=subprocess.run(command,cwd=ROOT,text=True,capture_output=True)
        self.assertEqual(result.returncode,0,result.stderr)
        return json.loads(result.stdout)
    def test_dry_run_does_not_write(self):
        report=self.run_tool()
        self.assertEqual(report["mode"],"dry-run")
        self.assertFalse((self.target/"governance/documentation-manifest.yaml").exists())
    def test_apply_uses_canonical_identity_and_preserves_readme(self):
        readme=self.target/"README.md"; readme.write_text("Existing content\n")
        self.run_tool(True)
        manifest=yaml.safe_load((self.target/"governance/documentation-manifest.yaml").read_text())
        self.assertEqual(manifest["function_id"],"dea:information-system-function-example")
        self.assertEqual(manifest["function_version"],"1.2.0")
        self.assertEqual(readme.read_text(),"Existing content\n")
    def test_existing_file_is_preserved(self):
        folder=self.target/"evidence"; folder.mkdir()
        path=folder/"README.md"; path.write_text("Preserve me\n")
        report=self.run_tool(True)
        self.assertIn("evidence/README.md",report["preserved"])
        self.assertEqual(path.read_text(),"Preserve me\n")
if __name__=="__main__": unittest.main()
