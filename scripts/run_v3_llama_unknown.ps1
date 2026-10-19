while (-not (Test-Path ./logs\v3_llama.done)) { Start-Sleep 30 }
Set-Location ./longdoc
$env:PYTHONIOENCODING='utf-8'; $env:V3_UNKNOWN_INSTRUCTION='1'
& ./.venv\Scripts\python.exe run_v3.py --model-tag llama_v3_unknowninstr --n 20 --workers 4 --exploratory --instances-dir instances_v3_side20 --runs-dir runs_v3_side *> ./logs\v3_llama_unknown.log
"EXIT $LASTEXITCODE" | Out-File ./logs\v3_llama_unknown.done
