# Quality gates

Before platform adaptation, verify:

- for a new article, the cover was generated and inspected before body drafting
- the 16:9 master keeps essential text and subjects inside a centered safe area suitable for WeChat wide crops and X previews
- the useful answer appears early
- factual claims have source URLs when research was required
- current dates and numerical claims were verified
- title, names, links, and numbers match the source material
- prose avoids repetitive section templates and promotional filler
- every image has a purpose, local path, and useful alt text
- no generated image contains unintended logos, watermarks, fake UI, or broken text
- the canonical Markdown renders in document order

Before external writes, verify:

- requested destinations and intended state are explicit
- Feishu is a native document, WeChat is a draft, and X is local-draft-only by default
- no existing partial document or draft will be duplicated
- secrets, access tokens, cookies, and device codes are absent from the content package
