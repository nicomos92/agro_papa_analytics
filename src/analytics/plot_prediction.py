import matplotlib.pyplot as plt
from yield_prediction import predict_yield

def plot_prediction():
    historical, forecast = predict_yield()

    plt.figure()
    plt.plot(
        historical["Year"],
        historical["yield_ton_per_ha"],
        label="Histórico"
    )

    plt.plot(
        forecast["Year"],
        forecast["predicted_yield_ton_per_ha"],
        linestyle="--",
        label="Proyección"
    )

    plt.title("Rendimiento de papa – histórico y proyección")
    plt.xlabel("Año")
    plt.ylabel("Toneladas por hectárea")
    plt.legend()
    plt.grid(True)
    plt.show()

if __name__ == "__main__":
    plot_prediction()
