# Legal hold (reversible)

Created for the 2027-01 legal-gate remediation on coursegauge.com. Nothing here is deleted from the live URL paths; these are preserved copies and notes so holds can be reversed after owner or counsel review.

## Images (`_legal_hold/images/`)

Copies of AI-generated assets whose depiction may include human figures or on-screen faces, which conflicts with prior “objects/scenes only, no people” licence wording in `legal/assets.json` and the image policy.

- `creator-recording-course*` — person from behind / device showing a face; previously used on Kajabi review and Teachable vs Thinkific.
- `online-course-laptop-desk*` — laptop screen may show a teaching figure; previously used on Thinkific review.

**Hold action on branch:** pages no longer use these as primary images (rebuild falls back to category scene images). Files remain under `/images/` so existing URLs do not 404. Do not re-attach until image policy, captions, and licence records are aligned.

`LEGAL_HOLD_IMAGES_WITH_PEOPLE=true` in `build.py`.

## Outreach (`_legal_hold/outreach/`)

Preserved copies of outreach drafts. Live `outreach/*.txt` files on this branch correct the false claim that review pages “carry affiliate links” while the site disclosure says there are no affiliate relationships.

## Not held

- Provider logos and product screenshots: none found in use (text trademarks only).
- AdSense: already detached (`ads.txt` empty; no `adsbygoogle` tags). Kept empty under `LEGAL_HOLD_ADS=true`.
