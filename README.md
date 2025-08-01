# Metaheuristic Optimization of 2D Rastrigin Function

This project applies three population-based metaheuristic algorithms — Genetic Algorithm (GA), Differential Evolution (DE), and Particle Swarm Optimization (PSO) — to minimize the 2D Rastrigin function:

```
f(x, y) = 20 + x² + y² – 10 * [cos(2πx) + cos(2πy)]
```

The Rastrigin function is multimodal with a global minimum at (0, 0) where f(0, 0) = 0.

---

## 🔧 Algorithms Implemented

- `genetic_algorithm.py`: GA with elitism, roulette selection, crossover, and mutation
- `differential_evolution.py`: DE with random mutation and binomial crossover
- `particle_swarm_optimization.py`: PSO with velocity updates and inertia weight

---

## 📁 Project Structure

```
rastrigin_metaheuristics/
├── convergence_data.csv              # Generation-wise best fitness values
├── convergence_plot.png              # Convergence plot of all algorithms
├── genetic_algorithm.py              # GA implementation
├── differential_evolution.py         # DE implementation
├── particle_swarm_optimization.py    # PSO implementation
├── Rastrigin_Metaheuristics_Report.pdf  # Final report (3–5 pages)
```

---

## 🚀 How to Run

1. Clone this repository or extract the ZIP:
```bash
git clone https://github.com/your-username/rastrigin-metaheuristics.git
cd rastrigin-metaheuristics
```

2. Install required Python packages (if needed):
```bash
pip install numpy matplotlib pandas
```

3. Run each algorithm individually and view convergence:
```bash
python genetic_algorithm.py
python differential_evolution.py
python particle_swarm_optimization.py
```

> You can integrate all three into a unified script to generate and compare convergence plots.

---

## 📊 Output

- Fitness values over 100 generations
- Final best solutions
- Convergence comparison plot
- PDF report with experimental setup and insights

---

## 📄 License

This project is developed for academic and educational purposes.
