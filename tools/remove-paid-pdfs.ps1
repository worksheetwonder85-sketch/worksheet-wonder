# ============================================================
#  Worksheet Wonder - remove-paid-pdfs.ps1  (website cutover v2)
#
#  MOVES every paid worksheet PDF out of this website folder
#  into a backup folder NEXT TO the project folder:
#
#       ..\ww-paid-backup\
#
#  Files are MOVED, never deleted. Nothing is lost - to undo,
#  copy the "assets" folder inside ww-paid-backup back over
#  this project folder. (GitHub history also keeps everything.)
#
#  What STAYS on the website (decided live, at runtime):
#    * the FIRST worksheet of every topic - the free sample.
#      Same rule freemium.js uses, read from database.js now.
#      (69 files in the current catalog.)
#    * every answer-key PDF  (assets\pdf\answers\*-answers.pdf)
#      (76 files.)  Total kept: 145 files.
#  EVERYTHING else under assets\pdf\ is moved out - including
#  the combined pack PDFs (addition.pdf and friends) that the
#  old Freebies page gave away. The new freebies.html in this
#  pack shows only the free samples, so no page links to the
#  moved files. After this runs, paid worksheet files are no
#  longer on the website at all. Gumroad holds the selling copies.
#
#  HOW TO RUN (from your project folder, in PowerShell):
#       powershell -ExecutionPolicy Bypass -File tools\remove-paid-pdfs.ps1
#
#  The script prints the counts FIRST and waits for Enter
#  before it moves a single file. It is safe to run again:
#  files already moved are simply not at the source any more.
#  Compare its counts with keep-list.txt / move-list.txt in
#  the project folder - they are snapshots of the same rule.
# ============================================================

$ErrorActionPreference = 'Stop'

$project = (Get-Location).Path
$dbPath  = Join-Path $project 'assets\js\database.js'
if (-not (Test-Path $dbPath)) {
    Write-Host "ERROR: assets\js\database.js not found."
    Write-Host "Run this script from your project folder (the one that contains assets, index.html, ...)."
    exit 1
}

# ---------- 1. Free files: first worksheet of every topic ----------
# Same rule as freemium.js: walk the catalog in order; the first
# worksheet seen for each topic name is the free one.
$dbText = Get-Content $dbPath -Raw
$blockMatch = [regex]::Match($dbText, '(?s)var WORKSHEETS = \[(.*?)\r?\n\];')
if (-not $blockMatch.Success) {
    Write-Host "ERROR: could not find the WORKSHEETS list in database.js. Nothing was moved."
    exit 1
}
$freeFiles = New-Object 'System.Collections.Generic.HashSet[string]'
$seenTopic = @{}
foreach ($line in ($blockMatch.Groups[1].Value -split "`r?`n")) {
    if ($line -notmatch "id:\s*'") { continue }
    $topic = 'misc'
    if ($line -match "topic:\s*'([^']*)'") { $topic = $Matches[1] }
    $file = $null
    if     ($line -match "file:\s*'([^']+)'")            { $file = $Matches[1] }
    elseif ($line -match "file:\s*IMG\s*\+\s*'([^']+)'") { $file = 'assets/images/' + $Matches[1] }
    if (-not $file) { continue }
    $key = 't:' + $topic
    if (-not $seenTopic.ContainsKey($key)) {
        $seenTopic[$key] = $true
        [void]$freeFiles.Add($file)
    }
}

# ---------- 2. Keep set = free samples + answer keys (decided below) ----------
# Answer keys are recognised in the walk: anything under
# assets\pdf\answers\ or named *-answers.pdf stays.
$keep = New-Object 'System.Collections.Generic.HashSet[string]'
foreach ($f in $freeFiles) { [void]$keep.Add($f) }

# ---------- 3. Walk every PDF on disk under assets\pdf ----------
$pdfRoot = Join-Path $project 'assets\pdf'
$onDisk = @()
foreach ($f in (Get-ChildItem $pdfRoot -Recurse -File -Filter '*.pdf')) {
    $rel = $f.FullName.Substring($project.Length + 1) -replace '\\', '/'
    $onDisk += [pscustomobject]@{ Rel = $rel; Name = $f.Name; Full = $f.FullName }
}

$keepOnDisk = @(); $moveList = @()
$freeKept = 0; $answerKept = 0
foreach ($item in $onDisk) {
    $isAnswer = ($item.Rel -like 'assets/pdf/answers/*') -or ($item.Name -like '*-answers.pdf')
    if ($isAnswer) {
        $keepOnDisk += $item; $answerKept++
    } elseif ($freeFiles.Contains($item.Rel)) {
        $keepOnDisk += $item; $freeKept++
    } else {
        $moveList += $item
    }
}

# ---------- 4. Summary first - move NOTHING yet ----------
$backupRoot = Join-Path (Split-Path $project -Parent) 'ww-paid-backup'
Write-Host ""
Write-Host "============================================================"
Write-Host " Worksheet Wonder - paid-PDF removal (MOVE only, no delete)"
Write-Host "============================================================"
Write-Host (" Project folder : {0}" -f $project)
Write-Host (" Backup folder  : {0}" -f $backupRoot)
Write-Host (" PDFs found under assets\pdf\ : {0}" -f $onDisk.Count)
Write-Host (" KEEP on website : {0}  ({1} free first-per-topic + {2} answer keys)" -f $keepOnDisk.Count, $freeKept, $answerKept)
Write-Host (" MOVE to backup  : {0}" -f $moveList.Count)
Write-Host ""
Read-Host "Press Enter to MOVE the paid PDFs now (or close this window / Ctrl+C to cancel)"

# ---------- 5. Move, with a log ----------
if (-not (Test-Path $backupRoot)) { New-Item -ItemType Directory -Path $backupRoot | Out-Null }
$stamp   = Get-Date -Format 'yyyy-MM-dd_HHmmss'
$logPath = Join-Path $backupRoot "moved-files-$stamp.txt"
"Worksheet Wonder - paid PDFs moved out of the website"   | Out-File $logPath -Encoding utf8
"Date: $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')"          | Out-File $logPath -Append -Encoding utf8
"From: $project"                                           | Out-File $logPath -Append -Encoding utf8
"To:   $backupRoot  (paths below mirror the project layout)" | Out-File $logPath -Append -Encoding utf8
""                                                         | Out-File $logPath -Append -Encoding utf8

$moved = 0; $skipped = 0; $failed = 0
foreach ($item in $moveList) {
    $dst = Join-Path $backupRoot ($item.Rel -replace '/', '\')
    if (Test-Path $dst) {
        $skipped++
        "SKIPPED (already in backup): $($item.Rel)" | Out-File $logPath -Append -Encoding utf8
        continue
    }
    try {
        $dstDir = Split-Path $dst -Parent
        if (-not (Test-Path $dstDir)) { New-Item -ItemType Directory -Path $dstDir -Force | Out-Null }
        Move-Item $item.Full $dst -ErrorAction Stop
        $moved++
        $item.Rel | Out-File $logPath -Append -Encoding utf8
    } catch {
        $failed++
        "FAILED: $($item.Rel) - $($_.Exception.Message)" | Out-File $logPath -Append -Encoding utf8
    }
}

Write-Host ""
Write-Host ("Done. Moved: {0} | Skipped (already backed up): {1} | Failed: {2}" -f $moved, $skipped, $failed)
Write-Host ("Full list of moved files: {0}" -f $logPath)
Write-Host "To UNDO: copy the 'assets' folder inside ww-paid-backup back over this project folder."
