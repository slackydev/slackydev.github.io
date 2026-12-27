# Basic controls

[Controls](forms-controls.html) shows how they look.

## Text and buttons

```api system/ui/controls.xpr
Text TText -LinesFor
Button TButton
IconButton
Check TCheck
Slider TSlider -Move -MoveTo
Group Divider
```

## Icons

```api system/ui/icons.xpr
Icon TIcon
AddIcon HasIcon IconNames DrawIcon SvgPath
```

## Layout

```api system/ui/layout.xpr
Row Column Grid Stack Wrap Spacer
Scroll TScroller -PlaceBars -Drag -ScrollInput -Extent -Margin -Header -BarX
```
