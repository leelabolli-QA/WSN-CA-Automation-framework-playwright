# Runs one feature and generates a timestamped combined QA dashboard plus Allure results.
# Persona is a report label; Env selects the configured dev/prod account.

param(
    [string]$Feature = "features/homepage.feature",
    [ValidatePattern("^[A-Za-z0-9][A-Za-z0-9_-]*$")]
    [string]$Persona = "",
    [ValidateSet("dev", "prod")]
    [string]$Env = "dev"
)

$ErrorActionPreference = "Stop"
$repoRoot = Split-Path -Parent $PSScriptRoot
Set-Location $repoRoot

if (-not (Test-Path -LiteralPath $Feature -PathType Leaf)) {
    throw "Feature file not found: $Feature"
}

$featureName = [System.IO.Path]::GetFileNameWithoutExtension($Feature)
$reportName = if ([string]::IsNullOrWhiteSpace($Persona)) {
    $featureName
} else {
    "${Persona}_${featureName}"
}
$allureDir = "reports/allure-results/$reportName"
$jsonDir = "reports/json-report"
$htmlDir = "reports/html-report"
$htmlFeatureDir = Join-Path $htmlDir "features"
$jsonOut = Join-Path $jsonDir "$reportName.json"
$htmlOut = Join-Path $htmlFeatureDir "$reportName.html"
$combinedOut = Join-Path $htmlDir "combined_report.html"
$failuresOut = Join-Path $jsonDir "failures.json"
New-Item -ItemType Directory -Path $allureDir, $jsonDir, $htmlFeatureDir -Force | Out-Null

foreach ($staleFile in @($jsonOut, $htmlOut, $failuresOut)) {
    if (Test-Path -LiteralPath $staleFile) {
        Remove-Item -LiteralPath $staleFile -Force -ErrorAction Stop
    }
}

# Prefer the .venv interpreter; fall back to env, then PATH.
if (Test-Path ".\.venv\Scripts\python.exe") {
    $python = ".\.venv\Scripts\python.exe"
} elseif (Test-Path ".\env\Scripts\python.exe") {
    $python = ".\env\Scripts\python.exe"
} else {
    $python = "python"
}

$env:USER_TYPE = $Env
$env:PYTHONUTF8 = "1"
$env:PYTHONIOENCODING = "utf-8"

& $python -m behave $Feature `
    -f allure_behave.formatter:AllureFormatter -o $allureDir `
    -f json.pretty -o $jsonOut `
    -f behave_html_formatter:HTMLFormatter -o $htmlOut `
    --no-capture

$runExitCode = $LASTEXITCODE
if ($runExitCode -ne 0) {
    Write-Warning "One or more scenarios failed."
}

& $python scripts/combine_feature_reports.py `
    $jsonOut `
    $htmlOut `
    $combinedOut `
    $Env

$reportExitCode = $LASTEXITCODE
if ($reportExitCode -ne 0) {
    Write-Host "Combined report generation failed."
    exit $reportExitCode
}

if ($runExitCode -ne 0) {
    exit $runExitCode
}

exit 0
