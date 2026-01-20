import matplotlib.pyplot as plt
from yield_analysis import yield_over_time

def plot_yield():
    df = yield_over_time()

    plt.figure()
    plt.plot(df["Year"], df["yield_ton_per_ha"])
    plt.title("Rendimiento de papa (tn/ha) – Argentina")
    plt.xlabel("Año")
    plt.ylabel("Toneladas por hectárea")
    plt.grid(True)
    plt.show()

if __name__ == "__main__":
    plot_yield()
