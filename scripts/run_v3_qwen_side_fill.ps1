while (-not (Select-String -Path ./logs\v3_chain.log -Pattern 'CHAIN DONE' -Encoding Unicode -Quiet)) { Start-Sleep 30 }
Set-Location ./longdoc
$env:PYTHONIOENCODING='utf-8'; $env:V3_NO_STOP='1'; $env:V2_NO_STOP='1'; $env:V3_UNKNOWN_INSTRUCTION='1'
& ./.venv\Scripts\python.exe run_v3.py --model-tag qwen_v3_unknowninstr --n 20 --workers 4 --think-strip --max-tokens 6000 --timeout 900 --exploratory --instances-dir instances_v3_side20 --runs-dir runs_v3_side *> ./logs\v3_qwen_side_fill.log
"EXIT $LASTEXITCODE" | Out-File ./logs\v3_qwen_side_fill.done
