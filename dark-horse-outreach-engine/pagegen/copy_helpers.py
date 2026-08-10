"""Small helpers shared by the page templates: slugging, first-name
extraction, and safe HTML escaping for prospect-supplied text."""

import html
import re


def slugify(handle):
    s = (handle or "prospect").lstrip("@").lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s or "prospect"


def first_name(name):
    """Best-effort first name from a channel title. Channel titles are
    brand names as often as person names ("Asia Forex Mentor – Ezekiel
    Chew", "David Duford", "TRADING MENTOR") — this is a heuristic, not a
    guarantee, and will occasionally need a manual touch-up."""
    if not name:
        return "there"
    # "Brand – Person Name" or "Brand | Person Name" -> take the segment
    # after the separator, since that's usually the actual person.
    for sep in (" – ", " - ", " | "):
        if sep in name:
            name = name.split(sep)[-1]
            break
    first = name.strip().split()[0] if name.strip() else ""
    # All-caps brand words ("TRADING", "IYOTUBEX") aren't names.
    if first.isalpha() and not first.isupper():
        return first
    return "there"


def esc(text):
    return html.escape(text or "")
