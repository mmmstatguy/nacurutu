param([Parameter(Mandatory,ParameterSetName="Proyecto",Position=0)][string]$Proyecto,
      [Parameter(Mandatory,ParameterSetName="Personal")][switch]$Personal,[switch]$Verificar)
$ErrorActionPreference='Stop'
[Console]::OutputEncoding=[Text.Encoding]::UTF8
$env:PYTHONIOENCODING='utf-8'
$opciones=@()
if($Personal){$opciones+='--personal'}else{$opciones+=$Proyecto}
if($Verificar){$opciones+='--verificar'}
python -B (Join-Path $PSScriptRoot 'instalar.py') @opciones
if($LASTEXITCODE){throw 'No se completó la instalación o el cotejo.'}
