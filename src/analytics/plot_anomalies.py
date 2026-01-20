import matplotlib.pyplot as plt
from anomaly_detection import detect_yield_anomalies

def plot_anomalies():
    df = detect_yield_anomalies()

    plt.figure()
    plt.plot(df["Year"], df["yield_ton_per_ha"], label="Rendimiento")
    plt.scatter(
        df[df["is_anomaly"]]["Year"],
        df[df["is_anomaly"]]["yield_ton_per_ha"],
        label="Años anómalos"
    )
    plt.title("Detección de anomalías en rendimiento de papa")
    plt.xlabel("Año")
    plt.ylabel("Toneladas por hectárea")
    plt.legend()
    plt.grid(True)
    plt.show()

if __name__ == "__main__":
    plot_anomalies()
