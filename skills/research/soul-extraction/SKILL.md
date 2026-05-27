---
name: soul-extraction
version: 1.0.0
description: Build a SOUL.md persona and voice profile from a person's public social profiles.
category: research
created: 2026-05-26
updated: 2026-05-26
triggers:
  - "build a soul.md for @[handle]"
  - "extract [person]'s voice/persona from their socials"
  - "profile this creator from their X/Instagram/TikTok"
  - "what's [handle]'s writing voice and worldview?"
  - "make a persona card for [person]"
---

# Soul Extraction

## Purpose

Turn a person's **public** social presence (X/Twitter, Instagram, TikTok,
LinkedIn, YouTube, etc.) into a single `SOUL.md` — a grounded persona and voice
profile capturing how they write, what they care about, and who they talk to.
Useful for writing in someone's voice, briefing an agent on a collaborator, or
researching a creator before outreach.

This skill **gathers and synthesizes** — it does not impersonate. Every trait it
records is tied to evidence (specific posts/profile fields), and it works from
public data only.

## When to Use

The user gives one or more handles/URLs and wants a persona, voice profile, or
"soul.md" for that person. For raw data pulls without synthesis, use the
`scrapping` (scraping-intel) skill directly.

## Prerequisites

- **`scrapping` / scraping-intel skill** for the social data (ScrapeCreators
  API — needs `SCRAPECREATORS_API_KEY`). It exposes profile/posts/bio endpoints
  for 20+ platforms.
- **maigret** (optional) to discover a person's handles across platforms from a
  single username before gathering.
- No data is collected beyond what each platform exposes publicly.

## Procedure

1. **Resolve handles.** If given one handle/name, optionally run `maigret
   <username>` to find the same person across platforms. Confirm matches with
   the user before profiling — don't assume same-username = same person.
2. **Gather public data** via the `scrapping` skill: for each platform, pull the
   profile (bio, follower counts, links) and a recent sample of posts/captions
   (and transcripts for video where available). Note dates and permalinks.
3. **Synthesize the SOUL.md** using `templates/SOUL.md` as the structure. For
   each section, write from the evidence — quote representative posts and cite
   their source/date. Distinguish what is *well-grounded* (stated plainly,
   repeatedly) from what is *inferred* (read between the lines).
4. **Write the file** to the path the user specifies (default
   `./SOUL.md`), and report the sources used and the confidence caveats.

## SOUL.md structure

See `templates/SOUL.md`. Sections: Snapshot · Voice & Tone (with example quotes)
· Themes & Interests · Values & Worldview · Communication Style · Audience &
Relationships · Do/Don't (for writing as them) · Sources · Confidence & Caveats.

## Grounding rules (do not skip)

- **Cite or cut.** If a trait isn't supported by a specific post or profile
  field, either label it as inference or leave it out. Never fabricate quotes,
  stats, or biography.
- **Voice ≠ truth.** You're modeling how they *present*, not adjudicating facts
  about them. Keep claims about the person hedged and sourced.
- **Recency matters.** Prefer recent posts for voice; flag when the sample is
  thin or old.

## Pitfalls

- ScrapeCreators charges credits per call — sample posts, don't exhaustively
  paginate unless asked.
- Platform handles are not unique identities; verify cross-platform matches.
- Gated/private accounts return little — say so rather than inventing.
- This profiles real people from their public data. Use it for collaborators,
  creators, and public figures with a legitimate reason; get consent for
  anything beyond public-figure research, and respect each platform's ToS.

## Output

A single `SOUL.md` at the requested path, plus a short report listing the
profiles/posts used and a confidence note (well-grounded vs inferred, sample
size, recency).
