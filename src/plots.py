"""Charts with clear titles and colour-blind-safe colours."""
import matplotlib.pyplot as plt  # drawing tool

BLUE, ORANGE, GREEN, GREY = "#0072B2", "#E69F00", "#009E73", "#999999"  # colour-blind-safe colours
COLOURS = [BLUE, ORANGE, GREEN]  # one colour per weather group


def save(fig, name):  # store a chart and show it
    """Save the chart into reports/figures and display it."""
    fig.tight_layout()  # stop labels overlapping
    fig.savefig(f"../reports/figures/{name}.png", dpi=150)  # write the picture file
    plt.show()  # display it in the notebook


def histograms(df):  # shapes of four measurements
    """Draw how often each value occurs."""
    fig, axes = plt.subplots(2, 2, figsize=(9, 6))  # a 2 by 2 grid
    labels = {"temp": "Temperature (°F)", "dewp": "Dew point (°F)", "wdsp": "Wind speed (knots)", "prcp": "Rainfall (inches)"}  # axis names
    for ax, (column, label) in zip(axes.ravel(), labels.items()):  # one panel per column
        ax.hist(df[column].dropna(), bins=30, color=BLUE)  # count the values in 30 bins
        ax.set(xlabel=label, ylabel="Days")  # name the axes
    fig.suptitle("Temperatures spread widely; wind and rain are mostly small")  # the takeaway
    save(fig, "01_histograms")  # save and show


def correlations(df):  # which columns move together
    """Draw a grid of correlations (1 means they rise together)."""
    table = df.corr()  # compare every pair of columns
    fig, ax = plt.subplots(figsize=(8, 7))  # one large panel
    image = ax.imshow(table, cmap="PuOr", vmin=-1, vmax=1)  # colour each cell
    ax.set_xticks(range(len(table)), table.columns, rotation=45)  # column names below
    ax.set_yticks(range(len(table)), table.columns)  # column names at the side
    for row in range(len(table)):  # every row
        for col in range(len(table)):  # every column
            value = table.iloc[row, col]  # the number in this cell
            ax.text(col, row, f"{value:.1f}", ha="center", va="center", color="white" if abs(value) > 0.6 else "black")  # write it
    fig.colorbar(image, label="Correlation")  # explain the colours
    ax.set_title("Temperature, dew point, max and min move together")  # the takeaway
    save(fig, "02_correlations")  # save and show


def scatter(df):  # temperature against dew point
    """Show dry and rainy days."""
    fig, ax = plt.subplots(figsize=(7, 5))  # one panel
    for flag, colour, label, size in [(0, GREY, "No rain flag", 12), (1, BLUE, "Rain or drizzle", 28)]:  # two kinds of day
        part = df[df["rain_drizzle"] == flag]  # pick those days
        ax.scatter(part["temp"], part["dewp"], color=colour, s=size, label=label)  # plot them
    ax.set(xlabel="Temperature (°F)", ylabel="Dew point (°F)", title="Warmer days have more moisture in the air")  # labels
    ax.legend()  # key
    save(fig, "03_temp_dewpoint")  # save and show


def cluster_choice(k_values, inertia, silhouette):  # help choose the number of groups
    """Draw the elbow and silhouette charts."""
    fig, (left, right) = plt.subplots(1, 2, figsize=(9, 4))  # two panels
    left.plot(k_values, inertia, "o-", color=BLUE)  # spread inside groups
    left.set(xlabel="Number of groups (k)", ylabel="Inertia (lower is tighter)", title="No sharp elbow")  # labels
    right.plot(k_values, silhouette, "o-", color=GREEN)  # separation between groups
    right.set(xlabel="Number of groups (k)", ylabel="Silhouette (higher is better)", title="Separation drops after 3")  # labels
    save(fig, "04_choose_k")  # save and show


def pca_map(points, groups, unusual, names):  # the two-dimensional weather map
    """Plot each day, coloured by group, with unusual days circled."""
    fig, ax = plt.subplots(figsize=(8, 6))  # one panel
    for number, name in names.items():  # each group
        chosen = groups == number  # its days
        ax.scatter(points[chosen, 0], points[chosen, 1], s=14, color=COLOURS[number], label=name)  # plot them
    ax.scatter(points[unusual, 0], points[unusual, 1], s=90, facecolors="none", edgecolors="black", label="Unusual day")  # circle anomalies
    ax.set(xlabel="PC1: mainly warmth", ylabel="PC2: mainly wind", title="Three weather groups: cold, mild and windy")  # labels
    ax.legend()  # key
    save(fig, "05_weather_map")  # save and show


def residuals(actual, predicted):  # temperature errors
    """Compare estimates with the truth."""
    fig, (left, right) = plt.subplots(1, 2, figsize=(9, 4))  # two panels
    left.scatter(actual, predicted, s=14, color=BLUE)  # estimate against truth
    left.plot([actual.min(), actual.max()], [actual.min(), actual.max()], "--", color=GREY)  # perfect line
    left.set(xlabel="Actual (°F)", ylabel="Estimated (°F)", title="Estimates follow the truth")  # labels
    right.scatter(predicted, actual - predicted, s=14, color=ORANGE)  # the misses
    right.axhline(0, linestyle="--", color=GREY)  # zero-error line
    right.set(xlabel="Estimated (°F)", ylabel="Actual minus estimated (°F)", title="Size of each miss")  # labels
    save(fig, "06_temperature_errors")  # save and show


def confusion(table):  # rain detector mistakes
    """Draw the four kinds of outcome."""
    fig, ax = plt.subplots(figsize=(5, 4.5))  # one panel
    ax.imshow(table, cmap="Blues")  # darker means more days
    for row in range(2):  # actual answer
        for col in range(2):  # predicted answer
            ax.text(col, row, table[row, col], ha="center", va="center", fontsize=16, color="white" if table[row, col] > table.max() / 2 else "black")  # write count
    ax.set_xticks([0, 1], ["No rain", "Rain"])  # predicted labels
    ax.set_yticks([0, 1], ["No rain", "Rain"])  # actual labels
    ax.set(xlabel="Model said", ylabel="Truth", title="Rain alarms are often false")  # takeaway
    save(fig, "07_confusion_matrix")  # save and show
