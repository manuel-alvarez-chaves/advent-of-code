# Advent of Code

I discovered "Advent of Code" in 2023 but, at that time, I only watched some people on YouTube try to solve the puzzles in [Rust](https://youtube.com/playlist?list=PLWtPciJ1UMuD3_8Pb-EqrFhkYpastR2cn&si=867OYl3nPSXMPo09). I will give it a crack in 2024 using Python (because it's the main language that I know) but hopefully this becomes a yearly tradition that I can use to experiment with new languages in the future.


## Workflow (2025+)

```sh
cp .env.example .env                  # once: paste your AoC session cookie
uv run scripts/new_day.py 2025 1      # creates 2025/day-01/solution.py + downloads input.txt
cd 2025
uv run day-01/solution.py             # print answers
uv run pytest day-01                  # tests (examples + known answers) live in solution.py
```

Each day is a single, self-contained file copied from `scripts/template.py`; nothing is shared between days.
Inputs and `.env` are gitignored.
