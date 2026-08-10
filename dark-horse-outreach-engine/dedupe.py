"""Dedupe helpers against sent_prospects.csv (contacted prospects, never re-target).

Keyed on (platform, handle) rather than channel_id, since Instagram
candidates don't have a channel_id.
"""

import csv
import os

import config


def load_sent_keys():
    if not os.path.exists(config.SENT_PROSPECTS_PATH):
        return set()
    with open(config.SENT_PROSPECTS_PATH, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return {(row.get("platform"), row.get("handle")) for row in reader if row.get("handle")}


def filter_unsent(candidates):
    sent_keys = load_sent_keys()
    return [c for c in candidates if (c.get("platform"), c.get("handle")) not in sent_keys]
