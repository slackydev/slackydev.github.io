# Build and run

Express is compiled with Free Pascal, and there are no ready-made downloads. The build takes less than a minute.

## What you need

- [Lazarus](https://www.lazarus-ide.org/), which brings Free Pascal with it. Express is tested with Lazarus 4.4 and FPC 3.2.4. FPC 3.2.2 with Lazarus 3.0 also builds it.
- On Linux: libffi, which most systems have. On Debian and Ubuntu this installs all of it:

```bash
sudo apt install fpc lcl-utils lcl-units libffi8
```

For [windows](forms.html) on Linux you also need X11, cairo, Pango and gdk-pixbuf. A desktop has them already.

## Build

```bash
git clone https://github.com/slackydev/Express
cd Express
lazbuild --build-mode=Release64 main.lpi
```

This gives you `main64`, or `main64.exe` on Windows. In Lazarus itself you can open `main.lpi` and choose the build mode under *Project > Project Options*.

| Build mode | Makes | For |
|---|---|---|
| `Release64` | `main64` | normal use |
| `Release32` | `main32` | 32-bit Windows |
| `Debug` | `debug` | working on Express itself. This is the default, and several times slower |

> Release64 compiles for processors with AVX2, which Intel and AMD have had since about 2013 and 2015. On an older one, change *Target processor* in the project options.

## Your first script

Save this as `hello.xpr`:

```pascal run
var name := 'world'
print 'Hello, ' + name

for (var i := 1; i <= 3; i += 1) do
  print i, i * i
```

```output
Hello, world
1 1
2 4
3 9
```

```bash
./main64 -q hello.xpr
```

**Use `-q`.** Without it, `main` prints how long compiling and running took, and waits for Enter at the end. With it you see only what the script prints. The exit code is 1 if the script has a mistake that keeps it from being compiled.

## The command line

```text
main [options] [script]
```

| Option | |
|---|---|
| `-q`, `--quiet` | shows only what the script prints |
| `-u <dir>`, `--unit-path=<dir>` | also looks for imported files in this folder. Repeat it for more |
| `-d<name>` | defines a name for `{$ifdef}` |
| `--unit-cache=<dir>` | keeps imported units compiled in this folder, so the next start is quicker |
| `--export=<dir>` | writes a unit as one `.xpu` file, to be used [without its source](units.html#units-without-their-source) |
| `--build=<file>` | makes an [executable](executables.html) of the script |
| `-p` | runs the Pascal test. Pascal files do not need it: `main -q program.pas` is enough |
| `-h`, `--help` | lists the options |

With no script at all, `main` runs its own tests.

## Where files are found

`main` looks for `system/` beside itself, so keep it in the Express folder, or copy the `system` folder along with it. You can start it from any other folder.

An [`import`](units.html) looks beside the file that has it, then in the folders of `-u`.

## Editors

`examples/simba.xpr` is a small editor for scripts, written in Express, which highlights, completes and runs them:

```bash
./main64 -q examples/simba.xpr
```

In other editors, the highlighting for Pascal or Delphi is close enough to be useful.

## When it does not work

| You see | Do this |
|---|---|
| `Cannot find unit file: system/internals.xpr` | `main` was moved away from the `system` folder. Put them side by side |
| `Can't find unit LazFileUtils` while building | build with `lazbuild`, or add the package LazUtils. Plain `fpc` does not know where Lazarus has it |
| A window opens, waits and nothing is printed | that is `main` without `-q`, which waits for Enter |
| `libffi` is reported missing when you call a library | Linux: install `libffi8`. 32-bit Windows: copy `compiler/ffi/bin/win32/libffi.dll` beside the program, as `libffi-8.dll` |
| It stops with an illegal instruction | the processor has no AVX2, see [Build](#build) |
