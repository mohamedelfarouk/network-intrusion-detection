# Decision Log

One `DEC-###` entry per load-bearing choice, recorded before implementing it.

| # | Decision | Why / evidence | Alternatives rejected | Date/agent |
|---|---|---|---|---|
| DEC-001 | The history is rebuilt from the 2024 files: each commit's author date is when its file was last saved, and its commit date is the day of the rebuild. | The log should follow the order the work happened in, without claiming the work was on GitHub in 2024. `README.md` and `HISTORY.md` say how it was done. | Today's dates on every commit, which reads as a log made in one night; both dates set to 2024, which hides the rebuild. | [CC 2026-12-10] |
| DEC-002 | Each notebook is committed once, as last saved; the models, charts and flowchart at their file times. | That is how the work would have been committed then: at the end, once it worked (owner). | Every saved version that Google Drive kept (38 of them). | [MA 2026-12-10] |
| DEC-003 | The dataset is linked, never copied. | Its publisher's page names no licence, and the file is 112 MB. | Committing it, or a sample of it. | [CC 2026-12-10] |
| DEC-004 | The only change to a 2024 file is removing Colab's two internal tags (`provenance`, `authorship_tag`) from each notebook's settings. | They are Colab's bookkeeping, not part of the work; every cell and output stays as it was. | Committing the notebooks untouched; clearing their outputs. | [CC 2026-12-10] |
| DEC-005 | MIT licence. | Anyone may reuse the work (owner). | No licence. | [MA 2026-12-10] |
