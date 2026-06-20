# WeChat draft publication

Use the installed `baoyu-post-to-wechat` skill in browser mode. Read its `SKILL.md` and article-posting reference before running scripts.

Requirements:

- `article.md` contains title and summary frontmatter.
- Images use Markdown syntax and relative local paths.
- Browser publisher recognizes the expected image count before login.
- The isolated Chrome profile is used; do not reuse the user's ordinary browser profile.

Typical command from the content package directory:

```bash
bun "$HOME/.codex/skills/baoyu-post-to-wechat/scripts/wechat-article.ts" \
  --markdown article.md --theme default --submit
```

The command saves a draft; it does not group-send the article. If the image count is wrong, stop before login, fix Markdown paths, and restart. Report success only after `Draft saved successfully` returns an `appmsgid`.
