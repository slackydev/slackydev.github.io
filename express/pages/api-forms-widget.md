# What every control has

These work on every control, and return it, so they can be chained. `T` is the class of the control.

```api system/ui/widget.xpr
T.Style T.Css T.Named T.Grow T.Hidden T.Disabled T.FadeIn T.OnClick T.Tip T.ContextMenu T.MenuFrom T.DragsTheWindow
```

```api system/ui/image.xpr
T.BackImage
```

## Themes

```api system/ui/widget.xpr
UseTheme LoadTheme AddTheme TextScale
```

## The class

You need most of this only for [a control of your own](forms-custom.html#a-control-of-your-own).

```api system/ui/widget.xpr
TWidget +Create -ByMouse -Veil -Nudge -BackArt -SpokenId -Through -ChildBlur -TakesWidth -CommandChanged -CommandsChanged -SetMenu -Greedy -Wants -Restyle -Unmeasure -UnmeasureAll -Stage -MustTouch -Drop -Attach -Detach -Free -Disable -AddTimer -SetAppear -Appear -CursorNow -Uncover -SetClick -DragsWindow -SetCss -SpokenPart -MenuPlace -KidScale
```

```api system/ui/style.xpr
EState
```

```api system/ui/base.xpr
TSpoken
```
