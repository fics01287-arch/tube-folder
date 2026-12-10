# dist 폴더의 "내용"을 ../tubefolder-extension-v2.zip 으로 압축한다(zip 맨 위에 manifest.json이 오도록).
# - Compress-Archive·CreateFromDirectory(구 .NET)는 경로 구분자를 \ 로 써서 Mac·리눅스에서 풀면 폴더가 깨진다.
# - tar는 한글 파일명을 UTF-8 표시 없이 저장해 이름이 깨진다.
# 그래서 항목 이름을 직접 / 로 만들고 UTF-8 이름으로 저장한다.
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.IO.Compression
Add-Type -AssemblyName System.IO.Compression.FileSystem
$src = (Resolve-Path 'dist').Path
$dst = [System.IO.Path]::GetFullPath((Join-Path (Split-Path $src -Parent) '..\tubefolder-extension-v2.zip'))
if (Test-Path $dst) { Remove-Item $dst -Force }
$zip = [System.IO.Compression.ZipFile]::Open($dst, [System.IO.Compression.ZipArchiveMode]::Create, [System.Text.Encoding]::UTF8)
try {
  Get-ChildItem -Path $src -Recurse -File | ForEach-Object {
    $rel = $_.FullName.Substring($src.Length).TrimStart('\','/').Replace('\','/')
    [void][System.IO.Compression.ZipFileExtensions]::CreateEntryFromFile($zip, $_.FullName, $rel, [System.IO.Compression.CompressionLevel]::Optimal)
  }
} finally { $zip.Dispose() }
Write-Host "zip 생성: $dst"
