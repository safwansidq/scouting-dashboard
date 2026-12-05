# Football Scouting Dashboard

An interactive Streamlit app for exploring player performance in the 2024/25 season across the Premier League, La Liga, Serie A, Bundesliga and Ligue 1.

I built it to test my Python skills and to learn **pandas** and **Plotly** on a real dataset.

## Features

**Player table (main page)**
- Search by player name
- Filter by league, club, position, age and minutes played
- Players sorted by overall percentile
- 10, 25 or 50 rows per page

The age and minutes sliders start at 18–30 and 1200–2500, so widen them to see every player.

**Player profile page**
- Pick a player from a searchable dropdown
- See their overall percentile and metric percentiles
- Compare their strengths on a radar chart, scaled from 0 to 100

## How the ratings work

1. **Primary position:** the first position listed for each player (FW, MF, DF or GK).
2. **Filter:** only players with at least 15 appearances and 900 minutes are kept (1,502 of 2,854 rows).
3. **Per-90 stats:** `stat / minutes * 90` for non-penalty expected goals (npxG), expected assists (xA) and progressive passes (PrgP).
4. **Percentiles:** each per-90 stat is ranked against players in the same position, across all five leagues.
5. **Overall score:** a weighted sum of those percentiles, with weights that depend on position:

| Position | npxG | xA | Progressive passes |
|---|---|---|---|
| Forward | 50% | 30% | 20% |
| Midfielder | 20% | 30% | 50% |
| Defender | 15% | 15% | 70% |
| Goalkeeper | 20% | 20% | 60% |

6. **Overall percentile:** the overall score ranked within each position.

The weights are my own choice, not an established model.

## Getting started

Developed with Python 3.14.

```bash
git clone https://github.com/safwansidq/scouting-dashboard.git
cd scouting-dashboard

python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

streamlit run app.py
```

Run the command from the project root, because the data file is loaded by a relative path. Open the player profile page from the sidebar.

## Project structure

```
├── app.py                  # Main page: filters and player table
├── pages/
│   └── player_profile.py   # Single-player stats and radar chart
├── utils/
│   └── data_processor.py   # Loading, filtering, per-90 stats, percentiles, scores
├── data/
│   └── players_data-2024_2025.csv
└── requirements.txt
```

## What I practised

- **Python:** functions, loops over nested dictionaries, list slicing and splitting code into modules
- **pandas:** loading CSVs, boolean masks, `groupby` with percentile ranks, `.loc` and `.iloc`, renaming and rounding
- **Streamlit:** sidebar widgets, multiple pages, session state for pagination
- **Plotly:** radar charts with `Scatterpolar` and fixing axis ranges

## Limitations

- Only attacking and passing metrics are used, so defensive ability isn't measured.
- Goalkeepers are scored on the same three metrics, so their ratings aren't meaningful.
- League strength isn't adjusted for.

## Possible next steps

The project stops here. Ideas that were planned but not built:
- A scatter plot with quadrant lines for comparing any two metrics
- A head-to-head comparison of two players
- Defensive and goalkeeper-specific metrics
- Moving chart code into `utils/visualizer.py`
