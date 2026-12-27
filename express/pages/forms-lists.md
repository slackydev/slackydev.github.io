# Lists, trees and tables

Only the rows that can be seen exist, so a million rows cost no more than twenty.

```pascal shot=lists
import 'system/ui.xpr' as *

type
  TFriend = class
    var Name: String
    var Age: Int
    constructor Create(name: String; age: Int)
      self.Name := name
      self.Age  := age
  TFriends = specialize TList<TFriend>

var win := Window('Friends', 760, 260)
var all := [new TFriend('Ada', 36), new TFriend('Niklaus', 90)]

// a list of text
var names := List(['one', 'two', 'three']).OnPick(lambda(i: Int)
  win.Toast('Row ' + i.ToStr()))

// a list where a row is what you like
var friends := new TFriends(all, lambda(f: TFriend): TWidget
  return Row([Icon('user'), Text(f.Name).Grow(), Text(f.Age.ToStr()).Style('muted')]).Css('pad: 5 8'))

// a table asks for each cell when it is seen
var table := Table(['Name', 'Age'])
table.Cells(all.Len(), lambda(row, col: Int): String
  return if(col = 0) all[row].Name else all[row].Age.ToStr())
table.Sortable()

var tree := Tree([Node('Fruit', [Node('Apple'), Node('Pear')]), Node('Bread')])

win.Content(Row([names.Grow(), friends.Grow(), table.Grow(2), tree.Grow()]).Css('align: stretch'))
win.Run()
```

![A list of text, a list of rows, a table and a tree](img/lists.png)

## Lists

| | |
|---|---|
| `.OnPick(f)`, `.OnOpen(f)` | a row is chosen, or opened by a double click or Enter |
| `.Many()` | the user can pick several |
| `.WhenEmpty(text)` | what is shown when there is nothing |
| `friends.Append(x)` | adds a row |
| `friends.Update(items)` | compares with what was there, and keeps the place |
| `.StickToEnd()` | follows new rows, as a chat does |

Rows of a `TList` can differ in height.

## Tables

- `.Sortable()` sorts by a click on a title. `.Values(f)` has it sort by numbers instead of text.
- `.OnEdit(lambda(row, col: Int; s: String): Bool ..)` makes the cells editable. Return whether you take the text.
- `.CellStyles(f)` gives cells names of the theme, for colours.
- Ctrl+C and Ctrl+V exchange cells with a spreadsheet.

## Trees

`Node(title, [..])` can also be filled the first time it is opened. `FileTree(path, '*.xpr')` does that with folders, and its `Search(text)` looks for files in them.

Members: [lists, trees and tables](api-forms-lists.html).
