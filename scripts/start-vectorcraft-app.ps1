# Starts the VectorCraft desktop app (optional file) and reports whether its
# agent window is discoverable by `vectorcraft-cli mcp` (plain, no --headless).
#
# Windows PowerShell 5.1+ / PowerShell 7+. Idempotent: if VectorCraft already
# runs, it only reports status.
#
#   .\start-vectorcraft-app.ps1                       # just open the app
#   .\start-vectorcraft-app.ps1 -File .\poster.svg    # open a document
#   .\start-vectorcraft-app.ps1 -WaitAgent 30         # wait up to 30 s for agent-connection.json
#
# Enabling the live window is a PERSON's choice and is never changed here:
#   VectorCraft > Edit > Preferences > AI Integrations >
#     [x] Let AI agents use this window   [x] Allow Agent Control
# While that is on, the app writes agent-connection.json into its settings
# folder (%APPDATA%\VectorCraft on Windows); plain `vectorcraft-cli mcp`
# (the skill's default MCP launcher) attaches to this window automatically.
# With the switch off, the launcher silently runs a private headless session.
param(
    [string]$File,
    [int]$WaitAgent = 0,
    [switch]$Quiet
)

$ErrorActionPreference = 'Stop'

function Find-VectorCraftApp {
    if ($env:VECTORCRAFT_APP -and (Test-Path -LiteralPath $env:VECTORCRAFT_APP)) {
        return (Resolve-Path -LiteralPath $env:VECTORCRAFT_APP).ProviderPath
    }
    $dirs = @()
    if ($env:ProgramFiles) { $dirs += (Join-Path $env:ProgramFiles 'VectorCraft') }
    if (${env:ProgramFiles(x86)}) { $dirs += (Join-Path ${env:ProgramFiles(x86)} 'VectorCraft') }
    if ($env:LOCALAPPDATA) {
        $dirs += (Join-Path $env:LOCALAPPDATA 'Programs\VectorCraft')
        $dirs += (Join-Path $env:LOCALAPPDATA 'Programs\ArtCraft\VectorCraft')
    }
    foreach ($d in $dirs) {
        $exe = Join-Path $d 'vectorcraft.exe'
        if (Test-Path -LiteralPath $exe) { return $exe }
    }
    $cmd = Get-Command 'vectorcraft.exe' -ErrorAction SilentlyContinue
    if ($cmd) { return $cmd.Source }
    return $null
}

function Get-AgentConnectionPath {
    $settings = Join-Path $env:APPDATA 'VectorCraft'
    return (Join-Path $settings 'agent-connection.json')
}

$app = Find-VectorCraftApp
$conn = Get-AgentConnectionPath

$existing = Get-Process -Name 'vectorcraft' -ErrorAction SilentlyContinue | Select-Object -First 1
if (-not $existing) {
    if (-not $app) {
        throw 'VectorCraft app not found. Install VectorCraft 0.26+ or set VECTORCRAFT_APP to vectorcraft.exe.'
    }
    $proc = $null
    if ($File) {
        if (-not (Test-Path -LiteralPath $File)) { throw "File not found: $File" }
        $full = (Resolve-Path -LiteralPath $File).ProviderPath
        $proc = Start-Process -FilePath $app -ArgumentList @(('"' + $full + '"')) -PassThru
    } else {
        $proc = Start-Process -FilePath $app -PassThru
    }
    if (-not $Quiet) { Write-Output "VectorCraft started (pid $($proc.Id)): $app" }
} else {
    if (-not $Quiet) { Write-Output "VectorCraft is already running (pid $($existing.Id))." }
    if ($File) {
        $full = (Resolve-Path -LiteralPath $File).ProviderPath
        Start-Process -FilePath $full | Out-Null
        if (-not $Quiet) { Write-Output "Asked Windows to open: $full" }
    }
}

# agent-connection.json only exists while the person has enabled AI Integrations
# and the window is serving agents. It disappears when the switch is turned off.
$deadline = (Get-Date).AddSeconds([Math]::Max(0, $WaitAgent))
while ($true) {
    if (Test-Path -LiteralPath $conn) { break }
    if ((Get-Date) -ge $deadline) { break }
    Start-Sleep -Milliseconds 500
}

if (Test-Path -LiteralPath $conn) {
    try {
        $info = Get-Content -LiteralPath $conn -Raw -Encoding UTF8 | ConvertFrom-Json
        if (-not $Quiet) {
            Write-Output "Agent window is discoverable: $conn (port $($info.port), pid $($info.pid))"
            Write-Output 'Plain `vectorcraft-cli mcp` (the skill default) attaches to this window. Agent file access stays inside the agent folders - run the `agent_folders` tool to see them.'
        }
    } catch {
        if (-not $Quiet) { Write-Output "agent-connection.json exists but could not be parsed yet: $conn" }
    }
} else {
    if (-not $Quiet) {
        Write-Output "No agent-connection.json yet: $conn"
        Write-Output 'Live window mode is OFF (or still starting). To let agents drive THIS window: Edit > Preferences > AI Integrations > turn on "Let AI agents use this window" and "Allow Agent Control". Without it, `vectorcraft-cli mcp` runs a private headless session (full engine, no visible window, full file access unless automation roots are set).'
    }
}
