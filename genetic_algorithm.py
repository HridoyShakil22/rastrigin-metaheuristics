import numpy as np

def rastrigin(X):
    x, y = X
    return 20 + x**2 + y**2 - 10 * (np.cos(2 * np.pi * x) + np.cos(2 * np.pi * y))

def genetic_algorithm(bounds, pop_size=30, max_gen=100, mutation_rate=0.1, elite_size=2):
    def crossover(p1, p2):
        alpha = np.random.rand()
        return alpha * p1 + (1 - alpha) * p2

    def mutate(ind):
        if np.random.rand() < mutation_rate:
            ind += np.random.normal(0, 0.1, size=2)
        return np.clip(ind, bounds[:, 0], bounds[:, 1])

    pop = np.random.uniform(bounds[:, 0], bounds[:, 1], (pop_size, 2))
    history = []

    for gen in range(max_gen):
        fitness = np.array([rastrigin(ind) for ind in pop])
        history.append(np.min(fitness))
        sorted_idx = np.argsort(fitness)
        new_pop = pop[sorted_idx[:elite_size]].tolist()
        probs = 1 / (1 + fitness)
        probs /= probs.sum()

        while len(new_pop) < pop_size:
            parents = pop[np.random.choice(len(pop), 2, p=probs)]
            child = crossover(*parents)
            child = mutate(child)
            new_pop.append(child)

        pop = np.array(new_pop)
    return history
