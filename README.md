# Individual Project: A Small Data Analysis

## Project Overview

This project was completed for the Programming for Data Scientists (MA719) module at the University of Essex. It uses Python to analyse the physical characteristics of three penguin species.

## Main Research Question

What is the relationship between flipper length and body mass within each penguin species?

## Dataset

The Palmer Penguins dataset contains 140 observations and 7 columns, including species, island, bill length, flipper length, body mass, sex, and year.

Data source: https://github.com/FelipeMaldonado/ma719-data

## Analysis

1. Species distribution
2. Average body mass by species
3. Body mass variability
4. Average body mass difference between sexes
5. Average flipper length by species
6. Correlation between flipper length and body mass

## Main Findings

All three penguin species showed a positive correlation between flipper length and body mass. Chinstrap penguins had the strongest correlation (0.520), while Adelie and Gentoo penguins had correlations of 0.128 and 0.198 respectively.

## Project Files

- `analysis.ipynb` — Data cleaning, analysis, visualisation and result validation.
- `penguins.csv` — Original dataset.
- `functions.py` — Custom functions for calculating means and differences.
- `test_functions.py` — Six unit tests for the custom functions.
- `README.md` — Project documentation.

## Requirements

- Python
- pandas
- matplotlib
- pytest

## Testing

Run the unit tests using:

`python -m pytest test_functions.py -v`

## Limitations

Missing values reduced the number of observations available for some analyses. Correlation does not establish causation.
