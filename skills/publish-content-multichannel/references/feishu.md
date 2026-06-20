# Feishu publication

Use the official `lark-cli` under user identity. Before commands, read the version-matched embedded guidance:

```bash
lark-cli skills read lark-shared
lark-cli skills read lark-drive references/lark-drive-import.md
lark-cli skills read lark-doc references/lark-doc-fetch.md
```

For a verified DOCX package, preview and import from the package directory:

```bash
lark-cli drive +import --as user --file article.docx --type docx --name "<title>" --dry-run
lark-cli drive +import --as user --file article.docx --type docx --name "<title>"
```

Read back the returned URL:

```bash
lark-cli docs +fetch --api-version v2 --as user --doc "<url>" --doc-format xml --detail simple
```

Verify title, opening, ending, links, source notes, and non-empty image tokens. Do not change sharing permissions unless requested. If import partially fails, keep the returned ticket or document URL and resume instead of creating a duplicate.
