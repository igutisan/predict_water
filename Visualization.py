import seaborn as sns
import matplotlib.pyplot as plt


def visualization(archivo_csv):

# Simulación de acumulación de agua en diferentes zonas
    zonas = np.random.randint(50, 300, size=(10, 10))  # Matriz 10x10 con valores aleatorios

    plt.figure(figsize=(8, 6))
    sns.heatmap(zonas, cmap="Blues", annot=True)
    plt.title("Mapa de acumulación de agua")
    plt.show()
