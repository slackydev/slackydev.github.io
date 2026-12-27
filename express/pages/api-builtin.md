# Built-in functions

These are there in every script, without an import. More of them, such as `Trim`, `Pos` and `StringReplace`, are in [the units of FPC](api-rtl.html).

## Strings and conversion

```pascal run
print Uppercase('abc'), Capitalize('hello world'), Ord('A'), Chr(66)
print IntToHex(255, 4), FormatFloat('0.00', 3.14159), FormatInt('%.5d', 42)
print StrToInt('12') + 1, StrToInt('x', -1), StrToFloat('2.5')
```

```output
ABC Hello World 65 'B'
00FF 3.14 00042
13 -1 2.5
```

| | |
|---|---|
| `x.ToStr(): String` | any value as text |
| `IntToStr(i)`, `UIntToStr(u)`, `FloatToStr(f)`, `PtrToStr(p)` | the same for one type |
| `StrToInt(s): Int` | 0 if it is not a number |
| `StrToInt(s, default): Int`, `StrToIntDef(s, default)` | the default if it is not a number |
| `StrToInt64(s)`, `StrToInt64Def(s, default)` | |
| `StrToFloat(s): Double`, `StrToFloat(s, default)` | |
| `IntToHex(i, digits): String` | at least so many digits |
| `Ord(c): Int`, `Chr(i): Char` | the number of a character, and back |
| `Lowercase(s)`, `Uppercase(s)`, `Capitalize(s)` | |
| `FormatInt(fmt, i)`, `FormatFloat(fmt, f)`, `FormatString(fmt, s)` | `%d`, `%.5d`, `%s` as in FPC's `Format`, or `0.00` for a float |
| `ToUTF16(s)`, `ToUTF8(s)`, `UTF16ToStr(..)` | for libraries that want 16-bit text |

A string has these as methods: `Len()`, `High()`, `Slice(start, stop)`, and `IndexOf(c)` for one character. `uses SysUtils` gives it many more, such as `Split`, `Replace` and `Contains`.

## Mathematics

```pascal run
print Round(2.567, 2), Round(2.5), Round(3.5)
print Trunc(-2.7), Floor(-2.7), Ceil(2.1)
print Power(2, 10), Sqrt(2.0), Max(3, 7)
```

```output
2.57 2 4
-2 -3 3
1024 1.4142135623731 7
```

| | |
|---|---|
| `Round(x): Int64` | a half goes to the even number |
| `Round(x, digits): Double` | so many digits behind the point |
| `Trunc(x)`, `Floor(x)`, `Ceil(x)` | towards zero, down, up |
| `Frac(x)` | what is behind the point |
| `Abs(x)`, `Min(a, b)`, `Max(a, b)` | |
| `Inc(x)`, `Inc(x, n)`, `Dec(x)`, `Dec(x, n)` | `x += n`. A typed pointer goes on by whole items |
| `Sqrt(x)`, `Power(b, e)`, `Exp(x)`, `Ln(x)` | |
| `Sin`, `Cos`, `Tan`, `ArcSin`, `ArcCos`, `ArcTan` | in radians |
| `ArcTan2(y, x)` | the angle of a direction |
| `PI`, `Euler` | |

## Random numbers

| | |
|---|---|
| `Random(): Double` | from 0 up to 1, without 1 |
| `Random(min, max): Int64`, `RandInt(min, max)` | a whole number, both included |
| `RandSeed` | set it, and the same numbers come again |

## Time

```pascal run
var d := EncodeDate(2026, 12, 27) + EncodeTime(14, 5, 0, 0)
print FormatDateTime('yyyy-mm-dd hh:nn', d)

var y, m, day: Int
DecodeDate(d, y, m, day)
print y, m, day
```

```output
2026-12-27 14:05
2026 12 27
```

| | |
|---|---|
| `Now()`, `Date()`, `Time(): Double` | a date is a number of days, and the time is its fraction |
| `EncodeDate(y, m, d)`, `EncodeTime(h, m, s, ms)` | make one |
| `DecodeDate(d, y, m, day)`, `DecodeTime(d, h, m, s, ms)` | take one apart |
| `FormatDateTime(fmt, d): String` | `yyyy mm dd hh nn ss`. Minutes are `nn` |
| `UnixTime()`, `DateTimeToUnix(d)`, `UnixToDateTime(u)` | seconds since 1970 |
| `MarkTime(): Double` | milliseconds with fractions, to measure with |
| `GetTickCount(): Int64` | milliseconds |
| `Sleep(ms)` | waits |

## Files

```pascal run
WriteFile('note.txt', 'one')
AppendFile('note.txt', ', two')
print ReadFile('note.txt'), GetFileSize('note.txt')
print ExtractFileName('/a/b.txt'), ExtractFileExt('/a/b.txt'), ExtractFilePath('/a/b.txt')
print DeleteFile('note.txt'), FileExists('note.txt')
```

```output
one, two 8
b.txt .txt /a/
True False
```

| | |
|---|---|
| `ReadFile(path): String` | all of it |
| `WriteFile(path, s)`, `AppendFile(path, s): Bool` | `False` if it did not work |
| `FileExists(path)`, `DirectoryExists(path)` | |
| `DeleteFile(path): Bool`, `GetFileSize(path): Int64` | |
| `ExtractFilePath`, `ExtractFileName`, `ExtractFileExt` | parts of a path |

For streams, folders and more, see [`SysUtils` and `Classes`](api-rtl.html).

## Types and values

| | |
|---|---|
| `SizeOf(T)` | bytes of a type or a variable |
| `Default(T)` | the empty value of a type |
| `TypeInfo(T)` | a pointer to what is known of a type |
| `Addr(x)` | the address of a variable, or a method as a value |
| `Assert(condition, message)` | raises [`EAssertion`](errors.html) when assertions are on |
| `Halt()` | ends the script |

## Threads and atomics

[Threads](threads.html) explains them.

| | |
|---|---|
| `ThreadSpawn(f): Int` | runs a lambda in a new thread, and gives its handle |
| `ThreadJoin(h)` | waits until it ends |
| `ThreadSuspend(h)`, `ThreadResume(h)`, `ThreadClose(h)` | |
| `GetThreadID(): UInt64` | the thread that asks |
| `TCriticalSection` | a lock: `Create`, `Lock`, `TryLock`, `Unlock`, `Destroy` |

Atomic functions change a variable that several threads use, without a lock. They take numbers, `Bool`, `Char`, enums and pointers, and not strings, arrays or objects.

| | |
|---|---|
| `AtomicLoad(x)`, `AtomicStore(x, v)` | read and write |
| `AtomicExchange(x, v)` | writes, and gives what was there |
| `AtomicCAS(x, old, v): Bool` | writes if `old` is there, and says whether it did |
| `AtomicAdd(x, n)`, `AtomicSub(x, n)` | change `x`, and give the new value |
| `AtomicMin`, `AtomicMax`, `AtomicAnd`, `AtomicOr`, `AtomicXor` | the same |

FPC's `InterlockedIncrement` and the others of its kind are there as well. They work as in FPC.

## Memory and libraries

[Libraries](ffi.html) explains these.

| | |
|---|---|
| `GetMem(n)`, `AllocMem(n)`, `ReAllocMem(p, n)`, `FreeMem(p)` | `AllocMem` fills it with zeros |
| `Move(source, dest, n)`, `FillByte(x, n, value)` | with variables, as in Pascal |
| `LoadLib(name)`, `GetProc(lib, name)`, `FreeLib(lib)` | a library at runtime |
| `create_callback(f)`, `free_callback(p)` | a function of yours for a library to call |

## Sockets and serial ports

The functions that begin with `fp`, such as `fpSocket`, `fpConnect`, `fpSend` and `fpRecv`, are those of FPC's `Sockets`. `SerOpen`, `SerRead` and the others with `Ser` are those of its `Serial`. `uses Sockets` and `uses Serial` give you their types and constants.
