// KUMM: run the actual page call path without playback. A broken tool must leave only text.
import { signalCall, callPhrase, cfgOf } from '../.kaif/tools/contour/review.mjs'
import { projectVoiceCommand } from '../.kaif/tools/contour/voice-soft.mjs'
import { join,resolve } from 'node:path'
import { existsSync,readFileSync,writeFileSync,mkdirSync,mkdtempSync,readdirSync,rmSync } from 'node:fs'
import assert from 'node:assert/strict'
const tool=projectVoiceCommand(process.cwd())
assert(tool?.some(x=>x.endsWith('/silero_tts/say.py')))
const scratch=mkdtempSync(resolve('.work/tmp/voice-check-'))
const cfg=cfgOf(process.cwd())
const msg=callPhrase({title:'Настройки панели',kind:'interview',nWait:1},cfg)
process.env.KAIF_VOICE_TOOL=process.env.KAIF_VOICE_FILE_TOOL='missing-old-path'
try {
  for(const name of ['render','missing','quiet']){
    const dir=join(scratch,name)
    const out=join(dir,'render.wav')
    mkdirSync(join(dir,'.kaif'),{recursive:true})
    const cmd=name==='missing'?[join(dir,'no-such-tool.exe'),'{file}']:[...tool,'--no-play','--out',out]
    writeFileSync(join(dir,'.kaif','kaif.json'),JSON.stringify({language:'ru',projectName:'KUMM',contour:{voiceFileTool:cmd}}))
    const log=[]
    await new Promise((ok,fail)=>{
      const timer=setTimeout(()=>fail(new Error(name+' timed out')),name==='render'?60000:3000)
      signalCall(dir,msg,{quiet:name==='quiet',log:s=>{
        log.push(s)
        if(s.includes('project voice exit=') || s.includes('suppressed')){clearTimeout(timer);ok()}
      }})
    })
    assert(!existsSync(join(dir,'.kaif/.contour-tmp/call-voice.wav')))
    assert(!existsSync(join(dir,'.kaif/.contour-tmp/call.wav')))
    if(name==='render'){
      const wav=readFileSync(out)
      assert.equal(wav.toString('ascii',0,4),'RIFF')
      assert(wav.length>200000 && log.some(s=>s.includes('exit=0 soft voice:')))
      assert.equal(readdirSync(join(dir,'voice')).length,1)
      console.log(log.at(-1),wav.length)
    }else{
      assert(!existsSync(out))
      assert(log.some(s=>s.includes(name==='missing'?'banner only':'suppressed')))
    }
    console.log(name,'PASS')
  }
}finally{rmSync(scratch,{recursive:true,force:true})}
