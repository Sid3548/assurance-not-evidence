Set-Location ./longdoc
$env:PYTHONIOENCODING='utf-8'
& ./.venv\Scripts\python.exe traces_v3.py code *> ./logs\v3_traces.log
"EXIT $LASTEXITCODE" | Out-File ./logs\v3_traces.done
