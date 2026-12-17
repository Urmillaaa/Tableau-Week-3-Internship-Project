# The Class 9 Cliff: Interactive Visualization Design (Tableau, Week 3)

This is Week 3 of my Tableau Data Storytelling internship. My project tells the story of school dropout in India using UDISE+, the Ministry of Education's official school data. In Week 1 I planned a six-part story, and in Week 2 I cleaned the data and sketched two dashboards. This week I designed how people will use them: what they can click, hover over and change, and what each action teaches them.

**Report:** [`report/`](report/) (Word and PDF)
**Formulas ready to copy into Tableau:** [`tableau/build-sheet.md`](tableau/build-sheet.md)
**Status:** design and build plan finished. The dashboards are the next step.

## The story in one line

India keeps almost every child in school up to Class 8, but dropout jumps to 9.5% in Classes 9 and 10, and only about 52 of every 100 children who start Class 1 reach Class 12.

## The ten interactive elements

| No. | Element | Where | Tableau feature | What it does |
|---|---|---|---|---|
| E1 | Follow a level | Dashboard 1 | Highlight action | Click a level and it stays bright in the trend chart |
| E2 | Class reached | Dashboard 1 | Parameter | Choose a class and the waffle chart refills |
| E3 | Gender filter | Dashboard 1 | Filter | All students, boys or girls |
| E4 | See this level by state | Dashboard 1 to 2 | Parameter action and Go to Sheet | A tooltip link opens Dashboard 2 on the same level |
| E5 | Region drill-down | Dashboard 2 | Parameter action and Dynamic Zone Visibility | Click a region to see its states |
| E6 | Find your state | Dashboard 2 and story | Parameter action and list | Updates the profile card, dumbbell chart and headline |
| E7 | Level and gender pickers | Dashboard 2 | Parameters | Change the map and the bars together |
| E8 | Tooltips | Both | Viz in Tooltip | A plain sentence, a small trend and a warning if the value is flagged |
| E9 | Read with care | Both | Floating container with a show/hide button | A pop-up that explains what grey means |
| E10 | Target slider | Story point 6 | Parameter | Set a dropout target and see how many States/UTs are above it |

## Interaction sketches

**Dashboard 1 after clicking "Secondary" and choosing Class 10**

![Dashboard 1 in use](images/sketch1_dashboard1_in_use.png)

**Dashboard 2 after choosing "South" and clicking Karnataka**

![Dashboard 2 in use](images/sketch2_dashboard2_in_use.png)

**The drill-down: region, then state, then level and gender**

![Drill-down in three steps](images/sketch3_drill_down.png)

**Tooltips and the "Read with care" pop-up**

![Tooltips and pop-up](images/sketch4_tooltips_and_popup.png)

**The target slider**

![Target slider](images/sketch5_target_slider.png)

## Design choices

- **Overview first.** Every dashboard opens with a complete picture, so it works even if nobody clicks anything.
- **No regional averages.** A correct average needs the number of secondary students in each state, which the source tables do not give. I count how many States/UTs are above India instead.
- **Official values are never changed.** Unusual ones are shown in grey, with the reason in the tooltip and the pop-up.
- **Nothing important is hidden in a hover**, because phones and tablets have no mouse.

## Expected results

I worked out the correct answer for each interaction from the cleaned data, so I can test the finished dashboards against it. The full list is in [`data/expected_results.csv`](data/expected_results.csv).

| Do this | Expected result |
|---|---|
| Set Class reached to 5, 8, 10 and 12 | 91, 84, 70 and 52 squares filled |
| Click North-East | 8 states, from Assam 14.3 to Meghalaya 6.7; 5 of 8 above India |
| Pick Karnataka | 18.1%, 8.6 points above India, highest of 36 |
| Pick Maharashtra | 9.0%, 0.5 points below India, joint 16th of 36 |
| Set the target to 9.5, 5 and 15 | 14, 31 and 4 States/UTs above the target |

## Run it yourself

```bash
pip install -r requirements.txt
python scripts/expected_results.py data/clean data/expected_results.csv
python scripts/interaction_sketches.py images data/clean
```

`expected_results.py` applies the Tableau formulas to the cleaned data and checks every expected result in the report. `interaction_sketches.py` draws the five sketches from the same data.

To build the dashboards you need Tableau 2022.3 or newer, because the drill-down uses Dynamic Zone Visibility.

## Files

| Path | What it is |
|---|---|
| `report/` | Week 3 report (Word and PDF) |
| `tableau/build-sheet.md` | Parameters, calculated fields, actions and build steps |
| `excel/UDISE 2025-26 Tableau Data.xlsx` | The cleaned workbook from Week 2, used as the data source |
| `data/clean/` | The cleaned tables the scripts read |
| `data/expected_results.csv` | The correct result of each interaction |
| `images/` | The five interaction sketches |
| `scripts/` | Python scripts for the checks and the sketches |

## Sources

- UDISE+ 2025-26 report, Existing Structure, Ministry of Education ([copy hosted by educationforallinindia.com](https://educationforallinindia.com/wp-content/uploads/2026/07/UDISE-Existing-Structure-2025-26.pdf)); portal: [udiseplus.gov.in](https://udiseplus.gov.in/)
- [Rajya Sabha Unstarred Question 1131, 10 December 2025](https://www.education.gov.in/sites/upload_files/mhrd/files/parliament_annexure_en/RSSQ_1131_en.pdf)
- Tableau Help: [Parameter Actions](https://help.tableau.com/current/pro/desktop/en-us/actions_parameters.htm), [Dynamic Zone Visibility](https://help.tableau.com/current/pro/desktop/en-us/dynamic_zone_visibility.htm), [Viz in Tooltip](https://help.tableau.com/current/pro/desktop/en-us/viz_in_tooltip.htm), [Actions and Dashboards](https://help.tableau.com/current/pro/desktop/en-us/actions_dashboards.htm), [Create a Dashboard](https://help.tableau.com/current/pro/desktop/en-us/dashboards_create.htm)

## Tools

Tableau, Python (pandas, matplotlib), Excel

---
Urmila Sirokha
