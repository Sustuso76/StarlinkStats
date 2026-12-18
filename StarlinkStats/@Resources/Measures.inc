; Shared measures for every StarlinkStats module.
; Starts the poller, keeps it alive (heartbeat + watchdog), and parses data.txt.


[Variables]
; Python interpreter without console window (must be on PATH, or put the full path)
PythonW=pythonw
SkinW=400
GraphX=84
GraphW=300
GraphH=70
FontFace=Segoe UI
ColorText=255,255,255,255
ColorDim=150,150,150,255
ColorLine=255,255,255,255
ColorGrid=255,255,255,35
ColorBg=0,0,0,225
ColorOk=80,200,120,255
ColorWarn=240,170,60,255
ColorBad=230,80,80,255
DotColor=120,120,120,255
StatusText=#TxtConnecting#
; Launched detached (not via RunCommand, which kills its child when the module
; that started it is unloaded). The poller stops by itself via the heartbeat.
StartPoller=["#PythonW#" "#@#starlink_poller.py"]

; ---------------------------------------------------------------- poller

; Heartbeat: while at least one module is loaded the poller keeps running
[mBeat]
Measure=Time
Format=%H%M%S
UpdateDivider=5
OnUpdateAction=[!WriteKeyValue Heartbeat "#CURRENTCONFIG#" "[mBeat]" "#@#heartbeat.ini"]
DynamicVariables=1

; Seconds since 1601 (UTC), same clock as the poller's data timestamp
[mNow]
Measure=Time
TimeZone=0
DaylightSavingTime=0

; Watchdog: (re)start the poller if data is older than 5 s.
; Extra instances exit immediately (single-instance lock).
[mAge]
Measure=Calc
Formula=mNow - mStamp
UpdateDivider=3
IfCondition=mAge > 5
IfTrueAction=#StartPoller#
IfConditionMode=1

; ---------------------------------------------------------------- data

[mData]
Measure=WebParser
URL=file://#@#data.txt
UpdateRate=1
ForceReload=1
; data.txt is UTF-8
CodePage=65001
LogSubstringErrors=0
RegExp=(?siU)^(.*)\|(.*)\|(.*)\|(.*)\|(.*)\|(.*)\|(.*)\|(.*)\|(.*)\|(.*)\|(.*)\|(.*)\|(.*)\|(.*)\|(.*)\|(.*)\|(.*)\|(.*)\|(.*)\|(.*)\|(.*)\|(.*)\|(.*)\|(.*)\|(.*)\|(.*)\|(.*)\|(.*)\|(.*)\|(.*)\|(.*)\|(.*)\|

[mOnline]
Measure=WebParser
URL=[mData]
StringIndex=1
IfCondition=mOnline = 1
IfTrueAction=[!SetVariable DotColor "80,200,120,255"][!SetVariable StatusText "#TxtOnline#"]
IfFalseAction=[!SetVariable DotColor "230,80,80,255"][!SetVariable StatusText "#TxtOffline#"]

[mDl]
Measure=WebParser
URL=[mData]
StringIndex=2

[mUl]
Measure=WebParser
URL=[mData]
StringIndex=3

[mLat]
Measure=WebParser
URL=[mData]
StringIndex=4

[mGDlRaw]
Measure=WebParser
URL=[mData]
StringIndex=5

[mGUlRaw]
Measure=WebParser
URL=[mData]
StringIndex=6

[mGLatRaw]
Measure=WebParser
URL=[mData]
StringIndex=7

[mDlMax]
Measure=WebParser
URL=[mData]
StringIndex=8

[mUlMax]
Measure=WebParser
URL=[mData]
StringIndex=9

[mLatMax]
Measure=WebParser
URL=[mData]
StringIndex=10

[mDlMaxLbl]
Measure=WebParser
URL=[mData]
StringIndex=11

[mUlMaxLbl]
Measure=WebParser
URL=[mData]
StringIndex=12

[mLatMaxLbl]
Measure=WebParser
URL=[mData]
StringIndex=13

[mT0]
Measure=WebParser
URL=[mData]
StringIndex=14

[mT1]
Measure=WebParser
URL=[mData]
StringIndex=15

[mT2]
Measure=WebParser
URL=[mData]
StringIndex=16

[mDrop]
Measure=WebParser
URL=[mData]
StringIndex=17

[mUptime]
Measure=WebParser
URL=[mData]
StringIndex=18

[mStamp]
Measure=WebParser
URL=[mData]
StringIndex=19

[mPw]
Measure=WebParser
URL=[mData]
StringIndex=20

[mGPwRaw]
Measure=WebParser
URL=[mData]
StringIndex=21

[mPwMax]
Measure=WebParser
URL=[mData]
StringIndex=22

[mPwMaxLbl]
Measure=WebParser
URL=[mData]
StringIndex=23

[mObst]
Measure=WebParser
URL=[mData]
StringIndex=24

[mObstNow]
Measure=WebParser
URL=[mData]
StringIndex=25

[mSignal]
Measure=WebParser
URL=[mData]
StringIndex=26

[mSignalOk]
Measure=WebParser
URL=[mData]
StringIndex=27

[mGps]
Measure=WebParser
URL=[mData]
StringIndex=28

[mEth]
Measure=WebParser
URL=[mData]
StringIndex=29

[mOutage]
Measure=WebParser
URL=[mData]
StringIndex=30

[mAlerts]
Measure=WebParser
URL=[mData]
StringIndex=31

[mAlertCount]
Measure=WebParser
URL=[mData]
StringIndex=32

; Graph measures: the scale (MaxValue) follows the 15-min peak
[mGDl]
Measure=Calc
Formula=mGDlRaw
MinValue=0
MaxValue=[mDlMax]
DynamicVariables=1

[mGUl]
Measure=Calc
Formula=mGUlRaw
MinValue=0
MaxValue=[mUlMax]
DynamicVariables=1

[mGLat]
Measure=Calc
Formula=mGLatRaw
MinValue=0
MaxValue=[mLatMax]
DynamicVariables=1

[mGPw]
Measure=Calc
Formula=mGPwRaw
MinValue=0
MaxValue=[mPwMax]
DynamicVariables=1
