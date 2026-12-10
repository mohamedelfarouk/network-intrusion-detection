# Network intrusion detection with AutoKeras

My bachelor project at the German University in Cairo, from 2024. Small neural networks read records of network traffic and say whether each record is an attack, and if it is, which kind. AutoKeras searched for the networks, and the data is NF-UNSW-NB15, a public set of 1.6 million flow records.

> **About the history.** I put this project on GitHub in December 2026 and rebuilt its history from the files as I last saved them in 2024: each one is committed at the time I last saved it. Everything after the tag `bachelor-2024` was written in 2026. [HISTORY.md](HISTORY.md) says where each commit came from.

## What it does

Each record in NF-UNSW-NB15 describes one flow between two machines: their addresses and ports, the protocol, the bytes and packets sent each way, the TCP flags and the duration. Most of the data is normal traffic (95.5%), and the rest falls into nine kinds of attack.

I trained two models. The binary model answers one question, attack or not. The ten-class model names the kind of attack, or says the flow is normal. Both are plain stacks of dense layers whose shape AutoKeras chose: three hidden layers of 256, 64 and 64 units for the binary model, and two of 64 and 32 for the ten-class one.

## Results

The binary model, tested on 162,312 records it did not see in training:

| | F1 | Precision | Recall | Accuracy |
|---|---|---|---|---|
| Attack or not | 88.5% | 89.8% | 87.3% | 99.0% |

On the same records, a random forest with default settings does slightly better (F1 90.2%), and a one-line rule on four sender addresses already reaches 79.3%. [Looking back](#looking-back) explains both.

The ten-class model, for the two kinds of attack it detects best:

| | F1 | Precision | Recall | Accuracy |
|---|---|---|---|---|
| Reconnaissance | 78.7% | 90.8% | 69.4% | 99.7% |
| Exploits | 70.1% | 60.8% | 82.9% | 98.9% |

On the other kinds it does far worse, and the second look has the F1 for every kind. Tested only on the records that both candidate training splits held out, the two F1 scores are 77.8% and 69.7%. The check below reproduces every number in both tables.

## How the work went

I started in early April 2024 with one day of CIC-IDS2017, to see what AutoKeras could do with traffic data (`InitialTrial`). Next came the original UNSW-NB15 sets, with DoS against normal traffic (`UNSW1`), and a run on the larger NF-UQ-NIDS that I set up but kept no output from (`NF-UQ-NIDS1`).

By mid-April I had settled on NF-UNSW-NB15. The first run took the whole dataset and five candidate networks (`NF-UNSW1`). The second trained on a fifth of the data while I tried different ways of sampling it (`NF-UNSW2`). The binary model came out of the third: half of the dataset, 20 candidate networks and a little over five hours on a CPU (`NF-UNSW3`). A day later I tested the ten-class model (`NF-UNSW-Multi`).

## What is in here

| Folder | What it holds | Written |
|---|---|---|
| `notebooks/` | the seven notebooks, with the output they had when I last saved them | 2024 |
| `models/` | the two saved models, their diagrams and the result charts | 2024 |
| `figures/` | the flowchart of the method | 2024 |
| `check/` | a script that works the results out again from the saved models | 2026 |
| `second-look/` | a notebook that measures what I would now report differently | 2026 |

## Run the check

1. Download NF-UNSW-NB15 (the first version) from the University of Queensland's [NIDS datasets page](https://staff.itee.uq.edu.au/marius/NIDS_datasets/). The data is not in this repository.
2. Install [uv](https://docs.astral.sh/uv/) and run:

   ```
   uv run check/rederive.py --data path/to/NF-UNSW-NB15.csv
   ```

3. The script prints the binary model's table of right and wrong answers and every number in the two tables above. `check/expected-output.txt` holds what it printed when I ran it.

It needs no TensorFlow. It reads the saved weights, runs the small networks with numpy and prepares the data exactly as the notebooks did.

To open the second look, point the environment variable `NF_UNSW_NB15` at the same file and run `uv run --with jupyterlab jupyter lab second-look/second_look.ipynb`.

## Looking back

I would build this differently today. Some choices were mine and deliberate. Two decisions were not mine. The rest were mistakes I did not see at the time.

### Choices I made on purpose

- **Every field stayed in, the addresses included.** Within the scope of a bachelor project, my supervisor and I decided not to hide anything from the model. A model that learns which machines attack is not wrong in itself; it is just not the general aim. In the half of the dataset I used, every attack comes from four sender addresses, and a one-line rule on those four reaches an F1 of 79.3%, against the model's 88.5%. Today I would leave the addresses out, or replace them with features that carry over to another network.
- **In the thesis, I compared my results with those of the dataset's own authors.** Theirs was the closest study I could find. They drop the addresses and ports and average five runs over the whole dataset, so their numbers and mine were not measured the same way.
- **Half the data, one split, one run and a small search.** I chose them to fit the compute I had: I trained on a CPU, and one run took over five hours. I did not know then that Colab offers a GPU in its free tier.

### Decisions that were not mine

- **The imbalance stayed as it is.** Leaving it was not my call. I was asked not to handle it, so that the project would not grow. It does show the imbalance plainly: the ten-class model finds Reconnaissance and Exploits, and nothing of Analysis, Backdoor or Worms. Class weights or resampling are where I would start now.
- **Prevention stayed as future work.** The thesis is called "A Deep Learning Approach for Intelligent Intrusion Prevention", yet what it builds is detection. That was not my call either. I was asked to describe the firewall side as the next step instead of building it. Looking back, I should have pushed to build it, or at least named the work for what it does.

### What I would do better

- **The AUC.** I computed it from the model's yes-or-no answers instead of its probabilities. I did not know there was another way. Done the usual way, the same models score 0.998 (attack or not), 0.998 (Reconnaissance) and 0.996 (Exploits), against the 0.934, 0.847 and 0.91 I reported.
- **Ports and other codes.** I scaled the two ports, the protocol number, the application protocol and the TCP flags as if they were amounts. They are labels, and belong in the model as categories.
- **A simple baseline.** I never trained a simple model on the same split, so I had no reference for how hard the task is. The second look now has one: a random forest with default settings, given the same inputs and tested on the same records. It reaches an F1 of 90.2% against my binary model's 88.5%, and a macro F1 of 46.7% against 37.8% across the ten classes. It matches or beats both of my models on every score except the binary model's AUC and the Reconnaissance F1.
- **Accuracy first.** I led with accuracy out of habit, and to show the imbalance beside the other scores. On data that is 95.5% normal, precision, recall and F1 say far more.
- **The ten-class training run.** I never saved the run that trained the ten-class model; back then I overwrote cells and moved files by hand. An earlier save of the notebook has the training code, but it splits the data 80/20, while the final notebook tests on a 50/50 split, so most of that test half may have been training data. The second look tests the model again on the 81,078 records that neither split trained on, and its two F1 scores come out within a point of the numbers above.
- **The first trial.** Its filter for near-constant columns looked at all the rows before the test part was split off. It was a learning mistake, and the notebooks after it do not repeat it.

The [second look](second-look/second_look.ipynb) measures several of these points on the saved models.

## Data

NF-UNSW-NB15 is described in Mohanad Sarhan, Siamak Layeghy, Nour Moustafa and Marius Portmann, "NetFlow Datasets for Machine Learning-based Network Intrusion Detection Systems", BDTA 2020 ([doi:10.1007/978-3-030-72802-1_9](https://doi.org/10.1007/978-3-030-72802-1_9)). Its page names no licence, so the data stays with its publisher, and this repository only links to it.

## Credits

This was my bachelor project at the German University in Cairo, supervised by Dr. Gamal AbdelShafy of Ain Shams University. Grade: A+.

## Licence

Apache License 2.0, see [LICENSE](LICENSE). You may use and change this work freely, for any purpose. Any copy or derived work you share must carry the credit in [NOTICE](NOTICE), which names me and links back to this repository.
