-- FNF: Neon Showdown
-- First Psych Engine Lua script.
-- Place this file inside mods/NeonShowdown/scripts/.

local introTag = 'neonShowdownIntro'

function onCreatePost()
    makeLuaText(introTag, 'NEON SHOWDOWN', 600, 0, 35)
    setTextSize(introTag, 32)
    setTextAlignment(introTag, 'center')
    setTextColor(introTag, '66FFFF')
    screenCenter(introTag, 'x')
    setProperty(introTag .. '.alpha', 0)
    addLuaText(introTag)

    doTweenAlpha('neonIntroIn', introTag, 1, 0.8, 'quadOut')
    runTimer('neonIntroHold', 1.8)
end

function onTimerCompleted(tag)
    if tag == 'neonIntroHold' then
        doTweenAlpha('neonIntroOut', introTag, 0, 0.8, 'quadIn')
    end
end

function onDestroy()
    cancelTimer('neonIntroHold')
end
