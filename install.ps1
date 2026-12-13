# Copies the cvsu-research skill into this PC's Claude Code skills folder (run again after a git pull to update).
$dst = Join-Path $env:USERPROFILE ".claude\skills\cvsu-research"
New-Item -ItemType Directory -Force $dst | Out-Null
Copy-Item -Recurse -Force (Join-Path $PSScriptRoot "cvsu-research\*") $dst
Write-Output "Installed to $dst"
