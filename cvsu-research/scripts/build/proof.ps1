param([string]$Docx)
# Runs Word's spelling and grammar check on a read-only copy and lists the flagged words/sentences.
$w = New-Object -ComObject Word.Application
$w.Visible = $false; $w.DisplayAlerts = 0
try {
  $doc = $w.Documents.Open($Docx, $false, $true, $false)
  $sp = @($doc.SpellingErrors | ForEach-Object { $_.Text } | Sort-Object -Unique)
  "SPELLING " + $sp.Count
  $sp | ForEach-Object { "  s: $_" }
  $g = @($doc.GrammaticalErrors | ForEach-Object { $_.Text.Trim() })
  "GRAMMAR " + $g.Count
  $g | ForEach-Object { "  g: " + $_.Substring(0, [Math]::Min(150, $_.Length)) }
  $doc.Close($false)
} finally { $w.Quit() }
