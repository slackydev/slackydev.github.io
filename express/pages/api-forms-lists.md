# Lists, trees and tables

## All of them

These work on lists, tables and trees, and can be chained.

```api system/ui/list.xpr
T.OnPick T.OnOpen T.Many T.NoPicking T.RowHeight T.StickToEnd T.WhenEmpty
TRows -Heights -Picks -AtEnd -SetPick -SetOpen -SetEmpty -SetStick -LaySoon -Picked -Splice
```

## Lists

```api system/ui/list.xpr
List TTextList
TList +Create
Item TItem
```

## Tables

```api system/ui/table.xpr
Table
TTable -CellOf -IconOf -StyleOf -TakeOrder -IsSorting -Step -ByCells -CanSort
TTableColumn
```

## Trees

```api system/ui/tree.xpr
Tree TTree -Collect -NodeAt -RowOf -Swap
Node TNode -Depth -Up -Free
FileTree TFileTree -NodeOf -Read -CheckFolders -SameNames -Keep
```
