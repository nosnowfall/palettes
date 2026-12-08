# palettes
A collection of my favorite color palettes and presets for plots. 

## the palettes
These are mostly for categorical data rather than sequential, where you can have more fun without weakening your data presentation. Scroll down for a list of the palettes.

![Color Swatches](./assets/swatches_all.png "Color Swatches")

A brief explanation:
- aquatic: Originally created for my thesis as an alternative to the default matlab/matplotlib colors. Fully readable in greyscale or with any colorblindness, optimized for IEEE print standards.
- zissou1: From the Wes Anderson Palettes blog. Somewhat useful for sequential or diverging data, but not great for contour plots.
- redballoon: Inspired by the classic film trick of a single bright focus in otherwise desaturated scenes, such as The Red Balloon or Pleasantville. Replacing the greyscale with a true grey colormap makes this perfect for highlighting individual points on optimization contours.
- riverwood: Picture a rocky stream flowing through the forest. You could use this for sequenced data in multiple categories.
- bonfire: Warm colors for diverging datasets.
- sunset: The default colors from Viz Palette, which I used to design several of these sets. Like the magma colormap but with a little more blue.
- royal alcazar: Constructed from a photo I took of the Royal Alcázar in Seville.

## the presets
Heavily inspired by *scienceplots*, IEEE guidelines, and classic datasheet figures, these presets are designed for maximum accessibility.

The 'snowfall' preset rotates color (okabe-ito) and then linestyle. The 'grayscale' stylesheet replaces okabe-ito with four linestyles in varying lightness. Each may be paired with one of 'sgrid', 'dgrid', or 'nogrid' (plus any other customizations).

![snowfall](./assets/test_plot.png) ![grayscale](./assets/test_plot2.png)