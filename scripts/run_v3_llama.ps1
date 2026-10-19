Set-Location D:\zhang-repro\longdoc
$env:PYTHONIOENCODING='utf-8'
& D:\zhang-repro\.venv\Scripts\python.exe run_v3.py --model-tag llama_v3 --workers 4 *> D:\zhang-repro\logs\v3_llama.log
"EXIT $LASTEXITCODE" | Out-File D:\zhang-repro\logs\v3_llama.done
