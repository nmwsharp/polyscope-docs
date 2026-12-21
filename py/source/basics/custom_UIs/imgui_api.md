# ImGui API Reference

All functions are in the `polyscope.imgui` namespace. Please see the [ImGui project](https://www.github.com/ocornut/imgui) for full documentation of ImGui functions and features.

These Python bindings are a 1:1 mapping of the C++ ImGui API, with concessions only for syntax that is not possible in Python. For example, C++ functions that take pointers and modify their arguments in-place instead return a Python tuple of `(is_changed, new_value)`.

See [here for an example UI]([[url.prefix]]/basics/interactive_UIs_and_animation/#sample-custom-ui).

## Functions

```python
IM_COL32() -> int
GetIO() -> ImGuiIO
GetStyle() -> ImGuiStyle
NewFrame() -> None
EndFrame() -> None
Render() -> None
GetDrawData() -> ImDrawData
CreateContext(shared_font_atlas: ImFontAtlas | None = None) -> CapsuleType
DestroyContext(ctx: CapsuleType | None = None) -> None
GetCurrentContext() -> CapsuleType
SetCurrentContext(ctx: CapsuleType) -> None
ShowDemoWindow(open: bool = True) -> bool
ShowMetricsWindow(open: bool = True) -> bool
ShowDebugLogWindow(open: bool = True) -> bool
ShowIDStackToolWindow(open: bool = True) -> bool
ShowAboutWindow(open: bool = True) -> bool
ShowStyleEditor(open: bool = True) -> bool
ShowStyleSelector(label: str) -> bool
ShowFontSelector(label: str) -> None
ShowUserGuide() -> None
GetVersion() -> str
StyleColorsDark(dst: ImGuiStyle | None = None) -> None
StyleColorsLight(dst: ImGuiStyle | None = None) -> None
StyleColorsClassic(dst: ImGuiStyle | None = None) -> None
Begin(
    name: str,
    open: bool,
    flags: int = 0,
    ) -> tuple[bool, bool]
Begin(
    name: str,
    flags: int = 0,
    ) -> bool
End() -> None
BeginChild(
    str_id: str,
    size: tuple[float, float] = (0.0, 0.0),
    child_flags: int = 0,
    window_flags: int = 0,
    ) -> bool
BeginChild(
    id: int,
    size: tuple[float, float] = (0.0, 0.0),
    child_flags: int = 0,
    window_flags: int = 0,
    ) -> bool
EndChild() -> None
IsWindowAppearing() -> bool
IsWindowCollapsed() -> bool
IsWindowFocused(flags: int = 0) -> bool
IsWindowHovered(flags: int = 0) -> bool
GetWindowDrawList() -> ImDrawList
GetWindowPos() -> tuple[float, float]
GetWindowSize() -> tuple[float, float]
GetWindowWidth() -> float
GetWindowHeight() -> float
SetNextWindowPos(
    pos: tuple[float, float],
    cond: int = 0,
    pivot: tuple[float, float] = (0.0, 0.0),
    ) -> None
SetNextWindowSize(
    size: tuple[float, float],
    cond: int = 0,
    ) -> None
SetNextWindowSizeConstraints(
    size_min: tuple[float, float],
    size_max: tuple[float, float],
    ) -> None
SetNextWindowContentSize(size: tuple[float, float]) -> None
SetNextWindowCollapsed(
    collapsed: bool,
    cond: int = 0,
    ) -> None
SetNextWindowFocus() -> None
SetNextWindowScroll(scroll: tuple[float, float]) -> None
SetNextWindowBgAlpha(alpha: float) -> None
SetWindowPos(
    pos: tuple[float, float],
    cond: int = 0,
    ) -> None
SetWindowPos(
    name: str,
    pos: tuple[float, float],
    cond: int = 0,
    ) -> None
SetWindowSize(
    size: tuple[float, float],
    cond: int = 0,
    ) -> None
SetWindowSize(
    name: str,
    size: tuple[float, float],
    cond: int = 0,
    ) -> None
SetWindowCollapsed(
    collapsed: bool,
    cond: int = 0,
    ) -> None
SetWindowCollapsed(
    name: str,
    collapsed: bool,
    cond: int = 0,
    ) -> None
SetWindowFocus() -> None
SetWindowFocus(name: str) -> None
GetScrollX() -> float
GetScrollY() -> float
SetScrollX(scroll_x: float) -> None
SetScrollY(scroll_y: float) -> None
GetScrollMaxX() -> float
GetScrollMaxY() -> float
SetScrollHereX(center_x_ratio: float = 0.5) -> None
SetScrollHereY(center_y_ratio: float = 0.5) -> None
SetScrollFromPosX(
    local_x: float,
    center_x_ratio: float = 0.5,
    ) -> None
SetScrollFromPosY(
    local_y: float,
    center_y_ratio: float = 0.5,
    ) -> None
PushFont(
    font: ImFont | None = None,
    font_size_base_unscaled: float = 0.0,
    ) -> None
PopFont() -> None
GetFont() -> ImFont
GetFontSize() -> float
GetFontBaked() -> ImFontBaked
PushStyleColor(
    idx: int,
    col: int,
    ) -> None
PushStyleColor(
    idx: int,
    col: tuple[float, float, float, float],
    ) -> None
PopStyleColor(count: int = 1) -> None
PushStyleVar(
    idx: int,
    val: float,
    ) -> None
PushStyleVar(
    idx: int,
    val: tuple[float, float],
    ) -> None
PushStyleVarX(
    idx: int,
    val_x: float,
    ) -> None
PushStyleVarY(
    idx: int,
    val_y: float,
    ) -> None
PopStyleVar(count: int = 1) -> None
PushItemFlag(
    option: int,
    enabled: bool,
    ) -> None
PopItemFlag() -> None
PushItemWidth(item_width: float) -> None
PopItemWidth() -> None
SetNextItemWidth(item_width: float) -> None
CalcItemWidth() -> float
PushTextWrapPos(wrap_local_pos_x: float = 0.0) -> None
PopTextWrapPos() -> None
GetFontTexUvWhitePixel() -> tuple[float, float]
GetColorU32(
    idx: int,
    alpha_mul: float = 1.0,
    ) -> int
GetColorU32(col: tuple[float, float, float, float]) -> int
GetColorU32(
    col: int,
    alpha_mul: float = 1.0,
    ) -> int
GetStyleColorVec4(idx: int) -> tuple[float, float, float, float]
GetCursorScreenPos() -> tuple[float, float]
SetCursorScreenPos(pos: tuple[float, float]) -> None
GetContentRegionAvail() -> tuple[float, float]
GetCursorPos() -> tuple[float, float]
GetCursorPosX() -> float
GetCursorPosY() -> float
SetCursorPos(local_pos: tuple[float, float]) -> None
SetCursorPosX(local_x: float) -> None
SetCursorPosY(local_y: float) -> None
GetCursorStartPos() -> tuple[float, float]
Separator() -> None
SameLine(
    offset_from_start_x: float = 0.0,
    spacing: float = -1.0,
    ) -> None
NewLine() -> None
Spacing() -> None
Dummy(size: tuple[float, float]) -> None
Indent(indent_w: float = 0.0) -> None
Unindent(indent_w: float = 0.0) -> None
BeginGroup() -> None
EndGroup() -> None
AlignTextToFramePadding() -> None
GetTextLineHeight() -> float
GetTextLineHeightWithSpacing() -> float
GetFrameHeight() -> float
GetFrameHeightWithSpacing() -> float
PushID(str_id: str) -> None
PushID(int_id: int) -> None
PopID() -> None
GetID(str_id: str) -> int
GetID(int_id: int) -> int
TextUnformatted(text: str) -> None
Text(text: str) -> None
TextColored(
    col: tuple[float, float, float, float],
    text: str,
    ) -> None
TextDisabled(text: str) -> None
TextWrapped(text: str) -> None
LabelText(
    label: str,
    text: str,
    ) -> None
BulletText(text: str) -> None
SeparatorText(label: str) -> None
Button(
    label: str,
    size: tuple[float, float] = (0.0, 0.0),
    ) -> bool
SmallButton(label: str) -> bool
InvisibleButton(
    str_id: str,
    size: tuple[float, float],
    flags: int = 0,
    ) -> bool
ArrowButton(
    str_id: str,
    dir: ImGuiDir,
    ) -> bool
Checkbox(
    label: str,
    v: bool,
    ) -> tuple[bool, bool]
CheckboxFlags(
    label: str,
    flags: int,
    flags_value: int,
    ) -> tuple[bool, int]
CheckboxFlags(
    label: str,
    flags: int,
    flags_value: int,
    ) -> tuple[bool, int]
RadioButton(
    label: str,
    active: bool,
    ) -> bool
RadioButton(
    label: str,
    v: int,
    v_button: int,
    ) -> tuple[bool, int]
ProgressBar(
    fraction: float,
    size_arg: tuple[float, float] = (-1.1754943508222875e-38, 0.0),
    overlay: str | None = None,
    ) -> None
Bullet() -> None
TextLink(label: str) -> bool
TextLinkOpenURL(
    label: str,
    url: str | None = None,
    ) -> bool
Image(
    user_texture_ref: ImTextureRef,
    image_size: tuple[float, float],
    uv0: tuple[float, float] = (0.0, 0.0),
    uv1: tuple[float, float] = (1.0, 1.0),
    ) -> None
ImageWithBg(
    user_texture_ref: ImTextureRef,
    image_size: tuple[float, float],
    uv0: tuple[float, float] = (0.0, 0.0),
    uv1: tuple[float, float] = (1.0, 1.0),
    bg_col: tuple[float, float, float, float] = (0.0, 0.0, 0.0, 0.0),
    tint_col: tuple[float, float, float, float] = (1.0, 1.0, 1.0, 1.0),
    ) -> None
ImageButton(
    str_id: str,
    user_texture_ref: ImTextureRef,
    image_size: tuple[float, float],
    uv0: tuple[float, float] = (0.0, 0.0),
    uv1: tuple[float, float] = (1.0, 1.0),
    bg_col: tuple[float, float, float, float] = (0.0, 0.0, 0.0, 0.0),
    tint_col: tuple[float, float, float, float] = (1.0, 1.0, 1.0, 1.0),
    ) -> bool
BeginCombo(
    label: str,
    preview_value: str,
    flags: int = 0,
    ) -> bool
EndCombo() -> None
Combo(
    label: str,
    current_item: int,
    items: Sequence[str],
    popup_max_height_in_items: int = -1,
    ) -> tuple[bool, int]
Combo(
    label: str,
    current_item: int,
    items_separated_by_zeros: str,
    popup_max_height_in_items: int = -1,
    ) -> tuple[bool, int]
DragFloat(
    label: str,
    v: float,
    v_speed: float = 1.0,
    v_min: float = 0.0,
    v_max: float = 0.0,
    format: str = '%.3f',
    flags: int = 0,
    ) -> tuple[bool, float]
DragFloat2(
    label: str,
    v: Sequence[float],
    v_speed: float = 1.0,
    v_min: float = 0.0,
    v_max: float = 0.0,
    format: str = '%.3f',
    flags: int = 0,
    ) -> tuple[bool, tuple[float, float]]
DragFloat3(
    label: str,
    v: Sequence[float],
    v_speed: float = 1.0,
    v_min: float = 0.0,
    v_max: float = 0.0,
    format: str = '%.3f',
    flags: int = 0,
    ) -> tuple[bool, tuple[float, float, float]]
DragFloat4(
    label: str,
    v: Sequence[float],
    v_speed: float = 1.0,
    v_min: float = 0.0,
    v_max: float = 0.0,
    format: str = '%.3f',
    flags: int = 0,
    ) -> tuple[bool, tuple[float, float, float, float]]
DragFloatRange2(
    label: str,
    v_current_min: float,
    v_current_max: float,
    v_speed: float = 1.0,
    v_min: float = 0.0,
    v_max: float = 0.0,
    format: str = '%.3f',
    format_max: str | None = None,
    flags: int = 0,
    ) -> tuple[bool, float, float]
DragInt(
    label: str,
    v: int,
    v_speed: float = 1.0,
    v_min: int = 0,
    v_max: int = 0,
    format: str = '%d',
    flags: int = 0,
    ) -> tuple[bool, int]
DragInt2(
    label: str,
    v: Sequence[int],
    v_speed: float = 1.0,
    v_min: int = 0,
    v_max: int = 0,
    format: str = '%d',
    flags: int = 0,
    ) -> tuple[bool, tuple[int, int]]
DragInt3(
    label: str,
    v: Sequence[int],
    v_speed: float = 1.0,
    v_min: int = 0,
    v_max: int = 0,
    format: str = '%d',
    flags: int = 0,
    ) -> tuple[bool, tuple[int, int, int]]
DragInt4(
    label: str,
    v: Sequence[int],
    v_speed: float = 1.0,
    v_min: int = 0,
    v_max: int = 0,
    format: str = '%d',
    flags: int = 0,
    ) -> tuple[bool, tuple[int, int, int, int]]
DragIntRange2(
    label: str,
    v_current_min: int,
    v_current_max: int,
    v_speed: float = 1.0,
    v_min: int = 0,
    v_max: int = 0,
    format: str = '%d',
    format_max: str | None = None,
    flags: int = 0,
    ) -> tuple[bool, int, int]
SliderFloat(
    label: str,
    v: float,
    v_min: float,
    v_max: float,
    format: str = '%.3f',
    flags: int = 0,
    ) -> tuple[bool, float]
SliderFloat2(
    label: str,
    v: Sequence[float],
    v_min: float,
    v_max: float,
    format: str = '%.3f',
    flags: int = 0,
    ) -> tuple[bool, tuple[float, float]]
SliderFloat3(
    label: str,
    v: Sequence[float],
    v_min: float,
    v_max: float,
    format: str = '%.3f',
    flags: int = 0,
    ) -> tuple[bool, tuple[float, float, float]]
SliderFloat4(
    label: str,
    v: Sequence[float],
    v_min: float,
    v_max: float,
    format: str = '%.3f',
    flags: int = 0,
    ) -> tuple[bool, tuple[float, float, float, float]]
SliderAngle(
    label: str,
    v_rad: float,
    v_degrees_min: float = -360.0,
    v_degrees_max: float = 360.0,
    format: str = '%.0f deg',
    flags: int = 0,
    ) -> tuple[bool, float]
SliderInt(
    label: str,
    v: int,
    v_min: int,
    v_max: int,
    format: str = '%d',
    flags: int = 0,
    ) -> tuple[bool, int]
SliderInt2(
    label: str,
    v: Sequence[int],
    v_min: int,
    v_max: int,
    format: str = '%d',
    flags: int = 0,
    ) -> tuple[bool, tuple[int, int]]
SliderInt3(
    label: str,
    v: Sequence[int],
    v_min: int,
    v_max: int,
    format: str = '%d',
    flags: int = 0,
    ) -> tuple[bool, tuple[int, int, int]]
SliderInt4(
    label: str,
    v: Sequence[int],
    v_min: int,
    v_max: int,
    format: str = '%d',
    flags: int = 0,
    ) -> tuple[bool, tuple[int, int, int, int]]
VSliderFloat(
    label: str,
    size: tuple[float, float],
    v: float,
    v_min: float,
    v_max: float,
    format: str = '%.3f',
    flags: int = 0,
    ) -> tuple[bool, float]
VSliderInt(
    label: str,
    size: tuple[float, float],
    v: int,
    v_min: int,
    v_max: int,
    format: str = '%d',
    flags: int = 0,
    ) -> tuple[bool, int]
InputText(
    label: str,
    buf: str,
    flags: int = 0,
    max_str_len: int = 1024,
    ) -> tuple[bool, str]
InputTextMultiline(
    label: str,
    buf: str,
    size: tuple[float, float] = (0.0, 0.0),
    flags: int = 0,
    max_str_len: int = 4096,
    ) -> tuple[bool, str]
InputTextWithHint(
    label: str,
    hint: str,
    buf: str,
    flags: int = 0,
    max_str_len: int = 1024,
    ) -> tuple[bool, str]
InputFloat(
    label: str,
    v: float,
    step: float = 0.0,
    step_fast: float = 0.0,
    format: str = '%.3f',
    flags: int = 0,
    ) -> tuple[bool, float]
InputFloat2(
    label: str,
    v: Sequence[float],
    format: str = '%.3f',
    flags: int = 0,
    ) -> tuple[bool, tuple[float, float]]
InputFloat3(
    label: str,
    v: Sequence[float],
    format: str = '%.3f',
    flags: int = 0,
    ) -> tuple[bool, tuple[float, float, float]]
InputFloat4(
    label: str,
    v: Sequence[float],
    format: str = '%.3f',
    flags: int = 0,
    ) -> tuple[bool, tuple[float, float, float, float]]
InputInt(
    label: str,
    v: int,
    step: int = 1,
    step_fast: int = 100,
    flags: int = 0,
    ) -> tuple[bool, int]
InputInt2(
    label: str,
    v: Sequence[int],
    flags: int = 0,
    ) -> tuple[bool, tuple[int, int]]
InputInt3(
    label: str,
    v: Sequence[int],
    flags: int = 0,
    ) -> tuple[bool, tuple[int, int, int]]
InputInt4(
    label: str,
    v: Sequence[int],
    flags: int = 0,
    ) -> tuple[bool, tuple[int, int, int, int]]
InputDouble(
    label: str,
    v: float,
    step: float = 0.0,
    step_fast: float = 0.0,
    format: str = '%.6f',
    flags: int = 0,
    ) -> tuple[bool, float]
ColorEdit3(
    label: str,
    col: Sequence[float],
    flags: int = 0,
    ) -> tuple[bool, tuple[float, float, float]]
ColorEdit4(
    label: str,
    col: Sequence[float],
    flags: int = 0,
    ) -> tuple[bool, tuple[float, float, float, float]]
ColorPicker3(
    label: str,
    col: Sequence[float],
    flags: int = 0,
    ) -> tuple[bool, tuple[float, float, float]]
ColorPicker4(
    label: str,
    col: Sequence[float],
    flags: int = 0,
    ) -> tuple[bool, tuple[float, float, float, float]]
ColorButton(
    desc_id: str,
    col: tuple[float, float, float, float],
    flags: int = 0,
    size: tuple[float, float] = (0.0, 0.0),
    ) -> bool
SetColorEditOptions(flags: int) -> None
TreeNode(label: str) -> bool
TreeNode(
    str_id: str,
    text: str,
    ) -> bool
TreeNodeEx(
    label: str,
    flags: int = 0,
    ) -> bool
TreeNodeEx(
    str_id: str,
    flags: int,
    text: str,
    ) -> bool
TreePush(str_id: str) -> None
TreePop() -> None
GetTreeNodeToLabelSpacing() -> float
CollapsingHeader(
    label: str,
    flags: int = 0,
    ) -> bool
CollapsingHeader(
    label: str,
    p_visible: bool,
    flags: int = 0,
    ) -> tuple[bool, bool]
SetNextItemOpen(
    is_open: bool,
    cond: int = 0,
    ) -> None
SetNextItemStorageID(storage_id: int) -> None
TreeNodeGetOpen(
    storage_id: int,
    flags: int = 0,
    ) -> bool
Selectable(
    label: str,
    selected: bool = False,
    flags: int = 0,
    size: tuple[float, float] = (0.0, 0.0),
    ) -> bool
Selectable(
    label: str,
    p_selected: bool,
    flags: int = 0,
    size: tuple[float, float] = (0.0, 0.0),
    ) -> tuple[bool, bool]
BeginMultiSelect(
    flags: int,
    selection_size: int = -1,
    items_count: int = -1,
    ) -> 'ImGuiMultiSelectIO'
EndMultiSelect() -> 'ImGuiMultiSelectIO'
SetNextItemSelectionUserData(selection_user_data: int) -> None
IsItemToggledSelection() -> bool
BeginListBox(
    label: str,
    size: tuple[float, float] = (0.0, 0.0),
    ) -> bool
EndListBox() -> None
ListBox(
    label: str,
    current_item: int,
    items: Sequence[str],
    height_in_items: int = -1,
    ) -> tuple[bool, int]
PlotLines(
    label: str,
    values: NDArray[numpy.float32],
    values_offset: int = 0,
    overlay_text: str | None = None,
    scale_min: float = 3.4028234663852886e+38,
    scale_max: float = 3.4028234663852886e+38,
    graph_size: tuple[float, float] = (0.0, 0.0),
    ) -> None
PlotHistogram(
    label: str,
    values: NDArray[numpy.float32],
    values_offset: int = 0,
    overlay_text: str | None = None,
    scale_min: float = 3.4028234663852886e+38,
    scale_max: float = 3.4028234663852886e+38,
    graph_size: tuple[float, float] = (0.0, 0.0),
    ) -> None
Value(
    prefix: str,
    b: bool,
    ) -> None
Value(
    prefix: str,
    v: int,
    ) -> None
Value(
    prefix: str,
    v: int,
    ) -> None
Value(
    prefix: str,
    v: float,
    float_format: str | None = None,
    ) -> None
BeginMenuBar() -> bool
EndMenuBar() -> None
BeginMainMenuBar() -> bool
EndMainMenuBar() -> None
BeginMenu(
    label: str,
    enabled: bool = True,
    ) -> bool
EndMenu() -> None
MenuItem(
    label: str,
    shortcut: str | None = None,
    selected: bool = False,
    enabled: bool = True,
    ) -> bool
MenuItem(
    label: str,
    shortcut: str,
    p_selected: bool,
    enabled: bool = True,
    ) -> tuple[bool, bool]
BeginTooltip() -> bool
EndTooltip() -> None
SetTooltip(text: str) -> None
BeginItemTooltip() -> bool
SetItemTooltip(text: str) -> None
BeginPopup(
    str_id: str,
    flags: int = 0,
    ) -> bool
BeginPopupModal(
    name: str,
    p_open: bool,
    flags: int = 0,
    ) -> tuple[bool, bool]
BeginPopupModal(
    name: str,
    flags: int = 0,
    ) -> bool
EndPopup() -> None
OpenPopup(
    str_id: str,
    popup_flags: int = 0,
    ) -> bool
OpenPopup(
    id: int,
    popup_flags: int = 0,
    ) -> bool
OpenPopupOnItemClick(
    str_id: str | None = None,
    popup_flags: int = 0,
    ) -> bool
CloseCurrentPopup() -> None
BeginPopupContextItem(
    str_id: str | None = None,
    popup_flags: int = 0,
    ) -> bool
BeginPopupContextWindow(
    str_id: str | None = None,
    popup_flags: int = 0,
    ) -> bool
BeginPopupContextVoid(
    str_id: str | None = None,
    popup_flags: int = 0,
    ) -> bool
IsPopupOpen(
    str_id: str,
    flags: int = 0,
    ) -> bool
BeginTable(
    str_id: str,
    columns: int,
    flags: int = 0,
    outer_size: tuple[float, float] = (0.0, 0.0),
    inner_width: float = 0.0,
    ) -> bool
EndTable() -> None
TableNextRow(
    row_flags: int = 0,
    min_row_height: float = 0.0,
    ) -> None
TableNextColumn() -> bool
TableSetColumnIndex(column_n: int) -> bool
TableSetupColumn(
    label: str,
    flags: int = 0,
    init_width_or_weight: float = 0.0,
    user_id: int = 0,
    ) -> None
TableSetupScrollFreeze(
    cols: int,
    rows: int,
    ) -> None
TableHeader(label: str) -> None
TableHeadersRow() -> None
TableAngledHeadersRow() -> None
TableGetSortSpecs() -> ImGuiTableSortSpecs
TableGetColumnCount() -> int
TableGetColumnIndex() -> int
TableGetRowIndex() -> int
TableGetColumnName(column_n: int = -1) -> str
TableGetColumnFlags(column_n: int = -1) -> int
TableSetColumnEnabled(
    column_n: int,
    v: bool,
    ) -> None
TableGetHoveredColumn() -> int
TableSetBgColor(
    target: int,
    color: int,
    column_n: int = -1,
    ) -> None
Columns(
    count: int = 1,
    id: str | None = None,
    borders: bool = True,
    ) -> None
NextColumn() -> None
GetColumnIndex() -> int
GetColumnWidth(column_index: int = -1) -> float
SetColumnWidth(
    column_index: int,
    width: float,
    ) -> None
GetColumnOffset(column_index: int = -1) -> float
SetColumnOffset(
    column_index: int,
    offset_x: float,
    ) -> None
GetColumnsCount() -> int
BeginTabBar(
    str_id: str,
    flags: int = 0,
    ) -> bool
EndTabBar() -> None
BeginTabItem(
    label: str,
    p_open: bool,
    flags: int = 0,
    ) -> tuple[bool, bool]
EndTabItem() -> None
TabItemButton(
    label: str,
    flags: int = 0,
    ) -> bool
SetTabItemClosed(tab_or_docked_window_label: str) -> None
LogToTTY(auto_open_depth: int = -1) -> None
LogToFile(
    auto_open_depth: int = -1,
    filename: str | None = None,
    ) -> None
LogToClipboard(auto_open_depth: int = -1) -> None
LogFinish() -> None
LogButtons() -> None
LogText(text: str) -> None
BeginDragDropSource(flags: int = 0) -> bool
SetDragDropPayload(
    type: str,
    data: str,
    cond: int = 0,
    ) -> bool
EndDragDropSource() -> None
BeginDragDropTarget() -> bool
AcceptDragDropPayload(
    type: str,
    flags: int = 0,
    ) -> ImGuiPayload
EndDragDropTarget() -> None
GetDragDropPayload() -> ImGuiPayload
BeginDisabled(disabled: bool = True) -> None
EndDisabled() -> None
PushClipRect(
    clip_rect_min: tuple[float, float],
    clip_rect_max: tuple[float, float],
    intersect_with_current_clip_rect: bool,
    ) -> None
PopClipRect() -> None
SetItemDefaultFocus() -> None
SetKeyboardFocusHere(offset: int = 0) -> None
SetNavCursorVisible(visible: bool) -> None
SetNextItemAllowOverlap() -> None
IsItemHovered(flags: int = 0) -> bool
IsItemActive() -> bool
IsItemFocused() -> bool
IsItemDisabled() -> bool
IsItemClicked(mouse_button: int = 0) -> bool
IsItemVisible() -> bool
IsItemEdited() -> bool
IsItemActivated() -> bool
IsItemDeactivated() -> bool
IsItemDeactivatedAfterEdit() -> bool
IsItemToggledOpen() -> bool
IsAnyItemHovered() -> bool
IsAnyItemActive() -> bool
IsAnyItemFocused() -> bool
GetItemID() -> int
GetItemRectMin() -> tuple[float, float]
GetItemRectMax() -> tuple[float, float]
GetItemRectSize() -> tuple[float, float]
GetItemFlags() -> int
GetItemClickedCountWithSingleClickDelay(
    mouse_button: int = 0,
    delay: float = -1.0,
    ) -> int
GetMainViewport() -> ImGuiViewport
GetBackgroundDrawList() -> ImDrawList
GetForegroundDrawList() -> ImDrawList
IsRectVisible(size: tuple[float, float]) -> bool
IsRectVisible(
    rect_min: tuple[float, float],
    rect_max: tuple[float, float],
    ) -> bool
GetTime() -> float
GetFrameCount() -> int
GetStyleColorName(idx: int) -> str
SetStateStorage(storage: 'ImGuiStorage') -> None
GetStateStorage() -> 'ImGuiStorage'
CalcTextSize(
    text: str,
    hide_text_after_double_hash: bool = False,
    wrap_width: float = -1.0,
    ) -> tuple[float, float]
ColorConvertU32ToFloat4(in_val: int) -> tuple[float, float, float, float]
ColorConvertFloat4ToU32(in_val: tuple[float, float, float, float]) -> int
ColorConvertRGBtoHSV(
    r: float,
    g: float,
    b: float,
    ) -> tuple[float, float, float]
ColorConvertHSVtoRGB(
    h: float,
    s: float,
    v: float,
    ) -> tuple[float, float, float]
IsKeyDown(key: ImGuiKey) -> bool
IsKeyPressed(
    key: ImGuiKey,
    repeat: bool = True,
    ) -> bool
IsKeyReleased(key: ImGuiKey) -> bool
IsKeyChordPressed(key_chord: int) -> bool
GetKeyPressedAmount(
    key: ImGuiKey,
    repeat_delay: float,
    rate: float,
    ) -> int
GetKeyName(key: ImGuiKey) -> str
SetNextFrameWantCaptureKeyboard(want_capture_keyboard: bool) -> None
Shortcut(
    key_chord: int,
    flags: int = 0,
    ) -> bool
SetNextItemShortcut(
    key_chord: int,
    flags: int = 0,
    ) -> None
SetItemKeyOwner(key: ImGuiKey) -> bool
IsMouseDown(button: int) -> bool
IsMouseClicked(
    button: int,
    repeat: bool = False,
    ) -> bool
IsMouseReleased(button: int) -> bool
IsMouseDoubleClicked(button: int) -> bool
IsMouseReleasedWithDelay(
    button: int,
    delay: float = -1.0,
    ) -> bool
GetMouseClickedCount(button: int) -> int
IsMouseHoveringRect(
    r_min: 'ImVec2',
    r_max: 'ImVec2',
    clip: bool = True,
    ) -> bool
IsMousePosValid(mouse_pos: 'ImVec2' | None = None) -> bool
IsAnyMouseDown() -> bool
GetMousePos() -> tuple[float, float]
GetMousePosOnOpeningCurrentPopup() -> tuple[float, float]
IsMouseDragging(
    button: int,
    lock_threshold: float = -1.0,
    ) -> bool
GetMouseDragDelta(
    button: int = 0,
    lock_threshold: float = -1.0,
    ) -> tuple[float, float]
ResetMouseDragDelta(button: int = 0) -> None
GetMouseCursor() -> int
SetMouseCursor(cursor_type: int) -> None
SetNextFrameWantCaptureMouse(want_capture_mouse: bool) -> None
GetClipboardText() -> str
SetClipboardText(text: str) -> None
LoadIniSettingsFromDisk(ini_filename: str) -> None
LoadIniSettingsFromMemory(
    ini_data: str,
    ini_size: int = 0,
    ) -> None
SaveIniSettingsToDisk(ini_filename: str) -> None
SaveIniSettingsToMemory() -> str
DebugTextEncoding(text: str) -> None
DebugFlashStyleColor(idx: int) -> None
DebugStartItemPicker() -> None
DebugCheckVersionAndDataLayout(
    version_str: str,
    sz_io: int,
    sz_style: int,
    sz_vec2: int,
    sz_vec4: int,
    sz_drawvert: int,
    sz_drawidx: int,
    ) -> bool
MemAlloc(size: int) -> CapsuleType
MemFree(ptr: CapsuleType) -> None
```

## Classes

### ImTextureRef

**Methods:**

```python
__init__() -> None
__init__(tex_id: int) -> None
__init__(tex_ptr: CapsuleType) -> None
GetTexID() -> int
```

### ImGuiTableSortSpecs

**Properties:**

```python
SpecsCount: int
SpecsDirty: bool
```

**Methods:**

```python
Specs() -> list[ImGuiTableColumnSortSpecs]
```

### ImGuiTableColumnSortSpecs

**Properties:**

```python
ColumnUserID: int
ColumnIndex: int
SortOrder: int
SortDirection: ImGuiSortDirection
```

### ImGuiPayload

**Properties:**

```python
DataSize: int
```

**Methods:**

```python
IsDataType(type: str) -> bool
IsPreview() -> bool
IsDelivery() -> bool
```

### ImDrawData

**Properties:**

```python
Valid: bool
FrameCount: int
CmdListsCount: int
TotalIdxCount: int
TotalVtxCount: int
DisplayPos: tuple[float, float]
DisplaySize: tuple[float, float]
FramebufferScale: tuple[float, float]
```

**Methods:**

```python
ScaleClipRects(fb_scale: tuple[float, float]) -> None
```

### ImGuiViewport

**Properties:**

```python
ID: int
Flags: int
Pos: tuple[float, float]
Size: tuple[float, float]
WorkPos: tuple[float, float]
WorkSize: tuple[float, float]
```

**Methods:**

```python
GetCenter() -> tuple[float, float]
GetWorkCenter() -> tuple[float, float]
```

### ImGuiIO

**Properties:**

```python
ConfigFlags: int
BackendFlags: int
DisplaySize: tuple[float, float]
DeltaTime: float
IniSavingRate: float
IniFilename: str
LogFilename: str
Fonts: ImFontAtlas
FontDefault: ImFont
FontAllowUserScaling: bool
DisplayFramebufferScale: tuple[float, float]
ConfigNavSwapGamepadButtons: bool
ConfigNavMoveSetMousePos: bool
ConfigNavCaptureKeyboard: bool
ConfigNavEscapeClearFocusItem: bool
ConfigNavEscapeClearFocusWindow: bool
ConfigNavCursorVisibleAuto: bool
ConfigNavCursorVisibleAlways: bool
MouseDrawCursor: bool
ConfigMacOSXBehaviors: bool
ConfigInputTrickleEventQueue: bool
ConfigInputTextCursorBlink: bool
ConfigInputTextEnterKeepActive: bool
ConfigColorEditFlags: int
ConfigDragClickToInputText: bool
ConfigWindowsResizeFromEdges: bool
ConfigWindowsMoveFromTitleBarOnly: bool
ConfigWindowsCopyContentsWithCtrlC: bool
ConfigScrollbarScrollByPage: bool
ConfigIniSettingsSaveLastUsedDate: bool
ConfigIniSettingsAutoDiscardMonths: int
ConfigMemoryCompactTimer: float
MouseDoubleClickTime: float
MouseDoubleClickMaxDist: float
MouseSingleClickDelay: float
MouseDragThreshold: float
KeyRepeatDelay: float
KeyRepeatRate: float
ConfigErrorRecovery: bool
ConfigErrorRecoveryEnableAssert: bool
ConfigErrorRecoveryEnableDebugLog: bool
ConfigErrorRecoveryEnableTooltip: bool
ConfigDebugIsDebuggerPresent: bool
ConfigDebugHighlightIdConflicts: bool
ConfigDebugHighlightIdConflictsShowItemPicker: bool
ConfigDebugBeginReturnValueOnce: bool
ConfigDebugBeginReturnValueLoop: bool
ConfigDebugIgnoreFocusLoss: bool
ConfigDebugIniSettings: bool
ConfigDebugDrawListDefaultsToStrokeLegacy: bool
BackendPlatformName: str
BackendRendererName: str
WantCaptureMouse: bool
WantCaptureKeyboard: bool
WantTextInput: bool
WantSetMousePos: bool
WantSaveIniSettings: bool
NavActive: bool
NavVisible: bool
Framerate: float
MetricsRenderVertices: int
MetricsRenderIndices: int
MetricsRenderWindows: int
MetricsActiveWindows: int
MouseDelta: tuple[float, float]
MousePos: tuple[float, float]
MouseDown: list[bool]
MouseWheel: float
MouseWheelH: float
MouseSource: ImGuiMouseSource
KeyCtrl: bool
KeyShift: bool
KeyAlt: bool
KeySuper: bool
KeyMods: int
WantCaptureMouseUnlessPopupClose: bool
MousePosPrev: tuple[float, float]
MouseClickedPos: list[tuple[float, float]]
MouseClickedTime: list[float]
MouseClicked: list[bool]
MouseDoubleClicked: list[bool]
MouseClickedCount: list[int]
MouseClickedLastCount: list[int]
MouseReleased: list[bool]
MouseDownOwned: list[bool]
MouseDownOwnedUnlessPopupClose: list[bool]
MouseDownDuration: list[float]
MouseDownDurationPrev: list[float]
MouseDragMaxDistanceSqr: list[float]
PenPressure: float
AppFocusLost: bool
InputQueueSurrogate: int
InputQueueCharacters: 'ImVector<unsigned short>'
```

**Methods:**

```python
AddKeyEvent(
    key: ImGuiKey,
    down: bool,
    ) -> None
AddKeyAnalogEvent(
    key: ImGuiKey,
    down: bool,
    v: float,
    ) -> None
AddMousePosEvent(
    x: float,
    y: float,
    ) -> None
AddMouseButtonEvent(
    button: int,
    down: bool,
    ) -> None
AddMouseWheelEvent(
    wheel_x: float,
    wheel_y: float,
    ) -> None
AddMouseSourceEvent(source: ImGuiMouseSource) -> None
AddFocusEvent(focused: bool) -> None
AddInputCharacter(c: int) -> None
AddInputCharacterUTF16(c: int) -> None
AddInputCharactersUTF8(str: str) -> None
SetKeyEventNativeData(
    key: ImGuiKey,
    native_keycode: int,
    native_scancode: int,
    native_legacy_index: int = -1,
    ) -> None
SetAppAcceptingEvents(accepting_events: bool) -> None
ClearEventsQueue() -> None
ClearInputKeys() -> None
ClearInputMouse() -> None
```

### ImGuiStyleColorsWrapper

**Methods:**

```python
__getitem__() -> tuple[float, float, float, float]
__setitem__() -> None
__len__() -> int
```

### ImGuiStyle

**Properties:**

```python
FontSizeBase: float
FontScaleMain: float
FontScaleDpi: float
Alpha: float
DisabledAlpha: float
WindowPadding: tuple[float, float]
WindowRounding: float
WindowBorderSize: float
WindowBorderHoverPadding: float
WindowMinSize: tuple[float, float]
WindowTitleAlign: tuple[float, float]
WindowMenuButtonPosition: ImGuiDir
ChildRounding: float
ChildBorderSize: float
PopupRounding: float
PopupBorderSize: float
FramePadding: tuple[float, float]
FrameRounding: float
FrameBorderSize: float
ItemSpacing: tuple[float, float]
ItemInnerSpacing: tuple[float, float]
CellPadding: tuple[float, float]
TouchExtraPadding: tuple[float, float]
IndentSpacing: float
ColumnsMinSpacing: float
ScrollbarSize: float
ScrollbarRounding: float
ScrollbarPadding: float
GrabMinSize: float
GrabRounding: float
LogSliderDeadzone: float
ImageRounding: float
ImageBorderSize: float
TabRounding: float
TabBorderSize: float
TabMinWidthBase: float
TabMinWidthShrink: float
TabCloseButtonMinWidthSelected: float
TabCloseButtonMinWidthUnselected: float
TabBarBorderSize: float
TabBarOverlineSize: float
TableAngledHeadersAngle: float
TableAngledHeadersTextAlign: tuple[float, float]
TreeLinesFlags: int
TreeLinesSize: float
TreeLinesRounding: float
MenuItemRounding: float
SelectableRounding: float
DragDropTargetRounding: float
DragDropTargetBorderSize: float
DragDropTargetPadding: float
ColorMarkerSize: float
ColorButtonPosition: ImGuiDir
ButtonTextAlign: tuple[float, float]
SelectableTextAlign: tuple[float, float]
InputTextCursorSize: float
SeparatorSize: float
SeparatorTextBorderSize: float
SeparatorTextAlign: tuple[float, float]
SeparatorTextPadding: tuple[float, float]
DisplayWindowPadding: tuple[float, float]
DisplaySafeAreaPadding: tuple[float, float]
MouseCursorScale: float
SymbolArrowSizeFactor: tuple[float, float]
SymbolArrowThicknessFactor: float
AntiAliasedLines: bool
AntiAliasedLineEnds: bool
AntiAliasedLinesUseTex: bool
AntiAliasedFill: bool
CurveTessellationMaxError: float
CurveTessellationTol: float
CircleTessellationMaxError: float
Colors: ImGuiStyleColorsWrapper
HoverStationaryDelay: float
HoverDelayShort: float
HoverDelayNormal: float
HoverFlagsForTooltipMouse: int
HoverFlagsForTooltipNav: int
```

**Methods:**

```python
ScaleAllSizes(scale_factor: float) -> None
```

### ImDrawList

**Methods:**

```python
PushClipRect(
    clip_rect_min: tuple[float, float],
    clip_rect_max: tuple[float, float],
    intersect_with_current_clip_rect: bool = False,
    ) -> None
PushClipRectFullScreen() -> None
PopClipRect() -> None
GetClipRectMin() -> tuple[float, float]
GetClipRectMax() -> tuple[float, float]
PushDrawFlag(
    flags: int,
    enabled: bool,
    ) -> None
PopDrawFlag() -> None
AddLine(
    p1: tuple[float, float],
    p2: tuple[float, float],
    col: int,
    thickness: float = 1.0,
    flags: int = 0,
    ) -> None
AddLineH(
    min_x: float,
    max_x: float,
    y: float,
    col: int,
    thickness: float = 1.0,
    flags: int = 0,
    ) -> None
AddLineV(
    x: float,
    min_y: float,
    max_y: float,
    col: int,
    thickness: float = 1.0,
    flags: int = 0,
    ) -> None
AddRect(
    p_min: tuple[float, float],
    p_max: tuple[float, float],
    col: int,
    rounding: float = 0.0,
    thickness: float = 1.0,
    flags: int = 0,
    ) -> None
AddRectFilled(
    p_min: tuple[float, float],
    p_max: tuple[float, float],
    col: int,
    rounding: float = 0.0,
    flags: int = 0,
    ) -> None
AddRectFilledMultiColor(
    p_min: tuple[float, float],
    p_max: tuple[float, float],
    col_upr_left: int,
    col_upr_right: int,
    col_bot_right: int,
    col_bot_left: int,
    ) -> None
AddQuad(
    p1: tuple[float, float],
    p2: tuple[float, float],
    p3: tuple[float, float],
    p4: tuple[float, float],
    col: int,
    thickness: float = 1.0,
    flags: int = 0,
    ) -> None
AddQuadFilled(
    p1: tuple[float, float],
    p2: tuple[float, float],
    p3: tuple[float, float],
    p4: tuple[float, float],
    col: int,
    ) -> None
AddTriangle(
    p1: tuple[float, float],
    p2: tuple[float, float],
    p3: tuple[float, float],
    col: int,
    thickness: float = 1.0,
    flags: int = 0,
    ) -> None
AddTriangleFilled(
    p1: tuple[float, float],
    p2: tuple[float, float],
    p3: tuple[float, float],
    col: int,
    ) -> None
AddCircle(
    center: tuple[float, float],
    radius: float,
    col: int,
    num_segments: int = 0,
    thickness: float = 1.0,
    flags: int = 0,
    ) -> None
AddCircleFilled(
    center: tuple[float, float],
    radius: float,
    col: int,
    num_segments: int = 0,
    ) -> None
AddNgon(
    center: tuple[float, float],
    radius: float,
    col: int,
    num_segments: int,
    thickness: float = 1.0,
    flags: int = 0,
    ) -> None
AddNgonFilled(
    center: tuple[float, float],
    radius: float,
    col: int,
    num_segments: int,
    ) -> None
AddEllipse(
    center: tuple[float, float],
    radius: tuple[float, float],
    col: int,
    rot: float = 0.0,
    num_segments: int = 0,
    thickness: float = 1.0,
    flags: int = 0,
    ) -> None
AddEllipseFilled(
    center: tuple[float, float],
    radius: tuple[float, float],
    col: int,
    rot: float = 0.0,
    num_segments: int = 0,
    ) -> None
AddText(
    pos: tuple[float, float],
    col: int,
    text: str,
    ) -> None
AddText(
    font: ImFont,
    font_size: float,
    pos: tuple[float, float],
    col: int,
    text_begin: str,
    wrap_width: float = 0.0,
    ) -> None
AddBezierCubic(
    p1: tuple[float, float],
    p2: tuple[float, float],
    p3: tuple[float, float],
    p4: tuple[float, float],
    col: int,
    thickness: float,
    num_segments: int = 0,
    flags: int = 0,
    ) -> None
AddBezierQuadratic(
    p1: tuple[float, float],
    p2: tuple[float, float],
    p3: tuple[float, float],
    col: int,
    thickness: float,
    num_segments: int = 0,
    flags: int = 0,
    ) -> None
AddPolyline(
    points: NDArray[numpy.float32],
    col: int,
    thickness: float,
    flags: int = 0,
    ) -> None
AddConvexPolyFilled(
    points: NDArray[numpy.float32],
    col: int,
    flags: int = 0,
    ) -> None
AddConcavePolyFilled(
    points: NDArray[numpy.float32],
    col: int,
    ) -> None
AddImage(
    user_texture_ref: ImTextureRef,
    p_min: tuple[float, float],
    p_max: tuple[float, float],
    uv_min: tuple[float, float] = (0.0, 0.0),
    uv_max: tuple[float, float] = (1.0, 1.0),
    col: int = 4294967295,
    ) -> None
AddImageQuad(
    user_texture_ref: ImTextureRef,
    p1: tuple[float, float],
    p2: tuple[float, float],
    p3: tuple[float, float],
    p4: tuple[float, float],
    uv1: tuple[float, float] = (0.0, 0.0),
    uv2: tuple[float, float] = (1.0, 0.0),
    uv3: tuple[float, float] = (1.0, 1.0),
    uv4: tuple[float, float] = (0.0, 1.0),
    col: int = 4294967295,
    ) -> None
AddImageRounded(
    user_texture_ref: ImTextureRef,
    p_min: tuple[float, float],
    p_max: tuple[float, float],
    uv_min: tuple[float, float],
    uv_max: tuple[float, float],
    col: int,
    rounding: float,
    flags: int = 0,
    ) -> None
PathClear() -> None
PathLineTo(pos: tuple[float, float]) -> None
PathLineToMergeDuplicate(pos: tuple[float, float]) -> None
PathFillConvex(
    col: int,
    flags: int = 0,
    ) -> None
PathFillConcave(col: int) -> None
PathStroke(
    col: int,
    thickness: float = 1.0,
    flags: int = 0,
    ) -> None
PathArcTo(
    center: tuple[float, float],
    radius: float,
    a_min: float,
    a_max: float,
    num_segments: int = 0,
    ) -> None
PathArcToFast(
    center: tuple[float, float],
    radius: float,
    a_min_of_12: int,
    a_max_of_12: int,
    ) -> None
PathEllipticalArcTo(
    center: tuple[float, float],
    radius: tuple[float, float],
    rot: float,
    a_min: float,
    a_max: float,
    num_segments: int = 0,
    ) -> None
PathBezierCubicCurveTo(
    p2: tuple[float, float],
    p3: tuple[float, float],
    p4: tuple[float, float],
    num_segments: int = 0,
    ) -> None
PathBezierQuadraticCurveTo(
    p2: tuple[float, float],
    p3: tuple[float, float],
    num_segments: int = 0,
    ) -> None
PathRect(
    rect_min: tuple[float, float],
    rect_max: tuple[float, float],
    rounding: float = 0.0,
    flags: int = 0,
    ) -> None
ChannelsSplit(count: int) -> None
ChannelsMerge() -> None
ChannelsSetCurrent(n: int) -> None
AddDrawCmd() -> None
CloneOutput() -> ImDrawList
```

### ImFontBaked

**Properties:**

```python
FallbackAdvanceX: float
Size: float
RasterizerDensity: float
Ascent: float
Descent: float
OwnerFont: ImFont
```

**Methods:**

```python
ClearOutputData() -> None
GetCharAdvance(c: int) -> float
IsGlyphLoaded(c: int) -> bool
```

### ImFontAtlas

**Properties:**

```python
Flags: int
TexGlyphPadding: int
TexUvScale: tuple[float, float]
TexUvWhitePixel: tuple[float, float]
```

**Methods:**

```python
AddFontDefault() -> ImFont
AddFontDefaultBitmap() -> ImFont
AddFontDefaultVector() -> ImFont
AddFontFromFileTTF(
    filename: str,
    size_pixels: float,
    ) -> ImFont
AddFontFromMemoryCompressedBase85TTF(
    compressed_font_data_base85: str,
    size_pixels: float,
    ) -> ImFont
RemoveFont(font: ImFont) -> None
Clear() -> None
ClearFonts() -> None
CompactCache() -> None
Build() -> bool
```

### ImFont

**Properties:**

```python
Scale: float
OwnerAtlas: ImFontAtlas
```

**Methods:**

```python
IsLoaded() -> bool
GetDebugName() -> str
CalcTextSizeA(
    size: float,
    max_width: float,
    wrap_width: float,
    text_begin: str,
    ) -> tuple[float, float]
CalcWordWrapPosition(
    size: float,
    text: str,
    wrap_width: float,
    ) -> str
GetFontBaked(
    font_size: float,
    density: float = -1.0,
    ) -> ImFontBaked
```

## Enums

### ImGuiDir

Members are available at module level (e.g. `psim.ImGuiDir_None`), or equivalently as attributes of the enum (e.g. `psim.ImGuiDir.ImGuiDir_None`).

```python
ImGuiDir_None = -1
ImGuiDir_Left = 0
ImGuiDir_Right = 1
ImGuiDir_Up = 2
ImGuiDir_Down = 3
ImGuiDir_COUNT = 4
```

### ImGuiSortDirection

Members are available at module level (e.g. `psim.ImGuiSortDirection_None`), or equivalently as attributes of the enum (e.g. `psim.ImGuiSortDirection.ImGuiSortDirection_None`).

```python
ImGuiSortDirection_None = 0
ImGuiSortDirection_Ascending = 1
ImGuiSortDirection_Descending = 2
```

### ImGuiKey

Members are available at module level (e.g. `psim.ImGuiKey_None`), or equivalently as attributes of the enum (e.g. `psim.ImGuiKey.ImGuiKey_None`).

```python
ImGuiKey_None = 0
ImGuiKey_NamedKey_BEGIN = 512
ImGuiKey_Tab = 512
ImGuiKey_LeftArrow = 513
ImGuiKey_RightArrow = 514
ImGuiKey_UpArrow = 515
ImGuiKey_DownArrow = 516
ImGuiKey_PageUp = 517
ImGuiKey_PageDown = 518
ImGuiKey_Home = 519
ImGuiKey_End = 520
ImGuiKey_Insert = 521
ImGuiKey_Delete = 522
ImGuiKey_Backspace = 523
ImGuiKey_Space = 524
ImGuiKey_Enter = 525
ImGuiKey_Escape = 526
ImGuiKey_LeftCtrl = 527
ImGuiKey_LeftShift = 528
ImGuiKey_LeftAlt = 529
ImGuiKey_LeftSuper = 530
ImGuiKey_RightCtrl = 531
ImGuiKey_RightShift = 532
ImGuiKey_RightAlt = 533
ImGuiKey_RightSuper = 534
ImGuiKey_Menu = 535
ImGuiKey_0 = 536
ImGuiKey_1 = 537
ImGuiKey_2 = 538
ImGuiKey_3 = 539
ImGuiKey_4 = 540
ImGuiKey_5 = 541
ImGuiKey_6 = 542
ImGuiKey_7 = 543
ImGuiKey_8 = 544
ImGuiKey_9 = 545
ImGuiKey_A = 546
ImGuiKey_B = 547
ImGuiKey_C = 548
ImGuiKey_D = 549
ImGuiKey_E = 550
ImGuiKey_F = 551
ImGuiKey_G = 552
ImGuiKey_H = 553
ImGuiKey_I = 554
ImGuiKey_J = 555
ImGuiKey_K = 556
ImGuiKey_L = 557
ImGuiKey_M = 558
ImGuiKey_N = 559
ImGuiKey_O = 560
ImGuiKey_P = 561
ImGuiKey_Q = 562
ImGuiKey_R = 563
ImGuiKey_S = 564
ImGuiKey_T = 565
ImGuiKey_U = 566
ImGuiKey_V = 567
ImGuiKey_W = 568
ImGuiKey_X = 569
ImGuiKey_Y = 570
ImGuiKey_Z = 571
ImGuiKey_F1 = 572
ImGuiKey_F2 = 573
ImGuiKey_F3 = 574
ImGuiKey_F4 = 575
ImGuiKey_F5 = 576
ImGuiKey_F6 = 577
ImGuiKey_F7 = 578
ImGuiKey_F8 = 579
ImGuiKey_F9 = 580
ImGuiKey_F10 = 581
ImGuiKey_F11 = 582
ImGuiKey_F12 = 583
ImGuiKey_F13 = 584
ImGuiKey_F14 = 585
ImGuiKey_F15 = 586
ImGuiKey_F16 = 587
ImGuiKey_F17 = 588
ImGuiKey_F18 = 589
ImGuiKey_F19 = 590
ImGuiKey_F20 = 591
ImGuiKey_F21 = 592
ImGuiKey_F22 = 593
ImGuiKey_F23 = 594
ImGuiKey_F24 = 595
ImGuiKey_Apostrophe = 596
ImGuiKey_Comma = 597
ImGuiKey_Minus = 598
ImGuiKey_Period = 599
ImGuiKey_Slash = 600
ImGuiKey_Semicolon = 601
ImGuiKey_Equal = 602
ImGuiKey_LeftBracket = 603
ImGuiKey_Backslash = 604
ImGuiKey_RightBracket = 605
ImGuiKey_GraveAccent = 606
ImGuiKey_CapsLock = 607
ImGuiKey_ScrollLock = 608
ImGuiKey_NumLock = 609
ImGuiKey_PrintScreen = 610
ImGuiKey_Pause = 611
ImGuiKey_Keypad0 = 612
ImGuiKey_Keypad1 = 613
ImGuiKey_Keypad2 = 614
ImGuiKey_Keypad3 = 615
ImGuiKey_Keypad4 = 616
ImGuiKey_Keypad5 = 617
ImGuiKey_Keypad6 = 618
ImGuiKey_Keypad7 = 619
ImGuiKey_Keypad8 = 620
ImGuiKey_Keypad9 = 621
ImGuiKey_KeypadDecimal = 622
ImGuiKey_KeypadDivide = 623
ImGuiKey_KeypadMultiply = 624
ImGuiKey_KeypadSubtract = 625
ImGuiKey_KeypadAdd = 626
ImGuiKey_KeypadEnter = 627
ImGuiKey_KeypadEqual = 628
ImGuiKey_AppBack = 629
ImGuiKey_AppForward = 630
ImGuiKey_Oem102 = 631
ImGuiKey_GamepadStart = 632
ImGuiKey_GamepadBack = 633
ImGuiKey_GamepadFaceLeft = 634
ImGuiKey_GamepadFaceRight = 635
ImGuiKey_GamepadFaceUp = 636
ImGuiKey_GamepadFaceDown = 637
ImGuiKey_GamepadDpadLeft = 638
ImGuiKey_GamepadDpadRight = 639
ImGuiKey_GamepadDpadUp = 640
ImGuiKey_GamepadDpadDown = 641
ImGuiKey_GamepadL1 = 642
ImGuiKey_GamepadR1 = 643
ImGuiKey_GamepadL2 = 644
ImGuiKey_GamepadR2 = 645
ImGuiKey_GamepadL3 = 646
ImGuiKey_GamepadR3 = 647
ImGuiKey_GamepadLStickLeft = 648
ImGuiKey_GamepadLStickRight = 649
ImGuiKey_GamepadLStickUp = 650
ImGuiKey_GamepadLStickDown = 651
ImGuiKey_GamepadRStickLeft = 652
ImGuiKey_GamepadRStickRight = 653
ImGuiKey_GamepadRStickUp = 654
ImGuiKey_GamepadRStickDown = 655
ImGuiKey_MouseLeft = 656
ImGuiKey_MouseRight = 657
ImGuiKey_MouseMiddle = 658
ImGuiKey_MouseX1 = 659
ImGuiKey_MouseX2 = 660
ImGuiKey_MouseWheelX = 661
ImGuiKey_MouseWheelY = 662
ImGuiKey_ReservedForModCtrl = 663
ImGuiKey_ReservedForModShift = 664
ImGuiKey_ReservedForModAlt = 665
ImGuiKey_ReservedForModSuper = 666
ImGuiKey_NamedKey_END = 667
ImGuiKey_NamedKey_COUNT = 155
ImGuiMod_None = 0
ImGuiMod_Ctrl = 4096
ImGuiMod_Shift = 8192
ImGuiMod_Alt = 16384
ImGuiMod_Super = 32768
ImGuiKey_COUNT = 667
```

### ImGuiMouseSource

Members are available at module level (e.g. `psim.ImGuiMouseSource_Mouse`), or equivalently as attributes of the enum (e.g. `psim.ImGuiMouseSource.ImGuiMouseSource_Mouse`).

```python
ImGuiMouseSource_Mouse = 0
ImGuiMouseSource_TouchScreen = 1
ImGuiMouseSource_Pen = 2
ImGuiMouseSource_COUNT = 3
```

### ImGuiSelectionRequestType

Members are available at module level (e.g. `psim.ImGuiSelectionRequestType_None`), or equivalently as attributes of the enum (e.g. `psim.ImGuiSelectionRequestType.ImGuiSelectionRequestType_None`).

```python
ImGuiSelectionRequestType_None = 0
ImGuiSelectionRequestType_SetAll = 1
ImGuiSelectionRequestType_SetRange = 2
```

### ImTextureFormat

Members are available at module level (e.g. `psim.ImTextureFormat_RGBA32`), or equivalently as attributes of the enum (e.g. `psim.ImTextureFormat.ImTextureFormat_RGBA32`).

```python
ImTextureFormat_RGBA32 = 0
ImTextureFormat_Alpha8 = 1
```

### ImTextureStatus

Members are available at module level (e.g. `psim.ImTextureStatus_OK`), or equivalently as attributes of the enum (e.g. `psim.ImTextureStatus.ImTextureStatus_OK`).

```python
ImTextureStatus_OK = 0
ImTextureStatus_Destroyed = 1
ImTextureStatus_WantCreate = 2
ImTextureStatus_WantUpdates = 3
ImTextureStatus_WantDestroy = 4
```

## Constants

```python
ImGuiWindowFlags_None: ImGuiWindowFlags_ = 0
ImGuiWindowFlags_NoTitleBar: ImGuiWindowFlags_ = 1
ImGuiWindowFlags_NoResize: ImGuiWindowFlags_ = 2
ImGuiWindowFlags_NoMove: ImGuiWindowFlags_ = 4
ImGuiWindowFlags_NoScrollbar: ImGuiWindowFlags_ = 8
ImGuiWindowFlags_NoScrollWithMouse: ImGuiWindowFlags_ = 16
ImGuiWindowFlags_NoCollapse: ImGuiWindowFlags_ = 32
ImGuiWindowFlags_AlwaysAutoResize: ImGuiWindowFlags_ = 64
ImGuiWindowFlags_NoBackground: ImGuiWindowFlags_ = 128
ImGuiWindowFlags_NoSavedSettings: ImGuiWindowFlags_ = 256
ImGuiWindowFlags_NoMouseInputs: ImGuiWindowFlags_ = 512
ImGuiWindowFlags_MenuBar: ImGuiWindowFlags_ = 1024
ImGuiWindowFlags_HorizontalScrollbar: ImGuiWindowFlags_ = 2048
ImGuiWindowFlags_NoFocusOnAppearing: ImGuiWindowFlags_ = 4096
ImGuiWindowFlags_NoBringToFrontOnFocus: ImGuiWindowFlags_ = 8192
ImGuiWindowFlags_AlwaysVerticalScrollbar: ImGuiWindowFlags_ = 16384
ImGuiWindowFlags_AlwaysHorizontalScrollbar: ImGuiWindowFlags_ = 32768
ImGuiWindowFlags_NoNavInputs: ImGuiWindowFlags_ = 65536
ImGuiWindowFlags_NoNavFocus: ImGuiWindowFlags_ = 131072
ImGuiWindowFlags_UnsavedDocument: ImGuiWindowFlags_ = 262144
ImGuiWindowFlags_NoNav: ImGuiWindowFlags_ = 196608
ImGuiWindowFlags_NoDecoration: ImGuiWindowFlags_ = 43
ImGuiWindowFlags_NoInputs: ImGuiWindowFlags_ = 197120
ImGuiWindowFlags_ChildWindow: ImGuiWindowFlags_ = 16777216
ImGuiWindowFlags_Tooltip: ImGuiWindowFlags_ = 33554432
ImGuiWindowFlags_Popup: ImGuiWindowFlags_ = 67108864
ImGuiWindowFlags_Modal: ImGuiWindowFlags_ = 134217728
ImGuiWindowFlags_ChildMenu: ImGuiWindowFlags_ = 268435456
ImGuiChildFlags_None: ImGuiChildFlags_ = 0
ImGuiChildFlags_Borders: ImGuiChildFlags_ = 1
ImGuiChildFlags_AlwaysUseWindowPadding: ImGuiChildFlags_ = 2
ImGuiChildFlags_ResizeX: ImGuiChildFlags_ = 4
ImGuiChildFlags_ResizeY: ImGuiChildFlags_ = 8
ImGuiChildFlags_AutoResizeX: ImGuiChildFlags_ = 16
ImGuiChildFlags_AutoResizeY: ImGuiChildFlags_ = 32
ImGuiChildFlags_AlwaysAutoResize: ImGuiChildFlags_ = 64
ImGuiChildFlags_FrameStyle: ImGuiChildFlags_ = 128
ImGuiChildFlags_NavFlattened: ImGuiChildFlags_ = 256
ImGuiItemFlags_None: ImGuiItemFlags_ = 0
ImGuiItemFlags_NoTabStop: ImGuiItemFlags_ = 1
ImGuiItemFlags_NoNav: ImGuiItemFlags_ = 2
ImGuiItemFlags_NoNavDefaultFocus: ImGuiItemFlags_ = 4
ImGuiItemFlags_ButtonRepeat: ImGuiItemFlags_ = 8
ImGuiItemFlags_AutoClosePopups: ImGuiItemFlags_ = 16
ImGuiItemFlags_AllowDuplicateId: ImGuiItemFlags_ = 32
ImGuiItemFlags_Disabled: ImGuiItemFlags_ = 64
ImGuiItemFlags_LiveEditOnInputText: ImGuiItemFlags_ = 128
ImGuiItemFlags_LiveEditOnInputScalar: ImGuiItemFlags_ = 256
ImGuiItemFlags_LiveEditOnInput: ImGuiItemFlags_ = 384
ImGuiItemFlags_MixedValue: ImGuiItemFlags_ = 512
ImGuiInputTextFlags_None: ImGuiInputTextFlags_ = 0
ImGuiInputTextFlags_CharsDecimal: ImGuiInputTextFlags_ = 1
ImGuiInputTextFlags_CharsHexadecimal: ImGuiInputTextFlags_ = 2
ImGuiInputTextFlags_CharsScientific: ImGuiInputTextFlags_ = 4
ImGuiInputTextFlags_CharsUppercase: ImGuiInputTextFlags_ = 8
ImGuiInputTextFlags_CharsNoBlank: ImGuiInputTextFlags_ = 16
ImGuiInputTextFlags_AllowTabInput: ImGuiInputTextFlags_ = 32
ImGuiInputTextFlags_EnterReturnsTrue: ImGuiInputTextFlags_ = 64
ImGuiInputTextFlags_EscapeClearsAll: ImGuiInputTextFlags_ = 128
ImGuiInputTextFlags_CtrlEnterForNewLine: ImGuiInputTextFlags_ = 256
ImGuiInputTextFlags_ReadOnly: ImGuiInputTextFlags_ = 512
ImGuiInputTextFlags_Password: ImGuiInputTextFlags_ = 1024
ImGuiInputTextFlags_AlwaysOverwrite: ImGuiInputTextFlags_ = 2048
ImGuiInputTextFlags_AutoSelectAll: ImGuiInputTextFlags_ = 4096
ImGuiInputTextFlags_ParseEmptyRefVal: ImGuiInputTextFlags_ = 8192
ImGuiInputTextFlags_DisplayEmptyRefVal: ImGuiInputTextFlags_ = 16384
ImGuiInputTextFlags_NoHorizontalScroll: ImGuiInputTextFlags_ = 32768
ImGuiInputTextFlags_NoUndoRedo: ImGuiInputTextFlags_ = 65536
ImGuiInputTextFlags_ElideLeft: ImGuiInputTextFlags_ = 131072
ImGuiInputTextFlags_CallbackCompletion: ImGuiInputTextFlags_ = 262144
ImGuiInputTextFlags_CallbackHistory: ImGuiInputTextFlags_ = 524288
ImGuiInputTextFlags_CallbackAlways: ImGuiInputTextFlags_ = 1048576
ImGuiInputTextFlags_CallbackCharFilter: ImGuiInputTextFlags_ = 2097152
ImGuiInputTextFlags_CallbackResize: ImGuiInputTextFlags_ = 4194304
ImGuiInputTextFlags_CallbackEdit: ImGuiInputTextFlags_ = 8388608
ImGuiInputTextFlags_WordWrap: ImGuiInputTextFlags_ = 16777216
ImGuiTreeNodeFlags_None: ImGuiTreeNodeFlags_ = 0
ImGuiTreeNodeFlags_Selected: ImGuiTreeNodeFlags_ = 1
ImGuiTreeNodeFlags_Framed: ImGuiTreeNodeFlags_ = 2
ImGuiTreeNodeFlags_AllowOverlap: ImGuiTreeNodeFlags_ = 4
ImGuiTreeNodeFlags_NoTreePushOnOpen: ImGuiTreeNodeFlags_ = 8
ImGuiTreeNodeFlags_NoAutoOpenOnLog: ImGuiTreeNodeFlags_ = 16
ImGuiTreeNodeFlags_DefaultOpen: ImGuiTreeNodeFlags_ = 32
ImGuiTreeNodeFlags_OpenOnDoubleClick: ImGuiTreeNodeFlags_ = 64
ImGuiTreeNodeFlags_OpenOnArrow: ImGuiTreeNodeFlags_ = 128
ImGuiTreeNodeFlags_Leaf: ImGuiTreeNodeFlags_ = 256
ImGuiTreeNodeFlags_Bullet: ImGuiTreeNodeFlags_ = 512
ImGuiTreeNodeFlags_FramePadding: ImGuiTreeNodeFlags_ = 1024
ImGuiTreeNodeFlags_SpanAvailWidth: ImGuiTreeNodeFlags_ = 2048
ImGuiTreeNodeFlags_SpanFullWidth: ImGuiTreeNodeFlags_ = 4096
ImGuiTreeNodeFlags_SpanLabelWidth: ImGuiTreeNodeFlags_ = 8192
ImGuiTreeNodeFlags_SpanAllColumns: ImGuiTreeNodeFlags_ = 16384
ImGuiTreeNodeFlags_LabelSpanAllColumns: ImGuiTreeNodeFlags_ = 32768
ImGuiTreeNodeFlags_NavLeftJumpsToParent: ImGuiTreeNodeFlags_ = 131072
ImGuiTreeNodeFlags_CollapsingHeader: ImGuiTreeNodeFlags_ = 26
ImGuiTreeNodeFlags_DrawLinesNone: ImGuiTreeNodeFlags_ = 262144
ImGuiTreeNodeFlags_DrawLinesFull: ImGuiTreeNodeFlags_ = 524288
ImGuiTreeNodeFlags_DrawLinesToNodes: ImGuiTreeNodeFlags_ = 1048576
ImGuiTreeNodeFlags_NavLeftJumpsBackHere: ImGuiTreeNodeFlags_ = 131072
ImGuiPopupFlags_None: ImGuiPopupFlags_ = 0
ImGuiPopupFlags_MouseButtonLeft: ImGuiPopupFlags_ = 4
ImGuiPopupFlags_MouseButtonRight: ImGuiPopupFlags_ = 8
ImGuiPopupFlags_MouseButtonMiddle: ImGuiPopupFlags_ = 12
ImGuiPopupFlags_NoReopen: ImGuiPopupFlags_ = 32
ImGuiPopupFlags_NoOpenOverExistingPopup: ImGuiPopupFlags_ = 128
ImGuiPopupFlags_NoOpenOverItems: ImGuiPopupFlags_ = 256
ImGuiPopupFlags_AnyPopupId: ImGuiPopupFlags_ = 1024
ImGuiPopupFlags_AnyPopupLevel: ImGuiPopupFlags_ = 2048
ImGuiPopupFlags_AnyPopup: ImGuiPopupFlags_ = 3072
ImGuiSelectableFlags_None: ImGuiSelectableFlags_ = 0
ImGuiSelectableFlags_NoAutoClosePopups: ImGuiSelectableFlags_ = 1
ImGuiSelectableFlags_SpanAllColumns: ImGuiSelectableFlags_ = 2
ImGuiSelectableFlags_AllowDoubleClick: ImGuiSelectableFlags_ = 4
ImGuiSelectableFlags_Disabled: ImGuiSelectableFlags_ = 8
ImGuiSelectableFlags_AllowOverlap: ImGuiSelectableFlags_ = 16
ImGuiSelectableFlags_Highlight: ImGuiSelectableFlags_ = 32
ImGuiSelectableFlags_SelectOnNav: ImGuiSelectableFlags_ = 64
ImGuiComboFlags_None: ImGuiComboFlags_ = 0
ImGuiComboFlags_PopupAlignLeft: ImGuiComboFlags_ = 1
ImGuiComboFlags_HeightSmall: ImGuiComboFlags_ = 2
ImGuiComboFlags_HeightRegular: ImGuiComboFlags_ = 4
ImGuiComboFlags_HeightLarge: ImGuiComboFlags_ = 8
ImGuiComboFlags_HeightLargest: ImGuiComboFlags_ = 16
ImGuiComboFlags_NoArrowButton: ImGuiComboFlags_ = 32
ImGuiComboFlags_NoPreview: ImGuiComboFlags_ = 64
ImGuiComboFlags_WidthFitPreview: ImGuiComboFlags_ = 128
ImGuiTabBarFlags_None: ImGuiTabBarFlags_ = 0
ImGuiTabBarFlags_Reorderable: ImGuiTabBarFlags_ = 1
ImGuiTabBarFlags_AutoSelectNewTabs: ImGuiTabBarFlags_ = 2
ImGuiTabBarFlags_TabListPopupButton: ImGuiTabBarFlags_ = 4
ImGuiTabBarFlags_NoCloseWithMiddleMouseButton: ImGuiTabBarFlags_ = 8
ImGuiTabBarFlags_NoTabListScrollingButtons: ImGuiTabBarFlags_ = 16
ImGuiTabBarFlags_NoTooltip: ImGuiTabBarFlags_ = 32
ImGuiTabBarFlags_DrawSelectedOverline: ImGuiTabBarFlags_ = 64
ImGuiTabBarFlags_FittingPolicyMixed: ImGuiTabBarFlags_ = 128
ImGuiTabBarFlags_FittingPolicyShrink: ImGuiTabBarFlags_ = 256
ImGuiTabBarFlags_FittingPolicyScroll: ImGuiTabBarFlags_ = 512
ImGuiTabBarFlags_FittingPolicyResizeDown: ImGuiTabBarFlags_ = 256
ImGuiTabItemFlags_None: ImGuiTabItemFlags_ = 0
ImGuiTabItemFlags_UnsavedDocument: ImGuiTabItemFlags_ = 1
ImGuiTabItemFlags_SetSelected: ImGuiTabItemFlags_ = 2
ImGuiTabItemFlags_NoCloseWithMiddleMouseButton: ImGuiTabItemFlags_ = 4
ImGuiTabItemFlags_NoPushId: ImGuiTabItemFlags_ = 8
ImGuiTabItemFlags_NoTooltip: ImGuiTabItemFlags_ = 16
ImGuiTabItemFlags_NoReorder: ImGuiTabItemFlags_ = 32
ImGuiTabItemFlags_Leading: ImGuiTabItemFlags_ = 64
ImGuiTabItemFlags_Trailing: ImGuiTabItemFlags_ = 128
ImGuiTabItemFlags_NoAssumedClosure: ImGuiTabItemFlags_ = 256
ImGuiFocusedFlags_None: ImGuiFocusedFlags_ = 0
ImGuiFocusedFlags_ChildWindows: ImGuiFocusedFlags_ = 1
ImGuiFocusedFlags_RootWindow: ImGuiFocusedFlags_ = 2
ImGuiFocusedFlags_AnyWindow: ImGuiFocusedFlags_ = 4
ImGuiFocusedFlags_NoPopupHierarchy: ImGuiFocusedFlags_ = 8
ImGuiFocusedFlags_RootAndChildWindows: ImGuiFocusedFlags_ = 3
ImGuiHoveredFlags_None: ImGuiHoveredFlags_ = 0
ImGuiHoveredFlags_ChildWindows: ImGuiHoveredFlags_ = 1
ImGuiHoveredFlags_RootWindow: ImGuiHoveredFlags_ = 2
ImGuiHoveredFlags_AnyWindow: ImGuiHoveredFlags_ = 4
ImGuiHoveredFlags_NoPopupHierarchy: ImGuiHoveredFlags_ = 8
ImGuiHoveredFlags_AllowWhenBlockedByPopup: ImGuiHoveredFlags_ = 32
ImGuiHoveredFlags_AllowWhenBlockedByActiveItem: ImGuiHoveredFlags_ = 128
ImGuiHoveredFlags_AllowWhenOverlappedByItem: ImGuiHoveredFlags_ = 256
ImGuiHoveredFlags_AllowWhenOverlappedByWindow: ImGuiHoveredFlags_ = 512
ImGuiHoveredFlags_AllowWhenDisabled: ImGuiHoveredFlags_ = 1024
ImGuiHoveredFlags_NoNavOverride: ImGuiHoveredFlags_ = 2048
ImGuiHoveredFlags_AllowWhenOverlapped: ImGuiHoveredFlags_ = 768
ImGuiHoveredFlags_RectOnly: ImGuiHoveredFlags_ = 928
ImGuiHoveredFlags_RootAndChildWindows: ImGuiHoveredFlags_ = 3
ImGuiHoveredFlags_ForTooltip: ImGuiHoveredFlags_ = 4096
ImGuiHoveredFlags_Stationary: ImGuiHoveredFlags_ = 8192
ImGuiHoveredFlags_DelayNone: ImGuiHoveredFlags_ = 16384
ImGuiHoveredFlags_DelayShort: ImGuiHoveredFlags_ = 32768
ImGuiHoveredFlags_DelayNormal: ImGuiHoveredFlags_ = 65536
ImGuiHoveredFlags_NoSharedDelay: ImGuiHoveredFlags_ = 131072
ImGuiDragDropFlags_None: ImGuiDragDropFlags_ = 0
ImGuiDragDropFlags_SourceNoPreviewTooltip: ImGuiDragDropFlags_ = 1
ImGuiDragDropFlags_SourceNoDisableHover: ImGuiDragDropFlags_ = 2
ImGuiDragDropFlags_SourceNoHoldToOpenOthers: ImGuiDragDropFlags_ = 4
ImGuiDragDropFlags_SourceAllowNullID: ImGuiDragDropFlags_ = 8
ImGuiDragDropFlags_SourceExtern: ImGuiDragDropFlags_ = 16
ImGuiDragDropFlags_PayloadAutoExpire: ImGuiDragDropFlags_ = 32
ImGuiDragDropFlags_PayloadNoCrossContext: ImGuiDragDropFlags_ = 64
ImGuiDragDropFlags_PayloadNoCrossProcess: ImGuiDragDropFlags_ = 128
ImGuiDragDropFlags_AcceptBeforeDelivery: ImGuiDragDropFlags_ = 1024
ImGuiDragDropFlags_AcceptNoDrawDefaultRect: ImGuiDragDropFlags_ = 2048
ImGuiDragDropFlags_AcceptNoPreviewTooltip: ImGuiDragDropFlags_ = 4096
ImGuiDragDropFlags_AcceptDrawAsHovered: ImGuiDragDropFlags_ = 8192
ImGuiDragDropFlags_AcceptPeekOnly: ImGuiDragDropFlags_ = 3072
ImGuiDataType_S8: ImGuiDataType_ = 0
ImGuiDataType_U8: ImGuiDataType_ = 1
ImGuiDataType_S16: ImGuiDataType_ = 2
ImGuiDataType_U16: ImGuiDataType_ = 3
ImGuiDataType_S32: ImGuiDataType_ = 4
ImGuiDataType_U32: ImGuiDataType_ = 5
ImGuiDataType_S64: ImGuiDataType_ = 6
ImGuiDataType_U64: ImGuiDataType_ = 7
ImGuiDataType_Float: ImGuiDataType_ = 8
ImGuiDataType_Double: ImGuiDataType_ = 9
ImGuiDataType_Bool: ImGuiDataType_ = 10
ImGuiDataType_String: ImGuiDataType_ = 11
ImGuiDataType_COUNT: ImGuiDataType_ = 12
ImGuiInputFlags_None: ImGuiInputFlags_ = 0
ImGuiInputFlags_Repeat: ImGuiInputFlags_ = 1
ImGuiInputFlags_RouteActive: ImGuiInputFlags_ = 1024
ImGuiInputFlags_RouteFocused: ImGuiInputFlags_ = 2048
ImGuiInputFlags_RouteGlobal: ImGuiInputFlags_ = 4096
ImGuiInputFlags_RouteAlways: ImGuiInputFlags_ = 8192
ImGuiInputFlags_RouteOverFocused: ImGuiInputFlags_ = 16384
ImGuiInputFlags_RouteOverActive: ImGuiInputFlags_ = 32768
ImGuiInputFlags_RouteUnlessBgFocused: ImGuiInputFlags_ = 65536
ImGuiInputFlags_RouteFromRootWindow: ImGuiInputFlags_ = 131072
ImGuiInputFlags_Tooltip: ImGuiInputFlags_ = 262144
ImGuiConfigFlags_None: ImGuiConfigFlags_ = 0
ImGuiConfigFlags_NavEnableKeyboard: ImGuiConfigFlags_ = 1
ImGuiConfigFlags_NavEnableGamepad: ImGuiConfigFlags_ = 2
ImGuiConfigFlags_NoMouse: ImGuiConfigFlags_ = 16
ImGuiConfigFlags_NoMouseCursorChange: ImGuiConfigFlags_ = 32
ImGuiConfigFlags_NoKeyboard: ImGuiConfigFlags_ = 64
ImGuiConfigFlags_IsSRGB: ImGuiConfigFlags_ = 1048576
ImGuiConfigFlags_IsTouchScreen: ImGuiConfigFlags_ = 2097152
ImGuiConfigFlags_NavEnableSetMousePos: ImGuiConfigFlags_ = 4
ImGuiConfigFlags_NavNoCaptureKeyboard: ImGuiConfigFlags_ = 8
ImGuiBackendFlags_None: ImGuiBackendFlags_ = 0
ImGuiBackendFlags_HasGamepad: ImGuiBackendFlags_ = 1
ImGuiBackendFlags_HasMouseCursors: ImGuiBackendFlags_ = 2
ImGuiBackendFlags_HasSetMousePos: ImGuiBackendFlags_ = 4
ImGuiBackendFlags_RendererHasVtxOffset: ImGuiBackendFlags_ = 8
ImGuiBackendFlags_RendererHasTextures: ImGuiBackendFlags_ = 16
ImGuiCol_Text: ImGuiCol_ = 0
ImGuiCol_TextDisabled: ImGuiCol_ = 1
ImGuiCol_WindowBg: ImGuiCol_ = 2
ImGuiCol_ChildBg: ImGuiCol_ = 3
ImGuiCol_PopupBg: ImGuiCol_ = 4
ImGuiCol_Border: ImGuiCol_ = 5
ImGuiCol_BorderShadow: ImGuiCol_ = 6
ImGuiCol_FrameBg: ImGuiCol_ = 7
ImGuiCol_FrameBgHovered: ImGuiCol_ = 8
ImGuiCol_FrameBgActive: ImGuiCol_ = 9
ImGuiCol_TitleBg: ImGuiCol_ = 10
ImGuiCol_TitleBgActive: ImGuiCol_ = 11
ImGuiCol_TitleBgCollapsed: ImGuiCol_ = 12
ImGuiCol_MenuBarBg: ImGuiCol_ = 13
ImGuiCol_ScrollbarBg: ImGuiCol_ = 14
ImGuiCol_ScrollbarGrab: ImGuiCol_ = 15
ImGuiCol_ScrollbarGrabHovered: ImGuiCol_ = 16
ImGuiCol_ScrollbarGrabActive: ImGuiCol_ = 17
ImGuiCol_CheckMark: ImGuiCol_ = 18
ImGuiCol_CheckboxSelectedBg: ImGuiCol_ = 19
ImGuiCol_SliderGrab: ImGuiCol_ = 20
ImGuiCol_SliderGrabActive: ImGuiCol_ = 21
ImGuiCol_Button: ImGuiCol_ = 22
ImGuiCol_ButtonHovered: ImGuiCol_ = 23
ImGuiCol_ButtonActive: ImGuiCol_ = 24
ImGuiCol_Header: ImGuiCol_ = 25
ImGuiCol_HeaderHovered: ImGuiCol_ = 26
ImGuiCol_HeaderActive: ImGuiCol_ = 27
ImGuiCol_Separator: ImGuiCol_ = 28
ImGuiCol_SeparatorHovered: ImGuiCol_ = 29
ImGuiCol_SeparatorActive: ImGuiCol_ = 30
ImGuiCol_ResizeGrip: ImGuiCol_ = 31
ImGuiCol_ResizeGripHovered: ImGuiCol_ = 32
ImGuiCol_ResizeGripActive: ImGuiCol_ = 33
ImGuiCol_InputTextCursor: ImGuiCol_ = 34
ImGuiCol_TabHovered: ImGuiCol_ = 35
ImGuiCol_Tab: ImGuiCol_ = 36
ImGuiCol_TabSelected: ImGuiCol_ = 37
ImGuiCol_TabSelectedOverline: ImGuiCol_ = 38
ImGuiCol_TabDimmed: ImGuiCol_ = 39
ImGuiCol_TabDimmedSelected: ImGuiCol_ = 40
ImGuiCol_TabDimmedSelectedOverline: ImGuiCol_ = 41
ImGuiCol_PlotLines: ImGuiCol_ = 42
ImGuiCol_PlotLinesHovered: ImGuiCol_ = 43
ImGuiCol_PlotHistogram: ImGuiCol_ = 44
ImGuiCol_PlotHistogramHovered: ImGuiCol_ = 45
ImGuiCol_TableHeaderBg: ImGuiCol_ = 46
ImGuiCol_TableBorderStrong: ImGuiCol_ = 47
ImGuiCol_TableBorderLight: ImGuiCol_ = 48
ImGuiCol_TableRowBg: ImGuiCol_ = 49
ImGuiCol_TableRowBgAlt: ImGuiCol_ = 50
ImGuiCol_TextLink: ImGuiCol_ = 51
ImGuiCol_TextSelectedBg: ImGuiCol_ = 52
ImGuiCol_TreeLines: ImGuiCol_ = 53
ImGuiCol_DragDropTarget: ImGuiCol_ = 54
ImGuiCol_DragDropTargetBg: ImGuiCol_ = 55
ImGuiCol_UnsavedMarker: ImGuiCol_ = 56
ImGuiCol_NavCursor: ImGuiCol_ = 57
ImGuiCol_NavWindowingHighlight: ImGuiCol_ = 58
ImGuiCol_NavWindowingDimBg: ImGuiCol_ = 59
ImGuiCol_ModalWindowDimBg: ImGuiCol_ = 60
ImGuiCol_COUNT: ImGuiCol_ = 61
ImGuiCol_NavHighlight: ImGuiCol_ = 57
ImGuiStyleVar_Alpha: ImGuiStyleVar_ = 0
ImGuiStyleVar_DisabledAlpha: ImGuiStyleVar_ = 1
ImGuiStyleVar_WindowPadding: ImGuiStyleVar_ = 2
ImGuiStyleVar_WindowRounding: ImGuiStyleVar_ = 3
ImGuiStyleVar_WindowBorderSize: ImGuiStyleVar_ = 4
ImGuiStyleVar_WindowMinSize: ImGuiStyleVar_ = 5
ImGuiStyleVar_WindowTitleAlign: ImGuiStyleVar_ = 6
ImGuiStyleVar_ChildRounding: ImGuiStyleVar_ = 7
ImGuiStyleVar_ChildBorderSize: ImGuiStyleVar_ = 8
ImGuiStyleVar_PopupRounding: ImGuiStyleVar_ = 9
ImGuiStyleVar_PopupBorderSize: ImGuiStyleVar_ = 10
ImGuiStyleVar_FramePadding: ImGuiStyleVar_ = 11
ImGuiStyleVar_FrameRounding: ImGuiStyleVar_ = 12
ImGuiStyleVar_FrameBorderSize: ImGuiStyleVar_ = 13
ImGuiStyleVar_ItemSpacing: ImGuiStyleVar_ = 14
ImGuiStyleVar_ItemInnerSpacing: ImGuiStyleVar_ = 15
ImGuiStyleVar_IndentSpacing: ImGuiStyleVar_ = 16
ImGuiStyleVar_CellPadding: ImGuiStyleVar_ = 17
ImGuiStyleVar_ScrollbarSize: ImGuiStyleVar_ = 18
ImGuiStyleVar_ScrollbarRounding: ImGuiStyleVar_ = 19
ImGuiStyleVar_ScrollbarPadding: ImGuiStyleVar_ = 20
ImGuiStyleVar_GrabMinSize: ImGuiStyleVar_ = 21
ImGuiStyleVar_GrabRounding: ImGuiStyleVar_ = 22
ImGuiStyleVar_ImageRounding: ImGuiStyleVar_ = 23
ImGuiStyleVar_ImageBorderSize: ImGuiStyleVar_ = 24
ImGuiStyleVar_TabRounding: ImGuiStyleVar_ = 25
ImGuiStyleVar_TabBorderSize: ImGuiStyleVar_ = 26
ImGuiStyleVar_TabMinWidthBase: ImGuiStyleVar_ = 27
ImGuiStyleVar_TabMinWidthShrink: ImGuiStyleVar_ = 28
ImGuiStyleVar_TabBarBorderSize: ImGuiStyleVar_ = 29
ImGuiStyleVar_TabBarOverlineSize: ImGuiStyleVar_ = 30
ImGuiStyleVar_TableAngledHeadersAngle: ImGuiStyleVar_ = 31
ImGuiStyleVar_TableAngledHeadersTextAlign: ImGuiStyleVar_ = 32
ImGuiStyleVar_TreeLinesSize: ImGuiStyleVar_ = 33
ImGuiStyleVar_TreeLinesRounding: ImGuiStyleVar_ = 34
ImGuiStyleVar_MenuItemRounding: ImGuiStyleVar_ = 35
ImGuiStyleVar_SelectableRounding: ImGuiStyleVar_ = 36
ImGuiStyleVar_DragDropTargetRounding: ImGuiStyleVar_ = 37
ImGuiStyleVar_ButtonTextAlign: ImGuiStyleVar_ = 38
ImGuiStyleVar_SelectableTextAlign: ImGuiStyleVar_ = 39
ImGuiStyleVar_SeparatorSize: ImGuiStyleVar_ = 40
ImGuiStyleVar_SeparatorTextBorderSize: ImGuiStyleVar_ = 41
ImGuiStyleVar_SeparatorTextAlign: ImGuiStyleVar_ = 42
ImGuiStyleVar_SeparatorTextPadding: ImGuiStyleVar_ = 43
ImGuiStyleVar_COUNT: ImGuiStyleVar_ = 44
ImGuiButtonFlags_None: ImGuiButtonFlags_ = 0
ImGuiButtonFlags_MouseButtonLeft: ImGuiButtonFlags_ = 1
ImGuiButtonFlags_MouseButtonRight: ImGuiButtonFlags_ = 2
ImGuiButtonFlags_MouseButtonMiddle: ImGuiButtonFlags_ = 4
ImGuiButtonFlags_EnableNav: ImGuiButtonFlags_ = 8
ImGuiButtonFlags_AllowOverlap: ImGuiButtonFlags_ = 4096
ImGuiColorEditFlags_None: ImGuiColorEditFlags_ = 0
ImGuiColorEditFlags_NoAlpha: ImGuiColorEditFlags_ = 2
ImGuiColorEditFlags_NoPicker: ImGuiColorEditFlags_ = 4
ImGuiColorEditFlags_NoOptions: ImGuiColorEditFlags_ = 8
ImGuiColorEditFlags_NoSmallPreview: ImGuiColorEditFlags_ = 16
ImGuiColorEditFlags_NoInputs: ImGuiColorEditFlags_ = 32
ImGuiColorEditFlags_NoTooltip: ImGuiColorEditFlags_ = 64
ImGuiColorEditFlags_NoLabel: ImGuiColorEditFlags_ = 128
ImGuiColorEditFlags_NoSidePreview: ImGuiColorEditFlags_ = 256
ImGuiColorEditFlags_NoDragDrop: ImGuiColorEditFlags_ = 512
ImGuiColorEditFlags_NoBorder: ImGuiColorEditFlags_ = 1024
ImGuiColorEditFlags_NoColorMarkers: ImGuiColorEditFlags_ = 2048
ImGuiColorEditFlags_AlphaOpaque: ImGuiColorEditFlags_ = 4096
ImGuiColorEditFlags_AlphaNoBg: ImGuiColorEditFlags_ = 8192
ImGuiColorEditFlags_AlphaPreviewHalf: ImGuiColorEditFlags_ = 16384
ImGuiColorEditFlags_AlphaBar: ImGuiColorEditFlags_ = 262144
ImGuiColorEditFlags_HDR: ImGuiColorEditFlags_ = 524288
ImGuiColorEditFlags_DisplayRGB: ImGuiColorEditFlags_ = 1048576
ImGuiColorEditFlags_DisplayHSV: ImGuiColorEditFlags_ = 2097152
ImGuiColorEditFlags_DisplayHex: ImGuiColorEditFlags_ = 4194304
ImGuiColorEditFlags_Uint8: ImGuiColorEditFlags_ = 8388608
ImGuiColorEditFlags_Float: ImGuiColorEditFlags_ = 16777216
ImGuiColorEditFlags_PickerHueBar: ImGuiColorEditFlags_ = 33554432
ImGuiColorEditFlags_PickerHueWheel: ImGuiColorEditFlags_ = 67108864
ImGuiColorEditFlags_PickerNoRotate: ImGuiColorEditFlags_ = 134217728
ImGuiColorEditFlags_InputRGB: ImGuiColorEditFlags_ = 268435456
ImGuiColorEditFlags_InputHSV: ImGuiColorEditFlags_ = 536870912
ImGuiColorEditFlags_AlphaPreview: ImGuiColorEditFlags_ = 0
ImGuiSliderFlags_None: ImGuiSliderFlags_ = 0
ImGuiSliderFlags_Logarithmic: ImGuiSliderFlags_ = 32
ImGuiSliderFlags_NoRoundToFormat: ImGuiSliderFlags_ = 64
ImGuiSliderFlags_NoInput: ImGuiSliderFlags_ = 128
ImGuiSliderFlags_WrapAround: ImGuiSliderFlags_ = 256
ImGuiSliderFlags_ClampOnInput: ImGuiSliderFlags_ = 512
ImGuiSliderFlags_ClampZeroRange: ImGuiSliderFlags_ = 1024
ImGuiSliderFlags_NoSpeedTweaks: ImGuiSliderFlags_ = 2048
ImGuiSliderFlags_ColorMarkers: ImGuiSliderFlags_ = 4096
ImGuiSliderFlags_AlwaysClamp: ImGuiSliderFlags_ = 1536
ImGuiMouseButton_Left: ImGuiMouseButton_ = 0
ImGuiMouseButton_Right: ImGuiMouseButton_ = 1
ImGuiMouseButton_Middle: ImGuiMouseButton_ = 2
ImGuiMouseButton_COUNT: ImGuiMouseButton_ = 5
ImGuiMouseCursor_None: ImGuiMouseCursor_ = -1
ImGuiMouseCursor_Arrow: ImGuiMouseCursor_ = 0
ImGuiMouseCursor_TextInput: ImGuiMouseCursor_ = 1
ImGuiMouseCursor_ResizeAll: ImGuiMouseCursor_ = 2
ImGuiMouseCursor_ResizeNS: ImGuiMouseCursor_ = 3
ImGuiMouseCursor_ResizeEW: ImGuiMouseCursor_ = 4
ImGuiMouseCursor_ResizeNESW: ImGuiMouseCursor_ = 5
ImGuiMouseCursor_ResizeNWSE: ImGuiMouseCursor_ = 6
ImGuiMouseCursor_Hand: ImGuiMouseCursor_ = 7
ImGuiMouseCursor_Wait: ImGuiMouseCursor_ = 8
ImGuiMouseCursor_Progress: ImGuiMouseCursor_ = 9
ImGuiMouseCursor_NotAllowed: ImGuiMouseCursor_ = 10
ImGuiMouseCursor_COUNT: ImGuiMouseCursor_ = 11
ImGuiCond_None: ImGuiCond_ = 0
ImGuiCond_Always: ImGuiCond_ = 1
ImGuiCond_Once: ImGuiCond_ = 2
ImGuiCond_FirstUseEver: ImGuiCond_ = 4
ImGuiCond_Appearing: ImGuiCond_ = 8
ImGuiTableFlags_None: ImGuiTableFlags_ = 0
ImGuiTableFlags_Resizable: ImGuiTableFlags_ = 1
ImGuiTableFlags_Reorderable: ImGuiTableFlags_ = 2
ImGuiTableFlags_Hideable: ImGuiTableFlags_ = 4
ImGuiTableFlags_Sortable: ImGuiTableFlags_ = 8
ImGuiTableFlags_NoSavedSettings: ImGuiTableFlags_ = 16
ImGuiTableFlags_ContextMenuInBody: ImGuiTableFlags_ = 32
ImGuiTableFlags_RowBg: ImGuiTableFlags_ = 64
ImGuiTableFlags_BordersInnerH: ImGuiTableFlags_ = 128
ImGuiTableFlags_BordersOuterH: ImGuiTableFlags_ = 256
ImGuiTableFlags_BordersInnerV: ImGuiTableFlags_ = 512
ImGuiTableFlags_BordersOuterV: ImGuiTableFlags_ = 1024
ImGuiTableFlags_BordersH: ImGuiTableFlags_ = 384
ImGuiTableFlags_BordersV: ImGuiTableFlags_ = 1536
ImGuiTableFlags_BordersInner: ImGuiTableFlags_ = 640
ImGuiTableFlags_BordersOuter: ImGuiTableFlags_ = 1280
ImGuiTableFlags_Borders: ImGuiTableFlags_ = 1920
ImGuiTableFlags_NoBordersInBody: ImGuiTableFlags_ = 2048
ImGuiTableFlags_NoBordersInBodyUntilResize: ImGuiTableFlags_ = 4096
ImGuiTableFlags_SizingFixedFit: ImGuiTableFlags_ = 8192
ImGuiTableFlags_SizingFixedSame: ImGuiTableFlags_ = 16384
ImGuiTableFlags_SizingStretchProp: ImGuiTableFlags_ = 24576
ImGuiTableFlags_SizingStretchSame: ImGuiTableFlags_ = 32768
ImGuiTableFlags_NoHostExtendX: ImGuiTableFlags_ = 65536
ImGuiTableFlags_NoHostExtendY: ImGuiTableFlags_ = 131072
ImGuiTableFlags_NoKeepColumnsVisible: ImGuiTableFlags_ = 262144
ImGuiTableFlags_PreciseWidths: ImGuiTableFlags_ = 524288
ImGuiTableFlags_NoClip: ImGuiTableFlags_ = 1048576
ImGuiTableFlags_PadOuterX: ImGuiTableFlags_ = 2097152
ImGuiTableFlags_NoPadOuterX: ImGuiTableFlags_ = 4194304
ImGuiTableFlags_NoPadInnerX: ImGuiTableFlags_ = 8388608
ImGuiTableFlags_ScrollX: ImGuiTableFlags_ = 16777216
ImGuiTableFlags_ScrollY: ImGuiTableFlags_ = 33554432
ImGuiTableFlags_SortMulti: ImGuiTableFlags_ = 67108864
ImGuiTableFlags_SortTristate: ImGuiTableFlags_ = 134217728
ImGuiTableFlags_HighlightHoveredColumn: ImGuiTableFlags_ = 268435456
ImGuiTableColumnFlags_None: ImGuiTableColumnFlags_ = 0
ImGuiTableColumnFlags_Disabled: ImGuiTableColumnFlags_ = 1
ImGuiTableColumnFlags_DefaultHide: ImGuiTableColumnFlags_ = 2
ImGuiTableColumnFlags_DefaultSort: ImGuiTableColumnFlags_ = 4
ImGuiTableColumnFlags_WidthStretch: ImGuiTableColumnFlags_ = 8
ImGuiTableColumnFlags_WidthFixed: ImGuiTableColumnFlags_ = 16
ImGuiTableColumnFlags_NoResize: ImGuiTableColumnFlags_ = 32
ImGuiTableColumnFlags_NoReorder: ImGuiTableColumnFlags_ = 64
ImGuiTableColumnFlags_NoHide: ImGuiTableColumnFlags_ = 128
ImGuiTableColumnFlags_NoClip: ImGuiTableColumnFlags_ = 256
ImGuiTableColumnFlags_NoSort: ImGuiTableColumnFlags_ = 512
ImGuiTableColumnFlags_NoSortAscending: ImGuiTableColumnFlags_ = 1024
ImGuiTableColumnFlags_NoSortDescending: ImGuiTableColumnFlags_ = 2048
ImGuiTableColumnFlags_NoHeaderLabel: ImGuiTableColumnFlags_ = 4096
ImGuiTableColumnFlags_NoHeaderWidth: ImGuiTableColumnFlags_ = 8192
ImGuiTableColumnFlags_PreferSortAscending: ImGuiTableColumnFlags_ = 16384
ImGuiTableColumnFlags_PreferSortDescending: ImGuiTableColumnFlags_ = 32768
ImGuiTableColumnFlags_IndentEnable: ImGuiTableColumnFlags_ = 65536
ImGuiTableColumnFlags_IndentDisable: ImGuiTableColumnFlags_ = 131072
ImGuiTableColumnFlags_AngledHeader: ImGuiTableColumnFlags_ = 262144
ImGuiTableColumnFlags_IsEnabled: ImGuiTableColumnFlags_ = 16777216
ImGuiTableColumnFlags_IsVisible: ImGuiTableColumnFlags_ = 33554432
ImGuiTableColumnFlags_IsSorted: ImGuiTableColumnFlags_ = 67108864
ImGuiTableColumnFlags_IsHovered: ImGuiTableColumnFlags_ = 134217728
ImGuiTableRowFlags_None: ImGuiTableRowFlags_ = 0
ImGuiTableRowFlags_Headers: ImGuiTableRowFlags_ = 1
ImGuiTableBgTarget_None: ImGuiTableBgTarget_ = 0
ImGuiTableBgTarget_RowBg0: ImGuiTableBgTarget_ = 1
ImGuiTableBgTarget_RowBg1: ImGuiTableBgTarget_ = 2
ImGuiTableBgTarget_CellBg: ImGuiTableBgTarget_ = 3
ImGuiListClipperFlags_None: ImGuiListClipperFlags_ = 0
ImGuiListClipperFlags_NoSetTableRowCounters: ImGuiListClipperFlags_ = 1
ImGuiMultiSelectFlags_None: ImGuiMultiSelectFlags_ = 0
ImGuiMultiSelectFlags_SingleSelect: ImGuiMultiSelectFlags_ = 1
ImGuiMultiSelectFlags_NoSelectAll: ImGuiMultiSelectFlags_ = 2
ImGuiMultiSelectFlags_NoRangeSelect: ImGuiMultiSelectFlags_ = 4
ImGuiMultiSelectFlags_NoAutoSelect: ImGuiMultiSelectFlags_ = 8
ImGuiMultiSelectFlags_NoAutoClear: ImGuiMultiSelectFlags_ = 16
ImGuiMultiSelectFlags_NoAutoClearOnReselect: ImGuiMultiSelectFlags_ = 32
ImGuiMultiSelectFlags_BoxSelect1d: ImGuiMultiSelectFlags_ = 64
ImGuiMultiSelectFlags_BoxSelect2d: ImGuiMultiSelectFlags_ = 128
ImGuiMultiSelectFlags_BoxSelectNoScroll: ImGuiMultiSelectFlags_ = 256
ImGuiMultiSelectFlags_ClearOnEscape: ImGuiMultiSelectFlags_ = 512
ImGuiMultiSelectFlags_ClearOnClickVoid: ImGuiMultiSelectFlags_ = 1024
ImGuiMultiSelectFlags_ScopeWindow: ImGuiMultiSelectFlags_ = 2048
ImGuiMultiSelectFlags_ScopeRect: ImGuiMultiSelectFlags_ = 4096
ImGuiMultiSelectFlags_SelectOnAuto: ImGuiMultiSelectFlags_ = 8192
ImGuiMultiSelectFlags_SelectOnClickAlways: ImGuiMultiSelectFlags_ = 16384
ImGuiMultiSelectFlags_SelectOnClickRelease: ImGuiMultiSelectFlags_ = 32768
ImGuiMultiSelectFlags_NavWrapX: ImGuiMultiSelectFlags_ = 65536
ImGuiMultiSelectFlags_NoSelectOnRightClick: ImGuiMultiSelectFlags_ = 131072
ImGuiMultiSelectFlags_SelectOnClick: ImGuiMultiSelectFlags_ = 8192
ImDrawFlags_None: ImDrawFlags_ = 0
ImDrawFlags_RoundTopLeft: ImDrawFlags_ = 16
ImDrawFlags_RoundTopRight: ImDrawFlags_ = 32
ImDrawFlags_RoundBottomLeft: ImDrawFlags_ = 64
ImDrawFlags_RoundBottomRight: ImDrawFlags_ = 128
ImDrawFlags_RoundNone: ImDrawFlags_ = 256
ImDrawFlags_RoundAll: ImDrawFlags_ = 240
ImDrawFlags_RoundTop: ImDrawFlags_ = 48
ImDrawFlags_RoundBottom: ImDrawFlags_ = 192
ImDrawFlags_RoundLeft: ImDrawFlags_ = 80
ImDrawFlags_RoundRight: ImDrawFlags_ = 160
ImDrawFlags_Closed: ImDrawFlags_ = 512
ImDrawFlags_JoinMiter: ImDrawFlags_ = 1024
ImDrawFlags_CapSquare: ImDrawFlags_ = 2048
ImDrawFlags_AAFill: ImDrawFlags_ = 4096
ImDrawFlags_AALines: ImDrawFlags_ = 8192
ImDrawFlags_AALineEnds: ImDrawFlags_ = 16384
ImDrawFlags_StrokeInside: ImDrawFlags_ = 131072
ImDrawFlags_StrokeCenter: ImDrawFlags_ = 262144
ImDrawFlags_StrokeCenterBiased: ImDrawFlags_ = 393216
ImDrawFlags_StrokeOutside: ImDrawFlags_ = 524288
ImDrawFlags_StrokeLegacy: ImDrawFlags_ = 917504
ImDrawFlags_TextNoPixelSnap: ImDrawFlags_ = 1048576
ImDrawFlags_UseTexForRoundCorners: ImDrawFlags_ = 2097152
ImDrawFlags_UseVtxOffset: ImDrawFlags_ = 4194304
ImDrawFlags_RoundCornersTopLeft: ImDrawFlags_ = 16
ImDrawFlags_RoundCornersTopRight: ImDrawFlags_ = 32
ImDrawFlags_RoundCornersBottomLeft: ImDrawFlags_ = 64
ImDrawFlags_RoundCornersBottomRight: ImDrawFlags_ = 128
ImDrawFlags_RoundCornersNone: ImDrawFlags_ = 256
ImDrawFlags_RoundCornersAll: ImDrawFlags_ = 240
ImDrawFlags_RoundCornersTop: ImDrawFlags_ = 48
ImDrawFlags_RoundCornersBottom: ImDrawFlags_ = 192
ImDrawFlags_RoundCornersLeft: ImDrawFlags_ = 80
ImDrawFlags_RoundCornersRight: ImDrawFlags_ = 160
ImFontAtlasFlags_None: ImFontAtlasFlags_ = 0
ImFontAtlasFlags_NoPowerOfTwoHeight: ImFontAtlasFlags_ = 1
ImFontAtlasFlags_NoMouseCursors: ImFontAtlasFlags_ = 2
ImFontAtlasFlags_NoBakedLines: ImFontAtlasFlags_ = 4
ImFontAtlasFlags_NoBakedRoundCorners: ImFontAtlasFlags_ = 8
ImFontFlags_None: ImFontFlags_ = 0
ImFontFlags_NoLoadError: ImFontFlags_ = 2
ImFontFlags_NoLoadGlyphs: ImFontFlags_ = 4
ImFontFlags_LockBakedSizes: ImFontFlags_ = 8
ImFontFlags_ImplicitRefSize: ImFontFlags_ = 16
ImGuiViewportFlags_None: ImGuiViewportFlags_ = 0
ImGuiViewportFlags_IsPlatformWindow: ImGuiViewportFlags_ = 1
ImGuiViewportFlags_IsPlatformMonitor: ImGuiViewportFlags_ = 2
ImGuiViewportFlags_OwnedByApp: ImGuiViewportFlags_ = 4
ImDrawListFlags_None: ImDrawListFlags_ = 0
ImDrawListFlags_AntiAliasedFill: ImDrawListFlags_ = 4096
ImDrawListFlags_AntiAliasedLines: ImDrawListFlags_ = 8192
ImDrawListFlags_AntiAliasedLinesUseTex: ImDrawListFlags_ = 8192
ImDrawListFlags_AllowVtxOffset: ImDrawListFlags_ = 4194304
ImDrawListFlags_TextNoPixelSnap: ImDrawListFlags_ = 1048576
```
