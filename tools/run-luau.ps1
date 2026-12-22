# Runs a Luau script inside the game on Roblox's servers (Open Cloud Luau Execution) and prints its logs and results.
# Place scripts do not auto-run there and physics is off, so the script should require the modules it tests.
# Usage: powershell -File tools/run-luau.ps1 path/to/test.luau [-Version 12]
# Needs ROBLOX_API_KEY with the universe.place.luau-execution-session write permission.
param(
	[Parameter(Mandatory = $true)][string]$Script,
	[string]$Version = "",
	[string]$UniverseId = "10792044032",
	[string]$PlaceId = "99568551777247",
	[int]$TimeoutSeconds = 280
)
$ErrorActionPreference = "Stop"
$key = $env:ROBLOX_API_KEY
if (-not $key) { $key = [Environment]::GetEnvironmentVariable("ROBLOX_API_KEY", "User") }
if (-not $key) { throw "ROBLOX_API_KEY is not set" }
$headers = @{ "x-api-key" = $key }
$base = "https://apis.roblox.com/cloud/v2/universes/$UniverseId/places/$PlaceId"
if ($Version) { $base = "$base/versions/$Version" }

$source = [System.IO.File]::ReadAllText((Resolve-Path $Script))
$body = @{ script = $source; timeout = "$($TimeoutSeconds)s" } | ConvertTo-Json -Compress
$task = Invoke-RestMethod -Method Post -Uri "$base/luau-execution-session-tasks" -Headers $headers -ContentType "application/json; charset=utf-8" -Body ([System.Text.Encoding]::UTF8.GetBytes($body))
Write-Host "task: $($task.path)"

$deadline = (Get-Date).AddSeconds($TimeoutSeconds + 60)
while ($task.state -ne "COMPLETE" -and $task.state -ne "FAILED" -and $task.state -ne "CANCELLED") {
	if ((Get-Date) -gt $deadline) { throw "gave up waiting for the task" }
	Start-Sleep -Seconds 3
	$task = Invoke-RestMethod -Method Get -Uri "https://apis.roblox.com/cloud/v2/$($task.path)" -Headers $headers
}
Write-Host "state: $($task.state)"

try {
	$logs = Invoke-RestMethod -Method Get -Uri "https://apis.roblox.com/cloud/v2/$($task.path)/logs?maxPageSize=10000" -Headers $headers
	foreach ($entry in $logs.luauExecutionSessionTaskLogs) {
		foreach ($m in $entry.messages) { Write-Host $m }
	}
} catch {
	Write-Host "(could not read logs: $($_.Exception.Message))"
}
if ($task.error) { Write-Host "ERROR: $($task.error.code) $($task.error.message)" }
if ($task.output) { Write-Host ("results: " + ($task.output.results | ConvertTo-Json -Depth 8 -Compress)) }
if ($task.state -ne "COMPLETE") { exit 1 }
