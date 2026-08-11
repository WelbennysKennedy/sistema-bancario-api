param(
    [string]$Message = ""
)

$ErrorActionPreference = "Stop"

if (-not (Test-Path ".git")) {
    Write-Error "Esta pasta ainda nao e um repositorio Git."
}

$changes = git status --porcelain
if (-not $changes) {
    Write-Host "Nada para publicar. O projeto ja esta atualizado localmente."
    exit 0
}

if (-not $Message) {
    $Message = "Update project $(Get-Date -Format 'yyyy-MM-dd HH:mm')"
}

if (Test-Path ".\venv\Scripts\python.exe") {
    .\venv\Scripts\python.exe -m pytest
} else {
    python -m pytest
}

git add .
git commit -m $Message
git push

Write-Host "Publicacao concluida."
