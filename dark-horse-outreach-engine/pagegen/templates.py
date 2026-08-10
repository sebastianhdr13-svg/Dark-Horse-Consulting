"""HTML templates for the 4 per-prospect pages: application (landing),
confirmation, downsell, and ICP sheet. Single-file, dark-luxury brand
styling shared across all four via _shell().
"""

import config
from pagegen import brand_config as brand
from pagegen.copy_helpers import esc, first_name
from pagegen.icp_content import get_icp_content, get_icp_research

_BASE_CSS = f"""
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html {{ scroll-behavior: smooth; }}
body {{
  background: {brand.BG_COLOR};
  color: {brand.WHITE};
  font-family: {brand.BODY_FONT};
  line-height: 1.6;
}}
body.glow-bg {{
  background:
    radial-gradient(ellipse 900px 520px at 50% -8%, rgba({brand.ACCENT_RGB}, 0.30), transparent 70%),
    radial-gradient(ellipse 700px 400px at 85% 15%, rgba({brand.ACCENT_RGB}, 0.14), transparent 70%),
    {brand.BG_COLOR};
  background-attachment: fixed;
}}
h1, h2, h3 {{ font-family: {brand.HEADLINE_FONT}; font-weight: {brand.HEADLINE_WEIGHT}; line-height: 1.2; }}
.wrap {{ max-width: 880px; margin: 0 auto; padding: 64px 24px; }}
.hero {{ text-align: center; }}
.badge {{
  display: inline-flex; align-items: center; gap: 10px;
  border: 1px solid {brand.ACCENT}; border-radius: 999px; padding: 8px 18px;
  font-size: 14px; letter-spacing: 0.04em; color: {brand.MUTED};
  margin-bottom: 32px;
  box-shadow: 0 0 16px rgba({brand.ACCENT_RGB}, 0.5);
}}
.badge .dot {{
  width: 8px; height: 8px; border-radius: 50%; background: {brand.ACCENT};
  box-shadow: 0 0 8px 2px rgba({brand.ACCENT_RGB}, 0.8);
  animation: dot-pulse 1.6s ease-in-out infinite;
}}
.badge img {{ width: 26px; height: 26px; border-radius: 50%; object-fit: cover; }}
.badge-divider {{ color: {brand.ACCENT}; opacity: 0.5; }}
.badge-large {{ padding: 16px 28px; font-size: 20px; gap: 14px; }}
.badge-large .dot {{ width: 11px; height: 11px; }}
.badge-large img {{ width: 40px; height: 40px; }}
@keyframes dot-pulse {{
  0%, 100% {{ opacity: 1; box-shadow: 0 0 8px 2px rgba({brand.ACCENT_RGB}, 0.8); }}
  50% {{ opacity: 0.4; box-shadow: 0 0 4px 1px rgba({brand.ACCENT_RGB}, 0.4); }}
}}
.badge b {{ color: {brand.WHITE}; }}
h1 {{ font-size: clamp(28px, 4vw, 44px); margin-bottom: 20px; }}
.accent {{ color: {brand.ACCENT}; }}
.underline-red {{ border-bottom: 4px solid #ff5c5c; padding-bottom: 3px; }}
.subhead {{ font-size: 19px; color: {brand.MUTED}; max-width: 640px; margin: 0 auto 40px; }}
.divider {{
  height: 1px; margin: 48px 0;
  background: linear-gradient(90deg, transparent, {brand.ACCENT}, transparent);
  box-shadow: 0 0 12px 1px rgba({brand.ACCENT_RGB}, 0.6);
}}
.section-label {{
  text-transform: uppercase; letter-spacing: 0.12em; font-size: 13px;
  color: {brand.ACCENT}; margin: 56px 0 20px;
}}
.video-frame {{
  width: 100%; aspect-ratio: 16/9; background: #141410;
  border: 1px solid #2a2a26; border-radius: 8px;
  display: flex; align-items: center; justify-content: center;
  color: {brand.MUTED}; font-size: 14px; overflow: hidden;
}}
.video-frame iframe {{ width: 100%; height: 100%; border: 0; }}
.video-frame.vsl-placeholder {{ flex-direction: column; gap: 18px; }}
.vsl-placeholder .play-circle {{
  width: 64px; height: 64px; border-radius: 50%;
  background: rgba(245, 245, 240, 0.08); border: 2px solid rgba(245, 245, 240, 0.35);
  display: flex; align-items: center; justify-content: center;
}}
.vsl-placeholder .play-circle::after {{
  content: ''; margin-left: 4px;
  border-style: solid; border-width: 11px 0 11px 18px;
  border-color: transparent transparent transparent {brand.WHITE};
}}
.vsl-placeholder .listen-text {{ color: {brand.WHITE}; font-size: 15px; }}
.vsl-placeholder .placeholder-note {{ color: {brand.MUTED}; font-size: 13px; opacity: 0.7; }}
.calendly-frame {{
  background: #101010; border: 1px solid {brand.ACCENT}; border-radius: 16px;
  padding: 16px; box-shadow: 0 0 32px rgba({brand.ACCENT_RGB}, 0.4);
}}
.calendly-frame .calendly-inline-widget {{ border-radius: 10px; overflow: hidden; }}
.embed-frame {{
  background: #101010; border: 1px solid {brand.ACCENT}; border-radius: 16px;
  padding: 16px; box-shadow: 0 0 32px rgba({brand.ACCENT_RGB}, 0.4);
  min-height: 500px;
}}
.embed-frame > div {{ border-radius: 10px; overflow: hidden; }}
.result-placeholder-grid {{
  display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px;
}}
@media (max-width: 560px) {{
  .result-placeholder-grid {{ grid-template-columns: repeat(2, 1fr); }}
}}
.result-placeholder-card {{
  aspect-ratio: 4/3; background: #101010; border: 1px solid #2a2a26; border-radius: 12px;
  display: flex; align-items: center; justify-content: center;
  color: {brand.MUTED}; font-size: 14px; text-align: center; padding: 12px;
}}

/* confirmation-example page: toast, RSVP mock, person card, doc modal, FAQ grid */
.badge.urgent {{ color: #ff5c5c; border-color: rgba(255, 92, 92, 0.4); box-shadow: 0 0 16px rgba(255, 92, 92, 0.35); }}
.badge.urgent .dot {{ background: #ff5c5c; box-shadow: 0 0 8px 2px rgba(255, 92, 92, 0.8); animation: none; }}
.toast {{
  max-width: 480px; margin: 0 auto 32px; display: flex; align-items: flex-start; gap: 14px;
  background: rgba(31, 191, 117, 0.08); border: 1px solid rgba(31, 191, 117, 0.35); border-radius: 12px;
  padding: 16px 18px; text-align: left; position: relative;
  opacity: 0; transform: translateY(-12px); transition: opacity .4s ease, transform .4s ease;
}}
.toast.show {{ opacity: 1; transform: translateY(0); }}
.toast-check {{
  flex-shrink: 0; width: 28px; height: 28px; border-radius: 50%; background: #1fbf75;
  display: flex; align-items: center; justify-content: center; color: #fff; font-size: 14px;
}}
.toast-title {{ font-weight: 700; font-size: 15px; margin-bottom: 2px; color: {brand.WHITE}; }}
.toast-sub {{ font-size: 13.5px; color: {brand.MUTED}; }}
.toast-close {{ position: absolute; top: 14px; right: 14px; background: none; border: none; color: {brand.MUTED}; font-size: 16px; cursor: pointer; }}

.person-intro {{
  max-width: 520px; margin: 0 auto 32px; display: flex; align-items: center; gap: 16px; text-align: left;
  border: 1px solid #2a2a26; border-radius: 14px; padding: 20px; background: #101010;
}}
.person-avatar {{
  width: 56px; height: 56px; border-radius: 50%; background: {brand.ACCENT}; color: #0a0a0a;
  display: flex; align-items: center; justify-content: center; font-weight: 800; font-size: 18px; flex-shrink: 0;
  font-family: {brand.HEADLINE_FONT};
}}
.person-name {{ font-weight: 700; font-size: 15px; margin-bottom: 2px; color: {brand.WHITE}; }}
.person-role {{ font-size: 12px; color: {brand.ACCENT}; margin-bottom: 6px; font-weight: 600; text-transform: uppercase; letter-spacing: 0.06em; }}
.person-desc {{ font-size: 14px; color: {brand.MUTED}; line-height: 1.5; }}

.rsvp-card {{ max-width: 520px; margin: 0 auto 28px; border: 1px solid #2a2a26; border-radius: 14px; overflow: hidden; text-align: left; background: #101010; }}
.rsvp-sender {{ padding: 14px 18px; font-size: 13px; color: {brand.MUTED}; border-bottom: 1px solid #2a2a26; }}
.rsvp-event-header {{ padding: 14px 18px; display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #2a2a26; }}
.rsvp-event-header .title {{ font-weight: 700; font-size: 14px; color: {brand.WHITE}; }}
.rsvp-event-header .cal-link {{ font-size: 12px; color: {brand.ACCENT}; }}
.rsvp-body {{ display: flex; gap: 16px; padding: 18px; }}
.rsvp-date-box {{ flex-shrink: 0; width: 56px; border: 1px solid #2a2a26; border-radius: 8px; text-align: center; overflow: hidden; }}
.rsvp-date-box .mon {{ background: #ff5c5c; color: #fff; font-size: 10px; font-weight: 700; padding: 2px 0; text-transform: uppercase; }}
.rsvp-date-box .day {{ font-size: 20px; font-weight: 800; padding: 4px 0 0; color: {brand.WHITE}; }}
.rsvp-date-box .dow {{ font-size: 10px; color: {brand.MUTED}; padding-bottom: 4px; }}
.rsvp-details {{ flex: 1; }}
.rsvp-row {{ font-size: 13px; margin-bottom: 6px; color: {brand.MUTED}; }}
.rsvp-row .label {{ display: inline-block; width: 52px; color: {brand.WHITE}; font-weight: 600; }}
.rsvp-yesno {{ display: flex; gap: 8px; margin-top: 12px; }}
.rsvp-yesno button {{ border: 1px solid #2a2a26; background: transparent; color: {brand.WHITE}; border-radius: 6px; padding: 6px 14px; font-size: 12.5px; cursor: pointer; font-family: {brand.BODY_FONT}; }}
.rsvp-yesno button.yes {{ background: {brand.ACCENT}; color: #0a0a0a; font-weight: 700; border-color: {brand.ACCENT}; }}
.rsvp-notice {{ padding: 14px 18px; border-top: 1px solid #2a2a26; background: rgba({brand.ACCENT_RGB}, 0.06); }}
.rsvp-notice .title {{ font-size: 13px; font-weight: 700; margin-bottom: 4px; color: {brand.WHITE}; }}
.rsvp-notice .sub {{ font-size: 12.5px; color: {brand.MUTED}; margin-bottom: 8px; }}
.rsvp-notice a {{ display: inline-block; font-size: 12.5px; font-weight: 700; color: #0a0a0a; background: {brand.ACCENT}; padding: 6px 12px; border-radius: 6px; text-decoration: none; }}
.rsvp-meet-box {{ padding: 16px 18px; border-top: 1px solid #2a2a26; display: flex; justify-content: space-between; align-items: center; gap: 16px; }}
.rsvp-meet-box .event-name-label {{ font-size: 11px; color: {brand.MUTED}; text-transform: uppercase; letter-spacing: 0.05em; }}
.rsvp-meet-box .event-name {{ font-size: 14px; font-weight: 700; margin: 4px 0; color: {brand.WHITE}; }}
.rsvp-meet-box .location {{ font-size: 12px; color: {brand.MUTED}; }}
.join-btn {{ flex-shrink: 0; background: {brand.ACCENT}; color: #0a0a0a; border: none; border-radius: 6px; padding: 10px 16px; font-weight: 700; font-size: 12.5px; cursor: pointer; }}

.steps-row {{ display: flex; gap: 16px; max-width: 520px; margin: 0 auto 20px; }}
.step-card {{ flex: 1; border: 1px solid #2a2a26; border-radius: 12px; padding: 16px; text-align: left; background: #101010; }}
.step-card .letter {{
  display: inline-flex; align-items: center; justify-content: center; width: 24px; height: 24px; border-radius: 50%;
  background: {brand.ACCENT}; color: #0a0a0a; font-weight: 800; font-size: 12px; margin-bottom: 10px;
}}
.step-card .title {{ font-weight: 700; font-size: 14px; margin-bottom: 4px; color: {brand.WHITE}; }}
.step-card .desc {{ font-size: 13px; color: {brand.MUTED}; }}
.spam-note {{ font-size: 12.5px; color: {brand.MUTED}; margin-top: 8px; }}

.doc-btn {{
  display: inline-block; background: {brand.ACCENT}; color: #0a0a0a; font-weight: 700; font-size: 15px;
  padding: 16px 32px; border-radius: 999px; border: none; cursor: pointer; font-family: {brand.HEADLINE_FONT};
  box-shadow: 0 0 24px rgba({brand.ACCENT_RGB}, 0.45);
}}
.modal-overlay {{
  display: none; position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(0, 0, 0, 0.8);
  z-index: 10000; align-items: center; justify-content: center; padding: 24px;
}}
.modal-overlay.open {{ display: flex; }}
.modal-box {{
  width: 100%; max-width: 960px; height: 80vh; background: #0a0a0a; border: 1px solid {brand.ACCENT};
  border-radius: 14px; overflow: hidden; position: relative; box-shadow: 0 0 40px rgba({brand.ACCENT_RGB}, 0.5);
}}
.modal-close {{
  position: absolute; top: 12px; right: 12px; z-index: 2; background: rgba(255, 255, 255, 0.1); color: {brand.WHITE};
  border: none; border-radius: 50%; width: 32px; height: 32px; font-size: 16px; cursor: pointer;
}}
.modal-inner {{ width: 100%; height: 100%; display: flex; align-items: center; justify-content: center; color: {brand.MUTED}; font-size: 14px; text-align: center; padding: 24px; }}

.faq-grid {{ display: grid; grid-template-columns: repeat(2, 1fr); gap: 20px; text-align: left; }}
.faq-item .video-frame {{ margin-bottom: 10px; }}
.faq-item .faq-q {{ font-size: 13.5px; font-weight: 700; color: {brand.WHITE}; }}
@media (max-width: 600px) {{ .faq-grid {{ grid-template-columns: 1fr; }} }}

.cards {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 16px; }}
.card {{
  border: 1px solid #2a2a26; border-radius: 8px; padding: 20px;
  color: inherit; background: #101010; display: flex; flex-direction: column;
}}
.card .num {{ color: {brand.ACCENT}; font-size: 13px; letter-spacing: 0.08em; margin-bottom: 10px; }}
.card h3 {{ font-size: 17px; margin-bottom: 6px; }}
.card p {{ font-size: 14px; color: {brand.MUTED}; margin-bottom: 18px; flex-grow: 1; }}
.card-btn {{
  display: inline-block; text-align: center; background: {brand.ACCENT}; color: #0a0a0a;
  text-decoration: none; font-weight: 700; font-size: 14px; padding: 10px 16px;
  border-radius: 6px; box-shadow: 0 0 14px rgba({brand.ACCENT_RGB}, 0.5);
  transition: box-shadow 0.15s, transform 0.15s;
}}
.card-btn:hover {{ box-shadow: 0 0 22px rgba({brand.ACCENT_RGB}, 0.85); transform: translateY(-1px); }}
.section-title-big {{ font-size: clamp(30px, 4.5vw, 42px); margin: 64px 0 32px; text-align: center; }}
.cards.built-cards {{ grid-template-columns: repeat(2, 1fr); gap: 22px; }}
.built-cards .card:nth-child(3):last-child {{ grid-column: 1 / -1; max-width: calc(50% - 11px); margin: 0 auto; }}
@media (max-width: 560px) {{
  .cards.built-cards {{ grid-template-columns: 1fr; }}
  .built-cards .card:nth-child(3):last-child {{ max-width: none; }}
}}
.built-cards .card {{ padding: 28px; }}
.built-cards .card .num {{ font-size: 15px; }}
.built-cards .card h3 {{ font-size: 20px; margin-bottom: 10px; }}
.built-cards .card p {{ font-size: 15px; }}
.built-cards .card-btn {{ padding: 13px 22px; font-size: 15px; }}
.faq-open-line {{ font-style: italic; color: {brand.MUTED}; margin-bottom: 12px; }}
.big-panel {{
  border: 1px solid #2a2a26; border-radius: 8px; padding: 32px;
  background: #101010; margin-top: 22px;
}}
.big-panel .num {{ color: {brand.ACCENT}; font-size: 15px; letter-spacing: 0.08em; margin-bottom: 14px; }}
.big-panel h3 {{ font-size: 22px; margin-bottom: 10px; }}
.big-panel p.desc {{ color: {brand.MUTED}; font-size: 15px; margin-bottom: 26px; }}
.tag-label {{
  text-align: center; color: {brand.MUTED}; text-transform: uppercase;
  letter-spacing: 0.1em; font-size: 13px; margin-bottom: 16px;
}}
.cta-button {{
  display: inline-block; background: {brand.ACCENT}; color: #0a0a0a;
  font-family: {brand.HEADLINE_FONT}; font-weight: {brand.HEADLINE_WEIGHT}; text-decoration: none;
  padding: 16px 32px; border-radius: 6px; font-size: 17px; margin-top: 8px;
}}
footer {{ margin-top: 64px; color: {brand.WHITE}; font-size: 13px; text-align: center; }}
.quote {{ border-left: 2px solid {brand.ACCENT}; padding-left: 16px; color: {brand.MUTED}; font-style: italic; margin: 24px 0; }}

/* ICP Avatar Research page: top row, two-tone headline, section groups, accordions */
.icp-top-row {{ margin-bottom: 24px; }}
.back-link {{ color: {brand.ACCENT}; text-decoration: none; font-weight: 700; font-size: 14px; }}
.back-link:hover {{ text-decoration: underline; }}
.icp-section-header {{
  color: {brand.ACCENT}; font-weight: 800; font-family: {brand.HEADLINE_FONT}; font-size: 15px;
  text-transform: uppercase; letter-spacing: 0.04em; margin: 48px 0 16px;
}}
.accordion-item {{ border: 1px solid #2a2a26; border-radius: 10px; margin-bottom: 12px; overflow: hidden; background: #101010; }}
.accordion-header {{
  display: flex; justify-content: space-between; align-items: center; gap: 12px;
  padding: 16px 20px; cursor: pointer; font-weight: 700; color: {brand.WHITE}; font-size: 15px;
  font-family: {brand.HEADLINE_FONT};
}}
.accordion-header .chevron {{ flex-shrink: 0; color: {brand.MUTED}; transition: transform 0.2s ease; }}
.accordion-item.open .accordion-header .chevron {{ transform: rotate(180deg); }}
.accordion-body {{ max-height: 0; overflow: hidden; transition: max-height 0.3s ease; padding: 0 20px; }}
.accordion-item.open .accordion-body {{ padding: 0 20px 18px; }}
.accordion-body ul {{ margin-left: 18px; }}
.accordion-body li {{ font-size: 14.5px; color: {brand.WHITE}; margin-bottom: 8px; line-height: 1.5; }}
.cta-wrap {{ text-align: center; margin: 48px 0; }}
.cta-glow {{
  display: inline-block; background: {brand.ACCENT}; color: #0a0a0a;
  font-family: {brand.HEADLINE_FONT}; font-weight: {brand.HEADLINE_WEIGHT}; text-decoration: none;
  padding: 18px 40px; border-radius: 999px; font-size: 18px;
  box-shadow: 0 0 32px rgba({brand.ACCENT_RGB}, 0.45);
}}
h2.section-title {{ font-size: clamp(24px, 3vw, 32px); margin: 64px 0 12px; text-align: center; }}
p.section-sub {{ color: {brand.MUTED}; text-align: center; max-width: 560px; margin: 0 auto 32px; }}
.results-grid {{ display: grid; gap: 20px; }}
.result-card {{ border: 1px solid #2a2a26; border-radius: 8px; padding: 24px; background: #101010; }}
.result-card .top {{
  display: flex; flex-direction: column; align-items: center; gap: 10px;
  text-align: center; margin-bottom: 18px;
}}
.result-card .top b {{ font-size: 20px; }}
.result-card img.avatar {{ width: 72px; height: 72px; border-radius: 50%; object-fit: cover; border: 2px solid {brand.ACCENT}; }}
.result-badge {{
  display: inline-block; background: {brand.ACCENT}; color: #0a0a0a;
  border: 1px solid {brand.ACCENT}; border-radius: 999px; padding: 8px 20px;
  font-weight: 700; font-size: 15px;
}}
.result-card p {{ color: {brand.MUTED}; font-size: 15px; }}
.proof-images {{ margin-top: 16px; }}
.proof-images a {{ display: block; }}
.proof-images img {{
  border-radius: 8px; border: 1px solid #2a2a26;
  display: block; transition: border-color 0.15s;
}}
.proof-images a:hover img {{ border-color: {brand.ACCENT}; }}
.proof-images .caption {{
  font-size: 12px; color: {brand.MUTED}; text-align: center; margin-top: 6px;
}}
.proof-main {{ margin-bottom: 16px; }}
.proof-main img {{ width: 100%; max-width: 100%; }}
.proof-row {{ display: flex; gap: 12px; }}
.proof-row-item {{ flex: 1; min-width: 0; }}
.proof-row-item img {{ width: 100%; max-height: 420px; object-fit: cover; object-position: top; }}
@media (max-width: 560px) {{ .proof-row {{ flex-direction: column; }} }}
.process-summary {{ text-align: center; max-width: 620px; margin: 0 auto 40px; color: {brand.MUTED}; }}
.process-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); gap: 20px; }}
.process-step {{ text-align: center; }}
.process-step .circle {{
  width: 44px; height: 44px; border-radius: 50%; border: 1px solid {brand.ACCENT};
  color: {brand.ACCENT}; display: flex; align-items: center; justify-content: center;
  font-family: {brand.HEADLINE_FONT}; font-weight: 700; margin: 0 auto 14px;
  box-shadow: 0 0 14px 2px rgba({brand.ACCENT_RGB}, 0.6);
}}
.process-step h3 {{ font-size: 16px; margin-bottom: 6px; }}
.process-step p {{ font-size: 13px; color: {brand.MUTED}; }}
.value-stack {{ display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }}
@media (max-width: 640px) {{ .value-stack {{ grid-template-columns: 1fr; }} }}
.value-col {{ border: 1px solid #2a2a26; border-radius: 8px; padding: 24px; background: #101010; }}
.value-col.paid {{ border-color: {brand.ACCENT}; box-shadow: 0 0 26px rgba({brand.ACCENT_RGB}, 0.35); }}
.value-col h4 {{ font-family: {brand.HEADLINE_FONT}; font-size: 15px; margin-bottom: 12px; }}
.value-col .cat {{ color: {brand.ACCENT}; text-transform: uppercase; font-size: 12px; letter-spacing: 0.08em; margin: 18px 0 8px; }}
.value-col .cat:first-of-type {{ margin-top: 0; }}
.value-col ul {{ margin-left: 18px; }}
.value-col li {{ font-size: 14px; color: {brand.WHITE}; margin-bottom: 8px; }}
.team-grid {{
  display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 360px));
  gap: 24px; justify-content: center;
}}
.team-card {{
  border: 1px solid {brand.ACCENT}; border-radius: 12px; padding: 40px; background: #101010;
  width: 100%; max-width: 360px; margin: 0 auto; text-align: center;
  box-shadow: 0 0 26px rgba({brand.ACCENT_RGB}, 0.35);
}}
.team-card img.avatar {{ width: 100px; height: 100px; border-radius: 50%; object-fit: cover; margin-bottom: 20px; border: 3px solid {brand.ACCENT}; }}
.team-card h3 {{ font-size: 26px; margin-bottom: 6px; }}
.team-card .role {{ color: {brand.MUTED}; font-size: 15px; margin-bottom: 22px; }}
.team-card .contact {{ font-size: 15px; color: {brand.MUTED}; text-align: left; line-height: 2; }}
.team-card .contact a {{ color: {brand.ACCENT}; text-decoration: none; }}
.team-card .contact a:hover {{ text-decoration: underline; }}
"""


def _title_case(text):
    return " ".join(w[:1].upper() + w[1:] if w else w for w in text.split(" "))


def _shell(body, prospect_name=None, body_class=None):
    display_text = _title_case(
        f"Made exclusively for {prospect_name} | {brand.BRAND_LOGO_TEXT}"
        if prospect_name else brand.BRAND_LOGO_TEXT
    )
    body_class_attr = f' class="{esc(body_class)}"' if body_class else ""
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(display_text)}</title>
<link rel="icon" type="image/png" href="../assets/logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="{brand.GOOGLE_FONTS_LINK}" rel="stylesheet">
<style>{_BASE_CSS}</style>
</head>
<body{body_class_attr}>
<div class="wrap">
{body}
<footer>{esc(display_text)}</footer>
</div>
</body>
</html>"""


def _badge(prospect, large=False):
    name = first_name(prospect.get("display_name_override") or prospect.get("name"))
    avatar = prospect.get("avatar_url")
    img_html = f'<img src="{esc(avatar)}" alt="{esc(name)}">' if avatar else ""
    cls = "badge badge-large" if large else "badge"
    return f"""<div class="{cls}"><span class="dot"></span>EXCLUSIVELY FOR <span class="badge-divider">|</span> {img_html}<b>{esc(name)}</b></div>"""


def _cta_button(label="Schedule Call"):
    return f'<div class="cta-wrap"><a class="cta-glow" href="#book">{esc(label)}</a></div>'


def _results_section():
    cards = []
    for case in brand.CASE_STUDIES:
        avatar_html = (
            f'<img class="avatar" src="{esc(case["avatar_url"])}" alt="">' if case.get("avatar_url") else ""
        )
        video_html = (
            f'<div class="video-frame" style="margin-top:14px;"><iframe src="{esc(case["video_embed_url"])}" '
            'allow="autoplay; fullscreen" allowfullscreen></iframe></div>'
            if case.get("video_embed_url") else ""
        )
        proof_images_html = ""
        if case.get("proof_images"):
            images = case["proof_images"]

            def _img_link(src):
                return (
                    f'<a href="{esc(src)}" target="_blank" rel="noopener"><img src="{esc(src)}" alt="Proof"></a>'
                    f'<div class="caption">Click to view full size</div>'
                )

            main_html = f'<div class="proof-main">{_img_link(images[0])}</div>' if images else ""
            row_html = ""
            if len(images) > 1:
                row_items = "".join(f'<div class="proof-row-item">{_img_link(src)}</div>' for src in images[1:])
                row_html = f'<div class="proof-row">{row_items}</div>'
            proof_images_html = f'<div class="proof-images">{main_html}{row_html}</div>'
        cards.append(f"""<div class="result-card">
  <div class="top">
    {avatar_html}
    <b>{esc(case["client_name"])}</b>
    <span class="result-badge">{esc(case["result_badge"])}</span>
  </div>
  <p>{esc(case["description"])}</p>
  {proof_images_html}
  {video_html}
</div>""")
    return f"""<h2 class="section-title">Our Clients Are <span class="accent">Winning</span></h2>
<div class="results-grid">{"".join(cards)}</div>"""


def _process_section():
    steps = "\n".join(
        f'<div class="process-step"><div class="circle">{s["n"]}</div><h3>{esc(s["title"])}</h3><p>{esc(s["desc"])}</p></div>'
        for s in brand.PROCESS_STEPS
    )
    return f"""<h2 class="section-title">{esc(brand.PROCESS_HEADLINE)}</h2>
<p class="section-sub">{esc(brand.PROCESS_SUMMARY)}</p>
<div class="process-grid">{steps}</div>"""


def _value_stack_section():
    paid_cats = "\n".join(
        f'<div class="cat">{esc(cat)}</div><ul>' + "".join(f"<li>{esc(item)}</li>" for item in items) + "</ul>"
        for cat, items in brand.FULL_SERVICE_DELIVERABLES.items()
    )
    free_items = "".join(
        f"<li>{esc(title)}</li>"
        for _, title, _, _ in _BUILT_FOR_YOU_ITEMS
    ) + f"<li>{esc(_FAQ_PANEL_ITEM[1])}</li>"
    return f"""<h2 class="section-title">What You Got Today vs <span class="accent">What You Get If You Work With Us</span></h2>
<div class="value-stack">
  <div class="value-col"><h4>What You Got Today (Free)</h4><ul>{free_items}</ul></div>
  <div class="value-col paid"><h4>What You Get If You Work With Us</h4>{paid_cats}</div>
</div>"""


def _team_section():
    cards = []
    for member in brand.TEAM_MEMBERS:
        avatar_html = (
            f'<img class="avatar" src="{esc(member["avatar_url"])}" alt="">' if member.get("avatar_url") else ""
        )
        instagram_handle = member.get("instagram", "").lstrip("@")
        youtube_handle = member.get("youtube", "").lstrip("@")
        youtube_line = (
            f'<br>YouTube: <a href="https://youtube.com/@{esc(youtube_handle)}" target="_blank" rel="noopener">{esc(member["youtube"])}</a>'
            if member.get("youtube") else ""
        )
        cards.append(f"""<div class="team-card">
  {avatar_html}
  <h3>{esc(member["name"])}</h3>
  <div class="role">{esc(member["title"])}</div>
  <div class="contact">
    Email: <a href="mailto:{esc(member["email"])}">{esc(member["email"])}</a><br>
    Phone: {esc(member["phone"])}<br>
    Instagram: <a href="https://instagram.com/{esc(instagram_handle)}" target="_blank" rel="noopener">{esc(member["instagram"])}</a>{youtube_line}
  </div>
</div>""")
    return f"""<h2 class="section-title-big">Quick Bio</h2>
<div class="team-grid">{"".join(cards)}</div>"""


_BUILT_FOR_YOU_ITEMS = [
    ("01", "Application Page", "Book-A-Call funnel landing page.", "application-example.html"),
    ("02", "Confirmation Page", "Post booking page, breaks limiting beliefs, gets leads pre-sold on the opportunity and program - increases show rate, close rate, etc.", "confirmation-example.html"),
    ("03", "ICP Avatar Research", "Deep-dive into your ideal client. Their fears, desires, objections, and buying triggers. Use this doc to tighten your copywriting (Emails, Instagram reels, YouTube videos, etc).", "icp-sheet.html"),
]

_FAQ_PANEL_ITEM = ("04", "FAQ Breakout Video Scripts", "{n} ready-to-film scripts, personalized to break limiting beliefs, gets leads pre-sold, and ultimately make more money.")


def _get_faq_scripts(prospect):
    """Returns this prospect's FAQ breakout scripts. Per the Breakout Video
    SOP, these should resonate specifically with THIS prospect's ICP, not a
    shared generic set — so a per-prospect "faq_scripts_override" in
    prospects_scored.json (a list of {question, open, answer} dicts, written
    from that prospect's own real icp_research, e.g. real objections/beliefs
    surfaced in their research) always wins over the niche-generic
    brand.FAQ_SCRIPT_TEMPLATES fallback used for prospects not yet
    researched this deeply."""
    return prospect.get("faq_scripts_override") or brand.FAQ_SCRIPT_TEMPLATES


def _built_for_you_cards(prospect):
    niche_display = config.NICHE_DISPLAY_NAMES.get(prospect.get("niche"), prospect.get("niche") or "your niche")
    faq_scripts = _get_faq_scripts(prospect)
    cards = "\n".join(
        f'<div class="card"><div class="num">{num}</div><h3>{esc(title)}</h3><p>{esc(desc)}</p>'
        f'<a class="card-btn" href="{href}" target="_blank" rel="noopener">View Page</a></div>'
        for num, title, desc, href in _BUILT_FOR_YOU_ITEMS
    )
    num, title, desc_template = _FAQ_PANEL_ITEM
    desc = desc_template.format(n=len(faq_scripts))
    rows = "\n".join(
        _faq_accordion_item(
            faq["question"].format(niche=niche_display),
            faq["open"].format(niche=niche_display),
            faq["answer"].format(niche=niche_display),
        )
        for faq in faq_scripts
    )
    faq_panel = f"""<div class="big-panel">
  <div class="num">{num}</div>
  <h3>{esc(title)}</h3>
  <p class="desc">{esc(desc)}</p>
  {rows}
</div>"""
    return (
        f'<h2 class="section-title-big">Here\'s What I Built For You</h2>'
        f'<div class="cards built-cards">{cards}</div>'
        f'{faq_panel}'
        f'{_ACCORDION_TOGGLE_SCRIPT}'
    )


def _calendly_themed_url():
    """Calendly supports theming its embed via query params — hex colors,
    no '#'. Matches the page's own brand colors (black/purple/white)
    instead of Calendly's default light-blue theme."""
    bg = brand.BG_COLOR.lstrip("#")
    text = brand.WHITE.lstrip("#")
    primary = brand.ACCENT.lstrip("#")
    separator = "&" if "?" in brand.CALENDLY_URL else "?"
    return f"{brand.CALENDLY_URL}{separator}background_color={bg}&text_color={text}&primary_color={primary}"


def render_application_page(prospect):
    name = first_name(prospect.get("display_name_override") or prospect.get("name"))

    calendly_block = (
        f'<div class="calendly-frame">'
        f'<div class="calendly-inline-widget" data-url="{esc(_calendly_themed_url())}" style="min-width:320px;height:630px;"></div>'
        '</div>'
        '<script src="https://assets.calendly.com/assets/external/widget.js" async></script>'
        if brand.CALENDLY_URL and not brand.CALENDLY_URL.endswith("REPLACE_ME")
        else '<div class="video-frame">[ CALENDLY EMBED GOES HERE — set CALENDLY_URL in pagegen/brand_config.py ]</div>'
    )

    body = f"""
<div class="hero">
{_badge(prospect, large=True)}
<h1>Our Client Generated <span class="accent">{esc(brand.PROOF_RESULT_STAT)}</span> {esc(brand.PROOF_CONTEXT)}.</h1>
<p class="subhead">{esc(brand.PROOF_SUBHEAD)}</p>
</div>

<div class="divider"></div>

{_built_for_you_cards(prospect)}

{_cta_button()}

{_results_section()}

{_cta_button()}

<h2 class="section-title" id="book">Book Your Call</h2>
{calendly_block}

{_process_section()}

{_cta_button()}

{_value_stack_section()}

{_cta_button()}

{_team_section()}
"""
    return _shell(body, prospect_name=name)


def render_confirmation_page(prospect):
    name = first_name(prospect.get("display_name_override") or prospect.get("name"))
    body = f"""
{_badge(prospect)}
<h1>You're Booked, <span class="accent">{esc(name)}</span>.</h1>
<p class="subhead">Check your inbox for the calendar invite. Before the call, take two minutes to look at
the ICP breakdown we put together on you — it's the same thinking that'll shape what we build together.</p>
<a class="cta-button" href="icp-sheet.html" target="_blank" rel="noopener">See Your ICP Breakdown →</a>
"""
    return _shell(body, prospect_name=name)


def render_application_example_page(prospect):
    """A standalone demo application/VSL page. Flow matches the reference
    builds (mbxwicks.com/application-page-mbxwicks and Wealth University's
    application page): flashing 'now accepting applications' badge, headline,
    one short guarantee/proof line, Step 1 VSL, a 'Get Started Today' button,
    Step 2 application form, then Results with case studies. No process
    breakdown, no value stack, no price, no FAQ block on this page — that
    stays on the confirmation/pre-call assets, per the application-page SOP.
    Headline checklist, applied every time: (1) matches the target
    customer's real awareness level — most of these YouTube audiences are
    aspiring beginners (problem-aware: they know the pain, not the
    mechanism), a few are practicing insiders fluent in the niche's own
    jargon (solution-aware: naming a specific mechanism lands). Which one
    applies is set per niche in icp_content.py, not assumed uniformly.
    Problem-aware niches use a fixed format: "Stop Trading Your Time For A
    Paycheck - See How Beginners Are Earning {X} {doing Y}" — the shared
    pain stays constant, only the earning amount and the specific
    mechanism/activity change per niche, written as a flowing continuation
    of the sentence, not a bracketed-off parenthetical. The mechanism should
    be genuinely specific to what this prospect's own business actually is
    (e.g. an AI automation agency, not a generic "agency") whenever we know
    that, and the earning figure should match what the prospect themselves
    actually says in their own content when we know it (e.g. a creator who
    talks about hitting $500/day beats a generic "$10K/month"). Both are set
    via the prospect's own "headline_mechanism_override" /
    "headline_earning_override" fields in prospects_scored.json, falling
    back to the niche-level default in icp_content.py otherwise. (2) hits at
    least 2 of the 4 U's (Urgent,
    Useful, Unique, Ultra-Specific), (3) answers 'what's in it for me'.
    Anywhere we don't have the prospect's own verified numbers, video, or a
    real guarantee mechanic, a bracketed placeholder is used instead of a
    fabricated one."""
    name = first_name(prospect.get("display_name_override") or prospect.get("name"))
    icp = get_icp_content(prospect.get("niche"))
    mechanism = prospect.get("headline_mechanism_override") or icp.get("headline_mechanism")
    earning = prospect.get("headline_earning_override") or icp.get("headline_earning")

    if prospect.get("headline_override"):
        # The two fixed sentence templates below assume the recipient reads
        # as an aspiring beginner chasing a first dollar figure. That breaks
        # down for prospects who are themselves an established authority
        # (a credibility stat like "27+ years in business" doesn't fit
        # grammatically into "beginners are earning ___") or whose real
        # offer isn't income-framed (e.g. a career-placement mechanism).
        # headline_override carries the full pre-written headline (with its
        # own <span class="accent"> wrapping) for exactly those cases.
        headline = prospect["headline_override"]
    elif icp["awareness_level"] == "solution_aware":
        headline = (
            f'Stop {esc(icp["headline_pain"])} and '
            f'<span class="accent">{esc(mechanism)} in {esc(icp["headline_timeframe"])}</span>'
        )
    else:
        headline = (
            f'Stop Trading Your Time For A Paycheck - See How Beginners Are Earning '
            f'<span class="accent">{esc(earning)} {esc(mechanism)}</span>'
        )

    typeform_block = (
        f'<div class="embed-frame"><div data-tf-live="{esc(brand.APPLICATION_TYPEFORM_ID)}"></div></div>'
        '<script src="https://embed.typeform.com/next/embed.js"></script>'
        if brand.APPLICATION_TYPEFORM_ID
        else '<div class="video-frame">[ APPLICATION FORM GOES HERE, swap in your own Typeform or GHL form embed ]</div>'
    )

    body = f"""
<div class="hero">
  <div class="badge"><span class="dot"></span>NOW ACCEPTING APPLICATIONS</div>
  <h1>{headline}</h1>
  <p class="subhead">[Add your guarantee or best verified client result here]</p>
</div>

<div class="tag-label">Step 1 &middot; Watch This Video</div>
<div class="video-frame vsl-placeholder">
  <div class="play-circle"></div>
  <div class="listen-text">Your video has already started. Click to listen.</div>
  <div class="placeholder-note">( VSL GOES HERE )</div>
</div>

<div class="cta-wrap"><a class="cta-glow" href="#apply">Get Started Today</a></div>

<div class="tag-label" id="apply">Step 2 &middot; Submit Your Application</div>
{typeform_block}

<div class="divider"></div>

<h2 class="section-title">Results</h2>
<div class="result-placeholder-grid">
{"".join(f'<div class="result-placeholder-card">Client Result #{i}</div>' for i in range(1, 16))}
</div>
"""
    return _shell(body, prospect_name=name, body_class="glow-bg")


def render_confirmation_example_page(prospect):
    """A standalone demo confirmation/pre-call page, built per the
    Confirmation Page SOP: toast + confetti on load, a video gate ('watch
    this before your call'), a confirm-your-call section (person-intro card
    + mock calendar RSVP + two-step instructions + spam note), a process
    video explaining the same unique mechanism named on the application
    page (icp_content.py's "process_action" — a second-person imperative
    version of the same mechanism as headline_mechanism, not a re-derived
    or unrelated one, so the two pages stay congruent), a Program Doc
    modal, an FAQ video grid (reusing the same 6 FAQ scripts already built
    as a free resource, for funnel cohesion), and a Results grid (same
    placeholder-card format as the application page's Results section, for
    visual consistency across the funnel). No pricing.
    Full guarantee terms belong here (the application page only teases
    them) but since we don't have this prospect's real guarantee mechanic,
    that section is a bracketed placeholder rather than fabricated. Video
    IDs, the sending email, exact date/time, and the Program Doc embed are
    all real assets the prospect has to supply, so they're placeholders
    too."""
    name = first_name(prospect.get("display_name_override") or prospect.get("name"))
    full_name = prospect.get("display_name_override") or prospect.get("name") or name
    niche_display = config.NICHE_DISPLAY_NAMES.get(prospect.get("niche"), prospect.get("niche") or "your niche")
    icp = get_icp_content(prospect.get("niche"))
    process_action = prospect.get("process_action_override") or icp.get("process_action")
    program_name = f"{full_name}'s Program"
    call_name = "Evaluation Session"
    initials = "".join(p[0].upper() for p in full_name.split()[:2] if p) or "?"

    faq_items = "".join(f"""<div class="faq-item">
  <div class="video-frame vsl-placeholder">
    <div class="play-circle"></div>
    <div class="placeholder-note">( VIDEO GOES HERE )</div>
  </div>
  <div class="faq-q">{esc(faq["question"].format(niche=niche_display))}</div>
</div>""" for faq in _get_faq_scripts(prospect))

    body = f"""
<canvas id="confetti-canvas" style="position:fixed;top:0;left:0;width:100%;height:100%;pointer-events:none;z-index:9999;"></canvas>

<div class="hero">
<div class="toast" id="app-toast">
  <div class="toast-check">&#10003;</div>
  <div>
    <div class="toast-title">Application received</div>
    <div class="toast-sub">Someone will contact you within 10 minutes</div>
  </div>
  <button class="toast-close" onclick="document.getElementById('app-toast').classList.remove('show')">&#10005;</button>
</div>

<div class="badge urgent"><span class="dot"></span>ACTION REQUIRED</div>
<h1>Your <span class="accent">{esc(call_name)}</span> Has Been Booked, But Is <span class="underline-red">Not Yet Confirmed</span>. Watch This Video Before Anything Else</h1>
<p class="subhead">This short video covers exactly what to expect on the call and how to get the most out of it</p>
</div>
<div class="video-frame vsl-placeholder">
  <div class="play-circle"></div>
  <div class="listen-text">Your video has already started. Click to listen.</div>
  <div class="placeholder-note">( WELCOME VIDEO GOES HERE )</div>
</div>

<div class="divider"></div>

<div class="hero">
<div class="badge"><span class="dot"></span>CONFIRM YOUR CALL</div>
<h2 class="section-title">Confirm The Call From <span class="accent">{esc(full_name)}</span></h2>
<p class="subhead">You'll receive a calendar invite at the email you applied with. When it arrives, do these two things</p>
</div>

<div class="person-intro">
  <div class="person-avatar">{esc(initials)}</div>
  <div>
    <div class="person-name">{esc(full_name)}</div>
    <div class="person-role">Founder</div>
    <div class="person-desc">You'll be speaking directly with {esc(name)} about your specific situation and goals</div>
  </div>
</div>

<div class="rsvp-card">
  <div class="rsvp-sender"><strong>{esc(full_name)}</strong> &lt;[Add your sending email]&gt;</div>
  <div class="rsvp-event-header">
    <div class="title">[Your Name] and {esc(full_name)}</div>
    <div class="cal-link">View on Google Calendar</div>
  </div>
  <div class="rsvp-body">
    <div class="rsvp-date-box">
      <div class="mon">[MON]</div>
      <div class="day">[DD]</div>
      <div class="dow">[DAY]</div>
    </div>
    <div class="rsvp-details">
      <div class="rsvp-row"><span class="label">When</span>[Add the confirmed date and time]</div>
      <div class="rsvp-row"><span class="label">Where</span>Google Meet</div>
      <div class="rsvp-row"><span class="label">Who</span>{esc(full_name)}*</div>
      <div class="rsvp-yesno">
        <button class="yes">Yes</button>
        <button>Maybe</button>
        <button>No</button>
      </div>
    </div>
  </div>
  <div class="rsvp-notice">
    <div class="title">This event isn't in your calendar yet</div>
    <div class="sub">Do you want to automatically add this and future invitations from {esc(full_name)} to your calendar</div>
    <a href="#">Add to calendar</a>
  </div>
  <div class="rsvp-meet-box">
    <div>
      <div class="event-name-label">Event Name</div>
      <div class="event-name">{esc(program_name)} | {esc(call_name)}</div>
      <div class="location">This is a Google Meet web conference. You can join from your computer, tablet, or smartphone</div>
    </div>
    <button class="join-btn">Join With Google Meet</button>
  </div>
</div>

<div class="steps-row">
  <div class="step-card">
    <div class="letter">A</div>
    <div class="title">Click "Add To Calendar"</div>
    <div class="desc">So the event lands in your calendar and you get a reminder</div>
  </div>
  <div class="step-card">
    <div class="letter">B</div>
    <div class="title">RSVP "Yes" To The Invite</div>
    <div class="desc">So {esc(full_name)} knows to expect you on the call</div>
  </div>
</div>
<p class="spam-note" style="text-align:center;">Can't find it? Check spam, then add [your sending email] to your contacts</p>

<div class="divider"></div>

<div class="hero">
<div class="badge"><span class="dot"></span>THE PROCESS</div>
<h2 class="section-title">Learn Exactly How To <span class="accent">{esc(process_action)}</span></h2>
<p class="subhead">A short walkthrough of the exact process, in {esc(name)}'s own words</p>
</div>
<div class="video-frame vsl-placeholder">
  <div class="play-circle"></div>
  <div class="listen-text">Your video has already started. Click to listen.</div>
  <div class="placeholder-note">( PROCESS VIDEO GOES HERE )</div>
</div>

<div class="divider"></div>

<div class="hero">
<div class="badge"><span class="dot"></span>THE FULL BREAKDOWN</div>
<h2 class="section-title">See Exactly What's Inside <span class="accent">{esc(program_name)}</span></h2>
<p class="subhead">Every deliverable, every call, every detail, laid out before you get on the phone</p>
<button class="doc-btn" onclick="document.getElementById('doc-modal').classList.add('open')">View Program Doc</button>
</div>

<div class="modal-overlay" id="doc-modal">
  <div class="modal-box">
    <button class="modal-close" onclick="document.getElementById('doc-modal').classList.remove('open')">&#10005;</button>
    <div class="modal-inner">[ Embed your offer breakdown deck here, Gamma or equivalent works well for this ]</div>
  </div>
</div>

<div class="divider"></div>

<div class="hero">
<div class="badge"><span class="dot"></span>COMMON QUESTIONS</div>
<h2 class="section-title">Answered Before You Even Ask</h2>
<p class="subhead">Short videos on the questions that come up most before a call</p>
</div>
<div class="faq-grid">
{faq_items}
</div>

<div class="divider"></div>

<h2 class="section-title">Results</h2>
<div class="result-placeholder-grid">
{"".join(f'<div class="result-placeholder-card">Number {i}</div>' for i in range(1, 16))}
</div>

<script src="https://cdn.jsdelivr.net/npm/canvas-confetti@1.9.2/dist/confetti.browser.min.js"></script>
<script>
(function () {{
  window.addEventListener('load', function () {{
    var toast = document.getElementById('app-toast');
    setTimeout(function () {{ toast.classList.add('show'); }}, 500);
    setTimeout(function () {{ toast.classList.remove('show'); }}, 6000);
  }});
  function celebrate() {{
    var myCanvas = document.getElementById('confetti-canvas');
    var myConfetti = confetti.create(myCanvas, {{ resize: true, useWorker: true }});
    var colors = ['{brand.ACCENT}', '{brand.WHITE}'];
    var duration = 3000;
    var end = Date.now() + duration;
    (function frame() {{
      myConfetti({{
        particleCount: 4, startVelocity: 0, ticks: 300,
        origin: {{ x: Math.random(), y: -0.05 }}, colors: colors,
        shapes: ['square', 'circle'], gravity: 0.5, scalar: 0.9, drift: 0
      }});
      if (Date.now() < end) {{ requestAnimationFrame(frame); }}
    }})();
  }}
  if (document.readyState === 'complete') {{ celebrate(); }}
  else {{ window.addEventListener('load', celebrate); }}
}})();
</script>
"""
    return _shell(body, prospect_name=name, body_class="glow-bg")


_ICP_RESEARCH_GROUPS = [
    ("WHO THEY ARE: Demographics & Life Fundamentals", [
        ("personal_demographics", "Personal Demographics"),
        ("financial_profile", "Financial Profile"),
        ("where_they_work", "Where They Work"),
        ("media_consumption", "Media Consumption"),
    ]),
    ("WHAT THEY FEEL: Emotional & Psychological Profile", [
        ("identity_self_perception", "Identity & Self-Perception"),
        ("current_emotional_state", "Current Emotional State"),
        ("pain_points_frustrations", "Pain Points & Frustrations"),
        ("desires_aspirations", "Desires & Aspirations"),
        ("beliefs_assumptions", "Beliefs & Assumptions"),
    ]),
    ("WHAT THEY SAY: Language & Communication Patterns", [
        ("problem_language", "Problem Language (How They Describe Their Struggles)"),
        ("desire_language", "Desire Language (How They Describe Their Ideal Future)"),
        ("objection_language", "Objection Language (How They Express Concerns)"),
        ("challenge_specific_language", "Challenge-Specific Language"),
    ]),
    ("WHAT THEY DO: Behaviors & Actions", [
        ("current_actions", "Current Actions (What They're Doing Now)"),
        ("decision_making_patterns", "Decision-Making Patterns"),
        ("learning_implementation", "Learning & Implementation"),
        ("online_behavior", "Online Behavior"),
    ]),
    ("HOW THEY THINK: Objections & Resistance Patterns", [
        ("challenge_specific_objections", "Challenge-Specific Objections"),
    ]),
    ("WHY THEY'LL REGISTER: Trigger Events & Urgency Drivers", [
        ("trigger_events", "Trigger Events (What Causes Them To Start Seeking Solutions)"),
        ("urgency_drivers", "Urgency Drivers (What Makes Them Act Now vs. Later)"),
        ("registration_triggers", "Registration Triggers (What Makes Them Say Yes)"),
    ]),
    ("HOW THEY'LL ENGAGE: Challenge-Specific Attributes", [
        ("coachability_assessment", "Coachability Assessment"),
        ("action_orientation_assessment", "Action-Orientation Assessment"),
        ("time_availability_assessment", "Time Availability Assessment"),
        ("learning_style", "Learning Style"),
        ("commitment_level", "Commitment Level"),
        ("show_up_likelihood", "Show-Up Likelihood"),
    ]),
]


_ACCORDION_TOGGLE_SCRIPT = """<script>
function toggleAccordion(header) {
  var item = header.parentElement;
  var body = item.querySelector('.accordion-body');
  if (item.classList.contains('open')) {
    item.classList.remove('open');
    body.style.maxHeight = null;
  } else {
    item.classList.add('open');
    body.style.maxHeight = body.scrollHeight + 'px';
  }
}
</script>"""


def _accordion_item(title, bullets):
    items_html = "\n".join(f"<li>{esc(b)}</li>" for b in bullets)
    return f"""<div class="accordion-item">
  <div class="accordion-header" onclick="toggleAccordion(this)">
    <span>{esc(title)}</span>
    <span class="chevron">&#9660;</span>
  </div>
  <div class="accordion-body"><ul>{items_html}</ul></div>
</div>"""


def _faq_accordion_item(question, open_line, answer):
    return f"""<div class="accordion-item">
  <div class="accordion-header" onclick="toggleAccordion(this)">
    <span>{esc(question)}</span>
    <span class="chevron">&#9660;</span>
  </div>
  <div class="accordion-body">
    <p class="faq-open-line">"{esc(open_line)}"</p>
    <p>{esc(answer)}</p>
  </div>
</div>"""


def render_icp_sheet(prospect):
    """Renders the ICP Avatar Research page. Content comes from a per-prospect
    "icp_research" override in prospects_scored.json when it exists (real,
    hands-on research done specifically on this prospect's own channel/
    socials/offer), falling back to the generic niche-level research in
    icp_content.py category by category for anything not yet researched.

    Workflow note: real per-prospect research should be the FIRST thing done
    for every new lead, before writing their application or confirmation
    page copy. It's what tells you their actual awareness level and real
    mechanism (e.g. discovering a prospect is a minor targeting other teens,
    or that their real offer is a specific named tool/platform) — details a
    niche bucket alone can't give you, and details the rest of that
    prospect's pages depend on to be accurate rather than generic."""
    name = first_name(prospect.get("display_name_override") or prospect.get("name"))
    niche_research = get_icp_research(prospect.get("niche"))
    prospect_research = prospect.get("icp_research") or {}

    groups_html = ""
    for group_title, items in _ICP_RESEARCH_GROUPS:
        accordions = "\n".join(
            _accordion_item(item_title, prospect_research.get(key) or niche_research.get(key, []))
            for key, item_title in items
        )
        groups_html += f'<div class="icp-section-header">{esc(group_title)}</div>\n{accordions}\n'

    body = f"""
<div class="icp-top-row">
  <a class="back-link" href="index.html" target="_blank" rel="noopener">&larr; Back To Main Page</a>
</div>
<div class="hero">
  {_badge(prospect)}
  <h1><span class="accent">ICP Avatar</span> Research</h1>
  <p class="subhead">Deep-dive into your ideal client. Their fears, desires, objections, and buying triggers.
  The foundation of all messaging.</p>
</div>

{groups_html}

{_ACCORDION_TOGGLE_SCRIPT}
"""
    return _shell(body, prospect_name=name)
