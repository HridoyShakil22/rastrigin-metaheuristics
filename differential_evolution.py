import numpy as np

def rastrigin(X):
    x, y = X
    return 20 + x**2 + y**2 - 10 * (np.cos(2 * np.pi * x) + np.cos(2 * np.pi * y))

def differential_evolution(bounds, pop_size=30, max_gen=100, F=0.8, CR=0.9):
    pop = np.random.uniform(bounds[:, 0], bounds[:, 1], (pop_size, 2))
    history = []

    for gen in range(max_gen):
        new_pop = np.copy(pop)
        for i in range(pop_size):
            idxs = np.random.choice([j for j in range(pop_size) if j != i], 3, replace=False)
            x1, x2, x3 = pop[idxs]
            mutant = np.clip(x1 + F * (x2 - x3), bounds[:, 0], bounds[:, 1])
            cross_points = np.random.rand(2) < CR
            if not np.any(cross_points):
                cross_points[np.random.randint(0, 2)] = True
            trial = np.where(cross_points, mutant, pop[i])
            if rastrigin(trial) < rastrigin(pop[i]):
                new_pop[i] = trial
        pop = new_pop
        fitness = np.array([rastrigin(ind) for ind in pop])
        history.append(np.min(fitness))
    return history
