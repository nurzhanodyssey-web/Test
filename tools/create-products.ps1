# Creates the game passes and developer products of src/shared/Products.luau on Roblox (Open Cloud)
# and writes their ids back into that file. Items that already exist (same name) are reused, never doubled.
# Without -Create it only shows what it would do.
#   powershell -ExecutionPolicy Bypass -File tools/create-products.ps1            the plan
#   powershell -ExecutionPolicy Bypass -File tools/create-products.ps1 -Create    do it
# The key in ROBLOX_API_KEY needs: game-pass:read, game-pass:write, developer-product:read, developer-product:write.
# An icon is uploaded when promo/store/<key>.png exists.
param(
	[switch]$Create,
	[string]$UniverseId = "10792044032",
	[string]$Api = "https://apis.roblox.com"
)
. (Join-Path $PSScriptRoot "open-cloud.ps1")
$root = Split-Path -Parent $PSScriptRoot
$file = Join-Path $root "src\shared\Products.luau"
$icons = Join-Path $root "promo\store"

# the two kinds of things for sale: address, name of the list and of the id in the answers
$kinds = @{
	Pass = @{ Url = "$Api/game-passes/v1/universes/$UniverseId/game-passes"; List = "gamePasses"; Id = "gamePassId"; Scope = "game-pass" }
	Item = @{ Url = "$Api/developer-products/v2/universes/$UniverseId/developer-products"; List = "developerProducts"; Id = "productId"; Scope = "developer-product" }
}

function Get-Existing($kind) {
	$all = @()
	$token = ""
	do {
		$url = "$($kind.Url)/creator?pageSize=50"
		if ($token) { $url += "&pageToken=" + [Uri]::EscapeDataString($token) }
		$page = Invoke-Roblox "GET" $url $null "$($kind.Scope):read"
		$all += @($page.($kind.List))
		$token = $page.nextPageToken
	} while ($token)
	return $all | Where-Object { $_ }
}

function New-ItemForm($def) {
	$icon = Join-Path $icons "$($def.Key).png"
	if (-not (Test-Path $icon)) { $icon = "" }
	$fields = [ordered]@{ name = $def.Name; description = $def.Desc; price = "$($def.Price)"; isForSale = "true" }
	return , (New-Form $fields "" "imageFile" $icon)
}

# what the game sells
$source = [IO.File]::ReadAllText($file, $utf8)
$border = $source.IndexOf("Products.Items = {")
$defs = foreach ($m in [regex]::Matches($source, 'key = "(\w+)", id = (\d+), price = (\d+), name = "([^"]+)", desc = "([^"]+)"')) {
	$g = $m.Groups
	[pscustomobject]@{
		Kind = if ($m.Index -lt $border) { "Pass" } else { "Item" }
		Key = $g[1].Value; Id = [long]$g[2].Value; Price = [int]$g[3].Value; Name = $g[4].Value; Desc = $g[5].Value
		Icon = Test-Path (Join-Path $icons "$($g[1].Value).png")
	}
}
if (@($defs).Count -ne 11) { throw "expected 11 items in Products.luau, found $(@($defs).Count)" }
$defs | Format-Table Kind, Key, Id, Price, Icon, Name -AutoSize | Out-String | Write-Host

if (-not $Create) {
	Write-Host "This is only the plan. Add -Create to create the items with id 0."
	exit 0
}

foreach ($kindName in "Pass", "Item") {
	$kind = $kinds[$kindName]
	$existing = Get-Existing $kind
	foreach ($def in $defs | Where-Object { $_.Kind -eq $kindName -and $_.Id -eq 0 }) {
		$found = $existing | Where-Object { $_.name -eq $def.Name } | Select-Object -First 1
		if ($found) {
			$def.Id = $found.($kind.Id)
			Write-Host "already there: $($def.Name) -> $($def.Id)"
		} else {
			$made = Invoke-Roblox "POST" $kind.Url { New-ItemForm $def } "$($kind.Scope):write"
			$def.Id = $made.($kind.Id)
			Write-Host "created: $($def.Name) -> $($def.Id)"
			Start-Sleep -Milliseconds 500
		}
		# saved after every item: a stop half way loses nothing
		$source = [regex]::Replace($source, "(key = `"$($def.Key)`", id = )\d+", "`${1}$($def.Id)")
		[IO.File]::WriteAllText($file, $source, $utf8)
	}
	# a missing permission can look like a success, so read everything again
	$existing = Get-Existing $kind
	foreach ($def in $defs | Where-Object { $_.Kind -eq $kindName }) {
		$real = $existing | Where-Object { $_.($kind.Id) -eq $def.Id } | Select-Object -First 1
		if (-not $real) { throw "$($def.Name) is not on Roblox" }
		$price = $real.priceInformation.defaultPriceInRobux
		$note = if ($price -ne $def.Price -or -not $real.isForSale) { "  <- CHECK: price $price, for sale $($real.isForSale)" } else { "" }
		Write-Host ("checked: {0,-18} {1,5} R$ {2}{3}" -f $def.Name, $price, $def.Id, $note)
	}
}
Write-Host "Done. Products.luau has the ids; publish the game to switch the store on."
