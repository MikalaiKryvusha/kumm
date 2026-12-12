                        if ($scn.name -eq 'kompfilm') {
                            $movieFolder = Join-Path $runDir 'video'
                            New-Item -ItemType Directory -Force $movieFolder | Out-Null
                            $name=$scene.id
                            $target=Join-Path $movieFolder "$name.mp4"
                            $windowPid=(Get-Process 'OblivionRemastered-Win64-Shipping' -ErrorAction Stop).Id
                            if ($windowPid -ne $game.Id) { throw 'Unexpected game window' }
                            $process=Get-Process -Id $game.Id
                            if ([int64]$hwnd -le 0 -or $process.MainWindowHandle -ne $hwnd) { throw 'Not the main game window' }
                            $src="gfxcapture=hwnd=$([int64]$hwnd):capture_cursor=0:capture_border=0:display_border=0:max_framerate=60:output_fmt=bgra"
                            $args0=@('-hide_banner','-nostdin','-loglevel','error','-y','-filter_complex',"$src[v]",'-map','[v]','-an','-t','26','-r','24','-fps_mode','cfr','-c:v','h264_nvenc','-preset','p4','-rc','vbr','-cq','15','-b:v','48M','-maxrate','88M','-bufsize','120M','-movflags','+faststart',$target)
                            $null=Send-Bench "kompview $($scene.shotMove)"
                            Wait-Game 1.5
                            Step "KOMP recording $name via HWND $hwnd"
                            $recorder=Start-Process ffmpeg.exe -WindowStyle Hidden -ArgumentList $args0 -PassThru -RedirectStandardError "$target.err"
                            Wait-Game 1.6
                            if ($recorder.HasExited -and (!(Test-Path $target) -or !(Get-Item $target).Length)) {
                                Step "Retrying $name with system-memory transfer"
                                $args0[6]="$src,hwdownload,format=bgra,format=nv12[v]"
                                $recorder=Start-Process ffmpeg.exe -WindowStyle Hidden -ArgumentList $args0 -PassThru -RedirectStandardError "$target.err2"
                            }
                            if (!$recorder.WaitForExit(36000)) { throw "Video capture timed out for $name" }
                            Send-Bench 'kompview reset'|Out-Null
                            $frames=& ffprobe.exe -v error -select_streams v:0 -show_entries stream=width,height,nb_frames -of csv=p=0 $target
                            if ($LASTEXITCODE -ne 0 -or $frames -ne '3840,2160,624') { throw "Video capture failed for $name ($frames)" }
                            Step "KOMP clip $name done"
                            Wait-Game 1
                            if ($scene.compare) {
                                $base = $script:kompOriginal.Clone()
                                $base['r.RayTracing.Culling.Radius']=40000
                                $alt = $base.Clone()
                                foreach ($prop in $scene.compare.PSObject.Properties) { $alt[$prop.Name]=$prop.Value }
                                $clip=Join-Path $movieFolder "$name-switch.mp4"
                                $args0[-1]=$clip
                                $args0[11]='36'
                                $recorder=Start-Process ffmpeg.exe -WindowStyle Hidden -ArgumentList $args0 -PassThru -RedirectStandardError "$clip.err"
                                $clock=[Diagnostics.Stopwatch]::StartNew()
                                for($i=0;$i -lt 10;$i++){
                                    $set=if($i%2 -eq 0){$base}else{$alt}
                                    $until=2.0+3*$i
                                    while ($clock.Elapsed.TotalSeconds -lt $until) {Start-Sleep -Milliseconds 10}
                                    foreach ($prop in $scene.compare.PSObject.Properties) {
                                        $n=$prop.Name
                                        $null=Send-Bench "cvar $n $($set[$n])"
                                    }
                                    Step "KOMP switch $name $i at $($clock.Elapsed.TotalSeconds)"
                                }
                                $null=$recorder.WaitForExit(12000)
                                foreach ($prop in $scene.compare.PSObject.Properties) {
                                    $n=$prop.Name
                                    $null=Send-Bench "cvar $n $($base[$n])"
                                }
                            }
                        }
