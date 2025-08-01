import numpy as np

def rastrigin(X):
    x, y = X
    return 20 + x**2 + y**2 - 10 * (np.cos(2 * np.pi * x) + np.cos(2 * np.pi * y))

def particle_swarm_optimization(bounds, pop_size=30, max_gen=100, w=0.7, c1=1.5, c2=1.5):
    pos = np.random.uniform(bounds[:, 0], bounds[:, 1], (pop_size, 2))
    vel = np.zeros_like(pos)
    pbest = pos.copy()
    pbest_val = np.array([rastrigin(p) for p in pos])
    gbest = pbest[np.argmin(pbest_val)]
    history = []

    for gen in range(max_gen):
        for i in range(pop_size):
            vel[i] = (w * vel[i] +
                      c1 * np.random.rand() * (pbest[i] - pos[i]) +
                      c2 * np.random.rand() * (gbest - pos[i]))
            pos[i] = np.clip(pos[i] + vel[i], bounds[:, 0], bounds[:, 1])
            val = rastrigin(pos[i])
            if val < pbest_val[i]:
                pbest[i] = pos[i]
                pbest_val[i] = val
                if val < rastrigin(gbest):
                    gbest = pos[i]
        history.append(np.min(pbest_val))
    return history
