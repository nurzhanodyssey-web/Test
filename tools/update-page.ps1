# Fills the page of the game on Roblox (Open Cloud): name, description, server size, icon and pictures.
# The texts come from promo/description.md. Without -Apply it only shows what it would change.
#   powershell -ExecutionPolicy Bypass -File tools/update-page.ps1            the plan
#   powershell -ExecutionPolicy Bypass -File tools/update-page.ps1 -Apply     do it
# The key in ROBLOX_API_KEY needs: universe.place:read, universe.place:write, asset:read, asset:write.
# Uploaded pictures are remembered in promo/page-assets.json, so a second run does not upload them again.
param(
	[switch]$Apply,
	[string]$UniverseId = "10792044032",
	[string]$PlaceId = "99568551777247",
	[int]$ServerSize = 24, # six squares for four players
	[string]$Api = "https://apis.roblox.com",
	[string]$GamesApi = "https://games.roblox.com"
)
. (Join-Path $PSScriptRoot "open-cloud.ps1")
Add-Type -AssemblyName System.Drawing
$promo = Join-Path (Split-Path -Parent $PSScriptRoot) "promo"
$memory = Join-Path $promo "page-assets.json"

# the pictures of the page in their order, with a text for people who cannot see them
$pictures = @(
	@{ File = "thumbnail-1-clean.jpg"; Text = "Two workers with brooms look up at a giant robot: one half is under rust and dirt, the other half is clean" }
	@{ File = "thumbnail-2-run.jpg"; Text = "Four workers run down a dark street from Rust Mother, a huge metal spider with a white mask" }
	@{ File = "thumbnail-3-monsters.jpg"; Text = "The three monsters: Rust Mother is NORMAL, The Lamplighter is HARD, The Janitor is NIGHTMARE" }
	@{ File = "thumbnail-4-fight.jpg"; Text = "The clean giant robot stands against The Janitor in the ruined city" }
	@{ File = "thumbnail-5-friends.jpg"; Text = "A crew of four workers looks at the giant robot that sleeps at the end of the street" }
)

# the indented lines under a heading of description.md
$lines = [IO.File]::ReadAllLines((Join-Path $promo "description.md"), $utf8)
function Get-Block([string]$heading) {
	$inside = $false
	$block = foreach ($line in $lines) {
		if ($line.StartsWith("## ")) { $inside = $line.StartsWith("## $heading") }
		elseif ($inside) { if ($line.StartsWith("    ")) { $line.Substring(4) } else { $line.Trim() } }
	}
	return ($block -join "`n").Trim()
}
$name = Get-Block "Name"
$description = Get-Block "Description"
if ($name.Length -lt 3 -or $name.Length -gt 50) { throw "the name has $($name.Length) characters, 3 to 50 are allowed" }
if ($description.Length -lt 1 -or $description.Length -gt 1000) { throw "the description has $($description.Length) characters, 1 to 1000 are allowed" }

function Test-Picture([string]$file, [double]$ratio) {
	$path = Join-Path $promo $file
	$image = [Drawing.Image]::FromFile($path)
	$w = $image.Width; $h = $image.Height
	$image.Dispose()
	if ([math]::Abs($w / $h - $ratio) -gt 0.01) { throw "$file is $w x $h, this is the wrong shape" }
	return "{0,-26} {1} x {2}, {3} KB" -f $file, $w, $h, [math]::Round((Get-Item $path).Length / 1KB)
}

# what the page shows now (public, no key)
$now = (Invoke-RestMethod "$GamesApi/v1/games?universeIds=$UniverseId").data[0]
if (-not $now -or "$($now.rootPlaceId)" -ne $PlaceId) { throw "this game does not exist: $UniverseId / $PlaceId" }
$owner = if ($now.creator.type -eq "Group") { @{ groupId = "$($now.creator.id)" } } else { @{ userId = "$($now.creator.id)" } }
Write-Host "name:        $($now.name)  ->  $name"
Write-Host "description: $("$($now.description)".Length) characters  ->  $($description.Length) characters"
Write-Host "server size: $($now.maxPlayers)  ->  $ServerSize"
Write-Host "icon:        $(Test-Picture 'icon.png' 1)"
foreach ($p in $pictures) { Write-Host "picture:     $(Test-Picture $p.File (16 / 9))" }
if (-not $Apply) {
	Write-Host "This is only the plan. Add -Apply to change the page."
	exit 0
}

$uploaded = @{}
if (Test-Path $memory) { ([IO.File]::ReadAllText($memory, $utf8) | ConvertFrom-Json).PSObject.Properties | ForEach-Object { $uploaded[$_.Name] = $_.Value } }

# Uploads and changes are finished only when their operation is.
function Wait-Operation($operation, [string]$what) {
	foreach ($try in 1..40) {
		if ($operation.error) { throw "${what}: $($operation.error.code) $($operation.error.message)" }
		if ($operation.done -or -not $operation.operationId) { return $operation }
		Start-Sleep -Milliseconds (500 + 100 * $try)
		$operation = Invoke-Roblox "GET" "$Api/assets/v1/operations/$($operation.operationId)" $null "asset:write"
	}
	throw "${what}: Roblox did not finish in time, run this script again later"
}

function Send-Picture([string]$file, [string]$title) {
	$path = Join-Path $promo $file
	$hash = (Get-FileHash $path -Algorithm SHA256).Hash
	if (-not $uploaded[$hash]) {
		$request = @{
			assetType = "Image"; displayName = $title; description = "Picture for the page of the game"
			creationContext = @{ creator = $owner; assetPrivacy = "OpenUse" }
		} | ConvertTo-Json -Depth 5 -Compress
		$done = Wait-Operation (Invoke-Roblox "POST" "$Api/assets/v1/assets" { New-Form @{ request = $request } "application/json" "fileContent" $path } "asset:write") $file
		if (-not $done.response.assetId) { throw "${file}: Roblox gave no number for the picture" }
		$uploaded[$hash] = "$($done.response.assetId)"
		[IO.File]::WriteAllText($memory, ($uploaded | ConvertTo-Json), $utf8) # saved after every picture: a stop half way loses nothing
		Write-Host "uploaded:    $file -> $($uploaded[$hash]) ($($done.response.moderationResult.moderationState))"
	} else {
		Write-Host "known:       $file -> $($uploaded[$hash])"
	}
	return "assets/$($uploaded[$hash])"
}

# Changes one field of the place: icon or previews
function Set-PlaceAsset([string]$field, $value) {
	$request = @{ assetId = $PlaceId; $field = $value } | ConvertTo-Json -Depth 5 -Compress
	Wait-Operation (Invoke-Roblox "PATCH" "$Api/assets/v1/assets/${PlaceId}?updateMask=$field" { New-Form @{ request = $request } "application/json" } "asset:write") $field | Out-Null
}

$place = "$Api/cloud/v2/universes/$UniverseId/places/$PlaceId"
$texts = @{ displayName = $name; description = $description; serverSize = $ServerSize } | ConvertTo-Json -Compress
Invoke-Roblox "PATCH" "${place}?updateMask=displayName,description,serverSize" { New-Object System.Net.Http.StringContent($texts, $utf8, "application/json") } "universe.place:write" | Out-Null
$icon = Send-Picture "icon.png" "Clean The Giant Robot icon"
Set-PlaceAsset "icon" $icon
$list = @(foreach ($p in $pictures) { @{ asset = Send-Picture $p.File "Clean The Giant Robot $([IO.Path]::GetFileNameWithoutExtension($p.File))"; altText = $p.Text } })
Set-PlaceAsset "previews" $list

# read everything again; Roblox may show a change only after some seconds
foreach ($try in 1..8) {
	$real = Invoke-Roblox "GET" $place $null "universe.place:read"
	$art = Invoke-Roblox "GET" "$Api/assets/v1/assets/${PlaceId}?readMask=icon,previews" $null "asset:read"
	$checks = [ordered]@{
		"name" = $real.displayName -ceq $name
		"description" = "$($real.description)".Replace("`r", "") -ceq $description
		"server size" = $real.serverSize -eq $ServerSize
		"icon" = $art.icon -eq $icon
		"pictures" = (@($art.previews | ForEach-Object { $_.asset }) -join " ") -eq (@($list | ForEach-Object { $_.asset }) -join " ")
	}
	if ($checks.Values -notcontains $false) { break }
	Start-Sleep -Seconds 3
}
foreach ($k in $checks.Keys) { Write-Host ("checked:     {0,-12} {1}" -f $k, $(if ($checks[$k]) { "ok" } else { "NOT as wanted" })) }
if ($checks.Values -contains $false) { exit 1 }
Write-Host "Done. Players see the pictures after Roblox has looked at them."
