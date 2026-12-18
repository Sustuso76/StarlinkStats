; Shared layout for one StarlinkStats module (big value, title, 15-min graph).
; The including skin defines: Title, Unit, ValueMeasure, GraphMeasure,
; MaxLabelMeasure, BgH.
; Requires Styles.inc.

; ---------------------------------------------------------------- meters

[MeterBg]
Meter=Shape
Shape=Rectangle 0,0,#SkinW#,#BgH#,14 | Fill Color #ColorBg# | StrokeWidth 0

[MeterValue]
Meter=String
MeterStyle=sBig
MeasureName=#ValueMeasure#
X=16
Y=10
Text=%1 #Unit#

[MeterTitle]
Meter=String
MeterStyle=sTitle
X=18
Y=54
Text=#Title#

[MeterStatus]
Meter=String
MeterStyle=sAxis
FontSize=10
FontColor=#ColorText#
StringAlign=Right
X=(#SkinW#-18)
Y=16
Text=#StatusText#
DynamicVariables=1

[MeterDot]
Meter=Shape
Shape=Ellipse 4,4,4 | Fill Color #DotColor# | StrokeWidth 0
X=([MeterStatus:X]-14)
Y=23
DynamicVariables=1

[MeterGridTop]
Meter=Shape
MeterStyle=sGrid
Y=94

[MeterGridBottom]
Meter=Shape
MeterStyle=sGrid
Y=(94+#GraphH#)

[MeterGraph]
Meter=Line
MeasureName=#GraphMeasure#
X=#GraphX#
Y=94
W=#GraphW#
H=#GraphH#
LineColor=#ColorLine#
LineWidth=1.5
AntiAlias=1
; one point every 3 s -> 300 points = 15 min (matches GRAPH_STEP in the poller)
UpdateDivider=3

[MeterMax]
Meter=String
MeterStyle=sAxis
MeasureName=#MaxLabelMeasure#
StringAlign=RightCenter
X=(#GraphX#-8)
Y=94
Text=%1 #Unit#

[MeterZero]
Meter=String
MeterStyle=sAxis
StringAlign=RightCenter
X=(#GraphX#-8)
Y=(94+#GraphH#)
Text=0 #Unit#

[MeterT0]
Meter=String
MeterStyle=sAxis
MeasureName=mT0
X=#GraphX#
Y=(98+#GraphH#)

[MeterT1]
Meter=String
MeterStyle=sAxis
MeasureName=mT1
StringAlign=Center
X=(#GraphX#+#GraphW#/2)
Y=(98+#GraphH#)

[MeterT2]
Meter=String
MeterStyle=sAxis
MeasureName=mT2
StringAlign=Right
X=(#GraphX#+#GraphW#)
Y=(98+#GraphH#)
