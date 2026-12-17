"""
Week 3: work out the correct result of each dashboard interaction.

Applies the same logic as the Tableau calculated fields to the cleaned Week 2
tables, compares the answers with the results stated in the report, and saves
them so the finished dashboards can be tested against them.

Usage: python scripts/expected_results.py data/clean data/expected_results.csv
"""
import sys
from pathlib import Path
import pandas as pd

CLEAN, OUT = Path(sys.argv[1]), Path(sys.argv[2])
drop = pd.read_csv(CLEAN / "dropout_long.csv")
ret = pd.read_csv(CLEAN / "retention_long.csv")
prof = pd.read_csv(CLEAN / "state_profile_2025_26.csv")
LEVELS = ["Primary", "Upper Primary", "Secondary"]
YEARS = ["2022-23", "2023-24", "2024-25", "2025-26"]


def current_slice(level="Secondary", gender="Total"):
    """[Current slice]: 2025-26, one level, one gender, India left out."""
    return drop[(drop.Year == "2025-26") & (drop.Level == level) & (drop.Gender == gender) & ~drop.Is_National]


def india_value(level="Secondary", gender="Total"):
    d = drop[(drop.Year == "2025-26") & (drop.Level == level) & (drop.Gender == gender) & drop.Is_National]
    return float(d.Dropout_Rate.max())


def state_rate(state, level="Secondary", gender="Total"):
    d = current_slice(level, gender)
    return float(d.loc[d.State == state, "Dropout_Rate"].max())


def state_rank(state):
    return 1 + int((current_slice().Dropout_Rate > state_rate(state)).sum())


def trend(state, level="Secondary"):
    d = drop[(drop.State == state) & (drop.Level == level) & (drop.Gender == "Total")]
    return d.set_index("Year").loc[YEARS, "Dropout_Rate"].tolist()


def profile(state):
    gap = round(state_rate(state) - india_value(), 1)
    return [state_rate(state), gap, state_rank(state), state_rate(state, gender="Boys"), state_rate(state, gender="Girls")]


def region(name):
    d = current_slice()
    d = d[d.Region == name].sort_values("Dropout_Rate", ascending=False)
    return [len(d), d.iloc[0].State, d.iloc[-1].State, int((d.Dropout_Rate > india_value()).sum())]


upper = current_slice("Upper Primary").sort_values("Dropout_Rate", ascending=False)
states = prof[~prof.Is_National]
ladakh_small = bool(states.loc[states.State == "Ladakh", "Flag_Small_Enrolment"].iloc[0])

# test, element, what to do, value from the data, value stated in the report
tests = [
    ("T1", "E1", "Click Secondary on Dashboard 1: trend line", trend("India"), [16.4, 14.1, 11.5, 9.5]),
    ("T2", "E2", "Set Class reached to 5, 8, 10 and 12: squares filled",
     ret[ret.Is_National].sort_values("Stage_Order").Children_per_100.tolist(), [91, 84, 70, 52]),
    ("T3", "E3", "Set Gender to Girls: level bars", [india_value(l, "Girls") for l in LEVELS], [0.1, 3.4, 8.0]),
    ("T4", "E4", "Click Upper Primary, then the tooltip link: highest state, its rate, grey zeros",
     [upper.iloc[0].State, float(upper.iloc[0].Dropout_Rate), int((upper.Dropout_Rate == 0).sum())], ["Bihar", 9.0, 5]),
    ("T5", "E5", "Click North-East: bars, highest, lowest, number above India",
     region("North-East"), [8, "Assam", "Meghalaya", 5]),
    ("T6", "E5", "Click All regions: region rows, dots",
     [int(current_slice().Region.nunique()), len(current_slice())], [7, 36]),
    ("T7", "E6", "Pick Karnataka: rate, gap vs India, rank, boys, girls", profile("Karnataka"), [18.1, 8.6, 1, 22.0, 13.9]),
    ("T8", "E6", "Pick Maharashtra: rate, gap vs India, rank, boys, girls", profile("Maharashtra"), [9.0, -0.5, 16, 9.8, 8.0]),
    ("T9", "E8", "Hover over Gujarat: trend; hover over Ladakh: care note shown",
     trend("Gujarat") + [ladakh_small], [23.3, 21.0, 16.9, 15.7, True]),
    ("T11", "E10", "Set the target to 9.5, 5 and 15: States/UTs above it",
     [int((states.Sec_Dropout_2025_26 > t).sum()) for t in (9.5, 5, 15)], [14, 31, 4]),
]

rows, wrong = [], 0
for test, element, action, found, stated in tests:
    ok = found == stated
    wrong += not ok
    rows.append({"Test": test, "Element": element, "Do this": action,
                 "Expected result": ", ".join(map(str, found)), "Matches report": "Yes" if ok else "No"})
    print(f"[{'OK' if ok else 'CHECK'}] {test} {action} -> {found}")
rows.append({"Test": "T10", "Element": "E9", "Do this": "Open and close the Read with care pop-up",
             "Expected result": "Covers the charts; closes without changing any selection", "Matches report": "Check by eye"})
rows.sort(key=lambda r: int(r["Test"][1:]))
pd.DataFrame(rows).to_csv(OUT, index=False)
print(f"{len(tests) - wrong} of {len(tests)} results match the report; T10 is checked by eye. Saved {OUT}")
sys.exit(1 if wrong else 0)
