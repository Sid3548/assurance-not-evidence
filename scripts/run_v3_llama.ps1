Set-Location ./longdoc
$env:PYTHONIOENCODING='utf-8'
& ./.venv\Scripts\python.exe run_v3.py --model-tag llama_v3 --workers 4 *> ./logs\v3_llama.log
"EXIT $LASTEXITCODE" | Out-File ./logs\v3_llama.done
