## Annotations

Annotations are informative elements drawn on top of scene content, such as text labels. They are separate from the [ImGui user interface]([[url.prefix]]/basics/custom_UIs/): they are always drawn, and they are included in [screenshots]([[url.prefix]]/features/screenshots/) with or without the UI.

Each annotation is registered with Polyscope under a name and returns a pointer (owned by Polyscope, do not `delete` it), which can then be modified or retrieved later by name (similar to how structures work).

### Text labels

A text label is a piece of text (single or multiple lines) placed at a position on the screen. Labels can be customized in their color, size, background, etc, and their text can be updated per-frame if desired.

![two viewports with titles and text labels]([[url.prefix]]/media/annotations_demo.jpg)

**Example:**
```cpp
#include "polyscope/polyscope.h"

polyscope::init();

// A title, centered at the top of the window
// Here we don't specify a name for the label, so it will be automatically generated
polyscope::TextLabel* resLabel = polyscope::addTextLabel("Simulation results", {.5f, .03f});
resLabel->setAnchor({.5f, 0.f})->setSize(2.f)->setColor({.1f, .1f, .5f, 1.f});

// A label with a name, so we can find and update it later. The background
// helps readability on top of the scene.
polyscope::addTextLabel("step label", "step 0", {.02f, .97f})
    ->setAnchor({0.f, 1.f})
    ->setBackgroundColor({1.f, 1.f, 1.f, .7f});

polyscope::show();

// ...later, e.g. each frame of an animation
polyscope::getTextLabel("step label")->setText("step 1");
resLabel->setText("New results"); // set by pointer or name

polyscope::removeTextLabel("step label");
```

??? func "`#!cpp TextLabel* polyscope::addTextLabel(std::string text, glm::vec2 position, AnnotationSpace space = AnnotationSpace::Screen)`"

    Add a text label with the given `text` at `position`. The label is registered under an automatically generated name, available as `label->name`.

??? func "`#!cpp TextLabel* polyscope::addTextLabel(std::string name, std::string text, glm::vec2 position, AnnotationSpace space = AnnotationSpace::Screen)`"

    Like above, but registers the label under the given `name`, which must be unique among text labels. Use the name to look up the label later with `getTextLabel()`.

Additionally, `getTextLabel(name)`, `hasTextLabel(name)`, `removeTextLabel(name, errorIfAbsent = false)`, and `removeAllAnnotations()` manage labels by name.

Text labels have these setters, each with a matching getter (`getText()`, etc). Setters return the label, so they can be chained.

```cpp
label->setText("two\nlines");                       // newlines OK, no automatic wrapping
label->setPosition({.5f, .5f}, AnnotationSpace::Screen);   // or ::Viewport, see below
label->setViewportIndex(1);                         // which viewport, for the Viewport space (default 0)
label->setAnchor({.5f, .5f});                       // which part of the text sits at the position, (0,0) = top-left (default)
label->setColor({1.f, 0.f, 0.f, 1.f});              // RGBA, default black
label->setSize(2.f);                                // multiplier on the default UI font size
label->setBackgroundColor({1.f, 1.f, 1.f, .7f});    // RGBA box behind the text, alpha 0 (default) for none
label->setEnabled(false);                           // disabled labels are not drawn
label->remove();                                    // remove from Polyscope, the pointer is then invalid
```

!!! note "Positioning Labels"
    The `position` is in normalized coordinates, `(0,0)` at the top-left to `(1,1)` at the bottom-right, interpreted according to the label's **space**:

    - `AnnotationSpace::Screen` (the default): relative to the whole window.
    - `AnnotationSpace::Viewport`: relative to one viewport (see `setViewportIndex()`), so the label follows the viewport if it moves or resizes.

    The **anchor** says which part of the text sits at the position: `(0,0)` (the default) is the top-left corner of the text, `(.5,.5)` centers it, and `(1,1)` is the bottom-right.



### Viewport labels

When using [multiple viewports]([[url.prefix]]/basics/camera_controls/#multiple-viewports), it is very common to put a title on each one. `addViewportLabels()` does this in one call.

```cpp
polyscope::view::createViewportGrid(2, 1);
polyscope::addViewportLabels({"before", "after"});
```

??? func "`#!cpp std::vector<TextLabel*> polyscope::addViewportLabels(std::vector<std::string> texts, ScreenLocation location = ScreenLocation::Top, float size = 1.3, glm::vec4 color = {0,0,0,1}, glm::vec4 backgroundColor = {1,1,1,.7})`"

    Add a title label to every viewport, at the top-center (`ScreenLocation::Top`) or bottom-center (`ScreenLocation::Bottom`) of each. There must be exactly one text per viewport. By default the labels have a semi-transparent background.

    The returned labels can be restyled further like any other text label.

### Integer labels

[[% include 'common/integer_label_quantity.md' %]]

Unlike the general text labels above, integer labels are [floating quantities]([[url.prefix]]/structures/floating_quantities/basics/), so they can be added to the scene root or to any structure, and are managed like other quantities.


## Messages

We've all been there: a crucial error message gets printed to the terminal, but lost in a tempest of text---noticing that error message could have saved two hours of debugging.  Polyscope contains a simple system for showing message dialogs in the UI which are sure to be noticed but stay out of the way.

There are a few levels of messages available:

- **error** A very bad error; immediately shows and blocks the UI for user response.
- **terminating error** Like `error`, but terminates the program after being dismissed.
- **warning** A medium priorty warning, shown the next time UI main loop executes. Warnings of the same type can be batched together, so these messages can be issued in a dense loop without drowning the program.
- **info** A low-priority message, which is just printed to `stdout`.

Messages can be dismissed by clicking the button in dialog box, or pressing `[space]`.

![messages demo]([[url.prefix]]/media/messages_demo.png)

Example:
```cpp
#include "polyscope/polyscope.h"

// Generate a single warning.
// Has no effect on the GUI until polyscope gets control flow
// back, which happens here in the show() call below.
polyscope::warning("Something went slightly wrong");

// Generate a lot of warnings. Becase all of these warnings 
// have the same base message (the first string), they will 
// be batched together and only shown as one dialog. The detail 
// message for the first such warning will also be shown.
for (int i = 0; i < 5000; i++) {
  polyscope::warning("Some problems come in groups", 
    "detail = " + std::to_string(i));
}

// The previous warnings would be displayed here
polyscope::show();

// Generating an error.
// The UI will block and show this error immediately. After 
// the error is dismissed, the call will return.
polyscope::error("Resistance is futile.");

// Generate a fatal error.
// After the error is dismissed, the program will terminate.
polyscope::terminatingError("Resistance is futile.");

// Disable the in-window popups, just print to stdout
polyscope::options::displayMessagePopups = false;
```


### Messages

??? func "`#!cpp void polyscope::info(std::string message)`"
    
    Simply logs a message to `stdout`.


??? func "`#!cpp void polyscope::warning(std::string baseMessage, std::string detailMessage = "")`"
    
    Create a warning message, to be displayed the next time the UI gets flow control. 

    When issuing a one-off warning, the `detailMessage` field need not be used.  However, if issuing warnings in a loop, warnings with the same `baseMessage` are batched together, so the UI doesn't get completely overwhelmed.

    Example:
    ```cpp
    #include "polyscope/polyscope.h"

    // Generate a single warning.
    // Has no effect on the GUI until polyscope gets control flow
    // back, which happens here in the show() call below.
    polyscope::warning("Something went slightly wrong");

    // Generate a lot of warnings. Becase all of these warnings 
    // have the same base message (the first string), they will 
    // be batched together and only shown as one dialog. The detail 
    // message for the first such warning will also be shown.
    for (int i = 0; i < 5000; i++) {
      polyscope::warning("Some problems come in groups", 
        "detail = " + std::to_string(i));
    }

    // The previous warnings would be displayed here
    polyscope::show();
    ```


??? func "`#!cpp void polyscope::error(std::string message)`"

    Generate an error, which is immediately shown in the GUI. After the error dialog is dismissed in the GUI, this function returns.

??? func "`#!cpp void polyscope::terminatingError(std::string message)`"

    Generate an error, which is immediately shown in the GUI. After the error dialog is dismissed in the GUI, the program terminates.

### Options

??? func "`#!cpp bool options::displayMessagePopups`"

    If `true`, warning and error popup dialogs are shown in the UI **and** printed to stdout. If `false`, they are only printed to stdout (assuming `verbosity > 0`).

    Default: `true`