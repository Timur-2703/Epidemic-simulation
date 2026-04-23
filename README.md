# Epidemic Simulation

An agent-based epidemic simulation built in Python. Models virus spread through a population with age-dependent mortality, health tracking, and vaccine development mechanics.

## Overview

This project simulates an epidemic using an SIR-like (Susceptible → Infected → Recovered/Dead) model. Each person in the population is modeled as an individual agent with unique attributes, creating emergent epidemic dynamics from simple local rules.

### Key Features

- **Agent-based model** — each person has individual health (HP), age, and infection status
- **Age-dependent mortality** — older individuals take more damage from the virus using a smooth scaling formula
- **Vaccine mechanic** — vaccine development begins after day 10 and heals infected individuals once complete
- **Probabilistic recovery** — infected individuals have a daily chance to recover naturally
- **Real-time visualization** — matplotlib chart shows epidemic curves (Healthy, Infected, Recovered, Dead)

## How It Works

### Classes

| Class | Purpose |
|-------|---------|
| `Person` | Individual agent with `health`, `age`, and `status` |
| `Virus` | Disease parameters: `contagiousness` and `mortality_rate` |
| `Simulation` | Runs daily simulation loop, manages vaccine progress |

### Simulation Logic (per day)

1. **Vaccine progress** — starts accumulating after day 10; once ready, heals infected with HP > 20
2. **Virus spread** — each infected person contacts 3 random people; healthy contacts may become infected based on virus contagiousness
3. **Health damage** — infected lose HP using the formula: `(mortality_rate × current_health + 3) × age_factor`
4. **Age factor** — `1 + (age - 30) / 100` — children take less damage, elderly take more
5. **Death** — HP reaches 0 → status changes to `dead`
6. **Recovery** — 20% daily chance to recover naturally with partial HP restoration

### Default Parameters

| Parameter | Value |
|-----------|-------|
| Population | 10,000 |
| Initial infected | 2 |
| Contagiousness | 0.3 (30% per contact) |
| Mortality rate | 0.4 |
| Daily contacts | 3 |
| Recovery chance | 20% per day |
| Vaccine start | Day 10 |
| Vaccine ready | Progress ≥ 20 |

## Sample Output

```
Day 1:  Healthy: 996, Infected: 4,   Recovered: 0,   Dead: 0
Day 5:  Healthy: 860, Infected: 105, Recovered: 30,  Dead: 5
Day 10: Healthy: 197, Infected: 347, Recovered: 355, Dead: 101
Day 15: Healthy: 71,  Infected: 72,  Recovered: 543, Dead: 314
Day 20: Healthy: 62,  Infected: 4,   Recovered: 567, Dead: 367
Day 24: Healthy: 62,  Infected: 0,   Recovered: 568, Dead: 370
```

![Epidemic Simulation Chart](epidemic_chart.png)

## Installation

```bash
git clone https://github.com/Timur-2703/epidemic-simulation.git
cd epidemic-simulation
pip install matplotlib
```

## Usage

```bash
python simulation.py
```

Modify parameters directly in the script to experiment with different scenarios:

```python
# Change population size
people = [Person(age=random.randint(1, 85), status='healthy') for _ in range(10000)]

# Adjust virus parameters
virus = Virus(contagiousness=0.3, mortality_rate=0.4)
```

## Project Structure

```
epidemic-simulation/
├── simulation.py       # Main simulation code
├── README.md
└── requirements.txt
```

## Technologies

- Python 3
- matplotlib

## Future Improvements

- Spatial model (grid/coordinates) for location-based transmission
- Doctor agents that reduce mortality in their vicinity
- Quarantine mechanics to limit contact rates
- Multiple virus strains with different parameters
- Monte Carlo analysis (run 1000+ simulations for statistical results)

## Author

Timur Khantimirov — [GitHub](https://github.com/Timur-2703)