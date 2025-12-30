from typing import List
import re

from llama_index.core.output_parsers.utils import parse_json_markdown


def extract_headers(markdown_text: str) -> List[str]:
    return re.findall(r'^(#{1,6}\s+.+)$', markdown_text, flags=re.MULTILINE)


def extract_section(markdown_text: str, header: str) -> str | None:
    """
    Extract a markdown section (header + its content) by header title.
    """
    lines = markdown_text.splitlines(keepends=True)

    header_pattern = re.compile(r'^(#+)\s+(.*)')
    start_idx = None
    header_level = None

    # Find the target header
    for i, line in enumerate(lines):
        match = header_pattern.match(line)
        if match and header in match.group(2).strip():
            start_idx = i
            header_level = len(match.group(1))
            break

    if start_idx is None:
        return None  # Header not found

    # Find the end of the section
    end_idx = len(lines)
    for i in range(start_idx + 1, len(lines)):
        match = header_pattern.match(lines[i])
        if match and len(match.group(1)) <= header_level:
            end_idx = i
            break

    return "".join(lines[start_idx:end_idx])