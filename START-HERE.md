# Start Here — No experience required

You do not need to learn all the tools today. We will install and verify one thing at a time.

## What you need
- A Windows computer
- Internet connection
- A microphone or headset (optional for the first test)
- Free software: VS Code, .NET SDK, OBS Studio, Python/Manim, FFmpeg and DaVinci Resolve

## First action
1. Open Windows Start.
2. Type `PowerShell`.
3. Open Windows PowerShell.
4. Run this safe inspection command:

```powershell
Get-CimInstance Win32_ComputerSystem | Select-Object Manufacturer, Model, TotalPhysicalMemory
Get-CimInstance Win32_Processor | Select-Object Name
Get-CimInstance Win32_VideoController | Select-Object Name
```

5. Copy the output and share it in ChatGPT. Do not share serial numbers or other identifying information.

We will choose recording and rendering settings based on the actual hardware. Do not install everything at once.
