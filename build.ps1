$ErrorActionPreference="Stop"
Set-Location $PSScriptRoot
if (!(Test-Path .venv\Scripts\python.exe)) {
    py -3.13 -m venv .venv
    if ($LASTEXITCODE) {throw "Python 3.13 required"}
}
$python=".venv\Scripts\python.exe"
& $python -m pip install -r requirements.txt
if ($LASTEXITCODE) {throw "Dependency install failed"}
& $python -m PyInstaller --noconfirm --clean --onefile --add-data "engine/remote.py:." --add-data "engine/common.py:." --add-data "engine/media.py:." --add-data "engine/catalog.json:." --collect-all kagglesdk --copy-metadata kaggle engine/worker.py
if ($LASTEXITCODE) {throw "Worker build failed"}
cargo build --release --locked
if ($LASTEXITCODE) {throw "Rust build failed"}
Copy-Item target\release\KaggleAIStudio.exe dist\KaggleAIStudio.exe -Force
Get-FileHash dist\KaggleAIStudio.exe
