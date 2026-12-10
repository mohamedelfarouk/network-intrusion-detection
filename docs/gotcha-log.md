# Gotcha Log

Numbered failures → prevention rules. Check before touching related areas.

| # | What went wrong | Prevention rule |
|---|---|---|
| G-001 | Caught before it happened: git on Windows can rewrite line endings, which would change the bytes of the 2024 notebooks. | `.gitattributes` marks the notebooks as files git must not convert, and `.h5` and `.png` files as binary. The rebuild also switched `core.autocrlf` off and checked every committed 2024 file against its original fingerprint. |
