    -- KOMP trailer. Move only the spectator camera, on game frames, from the settled point.
    if cam.komp then
        local c = cam.komp
        local t = math.max(0, math.min(1, (now-c.start)/c.duration))
        -- Soft acceleration at both ends, with most of the shot moving at nearly constant speed.
        local u = t - 0.62*math.sin(2*math.pi*t)/(2*math.pi)
        local a0 = math.rad(c.yaw)
        local along = c.forward*u
        local across = c.side*u
        tx = c.x + along*math.cos(a0) - across*math.sin(a0)
        ty = c.y + along*math.sin(a0) + across*math.cos(a0)
        tz = c.z + c.lift*u
        tyaw = c.yaw + c.pan*(u-0.5)
        tpitch = c.pitch + c.tilt*(u-0.5)
        posTau,rotTau,stages=0.16,0.2,2
    end
