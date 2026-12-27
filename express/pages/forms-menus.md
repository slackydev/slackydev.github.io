# Menus and dialogs

## Commands

A command is something that the program can do. Buttons, menu items and keys made from one all follow it:

```pascal shot=commands
import 'system/ui.xpr' as *

var win := Window('Commands', 500, 200)

var save := Command('Save', 'Ctrl+S', lambda()
  win.Toast('Saved')).Icon('save')
var quit := Command('Quit', 'Ctrl+Q', addr(win.AskToClose))

win.Menu([
  SubMenu('File', [save, Separator(), quit]),
  SubMenu('Help', [Command('About', lambda()
    Alert('A small program'))])
])
win.Content(Column([
  Text('The button, the menu and Ctrl+S do the same.'),
  Row([Button(save)]).ContextMenu([save])
]))
win.Run()
```

![A window with a menu](img/commands.png)

- `save.Enabled := False` turns it off everywhere at once: the button, the menu items and the keys.
- `Checkable(True)` gives it a mark.
- `SubMenu('Recent', []).Fill(f)` asks `f` for its items each time it opens.
- `win.Shortcuts([..])` is for keys without a menu.
- On macOS, `Ctrl` in a shortcut is the Command key.

## Ask the user

| | |
|---|---|
| `Alert(text)` | says something |
| `Confirm(text)` | `True` for OK |
| `Choose(text, ['Save', 'Throw away', 'Cancel'])` | the caption of the button |
| `Prompt(text, s)` | `True` for OK, and `s` is what was typed |
| `OpenFile(title, 'Pictures\|*.png;*.jpg')` | the path, or `''` |
| `SaveFile(title, filter)`, `ChooseFolder(title)` | the same |
| `win.Toast(text)` | a message that goes away by itself |

They wait for the answer, and the windows go on meanwhile. Any thread can ask.

```pascal
win.OnClose(lambda(): Bool
  return Confirm('Close without saving?'))
```

## A dialog of your own

```pascal
var name := Input()
if Dialog('New file', Column([Text('Name'), name]), ['Cancel', 'OK']).Show() = 'OK' then
  CreateIt(name.Text)
```

`Show` returns the caption of the button.

## Beside the clock

```pascal
var tray := TrayIcon('bell', 'My program', [open, Separator(), quit])
tray.OnClick(addr(win.Show))
tray.Message('Done', 'The file is ready')
```

`Notify(title, text)` shows a notice of the system without an icon. GNOME shows icons beside the clock only with an extension.
