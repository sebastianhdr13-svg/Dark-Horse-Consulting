"""Shared contact-link/email/Instagram-handle extraction, used by both the
YouTube and Instagram discovery modules against free-text bios/descriptions.
"""

import re

import config


def extract_links(text):
    """Extract email, Instagram handle, and any external/booking link found
    in free text. Returns a dict with any of: calendly, linktree, instagram,
    generic_url, email."""
    text = text or ""
    links = {}
    for label, pattern in config.LINK_PATTERNS.items():
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            links[label] = match.group(0)

    if "instagram" not in links:
        fallback = re.search(config.INSTAGRAM_HANDLE_FALLBACK_PATTERN, text, re.IGNORECASE)
        if fallback:
            links["instagram"] = f"@{fallback.group(1)}"

    return links
