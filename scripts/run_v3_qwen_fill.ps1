Set-Location D:\zhang-repro\longdoc
$env:PYTHONIOENCODING='utf-8'; $env:V3_NO_STOP='1'; $env:V2_NO_STOP='1'
& D:\zhang-repro\.venv\Scripts\python.exe run_v3.py --model-tag qwen_v3 --workers 4 --think-strip --max-tokens 6000 --timeout 900 *> D:\zhang-repro\logs\v3_qwen_fill.log
"EXIT $LASTEXITCODE" | Out-File D:\zhang-repro\logs\v3_qwen_fill.done
