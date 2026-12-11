# Random Data Generator

![Python](https://img.shields.io/badge/Python-3.8%2B-blue) ![License](https://img.shields.io/badge/License-MIT-green) ![CLI](https://img.shields.io/badge/Type-CLI-orange)

A command-line tool that generates realistic synthetic datasets (names, ages, cities, departments, salaries, scores) as CSV — perfect for testing, demos and practice analysis.

## Features

- Generates any number of rows with realistic Indian names, cities and departments
- Prints CSV to the terminal or writes it to a file with `--out`
- `--seed` flag for reproducible datasets
- Built-in demo (5 rows, seed 42) when run with no arguments

## How to Run

```bash
python3 random_data_generator.py 10
python3 random_data_generator.py 5 --seed 7 --out data.csv
python3 random_data_generator.py
```

## Example Output

```
id,name,age,city,department,salary,score
6752,Dev Patel,24,Pune,Sales,48210,73.4
```

## Author

**Shabd Vyas**
