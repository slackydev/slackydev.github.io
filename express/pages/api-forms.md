# Files of the toolkit

`import 'system/ui.xpr' as *` gives you all of it. A program that needs less can import single files, and is compiled faster. Each file brings the ones that it is made of.

| File in `system/ui/` | What is in it | Reference |
|---|---|---|
| `window.xpr`, `canvas.xpr` | windows, drawing, timers | [Windows](api-forms-window.html), [Canvas](api-forms-drawing.html) |
| `widget.xpr`, `style.xpr` | what all controls have, and themes | [Every control](api-forms-widget.html) |
| `layout.xpr`, `controls.xpr`, `icons.xpr` | rows and columns, text, buttons, sliders | [Basic controls](api-forms-controls.html) |
| `text.xpr`, `fields.xpr` | one line, several lines, numbers, selections | [Fields](api-forms-fields.html) |
| `command.xpr`, `popup.xpr`, `tray.xpr` | menus, keys, dialogs, the icon beside the clock | [Menus and dialogs](api-forms-menus.html) |
| `list.xpr`, `table.xpr`, `tree.xpr` | many rows | [Lists, trees and tables](api-forms-lists.html) |
| `tabs.xpr`, `frame.xpr` | pages, panels that can be dragged, a title bar of your own | [Tabs and docking](api-forms-tabs.html) |
| `files.xpr`, `disk.xpr` | dialogs and controls for files | [Files](api-forms-files.html) |
| `editor.xpr`, `document.xpr`, `log.xpr` | source code, and output | [The editor](api-forms-editor.html) |
| `image.xpr`, `world.xpr` | pictures, and surfaces that move and zoom | [Canvas and images](api-forms-drawing.html) |
| `chart.xpr`, `rich.xpr` | | [Charts and rich text](api-forms-charts.html) |
| `job.xpr`, `program.xpr` | work in the background | [Jobs and programs](api-forms-work.html) |

## How to read the reference

- **The function comes first**, and then the class of what it gives you: `Button(..)` and `TButton`. You need the name of the class for a variable without a value, or for a parameter.
- **A class has what its parent has.** `TButton(TWidget)` has all of [what every control has](api-forms-widget.html).
- **A method that returns its own class** can be chained.
- **Without an explanation** is what its name already says.
- **`TUIJob` is `lambda()`**, and the other types that end in `Proc` are lambdas too, with these parameters:

| Type | | Type | |
|---|---|---|---|
| `TUIJob` | `lambda()` | `TInputProc` | `lambda(TInputEvent)` |
| `TBoolProc` | `lambda(Bool)` | `TPaintProc` | `lambda(TCanvas)` |
| `TNumberProc` | `lambda(Double)` | `TColorProc` | `lambda(TColor)` |
| `TTextProc` | `lambda(String)` | `TCloseProc` | `lambda(): Bool` |
| `TIndexProc` | `lambda(Int)` | `TErrorProc` | `lambda(Exception)` |
| `TPathProc` | `lambda(String)` | `TNodeProc` | `lambda(TNode)` |
| `TRowText` | `lambda(Int): String` | `TCellText` | `lambda(Int, Int): String` |

The pages are made from the comments in the sources of Express.
