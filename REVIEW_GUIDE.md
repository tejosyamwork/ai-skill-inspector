# Reviewing a skill archive

1. Run `python inspector.py path/to/skill.zip`. An unsafe path produces exit code 1; an unreadable or oversized archive produces exit code 2.
2. Read `SKILL.md` and its referenced files. Identify instructions to access files, execute commands, install software, or contact remote services.
3. Review executable files and dependencies separately. A listed URL may be documentation or a network endpoint; this tool cannot tell which.
4. Test unfamiliar skills with non-sensitive example data in an appropriate isolated environment. Limit permissions to what the task needs.

The inventory only examines a subset of text-like file extensions, and it skips text files larger than one megabyte. It cannot identify all harmful behavior, encoded links, or indirect downloads. An empty result is not a safety certification.
