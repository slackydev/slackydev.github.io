# Canvas and images

## Draw

```api system/ui/canvas.xpr
TCanvas -SetClip -PX -PY -PW -RoundSteps -Depth
Font DefaultFont MeasureText
```

```api system/ui/base.xpr
RGB Fade Opacity Mix
TPath
```

## Images

```api system/ui/canvas.xpr
TImage +Create
```

```api system/ui/image.xpr
LoadImage ImageFrom ImageFromRaw LoadAnimation AnimationFrom
TImage.Save TImage.Encode TImage.ToRaw TImage.Part TImage.Resized
Picture TPicture
DrawFit PictureCache
```

## Surfaces that move and zoom

```api system/ui/world.xpr
Canvas TImageView -TellAt
TPenPoint
World TWorld
TPlane -Turned -SetPaint -SetAbove -SetSeen -PaintGround -IsPanning -Navigate
T.OnPaint T.OnPaintAbove T.OnView
```
