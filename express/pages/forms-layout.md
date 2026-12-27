# Layout and style

## Place controls

```pascal shot=layout
import 'system/ui.xpr' as *

var win := Window('Layout', 500, 300)
win.Content(Column([
  Row([Text('Name').Style('heading'), Spacer(), Button('Edit')]),
  Grid(2, [
    Text('Volume'), Slider(0, 100, 50),
    Text('Name'),   Input('one').Grow()
  ]),
  Memo('As high as there is room').Grow()
]))
win.Run()
```

![Rows, a grid and a field that grows](img/layout.png)

| | |
|---|---|
| `Row([..])`, `Column([..])` | beside and below each other |
| `Grid(columns, [..])` | columns that are as wide as their widest |
| `Wrap([..])` | a row that goes on below when it is full |
| `Stack([..])` | on top of each other |
| `Scroll(content)` | scrolls what is larger |
| `Spacer()` | takes the room that is left |
| `Group(title, [..])` | a box with a title |

A control is as large as what is in it. `.Grow()` lets it take the room that is left, and `.Grow(2)` twice as much as one with `.Grow()`.

A size is given in the style: `.Css('width: 220')`. Sizes are logical, so they look the same on a screen with 150%.

## Themes

Controls get their look from a theme. A window without any style of your own looks finished, in the dark and the light one. The dark one is the default, and `UseTheme('light')` changes it at any time.

`Style` puts names on a control, as classes do in CSS. `Css` changes that one control:

```pascal shot=style
import 'system/ui.xpr' as *

AddTheme('mine', '
  .card           { back: panel; radius: 10; pad: 14; transition: back 120ms; }
  .card:hover     { back: mix(panel, text, 8%); }
  .side           { width: 160; }
  @when window.width < 500 { .side { width: 60; } }
')

var win := Window('Style', 600, 220)
win.Content(Row([
  Column([Text('Side').Style('muted')]).Style('side'),
  Column([
    Text('A card').Style('heading'),
    Text('It gets lighter under the mouse.').Css('color: accent'),
    Row([Button('Edit'), Button('Delete').Style('danger')])
  ]).Style('card').Grow()
]))
win.Run()
```

![A card with a style of its own](img/style.png)

**Press F12 in any window** to open the inspector. Point at a control, and you see its size and which rule gave it which look.

### Rules

A rule starts with what it is for:

| | |
|---|---|
| `button` | a kind of control |
| `.card` | a name that was given with `Style` |
| `button.card` | both |
| `.card:hover` | in a state: `hover`, `focus`, `active`, `disabled`, `checked`, `selected` |
| `.card .title` | inside of another one |
| `@when window.width < 500 { .. }` | only then |

The later rule wins, and `Css` wins over all of them.

### What can be set

| | |
|---|---|
| Size | `width`, `height`, `min-width`, `max-width`, `min-height`, `max-height`, `pad`, `gap`, `align` |
| Surface | `back`, `border` and its sides, `radius`, `shadow`, `outline`, `opacity` |
| Text | `color`, `font`, `bold`, `italic`, `underline`, `strike`, `line-height`, `wrap` |
| Behaviour | `cursor`, `move`, `transition` |

### Colours

- Names of the theme: `bg`, `panel`, `text`, `muted`, `line`, `accent`, `danger` and others.
- `#4C8DFF`, or `#4C8DFF80` with transparency.
- `mix(a, b, 20%)` and `fade(a, 50%)`.
- For a background also `gradient(180, a, b)`, or a picture: `panel image("bg.jpg") cover`.

In a string of your script, write `accent` and not `$accent`, which would be [a variable of the script](language.html#strings). In a file, both are right.

### A theme in a file

`LoadTheme('my.css', True)` reads a file, and reads it again each time you save it, so you can watch what you change. A mistake is reported with its line, and the look from before stays.

A theme of three lines, setting `$bg`, `$text` and `$accent`, recolours everything.

## Larger text

`TextScale(1.2)` makes all text of the program a fifth larger, and the rows of lists with it.
