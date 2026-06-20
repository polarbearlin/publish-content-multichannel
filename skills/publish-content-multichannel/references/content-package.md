# Content package

Keep one self-contained folder:

```text
outputs/content-publish/<slug>/
├── package.json
├── article.md
├── article.docx          # when Feishu import is requested
├── x-draft.md            # when X is requested
└── images/
    ├── cover.png
    └── inline-01.png
```

Rules:

- Use kebab-case for `slug`.
- Keep `article`, image paths, and output paths relative to `package.json`.
- Do not reference temporary directories or files under `$CODEX_HOME`.
- Use `targets.feishu`: `document` or `skip`.
- Use `targets.wechat`: `draft` or `skip`.
- Use `targets.x`: `local-draft`, `browser-review`, or `skip`.
- Set `browser-review` only after the user explicitly asks to publish or open X for review.
- List source objects as `{ "url": "...", "accessed_at": "YYYY-MM-DD" }` when research was used.
- Keep the Markdown as the editorial source of truth. DOCX and platform drafts are derivatives.

Run `validate_package.py --stage source` before adaptation and `--stage ready` before external writes.
