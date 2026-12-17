# Tableau build sheet

Everything needed to build the interactive dashboards, in the order I will use it. Data source: `excel/UDISE 2025-26 Tableau Data.xlsx`. Needs Tableau 2022.3 or newer.

## 1. Parameters

| Parameter | Values | Starts at | Changed by |
|---|---|---|---|
| Pick Level | Primary, Upper Primary, Secondary | Secondary | List on Dashboard 2; click on a level bar |
| Pick Gender | Total, Boys, Girls | Total | List on Dashboard 2 |
| Pick Region | All regions, plus the 7 regions | All regions | Click on a region; list; "← All regions" button |
| Pick State | The 36 States/UTs | Maharashtra | Click on the map, bars or dumbbell; list |
| Pick Class | Class 5, Class 8, Class 10, Class 12 | Class 12 | List on Dashboard 1 |
| Target | 0 to 20, in steps of 0.5 | 9.5 | Slider in story point 6 |

## 2. Calculated fields

**Current slice** (filter on the map, region dots and state bars)

```
[Year]="2025-26" AND [Level]=[Pick Level] AND [Gender]=[Pick Gender] AND NOT [Is_National]
```

**In region** (filter on the map, state bars and dumbbell)

```
[Pick Region]="All regions" OR [Region]=[Pick Region]
```

**Show regions** (shows the region dots)

```
[Pick Region]="All regions"
```

**Show states** (shows the state bars)

```
[Pick Region]<>"All regions"
```

**India value** (dashed line and gaps)

```
{FIXED [Year],[Level],[Gender] : MAX(IF [Is_National] THEN [Dropout_Rate] END)}
```

**State rate** (profile card and headline)

```
{FIXED [Year],[Level],[Gender] : MAX(IF [State]=[Pick State] THEN [Dropout_Rate] END)}
```

**State rank** (rank on the profile card)

```
1 + SUM(IF NOT [Is_National] AND [Dropout_Rate]>[State rate] THEN 1 ELSE 0 END)
```

**Above India** ("5 of 8" next to each region)

```
SUM(IF NOT [Is_National] AND [Dropout_Rate]>[India value] THEN 1 ELSE 0 END)
```

**Headline** (sentence under the title)

```
"In " + [Pick State] + ", about " + STR(ROUND(MAX([State rate]))) + " of every 100 "
+ LOWER([Pick Level]) + " students left school in 2025-26."
```

**Gap sentence** (second half of the headline)

```
"That is " + STR(ROUND(ABS(MAX([State rate])-MAX([India value])),1))
+ IF MAX([State rate])>=MAX([India value]) THEN " points above India." ELSE " points below India." END
```

**Care note** (warning in tooltips; also sets the grey colour)

```
IF [Flag_Small_Enrolment] THEN "Read with care: under 100,000 students in total."
ELSEIF [Flag_Zero] THEN "Read with care: exactly 0.0%."
ELSE "" END
```

**Above target** (dot colour and count in story point 6)

```
[Sec_Dropout_2025_26]>[Target]
```

## 3. Build steps

1. Check the Tableau version, connect the workbook, and confirm the relationships and the State geographic role.
2. Create the 6 parameters and 12 calculated fields, and test each field in a simple table.
3. Build the Dashboard 1 sheets: big numbers, level bars, waffle (filtered to `[Reached]=[Pick Class]`) and trend.
4. Build the Dashboard 2 sheets: map, region dots, state bars, "← All regions" button, profile card, dumbbell and headline.
5. Build the tooltip trend sheet. Add it through Tooltip > Insert > Sheets and filter it on State only.
6. Lay out both dashboards at 1200 × 800 px with tiled containers. Put the region dots and the state bars in the same vertical container.
7. For those two sheets, open the Layout tab, tick "Control visibility using value" and choose Show regions or Show states.
8. Add the pop-up as a floating container with a show/hide button, set to start hidden.
9. Add the actions below through Dashboard > Actions, testing each one before adding the next.
10. Build story point 6 with the scatter plot, a reference line on Target, the count and the slider. Put the six story points together.
11. Test against `data/expected_results.csv`, publish to Tableau Public, and test again in a browser and on a phone.

## 4. Dashboard actions

| Action name | Type | From | Runs on | Effect |
|---|---|---|---|---|
| Follow a level | Highlight | Level bars | Select | Highlights Level in the trend chart |
| Carry the level | Change Parameter | Level bars | Select | Pick Level = Level; keep the value when cleared |
| See this level by state | Go to Sheet | Level bars | Menu | Opens Dashboard 2; the name becomes the tooltip link |
| Open a region | Change Parameter | Region dots | Select | Pick Region = Region; keep the value when cleared |
| Back to all regions | Change Parameter | "← All regions" sheet | Select | Pick Region = "All regions" |
| Pick a state | Change Parameter | Map, state bars, dumbbell | Select | Pick State = State; keep the value when cleared |
| Same state | Highlight | Map, region dots, state bars | Hover | Highlights State in the other charts |

**Tip for the "← All regions" button.** The button stays selected after one click, so a second click does nothing. To fix it, add two fields, `TRUE` and `FALSE`, to the button sheet, then a filter action from the button to itself that matches the TRUE field to the FALSE field. This clears the selection straight away.
