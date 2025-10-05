# modeling.py
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score, confusion_matrix
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
import joblib
from imblearn.over_sampling import SMOTE
from imblearn.pipeline import Pipeline as ImbPipeline

# Try XGBoost
try:
    from xgboost import XGBClassifier
    _HAS_XGB = True
except Exception:
    _HAS_XGB = False

from data_prep import prepare_features

def evaluate_preds(y_true, y_pred, y_prob=None):
    res = {}
    res["accuracy"] = accuracy_score(y_true, y_pred)
    res["precision"] = precision_score(y_true, y_pred, zero_division=0)
    res["recall"] = recall_score(y_true, y_pred, zero_division=0)
    res["f1"] = f1_score(y_true, y_pred, zero_division=0)
    if y_prob is not None:
        res["roc_auc"] = roc_auc_score(y_true, y_prob)
    else:
        res["roc_auc"] = np.nan
    return res

def train_and_compare(df, test_size=0.2, random_state=42, use_smote=True, save_best_path=None):
    """
    Entrena varios modelos y devuelve un DataFrame con métricas y un diccionario de modelos entrenados.
    """
    X, y, preprocessor, num_cols, cat_cols = prepare_features(df)

    # Train/test
    X_train, X_test, y_train, y_test = train_test_split(X, y, stratify=y, test_size=test_size, random_state=random_state)

    models = {
        "logreg": LogisticRegression(max_iter=2000, class_weight="balanced", random_state=random_state),
        "rf": RandomForestClassifier(n_estimators=200, random_state=random_state)
    }
    if _HAS_XGB:
        models["xgb"] = XGBClassifier(use_label_encoder=False, eval_metric="logloss", random_state=random_state)

    results = []
    trained_models = {}

    for name, clf in models.items():
        # Pipeline: preprocessor -> SMOTE (on training) -> classifier
        steps = []
        steps.append(("preprocessor", preprocessor))
        if use_smote:
            steps.append(("smote", SMOTE(random_state=random_state)))
        steps.append(("clf", clf))

        pipe = ImbPipeline(steps=steps)

        # Fit
        pipe.fit(X_train, y_train)

        # Predict
        y_pred = pipe.predict(X_test)
        y_prob = None
        try:
            y_prob = pipe.predict_proba(X_test)[:, 1]
        except Exception:
            pass

        metrics = evaluate_preds(y_test, y_pred, y_prob=y_prob)
        metrics["model"] = name
        results.append(metrics)
        trained_models[name] = pipe

    results_df = pd.DataFrame(results).set_index("model").sort_values("f1", ascending=False)

    # Guardar mejor modelo (por F1)
    if save_best_path is not None and not results_df.empty:
        best_name = results_df.index[0]
        joblib.dump(trained_models[best_name], save_best_path)
    print(f"Modelo guardado en {save_best_path} (mejor: {best_name})")

    return results_df, trained_models, (X_test, y_test), preprocessor



