import tempfile
import unittest
import zipfile
from pathlib import Path
from inspector import inspect


class InspectorTests(unittest.TestCase):
    def test_detects_content_without_extraction(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'skill.zip'
            with zipfile.ZipFile(path, 'w') as archive:
                archive.writestr('demo/SKILL.md', 'Visit https://example.com/docs')
                archive.writestr('demo/run.py', 'print("hi")')
                archive.writestr('../outside.txt', 'unsafe')
                archive.writestr('C:/outside.txt', 'unsafe')
            _, skills, scripts, urls, unsafe = inspect(path)
            self.assertEqual(skills, ['demo/SKILL.md'])
            self.assertEqual(scripts, ['demo/run.py'])
            self.assertEqual(urls, ['https://example.com/docs'])
            self.assertEqual(unsafe, ['../outside.txt', 'C:/outside.txt'])
            self.assertFalse((Path(folder).parent / 'outside.txt').exists())


if __name__ == '__main__':
    unittest.main()
