param(
    [string]$Feature = "features/newuser.feature",
    [ValidatePattern("^[A-Za-z0-9][A-Za-z0-9_-]*$")]
    [string]$Persona = "",
    [ValidateSet("dev", "prod")]
    [string]$Env = "dev"
)

try {
    & "$PSScriptRoot\scripts\run-report.ps1" -Feature $Feature -Persona $Persona -Env $Env
} catch {
    Write-Error $_
    exit 1
}
exit $LASTEXITCODE
