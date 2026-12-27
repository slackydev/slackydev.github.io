# Lists, dictionaries and sets

`TList`, `TDictionary` and `TSet` are classes, so a variable refers to one and does not copy it.

```pascal run
import 'system/collections.xpr' as *

var ages := new TDictionary<String, Int>()
ages.Add('Ada', 36)
ages['Niklaus'] := 90
print ages['Ada'], ages.Len(), ages.ContainsKey('Bob')

var found: Int
if not ages.TryGetValue('Bob', found) then print 'no Bob'
for var name in ages.Keys do print name, ages[name]

var list := new TList<Int>()
list.Add(4)
list[0] := 5
print list[0], list.GetCount()

var seen := new TSet<Int>()
seen.Add(1)
seen.Add(1)
print seen.Len(), seen.Contains(1)
```

```output
36 2 False
no Bob
Ada 36
Niklaus 90
5 1
1 True
```

An array does most of what a list does, and needs no import. `TList` is quicker when you add many items, because it gets more room than it needs.

`system/ui.xpr` has a `TList` too, which is [a control](forms-lists.html). If you want both, give one of the imports [a name of its own](units.html#when-a-name-is-taken).

```api system/collections.xpr
TList +Create
TDictionary +Create -HashKey -Resize -IndexOf
TSet +Create
```
