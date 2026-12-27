# Calling libraries

A function of a library, a DLL or an `.so`, is declared with `@native` and called as any other:

```pascal
@native('kernel32.dll::GetTickCount')
func TickCount(): UInt32; stdcall

print TickCount()
```

```pascal run
@native('libc.so.6::strlen')
func strlen(s: Pointer): Int; cdecl

var s := 'hello'
print strlen(addr(s[0]))
```

```output
5
```

The part in front of `::` is the file, and the part behind it is the name in it. The types have to be the ones that the library uses. Getting them wrong gives wrong values or a crash, not a message.

| C | Express |
|---|---|
| `int`, `unsigned` | `Int32`, `UInt32` |
| `long long`, `int64_t` | `Int64` |
| `size_t` | `UInt` |
| `float`, `double` | `Single`, `Double` |
| `char*` | `Pointer`, from `addr(s[0])` |
| `T*` for a result | `ref x: T`, or `^T` |
| `void*`, a handle | `Pointer` |

**Calling conventions** go behind the header: `cdecl`, `stdcall` for the Windows API, `register`, `ms_cdecl`, `sysv` and so on. In 64-bit programs it rarely matters.

**Text for Windows** is UTF-16. Assign a `String` to a `UnicodeString` to convert it, and `UTF16ToStr(p, count)` reads one that comes back, with a count of -1 for text that ends in a zero.

A library can also be loaded while the script runs, with `LoadLib`, `GetProc` and `FreeLib`.

## Functions that a library calls

Give the function a calling convention, and it can be passed on by its name:

```pascal run
type PInt32 = ^Int32

@native('libc.so.6::qsort')
func qsort(base: Pointer; count, size: Int; cmp: func(PInt32, PInt32): Int32; cdecl); cdecl

func Compare(a, b: PInt32): Int32; cdecl => a^ - b^

var list: array of Int32 = [5, 3, 9]
qsort(addr(list[0]), list.Len(), SizeOf(Int32), Compare)
print list
```

```output
[3, 5, 9]
```

On Windows the same function is in `msvcrt.dll`.

A lambda that uses variables around it needs `create_callback`, and `free_callback` when the library no longer has it:

```pascal
@native('user32.dll::EnumWindows')
func EnumWindows(callback: Pointer; param: Int): Int32; stdcall

var count := 0
var cb := create_callback(
  lambda(window: Pointer; param: Int): Int32
    count += 1
    return 1
)
EnumWindows(cb, 0)
free_callback(cb)
print count
```

**An error in a callback** can't pass through the library. The library gets a zero and goes on, and the error is raised once its function has returned to your script.

## Functions that wait

Write `@waits` below `@native` for a function that sleeps for long, such as one that waits for a message or for data. Other threads can then clean up memory while it does.

## A library written in Free Pascal

Strings and arrays can be exchanged with an FPC library if both use the same memory manager. Give it yours before anything else, with a function that the library has for it:

```pascal
@native('mylib.dll::SetMemManager')
func SetMemManager(manager: TMemoryManager)

SetMemManager(GetMemoryManager())
```
