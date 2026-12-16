# How sport labels affect ranking concentration

Basketball accounts for 81 appearances in the [athlete ranking summary](../../results/sport_summary.csv). Counting the single NBA entry alongside Basketball raises that figure to 82. This project measures how four explicit grouping choices affect the distribution of all 301 appearances.

![Original and grouped appearance counts for the four destination labels](results/groups.svg)

| Measure | Original labels | Grouped labels |
| --- | ---: | ---: |
| Labels | 20 | 16 |
| Ranking appearances | 301 | 301 |
| Top three appearances | 171 | 172 |
| Top three share | 56.81% | 57.14% |
| Sum of squared shares | 0.14381 | 0.14765 |

Basketball, Boxing and Golf remain the three largest groups. Their combined share rises by just **0.33 percentage points**. The F1 racing category changes more visibly, from 8 to 13 appearances, but stays outside the top three.

## Grouping choices

The [mapping table](aliases.csv) assigns NBA to Basketball, NFL to American Football, F1 Motorsports to F1 racing and lower-case ice hockey to Ice Hockey. Hockey remains separate because the label does not specify a type. The combined American Football / Baseball category stays intact so that each appearance counts once.

These are alternative classifications of ranking entries. A person may appear in multiple years. The analysis does not add unique athlete counts across labels or measure shares of earnings.

## Reproduce the results

From this directory, use Python 3.10+ with SQLite window functions:

    python run.py ../../results/sport_summary.csv
    python chart.py
    python -m unittest -v
    python verify.py ../../results/sport_summary.csv

The [SQL query](groups.sql) totals appearances by label and divides each count by its scenario total. The [summary](results/summary.csv) reports the three largest shares combined and the sum of all squared shares. The latter is the probability that two independent draws with replacement have the same label. The [group table](results/groups.csv) contains each count and share.

To explore another grouping, edit aliases.csv and rerun the commands. Use existing target labels and direct mappings only. The verification script recounts appearances and checks both scenarios with exact fractions.
