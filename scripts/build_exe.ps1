# Build TestBloond.exe with PyInstaller
$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
Set-Location $Root

Write-Host "==> Installing dependencies..." -ForegroundColor Cyan
python -m pip install -r requirements.txt

Write-Host "==> Building EXE..." -ForegroundColor Cyan
$app = Join-Path $Root "app\main.py"
$assets = Join-Path $Root "app\assets"
$paths = Join-Path $Root "app"

python -m PyInstaller `
  --noconfirm `
  --clean `
  --windowed `
  --name "TestBloond" `
  --paths $paths `
  --add-data "$assets;assets" `
  --distpath (Join-Path $Root "dist") `
  --workpath (Join-Path $Root "build") `
  --specpath (Join-Path $Root "build") `
  $app

$exe = Join-Path $Root "dist\TestBloond\TestBloond.exe"
if (Test-Path $exe) {
  Write-Host ""
  Write-Host "OK: $exe" -ForegroundColor Green
  Write-Host "Author: Joaquim Pedro de Morais Filho"
  Write-Host "Contact: zicutake@mail.ru | usacomment.com"
  Write-Host "Launcher: dist\Abrir_TestBloond.bat"
} else {
  Write-Error "Build failed - EXE not found."
}
