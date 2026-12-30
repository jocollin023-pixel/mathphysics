"""Interactive figures that still work where ipywidgets is not installed."""


def interactive_plot(func, **controls):
    """Attach controls to a plotting function.

    Each control is `name=(label, default, options)`, where options is either
    a (min, max, step) tuple, giving a slider, or a list, giving a drop-down.
    Without ipywidgets the figure is drawn once with the default values.
    """
    try:
        import ipywidgets as widgets
    except ImportError:
        print("ipywidgets is not installed: showing the default settings only.")
        func(**{name: default for name, (_, default, _) in controls.items()})
        return

    built = {}
    for name, (label, default, options) in controls.items():
        common = dict(value=default, description=label,
                      style={"description_width": "initial"},
                      layout=widgets.Layout(width="420px"))
        if isinstance(options, list):
            built[name] = widgets.Dropdown(options=options, **common)
        else:
            lo, hi, step = options
            integer = all(isinstance(v, int) for v in (default, lo, hi, step))
            slider = widgets.IntSlider if integer else widgets.FloatSlider
            # continuous_update=False redraws on release, keeping slow servers usable
            built[name] = slider(min=lo, max=hi, step=step,
                                 continuous_update=False, **common)
    widgets.interact(func, **built)
