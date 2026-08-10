"""Appends new prospects as rows directly in the live "Dark Horse Outreach
Engine" Google Sheet via a service account — no CSV hand-off. Dedupes on
the Handle column, so calling this again on an overlapping batch only
adds the rows that aren't already there; nothing existing is touched.
"""

from google.oauth2 import service_account
from googleapiclient.discovery import build

import config
from pagegen.copy_helpers import slugify

SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]

PLATFORM_DISPLAY = {"youtube": "YouTube"}


def _sheets_service():
    creds = service_account.Credentials.from_service_account_file(
        config.GOOGLE_SERVICE_ACCOUNT_PATH, scopes=SCOPES
    )
    return build("sheets", "v4", credentials=creds)


def _first_sheet_title(service):
    meta = service.spreadsheets().get(spreadsheetId=config.OUTREACH_SHEET_ID).execute()
    return meta["sheets"][0]["properties"]["title"]


def _existing_handles(service, sheet_title):
    result = service.spreadsheets().values().get(
        spreadsheetId=config.OUTREACH_SHEET_ID, range=f"'{sheet_title}'!B2:B"
    ).execute()
    return {row[0] for row in result.get("values", []) if row}


def _row_from_prospect(prospect, note):
    slug = slugify(prospect.get("handle"))
    is_researched = any(k.endswith("_override") for k in prospect)
    return [
        prospect.get("name") or "",
        prospect.get("handle") or "",
        PLATFORM_DISPLAY.get(prospect.get("platform"), prospect.get("platform") or ""),
        config.NICHE_DISPLAY_NAMES.get(prospect.get("niche"), prospect.get("niche") or ""),
        prospect.get("icp_score"),
        prospect.get("segment") or "",
        prospect.get("email") or "",
        prospect.get("instagram_handle") or "",
        prospect.get("channel_url") or "",
        f"{config.DEPLOYED_PAGES_BASE_URL}/{slug}/index.html",
        "Yes" if is_researched else "No",
        "Not Sent",
        "",  # Date Sent
        "",  # Follow Up Date
        "",  # Booked Call Date
        "",  # Closed Date
        note,
    ]


def fix_live_funnel_urls(service=None, sheet_title=None):
    """One-off repair: the Live Funnel URL column (J) was written as a
    local-relative path ("handle/index.html") instead of the real
    deployed URL. Rewrites every existing row's column J to the correct
    full URL, keyed by the Handle in column B so it lines up even if rows
    have been reordered."""
    service = service or _sheets_service()
    sheet_title = sheet_title or _first_sheet_title(service)

    result = service.spreadsheets().values().get(
        spreadsheetId=config.OUTREACH_SHEET_ID, range=f"'{sheet_title}'!B2:B"
    ).execute()
    handles = [row[0] if row else "" for row in result.get("values", [])]

    updates = []
    for i, handle in enumerate(handles):
        if not handle:
            continue
        slug = slugify(handle)
        row_num = i + 2  # data starts at row 2
        updates.append({
            "range": f"'{sheet_title}'!J{row_num}",
            "values": [[f"{config.DEPLOYED_PAGES_BASE_URL}/{slug}/index.html"]],
        })

    if updates:
        service.spreadsheets().values().batchUpdate(
            spreadsheetId=config.OUTREACH_SHEET_ID,
            body={"valueInputOption": "USER_ENTERED", "data": updates},
        ).execute()
    return len(updates)


def append_new_to_tracker(prospects, notes=None):
    """Appends a row for each prospect not already in the sheet (matched
    on Handle). notes is an optional {handle: note} map for the Notes
    column (e.g. flagging a niche-bucket mismatch found during research).
    Returns the prospects actually appended."""
    notes = notes or {}
    service = _sheets_service()
    sheet_title = _first_sheet_title(service)
    existing = _existing_handles(service, sheet_title)

    to_add = [p for p in prospects if p.get("handle") not in existing]
    if not to_add:
        return []

    rows = [_row_from_prospect(p, notes.get(p.get("handle"), "")) for p in to_add]
    service.spreadsheets().values().append(
        spreadsheetId=config.OUTREACH_SHEET_ID,
        range=f"'{sheet_title}'!A1:Q1",
        valueInputOption="USER_ENTERED",
        insertDataOption="INSERT_ROWS",
        body={"values": rows},
    ).execute()
    return to_add
