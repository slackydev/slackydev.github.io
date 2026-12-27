# Maps, heaps and buffers

These come from Simba. They are records: a variable of one is empty and ready, and there is nothing to create. Scripts in [`{$mode lape}`](pascal.html#lape) have them without an import.

```pascal run
import 'system/containers.pas' as *

type
  TNames   = specialize TStringMap<Int>
  TNearest = specialize THeap<Double>

var names: TNames
names.Value['Ada'] := 36
names.Value['Niklaus'] := 90
print names.Count, names.Value['ada'], names.Exists('Bob')

var heap: TNearest
heap.Push(2.5, 0)
heap.Push(0.5, 1)
print heap.Pop().Index, heap.Count
```

```output
2 36 False
1 1
```

## `TMap<K, V>` and `TStringMap<V>`

`TMap` looks at its keys one by one, and is for few of them. `TStringMap` finds strings by their hash. It does not care about capitals, unless `CaseSens` is `True`.

| | |
|---|---|
| `Value[key]` | read and write. A key that is not there gives `InvalidVal` |
| `Exists(key)`, `IndexOf(key)` | |
| `Delete(key)`, `DeleteIndex(i)`, `Clear()` | |
| `Count`, `Keys`, `Values` | |
| `KeyFromIndex[i]`, `ValueFromIndex[i]` | in the order they came |

## `THeap<V>`

Gives you the lowest value first.

| | |
|---|---|
| `Push(value, index)` | `index` is a number of yours that belongs to the value |
| `Pop()`, `Peek()` | the lowest one, with `Value` and `Index`. `Peek` leaves it there |
| `Count`, `Items`, `Clear()` | |

## `TArrayBuffer<V>`

An array that grows by more than it needs, so that adding is quick.

| | |
|---|---|
| `Add(value)`, `Add(values)` | |
| `First()`, `Last()`, `Pop()` | |
| `Count`, `Items` | `Items` can be longer than `Count` |
| `ToArray()`, `Clear()` | |
