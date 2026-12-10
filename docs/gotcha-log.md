# Gotcha Log

Numbered failures → prevention rules. Check before touching related areas.

| # | What went wrong | Prevention rule |
|---|---|---|
| G-001 | Caught before it happened: git on Windows can rewrite line endings, which would change the bytes of the 2024 notebooks. | `.gitattributes` marks the notebooks as files git must not convert, and `.h5` and `.png` files as binary. The rebuild also switched `core.autocrlf` off and checked every committed 2024 file against its original fingerprint. |
| G-002 | On the first push to the new repository, the gitleaks action tried to scan from the parent of the very first commit, which does not exist, and failed. It had found no secret. | The workflow runs the gitleaks program itself over the whole history (`--log-opts=--all`), pinned by version and checksum, so the first push and every later one are scanned in full. |
