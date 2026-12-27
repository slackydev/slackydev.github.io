# Tabs and docking

```api system/ui/tabs.xpr
Tabs TTabs -Dock -Size -TakeTab -Drag -CanMove -Bar
TTab -Tabs -Home -OnCross
Dock TDock -Home -Panel -NewTab -NewStack -Main -SetRoot -Beside -Emptied -Without -BuildAway -Build
Split SplitDown
TSplit -PartOf -BarSize -Shares -Drag -Least
```

## A title bar of your own

```api system/ui/frame.xpr
TWindow.Framed TitleBar WindowButtons
```
