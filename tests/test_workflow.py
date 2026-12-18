import os
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "skills/axure-prototype/scripts/workflow.py"


class Workflow(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        for name in ("首页", "订单", "设置"):
            widget = dict(type="box", text=name, x=0, y=0, w=120, h=40)
            (self.root / (name + ".json")).write_text(
                json.dumps(dict(fidelity="wireframe", widgets=[widget])), encoding="utf-8")

    def cli(self, *args, ok=True):
        result = subprocess.run([sys.executable, "-B", SCRIPT, *args], cwd=self.root,
                                capture_output=True, env=dict(os.environ, PYTHONUTF8="1"))
        self.assertEqual(result.returncode == 0, ok, result.stderr)
        return result.stdout.decode("utf-8")

    def generate(self, version="9"):
        self.cli("batch", version, "首页.json", "订单.json", "设置.json", "--version", version)
        return sorted((self.root / version).glob("*.rp"))

    def test_default_and_override(self):
        for name, flags, version in (("默认", [], 9), ("指定", ["--version", "11"], 11)):
            with self.subTest(version=version):
                self.cli("batch", name, "首页.json", *flags)
                data = (self.root / name / "001-首页.rp").read_bytes()
                self.assertEqual(data[:4], bytes([172, 239, version, 0]))

    def test_start_and_generate_without_launch(self):
        # 模拟多种安装环境，阻止测试进程调用任何外部程序。
        for versions in ({}, {9: {}}, {11: {}}, {9: {}, 11: {}}, {10: {}}):
            with self.subTest(versions=versions):
                code = """
import ast
import sys
from unittest.mock import patch
sys.path.insert(0, sys.argv[1])
import workflow
def guard(event, args):
    if event in ("subprocess.Popen", "os.startfile", "os.system", "os.posix_spawn"):
        raise AssertionError("意外启动外部程序")
sys.addaudithook(guard)
with patch.object(workflow.detect_axure, "installed", return_value=ast.literal_eval(sys.argv[2])):
    sys.argv = ["workflow.py", "start"]
    workflow.main()
    sys.argv = ["workflow.py", "batch", "生成", "首页.json"]
    workflow.main()
"""
                result = subprocess.run(
                    [sys.executable, "-B", "-c", code, str(SCRIPT.parent), repr(versions)],
                    cwd=self.root, capture_output=True, env=dict(os.environ, PYTHONUTF8="1"))
                self.assertEqual(result.returncode, 0, result.stderr)
                output = result.stdout.decode("utf-8")
                self.assertIn("仅在用户同意后验收" if versions.keys() & {9, 11}
                              else "自动跳过编辑器验收", output)
                project = self.root / "生成" / "001-首页.rp"
                self.assertEqual(project.read_bytes()[:4], bytes([172, 239, 9, 0]))
                project.unlink()
                project.parent.rmdir()

    def test_preflight(self):
        self.cli("batch", "临时", "首页.json", "缺失.json", "--version", "9", ok=False)
        self.assertFalse((self.root / "临时").exists())

    def test_conflicts(self):
        a, b, c = self.generate()
        other = self.generate("11")[0]
        for source in (a, other):
            self.cli("merge", "任务", a, source, ok=False)
        self.assertFalse((self.root / "任务").exists())

    def test_checkpoint(self):
        a, b, c = self.generate()
        original = a.read_bytes()
        self.cli("merge", "任务", a, b, c)
        self.cli("merge", "任务", a, b, c, ok=False)
        folder = self.root / "任务"
        work = folder / "working.rp"
        self.assertEqual(original, (folder / "backup.rp").read_bytes())
        self.cli("mark", "任务", "1", "订单", ok=False)
        # 用不同文件模拟保存和回退，只验证摘要及进度控制。
        work.write_bytes(b.read_bytes())
        self.cli("resume", "任务", ok=False)
        self.cli("mark", "任务", "2", "设置", ok=False)
        self.cli("mark", "任务", "1", "订单")
        self.assertIn(str(c), self.cli("resume", "任务"))
        work.write_bytes(original)
        self.cli("resume", "任务", ok=False)
        work.write_bytes(c.read_bytes())
        self.cli("mark", "任务", "2", "设置")
        self.cli("resume", "任务")
        self.assertEqual(original, a.read_bytes())
        c.write_bytes(original)
        self.cli("resume", "任务", ok=False)
