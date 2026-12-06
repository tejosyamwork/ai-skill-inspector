# AI Skill Inspector

Inspect the contents of an AI skill ZIP locally before installing it. This small Python tool lists files, `SKILL.md` files, common executable file types, referenced HTTP URLs, and suspicious archive paths. It never extracts or runs the archive and makes no network requests.

```sh
python inspector.py path/to/skill.zip
python -m unittest -v
```

Python 3.9+ is required. Exit code 1 indicates a suspicious archive path; exit code 2 indicates an error. Archives larger than the inspection limits are rejected.

**This is an inventory, not a security scanner.** It cannot detect all scripts, encoded URLs, malicious instructions, dependencies, or unsafe behavior. Review the actual files and use trusted sources. Do not share private files or credentials in an issue.

Contributions and reproducible issue reports are welcome. MIT licensed; see LICENSE.
