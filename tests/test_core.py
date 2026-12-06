import unittest
import core

class TestTool(unittest.TestCase):
    def test_behavior(self):
        self.assertEqual(core.outline_python('def run(): pass\nclass Bot: pass'), ['FunctionDef:run', 'ClassDef:Bot'])

if __name__ == "__main__":
    unittest.main()
