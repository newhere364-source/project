-- FNF: Neon Showdown
-- Psych Engine 0.7.3 stage script.
-- This stage uses generated rectangles so it needs no external background image.

function onCreate()
    makeLuaSprite('neonSky', '', -800, -500)
    makeGraphic('neonSky', 3000, 1800, '090B2B')
    setScrollFactor('neonSky', 0.1, 0.1)
    addLuaSprite('neonSky', false)

    makeLuaSprite('neonGlow', '', -800, 430)
    makeGraphic('neonGlow', 3000, 600, '17105A')
    setScrollFactor('neonGlow', 0.65, 0.65)
    addLuaSprite('neonGlow', false)

    -- Neon skyline blocks.
    local buildings = {
        {-500, 40, 180, 520, '101C55'},
        {-280, 160, 210, 400, '122B70'},
        {-20, 0, 190, 560, '101C55'},
        {220, 130, 180, 430, '122B70'},
        {450, 20, 220, 540, '101C55'},
        {720, 150, 190, 410, '122B70'},
        {960, 30, 220, 530, '101C55'},
        {1230, 140, 190, 420, '122B70'}
    }

    for i = 1, #buildings do
        local b = buildings[i]
        local tag = 'neonBuilding' .. i
        makeLuaSprite(tag, '', b[1], b[2])
        makeGraphic(tag, b[3], b[4], b[5])
        setScrollFactor(tag, 0.45, 0.45)
        addLuaSprite(tag, false)
    end

    -- Glowing floor.
    makeLuaSprite('neonFloor', '', -800, 700)
    makeGraphic('neonFloor', 3000, 500, '101044')
    setScrollFactor('neonFloor', 1, 1)
    addLuaSprite('neonFloor', false)

    -- Floor highlight strip.
    makeLuaSprite('neonFloorLine', '', -800, 700)
    makeGraphic('neonFloorLine', 3000, 8, '00D9FF')
    setProperty('neonFloorLine.alpha', 0.65)
    setScrollFactor('neonFloorLine', 1, 1)
    addLuaSprite('neonFloorLine', false)
end
