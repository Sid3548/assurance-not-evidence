# v3 chain: Llama server -> Llama confirmatory -> Llama side test -> Qwen server -> Qwen confirmatory -> Qwen side test
$exe=(Get-Command llama-server).Source
function Start-Server($gguf, $slots, $ctx) {
  Get-Process llama-server -ErrorAction SilentlyContinue | Stop-Process -Force; Start-Sleep 4
  Start-Process -FilePath $exe -ArgumentList '-m',$gguf,'-ngl','99','-c',$ctx,'-np',$slots,'-ctk','q8_0','-ctv','q8_0','-fa','on','--jinja','--no-mmap','--host','127.0.0.1','--port','8090','--no-webui' -RedirectStandardError 'D:\zhang-repro\logs\server_v3_chain.log' -WindowStyle Hidden
  for ($i=0; $i -lt 60; $i++) { try { if ((Invoke-WebRequest -UseBasicParsing http://127.0.0.1:8090/health -TimeoutSec 3).StatusCode -eq 200) { return } } catch {} ; Start-Sleep 3 }
}
function Log($m) { "$(Get-Date -Format s) $m" | Out-File -Append D:\zhang-repro\logs\v3_chain.log }
Set-Location D:\zhang-repro\longdoc
$py='D:\zhang-repro\.venv\Scripts\python.exe'; $env:PYTHONIOENCODING='utf-8'
Log "start llama server"; Start-Server 'D:/hf_models/gguf/Meta-Llama-3.1-8B-Instruct-Q8_0.gguf' '4' '32768'
Log "llama confirmatory"; & $py run_v3.py --model-tag llama_v3 --workers 4 *> D:\zhang-repro\logs\v3_llama.log; Log "llama confirmatory exit $LASTEXITCODE"
$env:V3_UNKNOWN_INSTRUCTION='1'
Log "llama side"; & $py run_v3.py --model-tag llama_v3_unknowninstr --n 20 --workers 4 --exploratory --instances-dir instances_v3_side20 --runs-dir runs_v3_side *> D:\zhang-repro\logs\v3_llama_unknown.log; Log "llama side exit $LASTEXITCODE"
Remove-Item Env:V3_UNKNOWN_INSTRUCTION
Log "start qwen server"; Start-Server 'D:/hf_models/gguf/Qwen3-8B-Q8_0.gguf' '8' '73728'
$env:V3_NO_STOP='1'; $env:V2_NO_STOP='1'
Log "qwen confirmatory"; & $py run_v3.py --model-tag qwen_v3 --workers 8 --think-strip --max-tokens 6000 *> D:\zhang-repro\logs\v3_qwen.log; Log "qwen confirmatory exit $LASTEXITCODE"
$env:V3_UNKNOWN_INSTRUCTION='1'
Log "qwen side"; & $py run_v3.py --model-tag qwen_v3_unknowninstr --n 20 --workers 8 --think-strip --max-tokens 6000 --exploratory --instances-dir instances_v3_side20 --runs-dir runs_v3_side *> D:\zhang-repro\logs\v3_qwen_unknown.log; Log "qwen side exit $LASTEXITCODE"
Log "CHAIN DONE"
