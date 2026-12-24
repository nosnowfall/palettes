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
    print("test1done")

def test_style():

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

    test1path = Path.cwd() / "assets" / "test_plot.png" # / "Desktop" / "test_plot.png"
    print(test1path)
    plt.savefig(test1path, bbox_extra_artists=[legend])
    plt.close()
    assert(test1path.exists)

def test_grays():
    spa.use_style(["grayscale", "sgrid"])
    np.random.seed(9091)
    dt = .01; fs=40000.
    t = np.arange(0,10,dt)
    y = 10. * np.sin(2*np.pi*2.5*t) + 3*np.cos(2*np.pi*10*t)
    y = y + 0.5*np.random.randn(*t.shape)
    
    
    fig, (ax0,ax1) = plt.subplots(2)
    ax0.plot(t,y)
    ax1.psd(y, NFFT=len(t)//2, noverlap=len(t)//4, Fs=fs)
    ax1.psd(y, NFFT=len(t)//4, noverlap=len(t)//8, Fs=fs)
    test2path = Path.cwd() / "assets" / "test_plot2.png" # / "Desktop" / "test_plot.png"
    ax1.set_xscale('log')
    print(test2path)
    plt.savefig(test2path)
    plt.close()
    assert(test2path.exists)