###this file should generate matplotlib color lists, maps etc###
import matplotlib as mpl
from matplotlib.colors import ListedColormap, LinearSegmentedColormap
from collections import namedtuple

def generate_colormaps() -> dict[str,ListedColormap|LinearSegmentedColormap]:
    maps: dict[str,ListedColormap|LinearSegmentedColormap] = dict()
    for map in map_base:
        match map[1]:
            case 'qual':
                maps[map[0]] = ListedColormap(map[2], map[0])
            case 'seq':
                maps[map[0]] = LinearSegmentedColormap.from_list(map[0], map[2])
            case 'both':
                maps[map[0] + '_qual'] = ListedColormap(map[2], map[0] + '_qual')
                maps[map[0] + '_seq'] = LinearSegmentedColormap.from_list(map[0] + '_seq', map[2])
    return maps

# list of ( name, type, [colors] )
# type can be 'qual', 'seq', or 'both'
map_base = [
    ("aquatic", 'qual', ["#00c0bc", "#8455a3", "#b01026", "#ffcd5c"]),
    ("zissou1", 'qual', ["#3b9ab2", "#78b7c5", "#ebcc2a", "#e1af00", "#f21a00"]),
    ("redballoon", 'qual', ["#000000", "#707070",  "#c8c8c8", "#e72300",  "#45b8ff"]),
    ("riverwood", 'qual', ["#006d00", "#09a301", "#8eb968", "#214ee1", "#2ad0ff", "#5288cf", "#bfbfbf", "#6b6b6b", "#3e3e3e"]),
    ("bonfire", 'qual', ["#b11804", "#ff5500", "#fdd634", "#ffb056", "#8d6a41", "#56431d"]),
    ("sunset", 'qual', ["#ffd700", "#ffb14e", "#fa8775", "#ea5f94", "#cd34b5", "#9500e8", "#4e00ff"]),
    ("royal alcazar", 'qual', ["#2e5d3a", "#74812c", "#69aef9", "#f5f5f5", "#b9a799", "#d99751", "#69646a", "#67411d"])
]