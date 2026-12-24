"""Load, clean and split the NOAA weather data."""
import numpy as np  # numbers and the "missing" marker (NaN)
import pandas as pd  # tables
from sklearn.model_selection import GroupShuffleSplit  # splits data while keeping groups together

SEED = 42  # fixed random number, so every run gives the same result
SENTINELS = {  # the special codes NOAA writes when a value was not measured
    9999.9: ["temp", "dewp", "slp", "max", "min"],  # columns that use 9999.9
    999.9: ["visib", "wdsp", "mxpsd", "gust", "sndp"],  # columns that use 999.9
    99.99: ["prcp"],  # rainfall uses 99.99
}  # end of the code list
REG_FEATURES = ["dewp", "slp", "stp", "visib", "wdsp", "mxpsd"]  # clues used to estimate temperature
CLF_FEATURES = ["temp"] + REG_FEATURES  # clues used to detect rain (temperature is allowed here)
WEATHER_FEATURES = ["temp", "dewp", "max", "min", "slp", "stp", "visib", "wdsp", "mxpsd"]  # clues for grouping days


def load_raw(path):  # read the file exactly as it is
    """Return the raw table with real dates."""
    return pd.read_csv(path, parse_dates=["date"])  # turn the date text into dates


def clean(raw):  # fix the problems in the raw table
    """Return a cleaned copy. Each rule looks at one row only, so nothing leaks from test data."""
    df = raw.copy()  # work on a copy so the raw table stays untouched
    for code, columns in SENTINELS.items():  # go through each special code
        df[columns] = df[columns].replace(code, np.nan)  # mark the code as missing
    for name in ["temp", "dewp", "slp", "visib", "wdsp"]:  # columns that have a reading counter
        df.loc[df[f"count_{name}"] == 0, name] = np.nan  # zero readings means missing
    df.loc[df["count_stp"] == 0, "stp"] = np.nan  # same rule for station pressure (a real 999.9 survives)
    df.loc[df["stp"] < 100, "stp"] += 1000  # put back the lost leading 1000
    return df  # hand back the clean table


def split_by_station(df):  # make the training and test sets
    """Hold out 20% of stations. No station appears in both sets."""
    splitter = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=SEED)  # one 80/20 split by group
    train_rows, test_rows = next(splitter.split(df, groups=df["stn"]))  # pick the row positions
    return df.iloc[train_rows], df.iloc[test_rows]  # return the two tables
