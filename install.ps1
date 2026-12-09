#requires -Version 7.0
param(
    [string[]]$SkillRefs,
    [switch]$All,
    [switch]$List,
    [string]$Destination,
    [ValidateSet('folder', 'skill', 'zip')][string]$Format,
    [ValidateSet('flat', 'group')][string]$Layout,
    [switch]$Help
)

$ErrorActionPreference = 'Stop'
$options = @()
if ($SkillRefs)    { $options += @('--skills') + $SkillRefs }
if ($All)          { $options += '--all' }
if ($List)         { $options += '--list' }
if ($Destination)  { $options += '--destination', $Destination }
if ($Format)       { $options += '--format', $Format }
if ($Layout)       { $options += '--layout', $Layout }
if ($Help)         { $options += '--help' }

$candidates = if ($IsWindows) {
    (Join-Path $PSScriptRoot '.venv/Scripts/python.exe'), 'python', 'py', 'python3'
} else {
    (Join-Path $PSScriptRoot '.venv/bin/python3'), 'python3', 'python'
}
foreach ($candidate in $candidates) {
    $exe = Get-Command $candidate -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
    if (-not $exe) { continue }
    $prefix = @()
    if ($candidate -eq 'py') { $prefix += '-3' }
    try {
        & $exe.Source @prefix -c 'import sys; sys.exit(sys.version_info < (3, 10))' *> $null
        if ($LASTEXITCODE -ne 0) { continue }
    } catch { continue }
    & $exe.Source @prefix (Join-Path $PSScriptRoot 'script/install_skills.py') @options
    exit $LASTEXITCODE
}
Write-Error 'Install Python 3.10+ or activate a compatible virtual environment.'
