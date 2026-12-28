# How languages are managed

One file per language, side by side, with a [BCP 47](https://www.rfc-editor.org/info/bcp47) tag in the name:

```text
layered-claude-md/
├── README.md            index page, always in English
├── article.pt-BR.md     original
└── article.en.md        translation (when it exists)
```

## Header of an original

```yaml
---
title: "CLAUDE.md em camadas"
lang: pt-BR
version: 1.0
updated: 2026-12-26
status: draft
article_url:
post_url:
---
```

## Header of a translation

The same fields, plus the two that link it to the original:

```yaml
source: article.pt-BR.md
source_version: 1.0
```

- `version` goes up on every content change.
- `source_version` is the version of the original that was translated. If the original moves on, the translation is stale.
- `status` is `draft`, `review` or `published`. The URLs belong to that language's own post, so a repost in another language keeps its own links.

## Checking

```bash
python3 scripts/translations.py
```

It prints one line per document and language, and exits with code 1 when a header is invalid or a translation is stale.
