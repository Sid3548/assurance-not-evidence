Set-Location D:\zhang-repro\longdoc
$env:PYTHONIOENCODING='utf-8'
& D:\zhang-repro\.venv\Scripts\python.exe traces_v3.py code *> D:\zhang-repro\logs\v3_traces.log
"EXIT $LASTEXITCODE" | Out-File D:\zhang-repro\logs\v3_traces.done
