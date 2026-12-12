                    # KOMP scene settings. This block runs inside the local 2.0.1 static scene driver.
                    if ($scn.name -eq 'komp040') {
                        if (!$script:kompOriginal) {
                            $script:kompOriginal = @{}
                            foreach ($key in $scn.kompKeys) {
                                $script:kompOriginal[$key] = (Send-Bench "get $key") -replace '^.*=', ''
                            }
                            Step ("KOMP baseline " + ($script:kompOriginal | ConvertTo-Json -Compress))
                        }
                        $wanted = $script:kompOriginal.Clone()
                        foreach ($v in $scene.preset.PSObject.Properties) { $wanted[$v.Name] = $v.Value }
                        foreach ($key in $wanted.Keys) {
                            if ("$($wanted[$key])" -match '^-?[0-9]+([.][0-9]+)?$') {
                                Send-Bench "cvar $key $($wanted[$key])" | Out-Null
                            }
                        }
                        Wait-Game 1
                        $actual = @{}
                        foreach ($key in $wanted.Keys) { $actual[$key] = (Send-Bench "get $key") -replace '^.*=', '' }
                        $size = [OblvBench.ImageTools]::ClientSize($hwnd)
                        if ($size[0] -ne 3840 -or $size[1] -ne 2160) { throw "Invalid KOMP frame size $size" }
                        Step ("KOMP " + $scene.id + " " + ($actual | ConvertTo-Json -Compress))
                    }
