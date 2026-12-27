# Methods of arrays, enums and sets

They need no import. `T` is the type of the items.

```pascal run
var a := [5, 3, 9, 1]
print a.Sorted(), a.Reversed(), a.Slice(1, 3), a.Slice(0, 4, 2)
print a.Sum(), a.Min(), a.Max(), a.Mean(), a.Median()
print a.IndexOf(9), a.Contains(7), a.First(), a.Last()

a.Insert(1, 100)        // before item 1
a.Remove(9)             // the first 9
a.Delete(0)             // item 0
print a
print a.Pop()
print a
```

```output
[1, 3, 5, 9] [1, 9, 3, 5] [3, 9] [5, 9]
18 1 9 4.5 4
2 False 5 1
[100, 3, 1]
1
[100, 3]
```

## Size

| | |
|---|---|
| `Len()`, `Length()` | how many there are |
| `High()`, `Low()` | the last index, which is -1 if it is empty, and the first |
| `SetLen(n)` | makes it longer or shorter. New items are empty |
| `IsEmpty()`, `Clear()` | |

## Change

| | |
|---|---|
| `Append(x)` | the same as `a += x` |
| `Pop(): T` | takes the last one out |
| `Insert(index, x)` | |
| `Delete(index)` | |
| `DeleteRange(first, last)` | both included |
| `Remove(x)` | the first that is equal |
| `Reverse()`, `Sort()` | the array itself. `Reversed()` and `Sorted()` give a new one |

## Take parts

| | |
|---|---|
| `Copy()` | an array of its own |
| `Slice(start, stop)` | without `stop`. `a[start..stop]` is the same |
| `Slice(start, stop, step)` | negative numbers count from the end |
| `CopyRange(first, last)` | with both |
| `Concat(b)` | both arrays in a new one |
| `First()`, `Last()`, `Random()` | |

## Find

| | |
|---|---|
| `Contains(x): Bool` | |
| `IndexOf(x)` | -1 if there is none |
| `IndicesOf(x)` | all places |
| `Equals(b): Bool` | |

## Sort

```pascal run
var a := [3, 1, 2]
a.Sort()
print a

a.Sort(lambda(ref a, b: Int): Int       // less than 0: a comes first
  return b - a)
print a

print ['x', 'y', 'z'].Sorted([3, 1, 2]) // by these numbers
```

```output
[1, 2, 3]
[3, 2, 1]
['y', 'z', 'x']
```

Strings can be compared only [with `uses SysUtils`](language.html#strings), so sorting them needs it as well:

```pascal run
uses SysUtils
print ['pear', 'apple'].Sorted()
```

```output
['apple', 'pear']
```

## Numbers

| | |
|---|---|
| `Sum()`, `Mean()`, `Median()` | |
| `Min()`, `Max()` | |
| `Mode()` | the most frequent one |
| `Variance()`, `StdDev()` | of all items: divided by how many there are |

## As sets of values

```pascal run
print [1, 2, 2, 3].Unique(), [1, 2, 3].Difference([2])
print [1, 2].SymDifference([2, 3]), [1, 2].Intersection([2, 3])
```

```output
[1, 2, 3] [1, 3]
[1, 3] [2]
```

| | |
|---|---|
| `Unique()` | each value once, in order |
| `Difference(b)` | in this one, and not in `b` |
| `SymDifference(b)` | in only one of the two |
| `Intersection(b)` | in both |

## Enums and sets

```pascal run
type EDay = enum(Mon, Tue, Wed)
var days: set of EDay := [EDay.Mon]
days.Include(EDay.Wed)
days.Exclude(EDay.Mon)
print days, days.Contains(EDay.Wed), days.ToArray()
print EDay.Mon.Next(), EDay.Wed.Prev(), EDay.Tue.ToStr()
```

```output
[Wed] True [Wed]
Tue Tue Tue
```

| | |
|---|---|
| `e.Next()`, `e.Prev()` | the one after it, and before it |
| `e.ToStr()` | its name |
| `s.Include(e)`, `s.Exclude(e)`, `s.Contains(e)` | |
| `s.ToArray()` | |
