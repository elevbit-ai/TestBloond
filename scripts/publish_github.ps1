# Publish Test Bloond repository to GitHub
$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
Set-Location $Root

$RepoName = "TestBloond"
$Description = "Test Bloond — educational color-spectrum image study software by Joaquim Pedro de Morais Filho"

if (-not (Test-Path ".git")) {
  git init
  git branch -M main
}

git add -A
git status

$msg = "Test Bloond v1.0.0 — estudo de analise cromatica por Joaquim Pedro de Morais Filho"
$staged = git diff --cached --name-only
if ($staged) {
  git commit -m $msg
} else {
  Write-Host "Nothing new to commit." -ForegroundColor Yellow
}

# Create remote if missing
$remote = git remote 2>$null
if (-not $remote) {
  Write-Host "Creating GitHub repository $RepoName ..." -ForegroundColor Cyan
  gh repo create $RepoName --public --source=. --remote=origin --description $Description --push
} else {
  git push -u origin main
}

$url = gh repo view --json url -q .url 2>$null
if ($url) {
  Write-Host "GitHub: $url" -ForegroundColor Green
  Set-Content -Path (Join-Path $Root "docs\GITHUB_URL.txt") -Value $url -Encoding UTF8
}
