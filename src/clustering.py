"""Unsupervised helpers: grouping, two-dimensional map and unusual days."""
import numpy as np  # number tools
from sklearn.cluster import KMeans  # groups similar days
from sklearn.decomposition import PCA  # squeezes many columns into two
from sklearn.ensemble import IsolationForest  # finds unusual rows
from sklearn.impute import SimpleImputer  # fills gaps
from sklearn.metrics import silhouette_score  # measures how separate groups are
from sklearn.pipeline import make_pipeline  # chains steps together
from sklearn.preprocessing import StandardScaler  # puts columns on one scale

SEED = 42  # same random number every run


def prepare(table):  # get the training data ready for grouping
    """Fill gaps and rescale, learning only from the rows given."""
    steps = make_pipeline(SimpleImputer(strategy="median"), StandardScaler())  # fill, then rescale
    return steps.fit_transform(table)  # learn and apply


def try_group_counts(X, k_values):  # compare different numbers of groups
    """Return one k-means fit and one silhouette score for each k."""
    fits = [KMeans(k, n_init=10, random_state=SEED).fit(X) for k in k_values]  # group once per k
    scores = [silhouette_score(X, fit.labels_) for fit in fits]  # score each grouping
    return fits, scores  # hand both back


def two_dimensions(X):  # make the weather map
    """Fit PCA and return it with the position of each row."""
    pca = PCA(n_components=2, random_state=SEED)  # keep two summary directions
    points = pca.fit_transform(X)  # learn them and place each day
    return pca, points  # hand both back


def most_unusual(X, count):  # find the oddest days
    """Return the row positions of the most unusual rows."""
    forest = IsolationForest(n_estimators=300, random_state=SEED).fit(X)  # learn what is normal
    return np.argsort(forest.score_samples(X))[:count]  # lowest scores are oddest
