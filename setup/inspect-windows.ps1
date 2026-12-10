# Read-only system inspection. Does not install or change anything.
Write-Host "`n=== COMPUTER ===" -ForegroundColor Cyan
Get-CimInstance Win32_ComputerSystem |
  Select-Object Manufacturer, Model,
    @{Name="RAM_GB";Expression={[math]::Round($_.TotalPhysicalMemory / 1GB, 1)}}

Write-Host "`n=== PROCESSOR ===" -ForegroundColor Cyan
Get-CimInstance Win32_Processor | Select-Object Name, NumberOfCores, NumberOfLogicalProcessors

Write-Host "`n=== GRAPHICS ===" -ForegroundColor Cyan
Get-CimInstance Win32_VideoController | Select-Object Name, AdapterRAM

Write-Host "`n=== DISK ===" -ForegroundColor Cyan
Get-CimInstance Win32_LogicalDisk -Filter "DeviceID='C:'" |
  Select-Object DeviceID,
    @{Name="Free_GB";Expression={[math]::Round($_.FreeSpace / 1GB, 1)}},
    @{Name="Size_GB";Expression={[math]::Round($_.Size / 1GB, 1)}}

Write-Host "`nCopy the results (omit serial numbers if any appear)." -ForegroundColor Green
