---
name: publish-content-multichannel
description: Turn a topic, draft, Markdown article, DOCX, or finished content package into a visual-first content package and platform-specific deliverables for Feishu, WeChat Official Account, and X/Twitter. Use when the user asks to write or repurpose an article across channels, design an article cover, publish to Feishu, create a WeChat draft, generate an X post or thread draft, or coordinate multi-platform publication. Generate the cover before drafting new articles. Keep X local-draft-only by default and require explicit publication intent before any public post.
---

# Publish Content Multichannel

Build one canonical article package, adapt it for each destination, and keep content creation separate from external publication.

## Defaults

- Store deliverables under `outputs/content-publish/<slug>/`.
- Preserve one canonical `article.md`; do not maintain divergent source articles.
- For new articles, make the cover the first produced editorial asset. Generate it before writing the body, then place it directly below the title/frontmatter and before the opening paragraph in `article.md`.
- Default to one cross-platform 16:9 cover with a centered safe area that survives wide WeChat crops and X previews. Keep essential subjects and text away from all edges.
- Create Feishu documents and WeChat drafts only when the user asks for those destinations.
- Generate X/Twitter content as a local `x-draft.md` by default. Do not open X, schedule, or publish unless the user explicitly requests it.
- Treat “publish everywhere” as permission for named destinations only. Never infer additional platforms.
- Do not change sharing permissions, schedule content, or make a public post without explicit instruction.

## Workflow

### 1. Fix the brief

Identify:

- source: topic, notes, existing article, URL-backed research, Markdown, or DOCX
- audience and language
- requested destinations: `feishu`, `wechat`, `x`
- intended state per destination
- required title, author, fixed opening/closing, and visual style

Use these action defaults when the user names a destination without more detail:

| Destination | Default action |
|---|---|
| Feishu | Create a native document |
| WeChat | Save to Official Account drafts |
| X/Twitter | Create a local draft only |

### 2. Design the cover first

For a new article, define the visual idea from the brief and use `imagegen` before drafting the body. Save the final image as `images/cover.png` or a versioned sibling. Design one platform-neutral 16:9 master unless the user asks for channel-specific variants.

Require:

- one clear idea tied to the article, not a decorative stock scene
- centered title/subject safe area for WeChat wide crops and X previews
- no platform logos, fake UI, watermarks, or unreadable generated text
- exact title text when text is embedded; otherwise use a text-free cover
- visual inspection before the image is referenced or published

### 3. Create the canonical article

Research current facts when needed and keep source URLs. Draft in Markdown around the approved cover direction. Place the cover directly below the title/frontmatter, before the opening paragraph. For Chinese prose, use `humanizer-zh` for the final language pass. Use `documents` when a verified DOCX is required.

For X/Twitter drafts grounded in current public conversation, read [references/x.md](references/x.md) and keep any source packet as research notes before writing the draft.

Read [references/quality-gates.md](references/quality-gates.md) before finalizing editorial content.

### 4. Build the portable content package

Read [references/content-package.md](references/content-package.md). Copy `assets/content-package.json` into the deliverable folder and replace placeholders. Keep every referenced path relative to the manifest.

Run source validation:

```bash
python scripts/validate_package.py outputs/content-publish/<slug>/package.json --stage source
```

### 5. Adapt by platform

Read [references/repurposing.md](references/repurposing.md), then create only the requested variants:

- Feishu: build/import a DOCX or create a native document; retain full links and source notes.
- WeChat: use mobile-friendly paragraphs, a concise summary, local image paths, and bottom citations for ordinary external links.
- X: create a standalone post or a short thread in `x-draft.md`; make each segment useful on its own and avoid automatic engagement bait.

Validate X drafts:

```bash
python scripts/check_x_draft.py outputs/content-publish/<slug>/x-draft.md
```

Run ready validation after platform files exist:

```bash
python scripts/validate_package.py outputs/content-publish/<slug>/package.json --stage ready
```

### 6. Execute named destinations

- For Feishu, read [references/feishu.md](references/feishu.md), publish with `lark-cli`, and read the document back before reporting success.
- For WeChat, read [references/wechat.md](references/wechat.md) and the installed `baoyu-post-to-wechat` skill, then save a browser-created draft and verify the returned draft ID.
- For X, stop after the local draft unless the user explicitly says to publish. For explicit publication, read [references/x.md](references/x.md), use a vetted X adapter, leave the composed post for review, and require confirmation at the final public-post action.

### 7. Verify and hand off

Return destination results in this order:

1. public or private document/draft URL when available
2. verified destination state
3. local package directory
4. any narrow blocker or manual review step

Never claim success without a Feishu URL/token, WeChat draft ID, or a validated local X draft. Never treat a filled X compose window as a published post.

## Failure rules

- Current research unavailable: stop before inventing time-sensitive facts.
- Missing images: continue text-only only when the user accepts that result or visuals were optional.
- Feishu auth missing: configure `lark-cli` locally; never request secrets in chat.
- WeChat login required: keep the isolated Chrome session open for QR login and resume without rebuilding content.
- X adapter missing: keep `x-draft.md`, report that publication is not configured, and do not install an unvetted adapter silently.
- Partial external write: preserve the existing document/draft and resume it instead of creating duplicates.
