## Annotations

Annotations are informative elements drawn on top of scene content, such as text labels. They are separate from the [ImGui user interface]([[url.prefix]]/basics/custom_UIs/): they are always drawn, and they are included in [screenshots]([[url.prefix]]/features/screenshots/) with or without the UI.

Each annotation is registered with Polyscope under a name and returns a handle, which can then be modified or retrieved later by name (similar to how structures work).

### Text labels

A text label is a piece of text (single or multiple lines) placed at a position on the screen. Labels can be customized in their color, size, background, etc, and their text can be updated per-frame if desired.

![two viewports with titles and text labels]([[url.prefix]]/media/annotations_demo.jpg)

**Example:**
```python
import polyscope as ps
ps.init()

# A title, centered at the top of the window
# Here we don't specify a name for the label, so it will be automatically generated
res_lab = ps.add_text_label("Simulation results", (.5, .03), anchor=(.5, 0.),
                  size=2., color=(.1, .1, .5))

# A label with a name, so we can find and update it later. The background
# helps readability on top of the scene.
ps.add_text_label("step 0", (.02, .97), anchor=(0., 1.),
                  background_color=(1., 1., 1., .7), name="step label")

ps.show()

# ...later, e.g. each frame of an animation
ps.get_text_label("step label").set_text("step 1")
res_lab.set_text("New results") # set by handle or name

ps.remove_text_label("step label")
```

??? func "`#!python add_text_label(text, position, space="screen", anchor=None, color=None, size=None, background_color=None, viewport_index=None, name=None)`"

    Add a text label with the given `text` at `position`, and return the label. The optional arguments set the properties described below; any which are omitted keep their defaults.

    If `name` is given, the label is registered under that name, which must be unique among text labels, and can be used to look the label up later with `get_text_label()`. Otherwise a name is generated, available from `label.get_name()`.

Additionally, `get_text_label(name)`, `has_text_label(name)`, `remove_text_label(name, error_if_absent=False)`, and `remove_all_annotations()` manage labels by name.

Text labels have these setters, each with a matching getter (`get_text()`, etc). Setters return the label, so they can be chained.

```python
label.set_text("two\nlines")                  # newlines OK, no automatic wrapping
label.set_position((.5, .5), space="screen")   # or "viewport", see below
label.set_viewport_index(1)                    # which viewport, for the "viewport" space (default 0)
label.set_anchor((.5, .5))                     # which part of the text sits at the position, (0,0) = top-left (default)
label.set_color((1., 0., 0.))                  # RGB or RGBA, default black
label.set_size(2.)                             # multiplier on the default UI font size
label.set_background_color((1., 1., 1., .7))   # RGBA box behind the text, alpha 0 (default) for none
label.set_enabled(False)                       # disabled labels are not drawn
label.remove()                                 # remove from Polyscope, the handle is then invalid
```

!!! note "Positioning Labels"
    The `position` is in normalized coordinates, `(0,0)` at the top-left to `(1,1)` at the bottom-right, interpreted according to the label's **space**:

    - `"screen"` (the default): relative to the whole window.
    - `"viewport"`: relative to one viewport (see `set_viewport_index()`), so the label follows the viewport if it moves or resizes.

    The **anchor** says which part of the text sits at the position: `(0,0)` (the default) is the top-left corner of the text, `(.5,.5)` centers it, and `(1,1)` is the bottom-right.



### Viewport labels

When using [multiple viewports]([[url.prefix]]/basics/camera_controls/#multiple-viewports), it is very common to put a title on each one. `add_viewport_labels()` does this in one call.

```python
ps.create_viewport_grid(2, 1)
ps.add_viewport_labels(["before", "after"])
```

??? func "`#!python add_viewport_labels(texts, location="top", size=1.3, color=(0,0,0,1), background_color=(1,1,1,.7))`"

    Add a title label to every viewport, at the top-center (`location="top"`) or bottom-center (`"bottom"`) of each, and return the list of labels. There must be exactly one text per viewport. By default the labels have a semi-transparent background.

    The returned labels can be restyled further like any other text label.

### Integer labels

[[% include 'common/integer_label_quantity.md' %]]

Unlike the general text labels above, integer labels are [floating quantities]([[url.prefix]]/structures/floating_quantities/basics/), so they can be added to the scene root or to any structure, and are managed like other quantities.


## Messages

We've all been there: a crucial error message gets printed to the terminal, but lost in a tempest of text---noticing that error message could have saved two hours of debugging.  Polyscope contains a simple system for showing message dialogs in the UI which are sure to be noticed but stay out of the way.

There are a few levels of messages available:

- **error** A very bad error; immediately shows and blocks the UI for user response.
- **warning** A medium priorty warning, shown the next time UI main loop executes. Warnings of the same type can be batched together, so these messages can be issued in a dense loop without drowning the program.
- **info** A low-priority message, which is just printed to `stdout`.

Messages can be dismissed by clicking the button in dialog box, or pressing `[space]`.

![messages demo]([[url.prefix]]/media/messages_demo.png)

Example:
```python
import polyscope as ps
ps.init()

# Generate a single warning.
# Has no effect on the GUI until polyscope gets control flow
# back, which happens here in the show() call below.
ps.warning("Something went slightly wrong")

# Generate a lot of warnings. Becase all of these warnings 
# have the same base message (the first string), they will 
# be batched together and only shown as one dialog. The detail 
# message for the first such warning will also be shown.
for i in range(5000):
  ps.warning("Some problems come in groups", "some details: " + str(i))

# The previous warnings would be displayed here
ps.show()

# Generating an error.
# The UI will block and show this error immediately. After 
# the error is dismissed, the call will return.
ps.error("Resistance is futile.");

# Disable the in-window popups, just print to stdout
ps.set_display_message_popups(False)
```


### Messages

??? func "`#!python info(message)`"

    Simply logs a message to `stdout`.


??? func "`#!python warning(message, detail="")`"

    Create a warning message, to be displayed the next time the UI gets flow control. 

    When issuing a one-off warning, the `detail` field need not be used.  However, if issuing warnings in a loop, warnings with the same base `message` are batched together, so the UI doesn't get completely overwhelmed (see example above).


??? func "`#!python error(message)`"
  
    Generate an error, which is immediately shown in the GUI. After the error dialog is dismissed in the GUI, this function returns.


### Options

??? func "`#!python set_display_message_popups(b)`"

    If `True`, warning and error popup dialogs are shown in the UI **and** printed to stdout. If `False`, they are only printed to stdout (assuming `verbosity > 0`).

    Default: `True`