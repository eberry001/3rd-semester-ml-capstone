"""Pipelines, tuning and scores."""
import numpy as np  # number tools
from sklearn.impute import SimpleImputer  # fills gaps
from sklearn.pipeline import Pipeline, FeatureUnion  # chains steps together
from sklearn.preprocessing import StandardScaler  # puts columns on the same scale
from sklearn.model_selection import GridSearchCV  # tries settings and keeps the best
from sklearn import metrics  # scoring tools


def make_pipeline(model, extra=None):  # build a safe chain of steps
    """Fill gaps, rescale, optionally add unsupervised columns, then model."""
    steps = [  # the steps always run in this order
        ("fill", SimpleImputer(strategy="median", add_indicator=True)),  # fill gaps and flag where they were
        ("scale", StandardScaler()),  # give every column the same scale
    ]  # end of the preparation steps
    if extra is not None:  # only for the bonus experiment
        steps.append(("add", FeatureUnion([("original", "passthrough"), ("extra", extra)])))  # keep originals AND add new columns
    steps.append(("model", model))  # the model comes last
    return Pipeline(steps)  # everything is learned from training rows only


def tune(model, settings, X, y, groups, folds, score):  # find the best settings
    """Cross-validate every setting, keeping each station in one fold."""
    search = GridSearchCV(make_pipeline(model), settings, cv=folds, scoring=score)  # set up the search
    search.fit(X, y, groups=groups)  # run it on the training data
    return search  # return the finished search


def regression_scores(actual, predicted):  # how far off are temperature estimates?
    """Average error (MAE) and error that punishes big misses (RMSE), in °F."""
    return {"MAE": metrics.mean_absolute_error(actual, predicted),  # typical miss
            "RMSE": metrics.root_mean_squared_error(actual, predicted)}  # big misses count more


def rain_scores(actual, predicted, chance):  # how good is the rain detector?
    """Scores suited to a rare event."""
    return {"precision": metrics.precision_score(actual, predicted, zero_division=0),  # rain alarms that were right
            "recall": metrics.recall_score(actual, predicted),  # rainy days that were caught
            "F1": metrics.f1_score(actual, predicted),  # balance of precision and recall
            "ROC AUC": metrics.roc_auc_score(actual, chance),  # ranking skill, 0.5 is guessing
            "PR AUC": metrics.average_precision_score(actual, chance)}  # ranking skill on the rare class


def best_threshold(actual, chance):  # choose the cut-off for saying "rain"
    """Pick the cut-off with the best F1, using cross-validation predictions only."""
    cuts = np.arange(0.05, 0.90, 0.01)  # cut-offs to try
    scores = [metrics.f1_score(actual, chance >= cut, zero_division=0) for cut in cuts]  # score each one
    return float(cuts[int(np.argmax(scores))])  # keep the best
