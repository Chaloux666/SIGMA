"""Angular random walk (historical SIGMA generator name retained)."""
import operator
import numpy as np


def generate_fractal(iterations=100, *, seed=None):
    """Return x/y coordinates; optional seed makes the walk reproducible.

    This is a stochastic path, not a proof of fractal dimension.
    """
    if isinstance(iterations, (bool, np.bool_)):
        raise TypeError('iterations must be an integer')
    n = operator.index(iterations)
    if not 0 <= n <= 1_000_000:
        raise ValueError('iterations must be between 0 and 1000000')
    rng = np.random if seed is None else np.random.default_rng(seed)
    x, y = [0], [0]
    for _ in range(n):
        angle = rng.choice([0, np.pi / 3, -np.pi / 3])
        x.append(x[-1] + np.cos(angle))
        y.append(y[-1] + np.sin(angle))
    return x, y



def generate_fractal_fast(iterations=100, *, seed):
    """Vectorized seeded angular walk. Returns the historical list interface.

    For a fixed NumPy environment, matches the seeded reference within
    floating-point tolerance. Explicit seed avoids changing global RNG state.
    """
    if isinstance(iterations, (bool, np.bool_)):
        raise TypeError('iterations must be an integer')
    n = operator.index(iterations)
    if not 0 <= n <= 1_000_000:
        raise ValueError('iterations must be between 0 and 1000000')
    if seed is None:
        raise ValueError('seed must be explicit')
    angles = np.random.default_rng(seed).choice([0, np.pi / 3, -np.pi / 3], size=n)
    x = np.concatenate(([0.0], np.cumsum(np.cos(angles))))
    y = np.concatenate(([0.0], np.cumsum(np.sin(angles))))
    return x.tolist(), y.tolist()

if __name__ == '__main__':
    import matplotlib.pyplot as plt
    x, y = generate_fractal(iterations=5000, seed=42)
    plt.figure(figsize=(8, 8))
    plt.plot(x, y, '.', markersize=0.5)
    plt.axis('equal')
    plt.axis('off')
    plt.title('SIGMA: angular random walk')
    plt.show()
