# Thread classes

[Threads](threads.html) explains how to use them. The functions `ThreadSpawn` and `Atomic…` need no import, and are with the [built-in functions](api-builtin.html#threads-and-atomics).

```pascal run
import 'system/threading.xpr' as *

var sum := new TAtomic<Int32>(0)
var ready := new TSignal()

ThreadSpawn(lambda()
  for (var i := 1; i <= 10; i += 1) do sum.Add(i)
  ready.Signal())
ready.Wait()
print sum.Load()
```

```output
55
```

```api system/threading.xpr
TThread +Create -Free
TAtomic +Create
TSignal +Create
RunOnMainThread
```
