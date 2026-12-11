"""Check the inline local links used by the project's production guides."""

from collections import deque
import os
from pathlib import Path
import re
import unittest
from urllib.parse import unquote, urlsplit


SCRIPTS = Path(os.environ.get("VIDEO_MAKER_TEST_SCRIPTS", Path(__file__).resolve().parents[1]))
SKILL = SCRIPTS.resolve().parent
ENTRY = SKILL / "SKILL.md"
GUIDES = {ENTRY, SKILL / "LEARNINGS.md", SKILL / "MEMORY.md", *(SKILL / "references").rglob("*.md")}
LINK = re.compile(r"\[[^\]\n]*\]\((?:<([^>]+)>|([^ )]+))\)")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})(.*)$")


def prose_lines(path):
    fence = None
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        match = FENCE.match(line)
        if match:
            token, tail = match.groups()
            if fence is None:
                fence = token
            elif token.startswith(fence) and not tail.strip():
                fence = None
        elif fence is None:
            yield number, line


def section_ids(path):
    sections = set()
    for _, line in prose_lines(path):
        match = re.match(r"^#{1,6}\s+(.+?)\s*#*$", line)
        if match:
            base = re.sub(r"[^\w -]", "", match[1].lower()).replace(" ", "-")
            section = base
            suffix = 0
            while section in sections:
                suffix += 1
                section = f"{base}-{suffix}"
            sections.add(section)
    return sections


def local_links(path):
    for number, line in prose_lines(path):
        for match in LINK.finditer(line):
            href = urlsplit(match[1] or match[2])
            if not (href.scheme or href.netloc):
                target = (path.parent / unquote(href.path)).resolve() if href.path else path
                yield number, target, unquote(href.fragment)


class SkillRouteTests(unittest.TestCase):
    def test_local_files_and_sections_exist(self):
        for guide in sorted(GUIDES):
            for line, target, section in local_links(guide):
                with self.subTest(guide=str(guide.relative_to(SKILL)), line=line):
                    self.assertTrue(target.exists(), str(target))
                    if section and target.suffix == ".md":
                        self.assertIn(section, section_ids(target), f"{target.name}#{section}")

    def test_production_guides_reachable_from_skill(self):
        reached = {ENTRY}
        pending = deque([ENTRY])
        while pending:
            for _, target, _ in local_links(pending.popleft()):
                if target in GUIDES and target not in reached:
                    reached.add(target)
                    pending.append(target)
        self.assertEqual(sorted(str(p.relative_to(SKILL)) for p in GUIDES - reached), [])
