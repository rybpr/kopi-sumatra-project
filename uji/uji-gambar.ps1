$akar = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
Set-Location $akar
$node = if (Test-Path '.\node.exe') { '.\node.exe' } else { 'node' }
$ErrorActionPreference = 'Stop'
$p = Start-Process $node -ArgumentList 'server.js' -PassThru -WindowStyle Hidden `
  -RedirectStandardOutput 'i.log' -RedirectStandardError 'i.err'
Start-Sleep -Seconds 3
$b = 'http://localhost:3000'
$gagal = 0

try {
  Write-Host 'Aset gambar'
  foreach ($f in @('favicon.svg', 'hero-dekor.svg', 'kopi-cadangan.svg',
                   'kopi-rb-01.svg', 'kopi-rb-02.svg', 'kopi-rb-03.svg', 'kopi-rb-04.svg')) {
    try {
      $r = Invoke-WebRequest "$b/img/$f" -UseBasicParsing
      $ok = $r.StatusCode -eq 200 -and $r.Content -match '<svg'
      if (-not $ok) { $script:gagal++ }
      Write-Host ('  ' + $(if ($ok) { 'OK' } else { 'GAGAL' }).PadRight(6) + $f + '  ' + $r.RawContentLength + ' byte')
    } catch { $script:gagal++; Write-Host ('  GAGAL  ' + $f) }
  }

  Write-Host ''
  Write-Host 'Rujukan gambar di halaman'
  $r = Invoke-WebRequest "$b/" -UseBasicParsing
  $src = [regex]::Matches($r.Content, 'src="/img/[^"]+"') | ForEach-Object { $_.Value }
  Write-Host ('  beranda   : ' + $src.Count + ' gambar -> ' + (($src | Select-Object -Unique) -join ', '))
  if (-not ($r.Content -match 'hero-dekor\.svg')) { $script:gagal++ }
  if (-not ($r.Content -match 'favicon\.svg')) { $script:gagal++ }

  $r = Invoke-WebRequest "$b/produk" -UseBasicParsing
  $src = [regex]::Matches($r.Content, 'src="/img/[^"]+"') | ForEach-Object { $_.Value }
  Write-Host ('  produk    : ' + $src.Count + ' gambar')
  if ($src.Count -ne 4) { $script:gagal++ }

  $r = Invoke-WebRequest "$b/produk/1" -UseBasicParsing
  $src = [regex]::Matches($r.Content, 'src="/img/[^"]+"') | ForEach-Object { $_.Value }
  Write-Host ('  detail    : ' + (($src | Select-Object -Unique) -join ', '))
  if (-not ($r.Content -match 'kopi-rb-01\.svg')) { $script:gagal++ }

  Write-Host ''
  Write-Host ('total masalah: ' + $gagal)
}
finally {
  Stop-Process -Id $p.Id -Force -ErrorAction SilentlyContinue
  Start-Sleep -Milliseconds 400
  Remove-Item -Force 'i.log', 'i.err' -ErrorAction SilentlyContinue
}
