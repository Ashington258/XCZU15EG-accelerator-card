[CmdletBinding()]
param(
    [ValidateSet('Steady_State_2Phase','Startup_2phase')]
    [string]$Schematic = 'Steady_State_2Phase',
    [string]$Netlist
)
$ErrorActionPreference = 'Stop'
if (!$Netlist) {
    $Netlist = Join-Path $PSScriptRoot "TPS546D24A_TRANS-PSpiceFiles\$Schematic\$Schematic.net"
}
if (!(Test-Path -LiteralPath $Netlist)) { throw "Generate the Capture netlist first: $Netlist" }
$lines = ((Get-Content -LiteralPath $Netlist -Raw) -replace '\r?\n\+',' ' -replace '\s*=\s*','=') -split '\r?\n' | ForEach-Object { $_.Trim() -replace '\s+',' ' }
function Assert-CaseValues([string]$row, [string[]]$expected) {
    foreach ($value in $expected) {
        if (($row -split ' ') -notcontains $value) { throw "Missing $value in: $row" }
    }
}
$steady = [int]($Schematic -eq 'Steady_State_2Phase')
Assert-CaseValues (($lines -match '^\.PARAM ') -join ' ') @('vin=12','vout=0.85','iload=50',"steady_state=$steady")
if ($lines -notcontains 'R_Rload VOUT 0 {VOUT/ILOAD}') { throw 'Unexpected load network' }
foreach ($i in 1,2) {
    $device = @($lines -match "^X_U$i ")
    if ($device.Count -ne 1 -or $device[0] -notmatch '^X_U\d (\S+ ){41}TPS546D24A_TRANS PARAMS: ') { throw "Check U$i pin count" }
    Assert-CaseValues $device[0] @('SS={STEADY_STATE}','VOUT_COMMAND={VOUT}','PINSTRAP=0','FREQUENCY=550k',"PHASE=$(180*($i-1))",'FAULT_IGNORE=0','TON_RISE=3.0m','GMI=100u','GMV=100u','RVI=55.0k','CZI=53.28p','CPI=6.4p','RVV=25k','CZV=500p','CPV=25p')
    Assert-CaseValues (($lines -match "^X_L$i ") -join ' ') @('L=270n','DCR=1.5m')
}
$caps = @($lines -match '^X_C\S+ VOUT 0 CESR ')
if ($caps.Count -ne 30) { throw "Unexpected output branch count: $($caps.Count)" }
foreach ($cap in $caps) { Assert-CaseValues $cap @('C=50u','ESR=45m','X=1') }
"PASS: $Schematic - 12 V to 0.85 V, nominal 50 A, 550 kHz, COUT-A. Settings only."
