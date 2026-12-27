# Make an executable

`main --build` turns a script into a program that runs by itself. It is native code all through. There is no interpreter in it, it needs no other file, and a small one is about half a megabyte.

It works on 64-bit Windows and on x86-64 Linux, and makes a program for the system it runs on. To get both, build on both.

## Once: compile the runtime

```bash
lazbuild compiler/backends/native_x64/xprstub.lpi
```

Every executable starts with a copy of this runtime. **Compile it again whenever you update Express**, together with `main`, so that the two fit together.

## Then: build

```bash
./main64 --build=hello hello.xpr
./hello
```

On Windows, give the file its extension: `--build=hello.exe`.

If you pass the finished program to somebody, they need only that file. A program with windows needs X11, cairo and Pango on Linux, which every desktop has. Libraries that your script loads itself have to be there as well.

## Console and icon on Windows

A program that uses `system/ui.xpr` opens no console on Windows. All others do. A line at the top of the script changes that:

```pascal
{$apptype gui}         // no console
{$apptype console}     // a console, for a program with windows too
{$appicon tool.ico}    // the picture of the program, and of its windows
```

- **What a program without a console prints** goes to the terminal or the pipe that it was started from. Without one, it goes nowhere.
- **An error that nobody handles** is shown in a message box there.
- **The path of the icon** is seen from the folder of the script. `main --icon=tool.ico --build=tool.exe tool.xpr` gives one from the command line instead.

Linux ignores these lines.

## What works in one

Threads, libraries, callbacks and windows all work as they do when the script is run. These do not:

- **Functions and types of a host.** What an [embedding program](embedding.html) adds to its scripts is not in an executable.
- **Compiling Express itself.** An editor that is an executable, for example, has to start `main` to run a script.

`{$ifdef EXECUTABLE}` tells the two apart:

```pascal run
{$ifdef EXECUTABLE}
print 'I am a program of my own'
{$else}
print 'I am run by main'
{$endif}
```

```output
I am run by main
```

A larger one to try is the editor for scripts:

```bash
./main64 --build=simba examples/simba.xpr
```

Leave the result beside `main`, because it runs scripts with that.

## Problems

| You see | Do this |
|---|---|
| `The runtime of executables, xprstub-…, is not there` | compile `xprstub.lpi` as above |
| `… is not an .ico file` | a renamed png is not enough. Save the picture as an icon |
| `Cannot replace …` | the program is still running. Close it, and build again |
| `this needs the 64-bit x86 version` | executables can't be made by a 32-bit or ARM build of Express |

The runtime is looked for beside `main` first, and then in `compiler/backends/native_x64/bin`.
