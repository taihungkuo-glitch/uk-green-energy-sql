from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib

# Save figures without opening plot windows
matplotlib.use("Agg")

import matplotlib.pyplot as plt


# STEP 1: Define project paths
project_folder = Path(__file__).resolve().parents[1]

results_folder = project_folder / "results"
visuals_folder = project_folder / "visuals"

visuals_folder.mkdir(parents=True, exist_ok=True)


# STEP 2: Configure figure appearance
plt.rcParams.update({
    "font.size": 11,
    "axes.titlesize": 15,
    "axes.labelsize": 11,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
})

colors = {
    "2024": "#64748B",
    "2025": "#0D9488",
}

source_note = "Supported by National Energy SO Open Data"


def save_figure(fig, filename):

    fig.text(
        0.02,
        0.015,
        source_note,
        fontsize=8,
        color="dimgray",
    )

    fig.tight_layout(rect=[0, 0.05, 1, 1])

    output_path = visuals_folder / filename

    fig.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight",
    )

    plt.close(fig)

    print(f"Saved: {output_path}")


# STEP 3: Electricity mix comparison
energy_mix = pd.read_csv(
    results_folder / "04_energy_mix.csv",
    dtype={"year": str},
)

mix = energy_mix.pivot(
    index="energy_source",
    columns="year",
    values="share_pct",
)

mix = mix.sort_values("2025")

fig, ax = plt.subplots(figsize=(10, 7))

positions = np.arange(len(mix))
width = 0.35

for i, year in enumerate(["2024", "2025"]):

    bars = ax.barh(
        positions + (i - 0.5) * width,
        mix[year],
        height=width,
        label=year,
        color=colors[year],
    )

    ax.bar_label(
        bars,
        fmt="%.1f%%",
        padding=4,
        fontsize=9,
    )

ax.set_yticks(positions)
ax.set_yticklabels(mix.index)

ax.set_xlabel("Share of electricity mix (%)")

ax.set_title(
    "Great Britain Electricity Mix: 2024 vs 2025"
)

ax.set_xlim(
    0,
    mix.max().max() * 1.22,
)

ax.legend(frameon=False)

ax.grid(axis="x", alpha=0.25)
ax.set_axisbelow(True)

save_figure(
    fig,
    "energy_mix_comparison.png",
)


# STEP 4: Monthly wind and solar generation
monthly = pd.read_csv(
    results_folder / "03_monthly_generation.csv"
)

monthly["date"] = pd.to_datetime(
    monthly["month"],
    format="%Y-%m",
)

monthly["year"] = (
    monthly["date"].dt.year.astype(str)
)

monthly["month_number"] = (
    monthly["date"].dt.month
)

fig, axes = plt.subplots(
    2,
    1,
    figsize=(11, 8),
    sharex=True,
)

generation_columns = [
    ("wind_generation_gwh", "Wind generation"),
    ("solar_generation_gwh", "Solar generation"),
]

for ax, (column, title) in zip(
    axes,
    generation_columns,
):

    for year in ["2024", "2025"]:

        subset = monthly[
            monthly["year"] == year
        ].sort_values("month_number")

        ax.plot(
            subset["month_number"],
            subset[column],
            color=colors[year],
            label=year,
            marker="o",
            linewidth=2,
            markersize=5,
        )

    ax.set_title(title, loc="left")
    ax.set_ylabel("Generation (GWh)")
    ax.set_ylim(bottom=0)

    ax.grid(alpha=0.25)
    ax.legend(frameon=False)

axes[1].set_xticks(range(1, 13))

axes[1].set_xticklabels([
    "Jan", "Feb", "Mar", "Apr",
    "May", "Jun", "Jul", "Aug",
    "Sep", "Oct", "Nov", "Dec",
])

fig.suptitle(
    "Monthly Wind and Solar Generation",
    fontsize=16,
    fontweight="bold",
)

save_figure(
    fig,
    "monthly_generation_trends.png",
)


# STEP 5: Renewable share and carbon intensity
carbon = pd.read_csv(
    results_folder / "05_carbon_intensity.csv",
    dtype={"year": str},
)

categories = [
    "0-20%",
    "20-40%",
    "40-60%",
    "60-100%",
]

carbon_summary = carbon.pivot(
    index="renewable_category",
    columns="year",
    values="avg_carbon_intensity",
).reindex(categories)

fig, ax = plt.subplots(figsize=(10, 6))

positions = np.arange(len(categories))
width = 0.35

for i, year in enumerate(["2024", "2025"]):

    bars = ax.bar(
        positions + (i - 0.5) * width,
        carbon_summary[year],
        width=width,
        color=colors[year],
        label=year,
    )

    ax.bar_label(
        bars,
        fmt="%.1f",
        padding=4,
        fontsize=10,
    )

ax.set_xticks(positions)
ax.set_xticklabels(categories)

ax.set_xlabel("Renewable electricity share")

ax.set_ylabel(
    "Average carbon intensity (gCO₂/kWh)"
)

ax.set_title(
    "Carbon Intensity by Renewable Electricity Share"
)

ax.set_ylim(
    0,
    carbon_summary.max().max() * 1.2,
)

ax.legend(frameon=False)

ax.grid(axis="y", alpha=0.25)
ax.set_axisbelow(True)

save_figure(
    fig,
    "renewable_share_carbon_intensity.png",
)


print("\nAll portfolio visualisations generated.")