# Common questions

## The language

### Why is my script slow?

It is interpreted, unless `{$jit max}` stands at its top. See [Speed](performance.html).

### Why can't I compare strings with `<`, or sort them?

The order of strings comes with `SysUtils`. Write `uses SysUtils` at the top. `=` and `!=` work without it.

### Why is `7 / 2` 3?

Both numbers are integers, and then `/` divides as integers do. `7 / 2.0` is 3.5. See [Operators](language.html#operators).

### Why does a changed array show up in another variable?

`b := a` lets both see the same items. `a.Copy()` gives you your own. See [Arrays](types.html#arrays).

### Why is there no error when I read past the end of an array?

Checks are off by default. `{$rangechecks on}` turns them on. See [Checking the index](types.html#checking-the-index).

### Where is `for i := 1 to 10`?

In Express it is `for (var i := 1; i <= 10; i += 1) do`, or `for var x in list do`. [Pascal files](pascal.html) have the one of Pascal, and you can import them.

### Do I have to free objects?

No. An object goes when nothing refers to it any more. Two that refer to each other stay, unless one of them does it with a plain pointer. See [How long an object lives](classes.html#how-long-an-object-lives).

## Building and running

### It says that a file of `system` is not found

Express looks for the folder `system` beside `main`. If you moved `main`, move `system` with it. In a program of your own, give the folder with [`LibrarySearchPaths`](embedding.html).

### Can I give somebody my script without Express?

Yes, as [an executable](executables.html). On 64-bit Windows and Linux it is one file, and needs nothing else of Express.

### Why does a console open beside my program on Windows?

An older `main` or `xprstub` made it. Compile both again: a program that uses `system/ui.xpr` has none now. See [Console and icon](executables.html#console-and-icon-on-windows).

### How do I use my Pascal or Lape code?

Import the `.pas` file as you import an `.xpr` file. See [Pascal and Lape](pascal.html).

## Windows

### The window does not answer while my code works

A handler runs in the thread of the windows. Put long work into [a job](forms-work.html), or into the main body of the script.

### How do I change a control from another thread?

Set its properties as usual. Only adding and removing controls needs `win.Sync(..)`. See [The script goes on](forms.html#the-script-goes-on).

### How do I find out why a control looks as it does?

Press F12 in the window, and point at it.

### Can I use it on a server without a screen?

Drawing, `Render` and tests work without one. See [Test without a screen](forms-custom.html#test-without-a-screen).

## Something is wrong with Express itself

Tell about it at [github.com/slackydev/Express/issues](https://github.com/slackydev/Express/issues), with the shortest script that shows it.
