import matplotlib.pyplot as plt
import numpy as np

def generate_fractal(iterations=100):
    """
    Générateur fractal simple basé sur des marches aléatoires angulaires.
    :param iterations: Nombre d'itérations pour construire la fractale
    :return: Coordonnées X, Y
    """
    x, y = [0], [0]
    for _ in range(iterations):
        angle = np.random.choice([0, np.pi / 3, -np.pi / 3])
        x.append(x[-1] + np.cos(angle))
        y.append(y[-1] + np.sin(angle))
    return x, y

# Exemple d'utilisation
if __name__ == "__main__":
    x, y = generate_fractal(iterations=5000)
    plt.figure(figsize=(8, 8))
    plt.plot(x, y, '.', markersize=0.5)
    plt.axis('off')
    plt.title("Fractal Base: SIGMA")
    plt.show()