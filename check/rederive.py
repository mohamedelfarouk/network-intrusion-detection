"""Work the results of this project out again from the two saved models.

No TensorFlow is needed: the saved weights are read with h5py and the small networks are run with numpy.
The data is prepared exactly as the notebooks NF-UNSW3 (attack or not) and NF-UNSW-Multi (ten classes) did.

Usage: uv run check/rederive.py --data path/to/NF-UNSW-NB15.csv [--models models]
"""

import argparse
from pathlib import Path

import h5py
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score, precision_score, recall_score, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import LabelEncoder, OneHotEncoder, StandardScaler


def load_weights(path):
    """The dense layers of a saved Keras model, in order, as (kernel, bias) pairs."""
    found = {}
    with h5py.File(path, "r") as f:

        def visit(name, obj):
            if isinstance(obj, h5py.Dataset):
                found[name] = np.array(obj)

        f["model_weights"].visititems(visit)
    layers = {}
    for name, array in found.items():
        layer = name.split("/")[0]
        if layer.startswith("dense"):
            layers.setdefault(layer, {})["kernel" if array.ndim == 2 else "bias"] = array
    order = sorted(layers, key=lambda n: int(n.split("_")[1]) if "_" in n else 0)
    return [(layers[n]["kernel"], layers[n]["bias"]) for n in order]


def forward(x, layers):
    """Run the network: ReLU between the dense layers, raw outputs at the end."""
    h = x.astype(np.float32)
    for i, (kernel, bias) in enumerate(layers):
        h = h @ kernel + bias
        if i < len(layers) - 1:
            h = np.maximum(h, 0)
    return h


def preprocessor(X):
    """The notebooks' preparation: numbers imputed and scaled, text columns (the addresses) one-hot encoded."""
    numbers = X.select_dtypes(include="number").columns
    text = X.select_dtypes(exclude="number").columns
    return ColumnTransformer(
        transformers=[
            ("num", Pipeline([("imputer", SimpleImputer(strategy="mean")), ("scaler", StandardScaler())]), numbers),
            (
                "cat",
                Pipeline(
                    [
                        ("imputer", SimpleImputer(strategy="constant", fill_value="missing")),
                        ("onehot", OneHotEncoder(handle_unknown="ignore")),
                    ]
                ),
                text,
            ),
        ]
    )


def binary_split(data):
    """As in NF-UNSW3: half of the data, kept in proportion of attacks, then one 80/20 split with seed 42."""
    _, sample = train_test_split(data, test_size=0.5, stratify=data["Label"], random_state=42)
    sample = sample.reset_index(drop=True)
    X = sample.drop(columns=["Label", "Attack"]).replace([np.inf, -np.inf], np.nan)
    return train_test_split(X, sample["Label"], test_size=0.2, random_state=42)


def ten_class_sample(data):
    """As in NF-UNSW-Multi: half of the data, kept in proportion of attack kinds; the kinds encoded in order."""
    _, sample = train_test_split(data, test_size=0.5, stratify=data["Attack"], random_state=42)
    sample = sample.reset_index(drop=True)
    encoder = LabelEncoder()
    y = pd.Series(encoder.fit_transform(sample["Attack"]), index=sample.index)
    X = sample.drop(columns=["Label", "Attack"]).replace([np.inf, -np.inf], np.nan)
    return X, y, list(encoder.classes_), sample["Attack"]


def ten_class_split(data):
    """The final save of NF-UNSW-Multi tests on a 50/50 split by attack kind, with seed 42."""
    X, y, names, kinds = ten_class_sample(data)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.5, stratify=kinds, random_state=42)
    return X_train, X_test, y_train, y_test, names


def scores(y_true, y_pred):
    """Accuracy, precision, recall and F1, plus the AUC computed as the thesis did, from yes-or-no answers."""
    return (
        accuracy_score(y_true, y_pred),
        precision_score(y_true, y_pred, zero_division=0),
        recall_score(y_true, y_pred),
        f1_score(y_true, y_pred),
        roc_auc_score(y_true, y_pred),
    )


def line(label, values):
    a, p, r, f, auc = values
    return (
        f"{label:<15} accuracy {a:.2%}  precision {p:.2%}  recall {r:.2%}  F1 {f:.2%}"
        f"  AUC as the thesis computed it {auc:.3f}"
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--data", required=True, help="path to NF-UNSW-NB15.csv")
    parser.add_argument("--models", default="models", help="the folder holding Binary/ and Multi-Class/")
    args = parser.parse_args()
    models = Path(args.models)

    data = pd.read_csv(args.data)
    data.columns = data.columns.str.strip()
    print(f"NF-UNSW-NB15: {len(data):,} records")

    X_train, X_test, _, y_test = binary_split(data)
    prep = preprocessor(X_train).fit(X_train)
    logits = forward(prep.transform(X_test).toarray(), load_weights(models / "Binary" / "best_autokeras_model.h5"))
    predicted = (logits[:, 0] > 0).astype(int)  # a probability above 0.5 is a logit above 0
    actual = y_test.to_numpy()
    (tn, fp), (fn, tp) = confusion_matrix(actual, predicted)
    print(f"\nAttack or not, as in NF-UNSW3: {len(actual):,} test records")
    print(f"{'':15} {'predicted normal':>18} {'predicted attack':>18}")
    print(f"{'actual normal':15} {tn:>18,} {fp:>18,}")
    print(f"{'actual attack':15} {fn:>18,} {tp:>18,}")
    print(line("attack or not", scores(actual, predicted)))

    X_train, X_test, _, y_test, names = ten_class_split(data)
    prep = preprocessor(X_train).fit(X_train)
    outputs = forward(
        prep.transform(X_test).toarray(), load_weights(models / "Multi-Class" / "best_autokeras_model.h5")
    )
    predicted = outputs.argmax(axis=1)
    actual = y_test.to_numpy()
    print(f"\nTen classes, as in NF-UNSW-Multi: {len(actual):,} test records")
    for kind in ("Reconnaissance", "Exploits"):
        k = names.index(kind)
        print(line(kind, scores((actual == k).astype(int), (predicted == k).astype(int))))


if __name__ == "__main__":
    main()
