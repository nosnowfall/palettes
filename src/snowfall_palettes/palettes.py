"""
this file should generate matplotlib color lists, maps etc
"""
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, LinearSegmentedColormap

def _generate_colormaps() -> tuple[dict[str,list[str]],dict[str,LinearSegmentedColormap]]:
    """transforms color sets into sequences or listed colormaps
    Returns:
        (cseqs, cmaps): sequences then maps"""
    cmaps: dict[str,LinearSegmentedColormap] = dict()
    cseqs: dict[str,list[str]] = dict()
    for cmap in _map_base:
        match cmap[1]:
            case 'qual':
                cseqs[cmap[0]] = cmap[2]
            case 'seq':
                cmaps[cmap[0]] = LinearSegmentedColormap.from_list(cmap[0], cmap[2])
                cmaps[cmap[0] + '_r'] = cmaps[cmap[0]].reversed()
    return (cseqs, cmaps)

def seq_from_map(cmap:ListedColormap|LinearSegmentedColormap, n:int) -> list:
    """return sequence of n colors from cmap, also register in mpl
    Parameters:
        cmap: registered matplotlib colormap
        n: number of colors
    Returns:
        seq: list of colors (also registered as f"{cmap.name}_s{n}")
    """
    colors = cmap(np.linspace(0,1,n))
    mpl.color_sequences.register(f"{cmap.name}_s{n}", colors)
    return colors

def use_style(styles:list[str]):
    """macro to use mpl stylesheets without namespace headaches
    Parameters:
        styles: list of named stylesheets
    """
    stylenames = ["snowfall_palettes.stylesheets." + style for style in styles]
    plt.style.use(stylenames)


# list of ( name, type, [colors] )
# type can be 'qual' or 'seq',
_map_base = [
    ("aquatic", 'qual', ["#00c0bc", "#8455a3", "#b01026", "#ffcd5c"]),
    ("zissou1", 'qual', ["#3b9ab2", "#78b7c5", "#ebcc2a", "#e1af00", "#f21a00"]),
    ("redballoon", 'qual', ["#000000", "#707070",  "#c8c8c8", "#e72300",  "#45b8ff"]),
    ("riverwood", 'qual', ["#006d00", "#09a301", "#8eb968", "#214ee1", "#2ad0ff", "#5288cf", "#bfbfbf", "#6b6b6b", "#3e3e3e"]),
    ("bonfire", 'qual', ["#b11804", "#ff5500", "#fdd634", "#ffb056", "#8d6a41", "#56431d"]),
    ("sunset", 'qual', ["#ffd700", "#ffb14e", "#fa8775", "#ea5f94", "#cd34b5", "#9500e8", "#4e00ff"]),
    ("royalalcazar", 'qual', ["#2e5d3a", "#74812c", "#69aef9", "#f5f5f5", "#b9a799", "#d99751", "#69646a", "#67411d"]),
    ("grays", 'qual', ["#000000", "#545454", "#818181", "#b0b0b0"]),
    ("okabe-ito-modified", 'qual', ["#E69F00", "#56B4E9", "#009E73", "#CC79A7", "#0072B2", "#D55E00", "#F5C710", "#000000"])
]