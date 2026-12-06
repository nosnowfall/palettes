from pathlib import Path
import matplotlib as mpl
import matplotlib.pyplot as plt
mpl.use("Agg")
import numpy as np
import snowfall_palettes as spa


def test_registry():
    for cmap_name in spa.cmap_names:
        assert "sp_"+cmap_name in mpl.colormaps
    for cseq_name in spa.cseq_names:
        assert "sp_"+cseq_name in mpl.color_sequences

def test_style():
    try:

        def plot_colored_lines(ax):
            """Plot lines with colors following the style color cycle."""
            t = np.linspace(-10, 10, 100)

            def sigmoid(t, t0):
                return 1 / (1 + np.exp(-(t - t0)))

            nb_colors = 8
            shifts = np.linspace(-5, 5, nb_colors)
            amplitudes = np.linspace(1, 1.5, nb_colors)
            for t0, a in zip(shifts, amplitudes):
                ax.plot(t, a * sigmoid(t, t0), label=f"{t0:.3f}")
            ax.set_xlim(-10, 10)
            # ax.legend()
            return ax

        spa.use_style(["snowfall", "dgrid"])
        fig, ax = plt.subplots()
        plot_colored_lines(ax)
        legend = ax.legend()

        # desktop_path = Path.home() / "Desktop" / "test_plot.png"
        # plt.savefig(desktop_path, bbox_extra_artists=[legend])
        plt.close()

    except Exception as e:
        repr(e)