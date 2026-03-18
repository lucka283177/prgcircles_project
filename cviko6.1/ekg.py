import matplotlib.pyplot as plt

def load_signal_from_txt(path):
    """Načte hodnoty z .txt souboru a vrátí list[float]."""
    values = []
    with open(path, "r") as f:
        for line in f:
            line = line.strip()
            if line:  # ignoruje prázdné řádky
                values.append(float(line))
    return values


def signal_min(values):
    """Vrátí minimum ze seznamu hodnot."""
    return min(values)


def signal_max(values):
    """Vrátí maximum ze seznamu hodnot."""
    return max(values)


def signal_avg(values):
    """Vrátí průměr ze seznamu hodnot."""
    return sum(values) / len(values)


def plot_signal(values):
    """Vykreslí graf signálu pomocí matplotlib."""
    plt.plot(values)
    plt.title("Signál")
    plt.xlabel("Vzorek")
    plt.ylabel("Hodnota")
    plt.grid(True)
    plt.show()


if __name__ == "__main__":
    # Testovací blok
    path = "ekg_signal.txt"
    values = load_signal_from_txt(path)

    print("Minimum:", signal_min(values))
    print("Maximum:", signal_max(values))
    print("Průměr:", signal_avg(values))

    plot_signal(values)
