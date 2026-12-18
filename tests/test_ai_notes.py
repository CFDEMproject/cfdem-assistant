import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from ai_notes import page_notes  # noqa: E402


def test_escaped_double_dashes_of_the_directive_are_restored():
    html = "<!-- AI-NOTE\nrun with - -parallel and - - -x, see - -docs\n-->"
    assert page_notes(html) == ["run with --parallel and ---x, see --docs"]


def test_a_note_without_dashes_is_unchanged():
    html = "<p>x</p><!-- AI-NOTE\nUse `a - b` and a-b.\n-->\n<!-- AI-NOTE\nsecond\n-->"
    assert page_notes(html) == ["Use `a - b` and a-b.", "second"]
