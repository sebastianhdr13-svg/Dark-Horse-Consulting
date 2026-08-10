"""Generates the 4 static pages (application, confirmation, downsell,
ICP sheet) for every prospect in prospects_scored.json.

Per the client's Phase 3 direction: all qualified leads (established +
audience_only) get pages for now, since the webinar funnel doesn't exist
yet. Pages are independent static files — no real Calendly redirect or
form-branching logic wired between them, by design (confirmed with client:
"each landing page separate").
"""

import json
import os

import config
from pagegen.copy_helpers import slugify
from pagegen.templates import (
    render_application_page,
    render_application_example_page,
    render_confirmation_page,
    render_confirmation_example_page,
    render_icp_sheet,
)

PAGE_RENDERERS = {
    "index.html": render_application_page,
    "application-example.html": render_application_example_page,
    "confirmation.html": render_confirmation_page,
    "confirmation-example.html": render_confirmation_example_page,
    "icp-sheet.html": render_icp_sheet,
}


def generate_all():
    if not os.path.exists(config.PROSPECTS_SCORED_JSON_PATH):
        print(f"No {config.PROSPECTS_SCORED_JSON_PATH} found — run main.py first.")
        return []

    with open(config.PROSPECTS_SCORED_JSON_PATH, encoding="utf-8") as f:
        prospects = json.load(f)

    generated = []
    for prospect in prospects:
        slug = slugify(prospect.get("handle"))
        outdir = os.path.join(config.OUTPUT_PAGES_DIR, slug)
        os.makedirs(outdir, exist_ok=True)

        for filename, renderer in PAGE_RENDERERS.items():
            html = renderer(prospect)
            with open(os.path.join(outdir, filename), "w", encoding="utf-8") as out:
                out.write(html)

        generated.append({"handle": prospect.get("handle"), "slug": slug, "dir": outdir})

    return generated


if __name__ == "__main__":
    results = generate_all()
    print(f"Generated {len(results)} prospect page sets in {config.OUTPUT_PAGES_DIR}")
    for r in results[:10]:
        print(f"  {r['handle']} -> outputs/pages/{r['slug']}/")
    if len(results) > 10:
        print(f"  ... and {len(results) - 10} more")
