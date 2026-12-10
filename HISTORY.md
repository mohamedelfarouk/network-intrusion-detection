# How this history was rebuilt

I put this project on GitHub in December 2026, two and a half years after the work. Instead of committing everything at once, I rebuilt the history from the files as they were in 2024, each committed at the time I last saved it.

- Each notebook is committed once, at the time I last saved it in Google Drive. That is how I would have committed it back then: at the end, once it worked.
- The models, their diagrams, the charts and the flowchart are committed at the time they were saved on my laptop.
- So the log follows when each file was finished, not when it was started. The first try (`InitialTrial`, started on 6 April 2024) comes second, because I saved it for the last time two minutes after `UNSW1`.
- Every 2024 commit carries two dates. The author date is when the file was last saved, and the commit date is the day of the rebuild. `git log --format=fuller` shows both.
- The files are as they were, with one exception. Colab writes two internal tags into each notebook's settings (`provenance` and `authorship_tag`), and I removed them. No cell and no output changed.
- The tag `bachelor-2024` marks the work as it stood when the thesis was submitted, on 19 May 2024. Everything after it was written in 2026.

| Saved (Cairo time) | File | Taken from | SHA-256 of the original, first 16 |
|---|---|---|---|
| 15/04/2024 12:26 | `notebooks/UNSW1.ipynb` | Google Drive, last saved version | `f31d455432c110d4` |
| 15/04/2024 12:28 | `notebooks/InitialTrial.ipynb` | Google Drive, last saved version | `a5961b65e050f667` |
| 15/04/2024 14:12 | `notebooks/NF-UQ-NIDS1.ipynb` | Google Drive, last saved version | `614a3089fc138a6d` |
| 22/04/2024 02:01 | `notebooks/NF-UNSW1.ipynb` | Google Drive, last saved version | `dcf70a23354f50df` |
| 24/04/2024 01:41 | `notebooks/NF-UNSW2.ipynb` | Google Drive, last saved version | `e8cc9983908fc8c6` |
| 26/04/2024 11:27 | `models/Binary/Bin_Metrics.png` | my laptop | `ac28a119c3269b5d` |
| 27/04/2024 16:19 | `notebooks/NF-UNSW3.ipynb` | Google Drive, last saved version | `bc67696fc81b10eb` |
| 27/04/2024 22:40 | `models/Binary/best_autokeras_model.h5` | my laptop | `c3f12b7223fcfc8c` |
| 27/04/2024 22:40 | `models/Binary/bin_model.png` | my laptop | `d2c26f1722a24e9e` |
| 28/04/2024 13:45 | `models/Multi-Class/best_autokeras_model.h5` | my laptop | `6222f4fcf1309f3a` |
| 28/04/2024 13:45 | `models/Multi-Class/mul_model.png` | my laptop | `fe89f149f7e88ffe` |
| 28/04/2024 15:14 | `notebooks/NF-UNSW-Multi.ipynb` | Google Drive, last saved version | `f588a387d6a1732e` |
| 28/04/2024 15:17 | `models/Multi-Class/Reconnaissance.png` | my laptop | `ec4c09b1beae5058` |
| 28/04/2024 15:17 | `models/Multi-Class/Exploits.png` | my laptop | `fcab8edf2972585f` |
| 28/04/2024 15:17 | `models/Multi-Class/DoS.png` | my laptop | `81693f9c0c28e545` |
| 28/04/2024 15:17 | `models/Multi-Class/Fuzzers.png` | my laptop | `0a275cf95525c846` |
| 17/05/2024 16:24 | `figures/Flowchart.png` | my laptop | `c16fe9e422ae0609` |

The data itself is not here; the README says where to get it.
