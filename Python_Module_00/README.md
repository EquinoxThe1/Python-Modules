# Growing Code

Small Python exercises about the basics of the language, using community garden examples.

## Requirements

- Python 3.10 or newer

## Exercises

| Folder | Function | What it does |
|--------|----------|--------------|
| `ex0` | `ft_hello_garden` | Prints a welcome message |
| `ex1` | `ft_garden_name` | Asks for a garden name and shows its status |
| `ex2` | `ft_plot_area` | Calculates the area of a rectangular plot |
| `ex3` | `ft_harvest_total` | Adds up three days of harvest |
| `ex4` | `ft_plant_age` | Checks if a plant is ready to harvest |
| `ex5` | `ft_water_reminder` | Says if the plants need water |
| `ex6` | `ft_count_harvest_iterative`, `ft_count_harvest_recursive` | Counts the days until harvest |
| `ex7` | `ft_seed_inventory` | Shows seed stock by unit |

Each file is named after its function, for example `ex0/ft_hello_garden.py`.

## How to use

From the root of the repository, where `main.py` is, run:

```bash
cd Python_Module_00
PYTHONPATH=ex7 python3 main.py
```

In `PYTHONPATH=ex7`, change the number to the exercise that you want to test. For example, to test exercise 2:

```bash
cd Python_Module_00
PYTHONPATH=ex2 python3 main.py
```
