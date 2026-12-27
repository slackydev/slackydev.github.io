# Threads

`ThreadSpawn` runs a function in a thread of its own, and `ThreadJoin` waits until it is done:

```pascal run
var results: array[2] of Int

func Work(index, limit: Int)
  var sum := 0
  for (var i := 1; i <= limit; i += 1) do sum += i
  ref results
  results[index] := sum

var a := ThreadSpawn(Work, 0, 1000)
var b := ThreadSpawn(Work, 1, 2000)
ThreadJoin(a)
ThreadJoin(b)
print results[0], results[1]
```

```output
500500 2001000
```

A lambda works as well: `ThreadSpawn(lambda() ..)`. It keeps what it uses alive.

## When two threads use the same thing

`x += 1` in two threads loses some of the additions. Atomic functions do not:

```pascal run
var hits: Int32

func Count()
  ref hits
  for (var i := 0; i < 1000; i += 1) do AtomicAdd(hits, 1)

var a := ThreadSpawn(Count)
var b := ThreadSpawn(Count)
ThreadJoin(a)
ThreadJoin(b)
print hits
```

```output
2000
```

They work for numbers, `Bool`, enums and pointers. All of them are in the [reference](api-builtin.html#threads-and-atomics). Use `AtomicLoad(x)` for a variable that another thread changes while you wait for it, because compiled code may keep a plain `x` in a register.

**Strings, arrays and objects need a lock**, so that one thread at a time gets at them:

```pascal run
var lock: TCriticalSection
lock := lock.Create()
var log: array of String

func Add(name: String)
  ref log
  lock.Lock()
  try
    log += name
  finally
    lock.Unlock()

var a := ThreadSpawn(Add, 'one')
var b := ThreadSpawn(Add, 'two')
ThreadJoin(a)
ThreadJoin(b)
print log.Len()
lock.Destroy()
```

```output
2
```

## Wait for another thread

A `TSignal` lets a thread sleep until another one wakes it. It uses no processor time meanwhile.

```pascal run
import 'system/threading.xpr' as *

var found := new TSignal()
var answer := 0
var t := ThreadSpawn(lambda()
  Sleep(20)
  answer := 42
  found.Signal())

if found.Wait(5000) then print answer      // False after five seconds
ThreadJoin(t)
```

```output
42
```

One `Signal` lets one `Wait` through. With `new TSignal(True)`, all go through until `Reset()`.

## A thread as a class

```pascal run
import 'system/threading.xpr' as *

type TSummer = class(TThread)
  var Total: Int
  @override
  func Execute()
    for (var i := 1; i <= 100; i += 1) do self.Total += i

var t := new TSummer(True)      // True: it does not start by itself
t.Start()
t.Join()
print t.Total
```

```output
5050
```

In a program with windows, a [job](forms-work.html) is usually the better choice. It reports how far it is, can be cancelled, and gives its result to the window. More is in the reference for [threading](api-threading.html).
