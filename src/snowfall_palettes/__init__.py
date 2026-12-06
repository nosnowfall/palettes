"""
snowfall_palettes
=============
This module is a set of customized color palettes and matplotlib stylesheets for scientific and engineering plotting

Author: nosnowfall

Version: 0.1.0, 2026-12-05

License: Apache/MIT

Features:
------------
- built in color sequences preregistered to the matplotlib registries
- seq_from_map(), a function to generate n colors from a colormap
- a set of stylesheets, usable with the following function to get around 3.13 namespace issues. The base style is "snowfall", and the "dgrid", "sgrid", and "nogrid" subsheets specify grid styles.
>>> use_style(["<style_sheet>"])

TO DO LIST:
----------------
- a scattersytle
- adjustments for jupyter notebooks
- different defaults for log plots
- a 'greyscale' option to override colors using more linestyles
"""

__version__ = "0.1.0"
import matplotlib as mpl

import snowfall_palettes
from .palettes import _generate_colormaps, seq_from_map, use_style

cseqs, cmaps = _generate_colormaps()

for sp_name, sp_cmap in cmaps.items():
    if "sp_"+sp_name not in mpl.colormaps:
        mpl.colormaps.register(cmap=sp_cmap, name="sp_"+sp_name)
for sp_name, sp_seq in cseqs.items():
    if "sp_"+sp_name not in mpl.color_sequences:
        mpl.color_sequences.register("sp_"+sp_name, sp_seq)

cmap_names = list(cmaps.keys())
cseq_names = list(cseqs.keys())