# Controls

```pascal shot=controls
import 'system/ui.xpr' as *

var win := Window('Controls', 560, 530)
win.Content(Column([
  Text('Settings').Style('title'),
  Group('Appearance', [
    Check('Show line numbers', True),
    Toggle('Dark theme', True),
    Radio(['Small', 'Medium', 'Large'], 1)
  ]),
  Grid(2, [
    Text('Volume'),   Slider(0, 100, 65),
    Text('Copies'),   Number(1, 99, 3),
    Text('Language'), Select(['English', 'Norsk', 'Deutsch']),
    Text('Colour'),   ColorField($4C8DFF)
  ]),
  Progress(0.4),
  Row([Spacer(), Button('Cancel'), Button('Save').Style('primary').Icon('save')])
]))
win.Run()
```

![Most of the basic controls](img/controls.png)

| | |
|---|---|
| `Text(s)` | `.Text`. Names of the theme: `title`, `heading`, `muted`, `hint`, `error` |
| `Button(caption)` | `.OnClick(f)`, `.Icon('save')`, `.IconOnly()`. Names: `primary`, `danger`, `plain` |
| `IconButton(icon, tip)` | a button that is an icon |
| `Check(text, yes)`, `Toggle(text, yes)` | `.Checked`, `.OnChange(lambda(yes: Bool) ..)` |
| `Radio(items, now)` | `.OnChange(lambda(i: Int) ..)` |
| `Slider(least, most, value)` | `.Value`, `.Step(1)`, `.OnChange(lambda(x: Double) ..)` |
| `Number(least, most, value)` | a number to type, with the arrow keys as well |
| `Select(items, now)` | one of a list. `.Selected`, `.Text` |
| `Input(text)` | one line. `.Hint(s)`, `.OnChange(f)`, `.OnEnter(f)`, `.Debounce(200)`, `.Secret()` |
| `Memo(text)` | several lines |
| `Progress(part)` | `.Value := 0.4` |
| `ColorField(color)` | a colour, and a way to choose another |
| `Icon(name)` | `IconNames()` lists them. `AddIcon(name, path)` takes the path of an SVG icon |
| `Divider()` | a line |

## What all of them have

| | |
|---|---|
| `.Style(names)`, `.Css(rules)`, `.Grow()` | [how it looks, and how large it is](forms-layout.html) |
| `.OnClick(f)` | works on everything, not only on buttons |
| `.Tip(text)` | what is said when the mouse rests on it |
| `.ContextMenu([..])` | the menu of the right button |
| `.Named(id)` | a name for `win.Find(id)` |
| `.Visible`, `.Enabled` | can be set at any time. `.Hidden()` and `.Disabled()` for the start |
| `.Focus()` | gives it the keyboard |
| `.FadeIn()` | it appears bit by bit |

## React to a change

```pascal
var volume := Text('50')

win.Content(Row([
  Slider(0, 100, 50).Step(1).OnChange(lambda(x: Double)
    volume.Text := Round(x).ToStr()),
  volume
]))
```

For a search while somebody types, `.Debounce(200)` waits until they have paused for so many milliseconds:

```pascal
Input().Hint('Search').Debounce(200).OnChange(lambda(s: String)
  Search(s))
```

## All members

See the reference for [basic controls](api-forms-controls.html), [fields](api-forms-fields.html), and [what every control has](api-forms-widget.html).
