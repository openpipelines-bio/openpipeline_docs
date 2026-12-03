"""Tests for scripts/reorder_sections.py, the last tidy step.

The reference workflow re-runs the tidy steps over every existing page each
week, so their output must be final after one pass: otherwise every run
reopens a PR of whitespace-only edits to versions already published.
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

import reorder_sections as rs  # noqa: E402

EXAMPLES = "## Example commands\n\n```bash\nnextflow run x\n```\n"


def test_moves_example_commands_last_with_one_blank_line_per_heading():
    page = ":::\n\n" + EXAMPLES + "\n## Argument groups\n\ntable\n"
    out = rs.reorder(page)
    assert out == ":::\n\n## Argument groups\n\ntable\n\n" + EXAMPLES
    assert rs.reorder(out) == out


def test_normalises_spacing_left_by_earlier_steps():
    # e.g. compose_viz can leave no blank line above a heading, or several
    page = ":::\n## Visualisation\n\nchart\n\n\n\n## Argument groups\n\ntable\n\n" + EXAMPLES
    out = rs.reorder(page)
    assert out == ":::\n\n## Visualisation\n\nchart\n\n## Argument groups\n\ntable\n\n" + EXAMPLES
    assert rs.reorder(out) == out
