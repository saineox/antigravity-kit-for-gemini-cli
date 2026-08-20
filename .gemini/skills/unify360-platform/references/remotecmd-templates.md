# Unify360 RemoteCMD JSON Template Guidelines (Tier 2 Reference)

> Load this reference when the issue involves: RemoteCMD, JSON template, CommandLine, Script, RCMD_FilesToUpload.

## JSON Schema Anatomy

Every Unify360 RemoteCMD template must have these root-level keys:

| Key | Type | Description |
|---|---|---|
| `CommandLine` | Object | Execution command arrays by OS (`linux`, `windows`) |
| `EnvironmentVariables` | Array | Key-value maps for target execution shells |
| `Name` | String | Unique template identifier in the Unify360 catalog |
| `RequestType` | String | Must always be `"RemoteCMD"` |
| `Script` | Array | Inline script blocks mapped to OS types |

## Artifact Harvesting (`RCMD_FilesToUpload`)

Declare files to automatically stream back to the central database:

```json
"EnvironmentVariables": [
   {
      "name": "RCMD_FilesToUpload",
      "value": [
         "Diagnostic_Report.txt",
         "Open_Ports_Inventory"
      ]
   }
]
```

**How it works**: Script generates files → script exits 0 → Unify360 scans for matches → files uploaded as downloadable artifacts.

## Cross-Platform Parity

### CommandLine Mapping
```json
"CommandLine": {
   "linux": ["sudo", "-E", "bash", "target_script.sh"],
   "windows": ["powershell.exe", "-ExecutionPolicy", "Bypass", "-f", "target_script.ps1"]
}
```

### Script Object Mapping
```json
"Script": [
   {
      "content": "#!/bin/bash\necho 'Running on Linux!'\nexit 0\n",
      "encoding": "text",
      "file_output_name": "target_script.sh",
      "os-type": "linux"
   },
   {
      "content": "Write-Host 'Running on Windows!' -ForegroundColor Green\n",
      "encoding": "text",
      "file_output_name": "target_script.ps1",
      "os-type": "windows"
   }
]
```

## Strict JSON Escaping Playbook

| Character | Raw | Escaped | Description |
|---|---|---|---|
| Double Quote | `"` | `\"` | Must escape everywhere in scripts |
| Backslash | `\` | `\\` | Must escape in paths, regexes, PowerShell |
| Newline / LF | `[Enter]` | `\n` | Multi-line scripts joined with `\n` |
| Carriage Return | `\r` | *(OMIT)* | Always remove Windows `\r` entirely |

## Certified Production-Ready Boilerplate

```json
{
   "CommandLine": {
      "linux": ["sudo", "-E", "bash", "diagnostic_probe.sh"],
      "windows": ["powershell.exe", "-ExecutionPolicy", "Bypass", "-f", "diagnostic_probe.ps1"]
   },
   "EnvironmentVariables": [
      {
         "name": "RCMD_FilesToUpload",
         "value": ["Diagnostic_Summary.txt"]
      }
   ],
   "Name": "allOS_Connectivity_Diagnostic_Template",
   "RequestType": "RemoteCMD",
   "Script": [
      {
         "content": "#!/bin/bash\n(\necho \"=== Host Connectivity Diagnostics Summary ===\"\necho \"Timestamp : $(date)\"\necho \"Target    : $(hostname)\"\n\necho \"Checking port 443 reachability to CrowdStrike Cloud...\"\nif curl -s -o /dev/null --connect-timeout 3 \"https://ts01-lanner-lion.cloudsink.net:443\" 2>/dev/null; then\n    echo \"[ OK ] Cloud Reachable\"\nelse\n    echo \"[FAIL] Cloud Unreachable\"\nfi\n) > Diagnostic_Summary.txt\necho \"Diagnostics generated successfully.\"\nexit 0\n",
         "encoding": "text",
         "file_output_name": "diagnostic_probe.sh",
         "os-type": "linux"
      },
      {
         "content": "$report = @()\n$report += \"=== Host Connectivity Diagnostics Summary ===\"\n$report += \"Timestamp : $(Get-Date)\"\n$report += \"Target    : $env:COMPUTERNAME\"\n\nWrite-Host \"Checking connection...\"\n$tcp = New-Object System.Net.Sockets.TcpClient\n$connect = $tcp.BeginConnect(\"ts01-lanner-lion.cloudsink.net\", 443, $null, $null)\n$wait = $connect.AsyncWaitHandle.WaitOne(3000, $false)\nif ($wait) {\n    $tcp.EndConnect($connect)\n    $report += \"[ OK ] Cloud Reachable\"\n} else {\n    $report += \"[FAIL] Cloud Unreachable\"\n}\n$tcp.Close()\n\n$report | Out-File -FilePath Diagnostic_Summary.txt -Encoding ASCII\nWrite-Host \"Diagnostics completed.\" -ForegroundColor Green\n",
         "encoding": "text",
         "file_output_name": "diagnostic_probe.ps1",
         "os-type": "windows"
      }
   ]
}
```

Use this boilerplate as the baseline for all new RemoteCMD automation templates.
