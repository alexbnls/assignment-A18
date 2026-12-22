import pandas as pd
from sklearn.model_selection import RepeatedStratifiedKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

SEED = 42
FEATURES = ["mcg", "gvh", "alm", "mit", "erl", "pox", "vac", "nuc"]
COLS = ["sequence_name"] + FEATURES + ["localization"]
THRESHOLD = 0.5


def load_yeast(path="data/yeast.data"):
    df = pd.read_csv(path, sep=r"\s+", header=None, names=COLS)
    n_iniziale = len(df)
    df = df.drop_duplicates(subset=FEATURES + ["localization"]).reset_index(drop=True)
    return df, n_iniziale


def make_cv(y):
    n_splits = min(5, int(pd.Series(y).value_counts().min()))
    return RepeatedStratifiedKFold(n_splits=n_splits, n_repeats=10, random_state=SEED)


def make_model():
    return make_pipeline(
        StandardScaler(),
        LogisticRegression(max_iter=5000, class_weight="balanced"),
    )


def select_representatives(X_train, threshold=THRESHOLD):
    """Regola di riduzione: va applicata SOLO al training del fold."""
    corr = X_train.corr(method="pearson").abs()
    feats = list(X_train.columns)
    seen, keep, groups = set(), [], []
    for f in feats:
        if f in seen:
            continue
        comp, stack = {f}, [f]
        while stack:
            g = stack.pop()
            for h in feats:
                if h not in comp and corr.loc[g, h] >= threshold:
                    comp.add(h)
                    stack.append(h)
        seen |= comp
        comp = [x for x in feats if x in comp]
        groups.append(comp)
        if len(comp) == 1:
            keep.append(comp[0])
        else:
            score = {
                g: corr.loc[g, [h for h in comp if h != g]].mean()
                for g in comp
            }
            keep.append(max(comp, key=lambda g: (score[g], -comp.index(g))))
    return [x for x in feats if x in keep], groups
