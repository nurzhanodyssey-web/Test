# Shared by create-products.ps1 and update-page.ps1: the key and the requests to Roblox Open Cloud.
$ErrorActionPreference = "Stop"
$utf8 = New-Object System.Text.UTF8Encoding($false)
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
Add-Type -AssemblyName System.Net.Http

$key = $env:ROBLOX_API_KEY
if (-not $key) { $key = [Environment]::GetEnvironmentVariable("ROBLOX_API_KEY", "User") }
if (-not $key) { throw "ROBLOX_API_KEY is not set" }
$http = New-Object System.Net.Http.HttpClient
$http.DefaultRequestHeaders.Add("x-api-key", $key)

# Sends a request; returns the parsed answer or throws a readable error. Waits when Roblox asks to slow down.
# $body is a block that makes the content. It runs in here, so it must not use the names of this function.
function Invoke-Roblox([string]$method, [string]$url, [scriptblock]$body, [string]$scope) {
	foreach ($try in 1..5) {
		$message = New-Object System.Net.Http.HttpRequestMessage((New-Object System.Net.Http.HttpMethod($method)), $url)
		if ($body) { $message.Content = & $body }
		$answer = $http.SendAsync($message).Result
		$text = $utf8.GetString($answer.Content.ReadAsByteArrayAsync().Result)
		if ([int]$answer.StatusCode -eq 429) { Start-Sleep -Seconds (2 * $try); continue }
		if (-not $answer.IsSuccessStatusCode) {
			$hint = if ([int]$answer.StatusCode -in 401, 403) { " (does the key have the permission $scope ?)" } else { "" }
			throw "$method $url -> $([int]$answer.StatusCode)$hint $text"
		}
		return $text | ConvertFrom-Json
	}
	throw "Roblox keeps asking to slow down, try again later"
}

# A form with text fields and at most one picture. fields: name -> text; type: the content type of the text fields (or nothing)
function New-Form($fields, [string]$type, [string]$fileField, [string]$file) {
	$border = "form" + [Guid]::NewGuid().ToString("N")
	$form = New-Object System.Net.Http.MultipartFormDataContent($border)
	$form.Headers.Remove("Content-Type") | Out-Null
	$form.Headers.TryAddWithoutValidation("Content-Type", "multipart/form-data; boundary=$border") | Out-Null # .NET puts it in quotes, not every server likes that
	foreach ($k in $fields.Keys) {
		$part = New-Object System.Net.Http.StringContent([string]$fields[$k], $utf8)
		$part.Headers.ContentType = if ($type) { New-Object System.Net.Http.Headers.MediaTypeHeaderValue($type) } else { $null }
		$form.Add($part, "`"$k`"")
	}
	if ($file) {
		$part = New-Object System.Net.Http.ByteArrayContent(, [IO.File]::ReadAllBytes($file))
		$part.Headers.ContentType = New-Object System.Net.Http.Headers.MediaTypeHeaderValue($(if ($file -like "*.png") { "image/png" } else { "image/jpeg" }))
		$form.Add($part, "`"$fileField`"", "`"$(Split-Path -Leaf $file)`"")
	}
	return , $form
}
