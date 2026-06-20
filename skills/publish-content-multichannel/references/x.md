# X/Twitter drafts and publication

Default to a local `x-draft.md`. A valid thread uses a line containing only `---` between posts.

Before handing off, run:

```bash
python scripts/check_x_draft.py outputs/content-publish/<slug>/x-draft.md
```

Do not open X, schedule, or publish when the user asks only for a draft.

When the user explicitly asks to publish:

1. Prefer a vetted local browser adapter such as `baoyu-post-to-x`.
2. If it is not installed, security-vet it before installation.
3. Use an isolated Chrome profile and manual login.
4. Fill text and media, then leave the compose window for review.
5. Confirm immediately before the final public-post action unless the user explicitly requested immediate publication in the current request.
6. Verify the resulting post URL if publication occurs.

Use Typefully only when the user wants managed drafts, scheduling, team review, or cross-network queues and accepts a third-party account/API key.
