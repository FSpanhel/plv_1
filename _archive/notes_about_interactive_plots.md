# Remote notebooks
- JupyterHub
- mybinder
  - Learnings: Sometimes the mybinder notebook does not start which is quite annoying. It also terminates when there is no interaction with the website.
- Google Colab: Launches immediately.
- [`JupyterLite`](https://jupyterlite.readthedocs.io/en/stable/). Launches immediately. No time-out.

# Interactive Python Plots
- `plotly`: [It only seems to be possible to have one slider](https://plotly.com/python/sliders/)
- `dash`: Is this the same as `plotly`?
- `bokeh`: Two sliders may be possible.
- `bqplot`: Provides a plotting tool in which the plot, and the lines, markers, labels and legend, all act as widgets. bqplot was developed using both Python and JavaScript. On the JavaScript side bqplot uses d3 to do the drawing in the browser. -> Did not investigate.
- `ipywidgets`: 
  - Dependencies: Note that recently there has been a major upgrade to v8. Several packages are only compatible with <8.
  - Tipps & Tricks:
    - HBox and VBox: See in-depth tutorial: 08.Ipywidgets_8/08.00-ipywidgets_8.ipynb
    - Use `continuous_update=False` in widgets to avoid automatic updating of a plot
    - Although it is mentioned, LaTeX rendering of widget descriptions does not work
  - References
    - [Latest ipywidgets docs (static)](https://ipywidgets.readthedocs.io/en/latest)
        - I had a complete look on it. In general, this doc has more information than [v7.6.2](https://ipywidgets.readthedocs.io/en/7.6.2), although it is strange that interact is mentioned so late.
    - [Ipywidgets docs in JupyterLite](https://ipywidgets.readthedocs.io/en/stable/_static/lab/index.html) -> Strongly recommended!
      - I had a complete look on it.
    - [Video](https://www.youtube.com/watch?v=eWzY2nGfkXk) -> Did not watch it yet.
    - [Ipywidgets tutorial](https://github.com/jupyter-widgets/tutorial) which is [mentioned by the docs](https://ipywidgets.readthedocs.io/en/stable/tutorials/index.html)
      - [Binder](https://mybinder.org/v2/gh/jupyter-widgets/tutorial/main?urlpath=%2Flab%2Ftree%2Fnotebooks)
      - Relevant notebooks:
        - 02.Widget_overview/01.Interact/01.00-Using-Interact.ipynb
          - Explains everything there is to know about interact.
          - This introduces `ipyml` and `mpl-interactions`
          - 02.Widget_overview/01.Interact/01.00-Using-Interact.ipynb#Fully-interactive-plot
            - Use line.set_data to update the plot and not redraw the whole figure
            - Requires ipyml
    - [Widget List](https://ipywidgets.readthedocs.io/en/8.1.2/examples/Widget%20List.html). Note that the [widget list](https://ipywidgets.readthedocs.io/en/7.6.2/examples/Widget%20List.html) of 7.6.2 does not contain  all widgets which are available, e.g., FileUpload.
    - JupyterLite https://jupyterlite.readthedocs.io/en/stable/_static/lab/index.html?path=intro.ipynb -> Go to the folder pyodide
- [`ipyml`](https://matplotlib.org/ipympl/index.html): 
  - Purpose: 
    - "Enables using the interactive features of matplotlib in Jupyter Notebooks, Jupyter Lab, Google Colab, VSCode notebooks." -> This means that, e.g., I can zoom into a figure or the x and y value are displayed. I can also drag the figure which makes sense for 3d plots but not so much for 2d plots. Moreover it seems that this makes fig.canvas a widget which is required if I want to make an interactive plot using line.set_data
    - The widely-used plotting library matplotlib also has a widget interface. Use %matplotlib widget in the notebook to have interactive plots that are widgets. Look at the documentation for ipympl for more details on using it as a widget.
  - How to use: To activate the ipympl backend all you need to do is include the %matplotlib ipympl magic in the notebook. Alternatively you can use %matplotlib widget which will have the same effect.
  - Dependencies: https://matplotlib.org/ipympl/installing.html#compatibility-table
  - Configuration: https://matplotlib.org/ipympl/examples/full-example.html
    - Always use `fig.canvas.header_visible = False`  # Hide the Figure name at the top of the figure
    - fig.canvas.footer_visible = False  # This also eliminates some (unnecessary) space below the figure
  - Question: Do I need ipyml for interactive plots?
  - [Use set_data to update an image in a performant manner](https://matplotlib.org/ipympl/examples/full-example.html#update-image-data-in-a-performant-manner)
- [`mpl-interactions`](https://mpl-interactions.readthedocs.io/en/stable/examples/usage.html#categoricals):
  - Dependencies:
    - mpl-interactions -> the in-depth tutorial uses 0.22.0
    - ipywidgets -> the in-depth tutorial uses 7.7.0, mpl-interactin does not seem to work with >=8
    - ipympl -> the tutorial uses 0.9.1, as a result I need matplotlib <= 3.7 according to https://matplotlib.org/ipympl/installing.html#compatibility-table


# Old stuff


https://github.com/matplotlib/ipympl/issues/460
https://github.com/matplotlib/ipympl/issues/460#issuecomment-1100202141
This looks like the the widgets version 8 manager. Currentl ipympl requires ipywidgets< 8 but somehow that's not getting cleared. If you can get the javascript of ipywidgets back to pre version 8 it should fixes things. But that's just a workaround, we really need to just update our requirements (which will require testing for the new ipywidgets

I also had to install the latest version of nodejs (mamba install nodejs)


# Widgets overview
https://minrk-ipywidgets.readthedocs.io/en/latest/examples/Widget%20List.html#Numeric-widgets

# 
(1) x is a str or time data
läuft die grafik einigermaßen schnell?
x axis muss year month sein
-> Frage: Inwiefern kann ich dates auf der x-Achse plotten?

