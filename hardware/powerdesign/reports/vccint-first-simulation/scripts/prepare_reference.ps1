[CmdletBinding()]
param(
    [Parameter(Mandatory)][string]$ProjectDir,
    [ValidateSet('Reference','Parameters','COUT-A','COUT-B')][string]$Stage = 'Reference'
)

$ErrorActionPreference = 'Stop'
$root = (Resolve-Path -LiteralPath $ProjectDir).Path
$lib = Join-Path $root 'TPS546D24A_TRANS.LIB'
$net = Join-Path $root 'TPS546D24A_TRANS-PSpiceFiles\Steady_State_2Phase\Steady_State_2Phase.net'
if ((Get-FileHash -LiteralPath $lib).Hash -ne 'D25D2E36AD42C315D4CABD7CE95C750EA48754ECAC863447CABDB2F9A4FB0B52') {
    throw 'Unexpected TI model revision. Recheck the reference profile before use.'
}
if ((Get-Content -LiteralPath "${lib}errorLog" -Raw).Trim() -ne 'Signature valid.' -or !(Test-Path -LiteralPath "${lib}sig")) {
    throw 'Open the project copy in Capture and verify the TI library first.'
}
$text = (Get-Content -LiteralPath $net -Raw) -replace '\r?\n\+\s*', ' '
$devices = @($text -split '\r?\n' | Where-Object { $_ -match '^X_U[12]\s+.*\sTPS546D24A_TRANS\s' })
if ($devices.Count -ne 2 -or $text -notmatch '(?im)^\.PARAM\s+vin=12\s+steady_state=1\s+vout=0\.8\s+iload=40\s*$') {
    throw 'Expected the original 12 V / 0.8 V / 40 A two-phase reference.'
}
foreach ($device in $devices) {
    if ($device -notmatch '\bSS=\s*\{STEADY_STATE\}' -or $device -notmatch '\bPINSTRAP=1\b' -or $device -notmatch '\bFAULT_IGNORE=1\b') {
        throw 'Unexpected reference device settings.'
    }
}
if ($root -match '[^\x20-\x7e]') { throw 'Use an ASCII project path for PSpice.' }
$output = Join-Path $root "$Stage.cir"
$tran = '0 0.2m 0.19m 15n'
if ($Stage -ne 'Reference') {
    if ((Get-FileHash -LiteralPath $net).Hash -ne 'A90AC1BBC422EBC9FCD596C9318BE0B045AB587CE62D948FFCE1CC9C1C05CC1F') {
        throw 'Capture netlist differs from the validated template. Review before transforming.'
    }
    $net = Join-Path $root "$Stage.net"
    if ((Test-Path $net) -or (Test-Path $output)) { throw 'Stage already exists. Use a clean copy.' }
    $lines = foreach ($line in ($text -split '\r?\n')) {
        if ($line -match '^X_U[12]\s') {
            $line = $line -replace '\bPINSTRAP=1\b','PINSTRAP=0'
            if ($line -match '^X_U2\s') { $line = $line -replace '\bPHASE=0\b','PHASE=180' }
            if ($Stage -like 'COUT-*') {
                $loop = if ($Stage -eq 'COUT-A') { 'RVV=25k CZV=500p CPV=25p' } else { 'RVV=30k CZV=500p CPV=18.75p' }
                $line = $line -replace '\b(RVI|CZI|CPI|GMV|RVV|CZV|CPV|TON_RISE|TON_DELAY|FAULT_IGNORE)=\S+', ''
                $line += " RVI=55k CZI=53.28p CPI=6.4p GMV=100u $loop TON_RISE=3m TON_DELAY=0.4m FAULT_IGNORE=0"
            }
            # Keep physical lines short without breaking parameter assignments.
            $line = ($line -replace '=\s+{','={' -replace '\s+',' ') -replace '(.{65,76}) ', "`$1`r`n+ "
        }
        if ($Stage -like 'COUT-*') {
            if ($line -match '^X_C\S+\s+VOUT\s+0\s+CESR') { continue }
            if ($line -match '^X_L[12]\s') { $line = $line -replace 'L=150n\s+DCR=0.15m','L=270n DCR=1.5m' }
            if ($line -match '^\.PARAM') { $line = '.PARAM vin=12 steady_state=1 vout=0.85 iload=50' }
        }
        $line
    }
    if ($Stage -like 'COUT-*') {
        $tran = '0 300u 200u 15n'
        $cap = if ($Stage -eq 'COUT-A') { '1500u' } else { '2200u' }
        $lines += "X_COUT VOUT 0 CESR PARAMS: C=$cap ESR=1.5m X=1 IC={STEADY_STATE*VOUT}"
    }
    $lines | Out-File -LiteralPath $net -Encoding ascii -NoClobber
}
@"
TI two phase diagnostic $Stage
.lib "$lib"
.lib "nom_pspti.lib"
.lib "nom.lib"
.options ADVCONV FILEMODELSEARCH
.options ABSTOL=1n ITL1=500 ITL2=50 ITL4=40
.tran $tran
.probe64 V(alias(*)) I(alias(*))
.inc "$net"
.end
"@ | Out-File -LiteralPath $output -Encoding ascii -NoClobber
Get-Item -LiteralPath $output
