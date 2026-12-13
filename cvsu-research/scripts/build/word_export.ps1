param([string]$Docx, [string]$Pdf)
# Opens a .docx in a hidden Word, updates the TOC/fields, saves it, and exports a PDF.
$w = New-Object -ComObject Word.Application
$w.Visible = $false; $w.DisplayAlerts = 0
try {
  $doc = $w.Documents.Open($Docx, $false, $false, $false)
  foreach ($t in $doc.TablesOfContents) { $t.Update() }
  $doc.Fields.Update() | Out-Null
  $doc.Save()
  $doc.ExportAsFixedFormat($Pdf, 17)
  "exported, pages: " + $doc.ComputeStatistics(2)
  $doc.Close($false)
} finally { $w.Quit() }
