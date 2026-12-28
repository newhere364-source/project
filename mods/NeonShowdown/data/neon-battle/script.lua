-- FNF: Neon Showdown
-- Psych Engine 0.7.3 song script for "Neon Battle".

local titleTag = 'neonBattleTitle'

function onCreatePost()
    makeLuaText(titleTag, 'NEON BATTLE', 500, 0, 110)
    setTextSize(titleTag, 34)
    setTextAlignment(titleTag, 'center')
    setTextColor(titleTag, '66FFFF')
    screenCenter(titleTag, 'x')
    setProperty(titleTag .. '.alpha', 0)
    addLuaText(titleTag)
end

function onSongStart()
    doTweenAlpha('neonBattleTitleIn', titleTag, 1, 0.5, 'quadOut')
    runTimer('neonBattleTitleHold', 1.5)
end

function onTimerCompleted(tag)
    if tag == 'neonBattleTitleHold' then
        doTweenAlpha('neonBattleTitleOut', titleTag, 0, 0.7, 'quadIn')
    end
end
