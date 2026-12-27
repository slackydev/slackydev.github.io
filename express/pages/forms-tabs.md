# Tabs, docking and files

```pascal shot=dock
import 'system/ui.xpr' as *

var win := Window('Dock', 800, 420)
var pages := Tabs().Closable().Movable()
pages.Page('new.xpr', Editor('import "geometry.xpr" as *

print Area(3, 4)').Language(ExpressLanguage()).Gutter('numbers'))

var output := Log()
output.Post('Ready', 'comment')          // from any thread

win.Content(Dock()
  .Left('Files', List(['new.xpr', 'geometry.xpr', 'shapes.xpr']), 200)
  .Center(pages)
  .Bottom('Output', output, 120))
win.Run()
```

![A window with panels at its sides](img/dock.png)

The user can drag a panel by its tab to another side, onto other tabs, or out of the window, where it becomes a window of its own.

| | |
|---|---|
| `dock.Remember('layout.txt')` | keeps the arrangement in a file for the next start |
| `dock.IsShown('Output') := False` | hides a panel |
| `Split([a, b], [])`, `SplitDown([a, b], [])` | only a bar between two controls, that can be moved |

## A log

`Log()` shows lines that come from any thread. The second parameter of `Post` is a name of the theme, such as `error` or `comment`. It follows the last line until the user scrolls up.

## Files

- [`OpenFile`, `SaveFile` and `ChooseFolder`](forms-menus.html#ask-the-user) are the dialogs.
- `FileBrowser(folder, mask)` is what they are made of, as a control: folders, search, sorting, new folder, rename, delete. `OnOpen` and `OnPick` get the path, and `Selection` has all that are picked.
- **Files dropped from another program** come to `win.OnInput`, with `e.Kind = EEvent.Drop` and their paths in `e.Files`.

Members: [tabs and docking](api-forms-tabs.html), [files](api-forms-files.html).
