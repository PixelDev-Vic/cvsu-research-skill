<#
.SYNOPSIS
  Fetch a web source (article URL or DOI) with Obscura for the CvSU research vault.

.DESCRIPTION
  -Mode meta     (default) prints the page's citation metadata as JSON
                 (citation_*, dc.*, og:* meta tags: authors, title, journal, volume,
                 issue, pages, date, DOI, PDF link). citation_reference is dropped.
  -Mode markdown prints the rendered page as Markdown (full text for summarising).
  -Mode both     writes metadata JSON, then a line "----- MARKDOWN -----", then Markdown.

  -Out <file>    saves the output to a file instead of printing it.

.EXAMPLE
  powershell -NoProfile -File fetch-source.ps1 10.1371/journal.pone.0000308
  powershell -NoProfile -File fetch-source.ps1 https://example.org/article -Mode markdown -Out page.md
#>
param(
  [Parameter(Mandatory = $true, Position = 0)][string]$Source,
  [ValidateSet('meta', 'markdown', 'both')][string]$Mode = 'meta',
  [string]$Out,
  [int]$Timeout = 45
)

$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [Text.Encoding]::UTF8

$exe = Join-Path $env:LOCALAPPDATA 'Programs\Obscura\obscura.exe'
if (-not (Test-Path $exe)) {
  $cmd = Get-Command obscura -ErrorAction SilentlyContinue
  if ($cmd) { $exe = $cmd.Source } else { throw "Obscura not found at $exe or on PATH." }
}

# Bare DOIs ("10.xxxx/...", "doi:10.xxxx/...") resolve through doi.org.
$url = $Source.Trim()
if ($url -match '^(?:doi:\s*)?(10\.\d{4,9}/\S+)$') { $url = "https://doi.org/$($Matches[1])" }

$metaJs = @'
JSON.stringify(Object.fromEntries([...document.querySelectorAll(`meta[name^='citation_'],meta[name^='dc.'],meta[name^='DC.'],meta[property^='og:']`)]
  .map(e => [e.getAttribute('name') || e.getAttribute('property'), e.content])
  .filter(([k]) => k !== 'citation_reference')
  .reduce((m, [k, v]) => (m.get(k) || m.set(k, []).get(k)).push(v) && m, new Map())
  .set('_final_url', [location.href])
  .set('_page_title', [document.title])))
'@ -replace "`r?`n", ' '
# Windows PowerShell 5.1 drops embedded double quotes when passing arguments to
# native programs, so the JS above must use only single quotes and backticks.

$parts = @()
if ($Mode -in 'meta', 'both') {
  $parts += (& $exe fetch $url --stealth --quiet --timeout $Timeout --eval $metaJs | Out-String).Trim()
}
if ($Mode -eq 'both') { $parts += '----- MARKDOWN -----' }
if ($Mode -in 'markdown', 'both') {
  $parts += (& $exe fetch $url --stealth --quiet --timeout $Timeout --dump markdown | Out-String).Trim()
}

$result = $parts -join "`n"
if ($Out) { Set-Content -Path $Out -Value $result -Encoding utf8; "Saved to $Out" } else { $result }
