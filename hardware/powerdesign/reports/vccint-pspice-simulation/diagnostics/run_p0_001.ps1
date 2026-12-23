[CmdletBinding()]
param([int]$TimeoutSeconds=3600)
$ErrorActionPreference='Stop'
$dir=(Resolve-Path $PSScriptRoot).Path
$cir=Join-Path $dir 'P0-001_datasheet_stack.cir'
$net=Join-Path $dir 'P0-001_datasheet_stack.net'
$exe='C:\Cadence\PSpiceTI\tools\bin\pspice.exe'
if (!(Test-Path $exe)) { throw "PSpice not found: $exe" }
if (!(Test-Path $cir) -or !(Test-Path $net)) { throw 'P0-001 input files are missing.' }
$body=Get-Content $net -Raw
foreach($required in @('R_MSEL2_FLOAT MSEL2 BP1V5 1Meg','PINSTRAP=0','FREQUENCY=550k','X_L1','X_L2','RVI=55.0k')) { if($body -notmatch [regex]::Escape($required)) { throw "P0-001 netlist check failed: $required" } }
if($body -match 'R_R10_P1\s+MSEL2\s+BP1V5\s+21\.5k' -or $body -match 'R_R18_P1\s+0\s+MSEL2\s+4\.64k') { throw 'Old U1 MSEL2 divider is still present.' }
$old=Get-ChildItem $dir -Filter 'P0-001_datasheet_stack.*' | Where-Object { $_.Extension -in '.out','.dat','.json','.mif','.1OP' }
if($old) { throw "Old P0-001 output exists. Move it aside before rerunning: $($old.Name -join ', ')" }
Write-Host 'PASS: P0-001 standalone netlist checks.' -ForegroundColor Green
Write-Host 'Running outside the Capture OPJ project.'
$proc=Start-Process -FilePath $exe -ArgumentList @('/r',$cir) -WorkingDirectory $dir -PassThru
$deadline=(Get-Date).AddSeconds($TimeoutSeconds)
while((Get-Date) -lt $deadline) {
  $dat=Join-Path $dir 'P0-001_datasheet_stack.dat'
  $out=Join-Path $dir 'P0-001_datasheet_stack.out'
  if((Test-Path $dat) -and (Test-Path $out)) { Write-Host "Output ready: $dat"; exit 0 }
  Start-Sleep -Seconds 10
}
throw "Timed out waiting for PSpice output. Check SimSrvr and $dir"