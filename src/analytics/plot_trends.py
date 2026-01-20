import matplotlib.pyplot as plt
from production_trends import production_over_time

def plot_production():
    df = production_over_time()

    plt.figure()
    plt.plot(df["Year"], df["total_production"])
    plt.title("Producción de papa en Argentina")
    plt.xlabel("Año")
    plt.ylabel("Toneladas")
    plt.grid(True)
    plt.show()

if __name__ == "__main__":
    plot_production()
