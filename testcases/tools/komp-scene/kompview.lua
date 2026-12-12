-- Camera offsets in centimetres and degrees. The actor under the camera stays put.
function V.kompview(rest)
    if rest == "reset" then cam.komp=nil;cam.snap=true;return "reset" end
    if not (cam.on and cam.x and cam.actor and cam.actor:IsValid()) then error("no spectator camera") end
    local n={}
    for token in rest:gmatch("%S+") do n[#n+1]=assert(tonumber(token)) end
    if #n~=6 then error("duration forward side lift pan tilt") end
    cam.komp={start=os.clock()+3.5,duration=n[1],forward=n[2],side=n[3],lift=n[4],pan=n[5],tilt=n[6],
        x=cam.x,y=cam.y,z=cam.z,yaw=cam.yaw,pitch=cam.pitch}
    cam.snap=true
    return "ready"
end
