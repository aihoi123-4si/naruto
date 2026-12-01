import streamlit as st
import base64, os

st.set_page_config(page_title="Ninja Chakra Online", layout="wide")
st.markdown("<h1 style='text-align:center;color:#ff8a2a;margin:0'>🥷 NINJA CHAKRA ONLINE ⚡</h1>", unsafe_allow_html=True)

# ================= NHẠC NỀN =================
# Đặt file nhạc (mp3/ogg/wav/m4a) cùng thư mục với file .py này (hoặc music/, assets/, static/)
# hoặc tải lên ở ô bên dưới. Nếu không có file, game tự phát nhạc tổng hợp.
AUDIO_MIME = {".mp3": "audio/mpeg", ".ogg": "audio/ogg", ".wav": "audio/wav",
              ".m4a": "audio/mp4", ".aac": "audio/aac", ".flac": "audio/flac"}
MAX_MB = 25

def _find_music():
    here = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.getcwd()
    folders = [here, os.path.join(here, "music"), os.path.join(here, "assets"),
               os.path.join(here, "static"), os.getcwd()]
    found, seen = [], set()
    for folder in folders:
        if folder in seen or not os.path.isdir(folder):
            continue
        seen.add(folder)
        for name in sorted(os.listdir(folder)):
            if os.path.splitext(name)[1].lower() in AUDIO_MIME:
                found.append(os.path.join(folder, name))
    pref = ("ninja", "naruto", "theme", "music", "bgm", "nhac", "song")
    found.sort(key=lambda p: (0 if any(k in os.path.basename(p).lower() for k in pref) else 1))
    return found[0] if found else None

@st.cache_data(show_spinner=False)
def _file_to_uri(path, mtime):
    ext = os.path.splitext(path)[1].lower()
    with open(path, "rb") as f:
        data = f.read()
    return f"data:{AUDIO_MIME.get(ext, 'audio/mpeg')};base64," + base64.b64encode(data).decode()

music_uri, music_label = "", "Chưa có file nhạc -> dùng nhạc tổng hợp dự phòng"
with st.expander("🎵 Nhạc nền (bấm để tải file nhạc nếu muốn)"):
    up = st.file_uploader("Chọn file nhạc", type=[e[1:] for e in AUDIO_MIME])
    if up is not None:
        if up.size > MAX_MB * 1024 * 1024:
            st.warning(f"File lớn hơn {MAX_MB} MB, hãy chọn file nhỏ hơn.")
        else:
            ext = os.path.splitext(up.name)[1].lower()
            music_uri = f"data:{AUDIO_MIME.get(ext, 'audio/mpeg')};base64," + base64.b64encode(up.getvalue()).decode()
            music_label = f"Đang dùng file đã tải lên: {up.name}"
    if not music_uri:
        p = _find_music()
        if p and os.path.getsize(p) <= MAX_MB * 1024 * 1024:
            music_uri = _file_to_uri(p, os.path.getmtime(p))
            music_label = f"Đang dùng file: {os.path.basename(p)}"
    st.caption(music_label + "  •  Nhạc bắt đầu phát sau cú bấm chuột đầu tiên trong game.")

game_code = r"""
<!DOCTYPE html>
<html><head><meta charset="utf-8">
<style>
html,body{margin:0;padding:0;background:#0b0f14;height:100%;overflow:hidden}
#c{position:absolute;left:0;top:0;border-radius:10px;box-shadow:0 6px 30px rgba(0,0,0,.6);touch-action:none;user-select:none;cursor:crosshair}
</style></head>
<body><canvas id="c" width="900" height="600"></canvas>
<script>
"""

JS_BASE = r"""
const MUSIC_SRC="__MUSIC_SRC__";
const store={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
if(typeof CanvasRenderingContext2D!=='undefined'&&!CanvasRenderingContext2D.prototype.roundRect){
  CanvasRenderingContext2D.prototype.roundRect=function(x,y,w,h,r){r=Array.isArray(r)?(r[0]||0):(r||0);this.moveTo(x+r,y);this.arcTo(x+w,y,x+w,y+h,r);this.arcTo(x+w,y+h,x,y+h,r);this.arcTo(x,y+h,x,y,r);this.arcTo(x,y,x+w,y,r);this.closePath();};
}
const cv=document.getElementById('c'); const ctx=cv.getContext('2d');
const W=900,H=600;
let isMuted=store.get('nrpg_muted')==='1', sfxOn=store.get('nrpg_sfx')!=='0';

// ---------- Âm thanh ----------
const AC=window.AudioContext||window.webkitAudioContext; let au=null;
function initAudio(){ try{ if(!au&&AC) au=new AC(); if(au&&au.state==='suspended') au.resume(); }catch(e){ au=null; } }
function tone(type,f1,f2,dur,vol,delay){
  if(!sfxOn) return; initAudio(); if(!au) return; const t=au.currentTime+(delay||0);
  const o=au.createOscillator(), g=au.createGain(); o.type=type; o.frequency.setValueAtTime(f1,t);
  if(f2!==f1) o.frequency.exponentialRampToValueAtTime(Math.max(20,f2),t+dur);
  g.gain.setValueAtTime(vol,t); g.gain.exponentialRampToValueAtTime(.0001,t+dur); o.connect(g); g.connect(au.destination); o.start(t); o.stop(t+dur+.02);
}
const SFXF={
  swing:()=>tone('sawtooth',420,180,.09,.07), hit:()=>tone('square',220,90,.07,.09), crit:()=>{tone('square',500,200,.1,.1);tone('triangle',900,400,.1,.08);},
  skill:()=>{tone('sawtooth',300,700,.18,.1);tone('triangle',600,200,.2,.07);}, boom:()=>{tone('sawtooth',150,35,.45,.22);},
  zap:()=>tone('square',1100,300,.12,.08), heal:()=>{tone('sine',500,800,.2,.12);tone('sine',800,1100,.2,.1,.12);},
  level:()=>[523,659,784,1047,1319].forEach((f,i)=>tone('triangle',f,f,.22,.15,i*.1)), loot:()=>{tone('sine',900,1400,.12,.14);tone('sine',1200,1800,.14,.12,.1);},
  rare:()=>[784,988,1175,1568,1976].forEach((f,i)=>tone('triangle',f,f,.3,.17,i*.12)), boss:()=>{tone('sawtooth',90,50,1.1,.25);tone('square',70,40,1.1,.15,.2);},
  hurt:()=>tone('sawtooth',160,70,.15,.12), dash:()=>tone('triangle',700,200,.14,.08), ui:()=>tone('square',700,900,.05,.05), die:()=>[330,262,196,131].forEach((f,i)=>tone('sawtooth',f,f*.9,.35,.15,i*.2)),
  coin:()=>tone('square',988,1318,.08,.07), buy:()=>{tone('square',700,900,.06,.07);tone('square',900,1200,.08,.07,.07);}, bad:()=>tone('square',150,110,.12,.09)
};
function snd(n){ try{ SFXF[n](); }catch(e){} }

// ---------- Nhạc nền ----------
let useSynth=!MUSIC_SRC||MUSIC_SRC.indexOf('__MUSIC')===0, musicOn=false, synthTimer=null, mstep=0;
const bgm=new Audio();
if(!useSynth){ bgm.src=MUSIC_SRC; bgm.loop=true; bgm.volume=.55; bgm.addEventListener('error',()=>{ useSynth=true; if(musicOn&&!isMuted) startSynth(); }); }
const MEL=[330,0,392,440,0,494,440,392,330,0,294,330,0,262,0,0,330,0,392,440,0,523,494,440,392,0,330,294,262,0,0,0], BAS=[82,82,98,98,73,73,82,82];
function nt(type,f,d,v,t){ const o=au.createOscillator(), g=au.createGain(); o.type=type; o.frequency.value=f; g.gain.setValueAtTime(v,t); g.gain.linearRampToValueAtTime(.0001,t+d); o.connect(g); g.connect(au.destination); o.start(t); o.stop(t+d); }
function startSynth(){
  if(synthTimer) return; initAudio(); if(!au) return;
  synthTimer=setInterval(()=>{ if(isMuted||PAUSED) return; const t=au.currentTime, f=MEL[mstep%32]*(boss?1.12:1);
    if(f) nt('square',f,.22,.025,t); if(mstep%2===0) nt('triangle',BAS[(mstep>>1)%8]*(boss?1.2:1),.4,.06,t); if(boss&&mstep%4===0) nt('sawtooth',55,.2,.03,t); mstep++; },230);
}
function stopSynth(){ if(synthTimer){ clearInterval(synthTimer); synthTimer=null; } }
function playMusic(){ if(isMuted) return; if(useSynth){ startSynth(); return; } try{ const p=bgm.play(); if(p&&p.catch) p.catch(()=>{}); }catch(e){} }
function pauseMusic(){ stopSynth(); try{ bgm.pause(); }catch(e){} }
function toggleMusic(){ isMuted=!isMuted; store.set('nrpg_muted',isMuted?'1':'0'); if(isMuted) pauseMusic(); else playMusic(); }
function toggleSfx(){ sfxOn=!sfxOn; store.set('nrpg_sfx',sfxOn?'1':'0'); }

// ---------- Tiện ích ----------
const E_=(c,x,y,rx,ry,f,s,r,lw)=>{c.beginPath();c.ellipse(x,y,rx,ry,r||0,0,7);if(f){c.fillStyle=f;c.fill();}if(s){c.strokeStyle=s;c.lineWidth=lw||2;c.stroke();}};
const C_=(c,x,y,r,f,s,lw)=>{c.beginPath();c.arc(x,y,r,0,7);if(f){c.fillStyle=f;c.fill();}if(s){c.strokeStyle=s;c.lineWidth=lw||2;c.stroke();}};
const L_=(c,x1,y1,x2,y2,w,col)=>{c.strokeStyle=col;c.lineWidth=w;c.lineCap='round';c.beginPath();c.moveTo(x1,y1);c.lineTo(x2,y2);c.stroke();};
const R_=(c,x,y,w,h,r,f,s)=>{c.beginPath();c.roundRect(x,y,w,h,r);if(f){c.fillStyle=f;c.fill();}if(s){c.strokeStyle=s;c.lineWidth=2;c.stroke();}};
const FFB='"Arial Black",Arial,sans-serif';
function T(str,x,y,size,fill,align,stroke,lw,ff){ ctx.font='bold '+size+'px '+(ff||FFB); ctx.textAlign=align||'left'; ctx.lineJoin='round';
  if(stroke){ ctx.lineWidth=lw||Math.max(3,size/6); ctx.strokeStyle=stroke; ctx.strokeText(str,x,y); } ctx.fillStyle=fill||'#fff'; ctx.fillText(str,x,y); }
function rnd(a,b){ return a+Math.random()*(b-a); }
function rint(a,b){ return Math.floor(rnd(a,b+1)); }
function clamp(v,a,b){ return v<a?a:(v>b?b:v); }
function dist(ax,ay,bx,by){ return Math.hypot(ax-bx,ay-by); }
function angDiff(a,b){ let d=a-b; while(d>Math.PI) d-=6.2832; while(d<-Math.PI) d+=6.2832; return d; }
function fmt(n){ n=Math.floor(n); return n>=1e6?(n/1e6).toFixed(1)+'M':(n>=1e4?(n/1e3).toFixed(1)+'K':String(n)); }
function wrapT(str,x,y,maxW,lh,size,col){
  ctx.font='bold '+size+'px Arial'; const words=str.split(' '); let line='';
  for(const w of words){ const t=line?line+' '+w:w; if(ctx.measureText(t).width>maxW&&line){ T(line,x,y,size,col,'left',null,0,'Arial'); y+=lh; line=w; } else line=t; }
  if(line){ T(line,x,y,size,col,'left',null,0,'Arial'); y+=lh; } return y;
}
function rng(seed){ let a=seed>>>0; return function(){ a|=0; a=a+0x6D2B79F5|0; let t=Math.imul(a^a>>>15,1|a); t=t+Math.imul(t^t>>>7,61|t)^t; return ((t^t>>>14)>>>0)/4294967296; }; }
let PAUSED=false, boss=null, ZBAN=null;
"""

JS_DATA = r"""
// ================= DỮ LIỆU =================
const RAR={common:{n:'Thường',col:'#c8d0d8',w:60,m:1},uncommon:{n:'Hiếm',col:'#5ad06a',w:25,m:1.15},rare:{n:'Quý',col:'#4aa8ff',w:11,m:1.35},legendary:{n:'Huyền Thoại',col:'#ffb020',w:3.5,m:1.6},mythical:{n:'Thần Thoại',col:'#ff4a8a',w:.5,m:2}};
const WW=6000, WH=4000;
const ZONES=[
  {id:0,n:'Làng Khởi Đầu',x:0,y:0,lv:[1,10],col:'#5aa84a',col2:'#4f9a42',mobs:['bandit','wolf'],boss:'bandit_chief',camp:[1000,1000],safe:300},
  {id:1,n:'Rừng Bóng Tối',x:2000,y:0,lv:[10,30],col:'#2f5a3a',col2:'#285030',mobs:['shadow','spider'],boss:'fox_spirit',camp:[2300,500],safe:230},
  {id:2,n:'Sa Mạc Cát Đỏ',x:4000,y:0,lv:[30,60],col:'#d8b46a',col2:'#cfa95e',mobs:['sand_nin','scorpion'],boss:'sand_colossus',camp:[4300,500],safe:230},
  {id:3,n:'Núi Tuyết Băng',x:4000,y:2000,lv:[60,100],col:'#e6eef6',col2:'#d8e4f0',mobs:['ice_puppet','snow_wolf'],boss:'ice_queen',camp:[4300,2500],safe:230},
  {id:4,n:'Đảo Núi Lửa',x:2000,y:2000,lv:[100,150],col:'#4a2a2a',col2:'#3e2222',mobs:['lava_beast','fire_nin'],boss:'lava_dragon',camp:[2300,2500],safe:230},
  {id:5,n:'Cung Điện Mây',x:0,y:2000,lv:[150,200],col:'#b8c8f0',col2:'#aebfe8',mobs:['cloud_samurai','thunder_hawk'],boss:'sky_lord',camp:[400,2500],safe:230}
];
function zoneAt(x,y){ const cx=clamp(Math.floor(x/2000),0,2), cy=clamp(Math.floor(y/2000),0,1); return cy===0?cx:(cx===2?3:(cx===1?4:5)); }
const MOB={
  bandit:{n:'Sơn Tặc',lvf:.15,spd:95,kind:'melee',rng:48,cd:1.5,r:16,draw:'hum',o:{top:'#6a4a2a',pants:'#3a2a1a',mask:'#8a2a2a',hair:'#2a1a10',wp:'club'}},
  wolf:{n:'Sói Rừng',lvf:.55,spd:150,kind:'melee',rng:42,cd:1.1,r:16,draw:'beast',o:{col:'#8a8a94',col2:'#5a5a64',eye:'#ffd23f'}},
  shadow:{n:'Ninja Bóng Đêm',lvf:.2,spd:110,kind:'ranged',rng:250,cd:2,r:16,draw:'hum',o:{top:'#2a2a3a',pants:'#1a1a24',mask:'#1a1a24',hair:'#111',wp:'kunai'}},
  spider:{n:'Nhện Độc',lvf:.6,spd:130,kind:'melee',rng:44,cd:1.2,r:18,draw:'spider',o:{col:'#3a2a4a',col2:'#8a3aba'}},
  sand_nin:{n:'Ninja Cát',lvf:.2,spd:105,kind:'ranged',rng:240,cd:1.9,r:16,draw:'hum',o:{top:'#c8a060',pants:'#8a6a3a',mask:'#a88040',hair:'#c05a2a',wp:'none'}},
  scorpion:{n:'Bọ Cạp Cát',lvf:.6,spd:120,kind:'charger',rng:200,cd:2.2,r:20,draw:'spider',o:{col:'#a86a2a',col2:'#e8a03a'}},
  ice_puppet:{n:'Con Rối Băng',lvf:.25,spd:85,kind:'melee',rng:52,cd:1.7,r:20,draw:'golem',o:{col:'#bfe4ff',col2:'#7ab8e8'}},
  snow_wolf:{n:'Sói Tuyết',lvf:.65,spd:165,kind:'melee',rng:44,cd:1,r:17,draw:'beast',o:{col:'#f0f6ff',col2:'#b8c8e0',eye:'#4aa8ff'}},
  lava_beast:{n:'Quái Dung Nham',lvf:.25,spd:95,kind:'ranged',rng:230,cd:2.1,r:22,draw:'golem',o:{col:'#6a2a1a',col2:'#ff6a1a'}},
  fire_nin:{n:'Ninja Hỏa',lvf:.65,spd:115,kind:'ranged',rng:250,cd:1.8,r:16,draw:'hum',o:{top:'#8a1a1a',pants:'#3a0a0a',mask:'#3a0a0a',hair:'#ff6a1a',wp:'none'}},
  cloud_samurai:{n:'Võ Sĩ Mây',lvf:.3,spd:125,kind:'melee',rng:56,cd:1.2,r:17,draw:'hum',o:{top:'#e8eefc',pants:'#6a7aa8',mask:'#ffffff',hair:'#cfd8f0',wp:'katana'}},
  thunder_hawk:{n:'Diều Hâu Sấm',lvf:.7,spd:140,kind:'charger',rng:220,cd:2,r:18,draw:'bird',o:{col:'#ffe040',col2:'#6a5a20'}}
};
const BOSS={
  bandit_chief:{n:'Thủ Lĩnh Sơn Tặc',zone:0,pos:[1500,450],r:40,draw:'hum',o:{top:'#5a3a1a',pants:'#2a1a0a',mask:'#aa2a2a',hair:'#1a1008',wp:'club'},moves:['slam','charge','summon'],drop:{sw:{katana:.35,twin:.2},jt:{fire:.35,wind:.25}}},
  fox_spirit:{n:'Hồ Yêu Rừng Sâu',zone:1,pos:[3300,1400],r:46,draw:'fox',o:{col:'#ff9a30',col2:'#c05a10',eye:'#ff2a2a'},moves:['charge','fan','slam','nova'],drop:{sw:{flame:.3,chain:.3},jt:{lightning:.35,wood:.3}}},
  sand_colossus:{n:'Sa Thần Khổng Lồ',zone:2,pos:[5000,1300],r:58,draw:'golem',o:{col:'#d8b46a',col2:'#a8743a'},moves:['slam','rain','nova','summon'],drop:{sw:{great:.3,thunder:.25},jt:{earth:.3,clone:.3}}},
  ice_queen:{n:'Nữ Hoàng Băng Giá',zone:3,pos:[5000,3300],r:44,draw:'queen',o:{},moves:['beam','fan','nova','rain'],drop:{sw:{frost:.3},jt:{ice:.4,water:.4,sage:.12}}},
  lava_dragon:{n:'Hỏa Long Núi Lửa',zone:4,pos:[3200,3300],r:62,draw:'dragon',o:{},moves:['charge','fan','slam','beam','rain'],drop:{sw:{dark:.12,windgod:.08},jt:{spiral:.12,darkeye:.06,sage:.15}}},
  sky_lord:{n:'Thiên Tôn Mây',zone:5,pos:[1300,3200],r:50,draw:'lord',o:{},moves:['beam','rain','nova','fan','charge','summon'],drop:{sw:{windgod:.15,chakra:.06},jt:{fox:.04,darkeye:.1,sage:.22,spiral:.15}}}
};
const S=(n,k,cost,cd,dmg,o)=>Object.assign({n,k,cost,cd,dmg},o||{});
const SK={
  m_z:S('Quyền Chakra','dash',8,3,2,{dist:170,w:56,col:'#ffd23f'}),
  m_x:S('Cước Phong','nova',14,5,2.4,{r:125,col:'#ffe28a',st:{knock:260}}),
  m_c:S('Mưa Đấm','barrage',20,9,.8,{r:95,hits:8,col:'#ffb84a'}),
  m_v:S('Bát Môn Độn','buff',34,26,0,{dur:12,dmgm:1.5,spdm:1.35,col:'#ff5a2a'}),
  s_wave:S('Kiếm Khí','proj',12,3,2.2,{spd:540,r:22,life:.9,pierce:3,shape:'cres',sw:1}),
  s_spin:S('Vòng Kiếm','nova',16,5,2.8,{r:112,sw:1,st:{knock:200}}),
  s_dash:S('Phi Trảm','dash',14,4,2.6,{dist:210,w:62,sw:1}),
  s_rain:S('Mưa Kiếm','rain',28,12,1.7,{n:9,r:160,delay:.35,sw:1}),
  f_z:S('Hỏa Cầu','proj',14,2.5,2.4,{spd:440,r:17,life:1.3,col:'#ff7a1a',st:{burn:3},shape:'orb'}),
  f_x:S('Hỏa Long','beam',26,7,3.4,{len:380,w:54,col:'#ff5a1a',st:{burn:4}}),
  f_c:S('Biển Lửa','nova',32,11,3.2,{r:175,col:'#ff6a1a',st:{burn:4}}),
  f_v:S('Đại Hỏa Cầu','aoe',58,24,8.5,{r:195,delay:.75,range:480,col:'#ff4a1a',st:{burn:5,knock:200}}),
  a_z:S('Thủy Đạn','proj',14,2.4,2.3,{spd:470,r:16,life:1.2,col:'#4aa8ff',st:{slow:2.5},shape:'orb'}),
  a_x:S('Sóng Nước','proj',28,8,3.4,{spd:380,r:46,life:1.1,col:'#58b8ff',pierce:9,st:{knock:240},shape:'wave'}),
  a_c:S('Thủy Long','proj',30,12,4.2,{spd:340,r:26,life:2.2,col:'#3a98ee',homing:1,shape:'orb'}),
  a_v:S('Ngục Thủy','aoe',58,25,7,{r:210,delay:.6,range:420,col:'#3aa0ff',st:{slow:4}}),
  e_z:S('Đá Ném','proj',14,2.6,2.7,{spd:360,r:20,life:1.2,col:'#b08850',shape:'rock'}),
  e_x:S('Gai Đất','lineaoe',26,8,2.5,{n:7,gap:46,r:46,delay:.12,col:'#a07840',st:{stun:1}}),
  e_c:S('Tường Đất','shield',30,18,0,{dur:7,abs:.45,col:'#b08850'}),
  e_v:S('Địa Chấn','nova',60,24,5.5,{r:230,col:'#a07840',st:{stun:2,knock:220}}),
  w_z:S('Lưỡi Gió','proj',13,2.2,2.1,{spd:620,r:20,life:.9,col:'#bfffe0',pierce:4,shape:'cres'}),
  w_x:S('Lốc Xoáy','tornado',30,10,1.3,{spd:130,r:70,life:3.2,pulse:.35,col:'#aaf0d0'}),
  w_c:S('Cuồng Phong','cone',26,9,3,{r:215,ang:110,col:'#cfffe8',st:{knock:380}}),
  w_v:S('Bão Tố','pull',60,24,6.5,{r:240,col:'#a0f0d0'}),
  l_z:S('Lôi Tiễn','proj',16,2.2,2.5,{spd:760,r:14,life:.9,col:'#ffe040',st:{stun:.5},shape:'bolt'}),
  l_x:S('Lôi Thiểm','dash',28,7,3.6,{dist:290,w:66,col:'#ffe040',st:{stun:1}}),
  l_c:S('Sấm Rền','rain',34,13,2.6,{n:8,r:190,delay:.45,col:'#ffe860',st:{stun:1}}),
  l_v:S('Lôi Long','beam',64,26,9.5,{len:560,w:86,col:'#fff080',st:{stun:2}}),
  d_z:S('Dây Leo','proj',15,2.6,2.2,{spd:430,r:16,life:1.2,col:'#5ac05a',st:{root:2},shape:'orb'}),
  d_x:S('Rừng Rậm','aoe',34,10,3.4,{r:155,delay:.5,range:420,col:'#4aa84a',st:{root:3}}),
  d_c:S('Hồi Sinh Mộc','heal',40,20,0,{pct:.35,col:'#7aee7a'}),
  d_v:S('Thần Mộc','aoe',62,26,7.5,{r:225,delay:.8,range:440,col:'#3a983a',st:{root:4}}),
  i_z:S('Băng Tiễn','proj',14,2.3,2.5,{spd:520,r:14,life:1,col:'#9fe0ff',st:{slow:3},shape:'shard'}),
  i_x:S('Băng Hàn','cone',30,9,3.2,{r:225,ang:100,col:'#bfeaff',st:{freeze:1.6}}),
  i_c:S('Giáp Băng','shield',32,18,0,{dur:8,abs:.5,col:'#9fe0ff'}),
  i_v:S('Bão Tuyết','aoe',64,26,7.2,{r:245,delay:.7,range:440,col:'#aee6ff',st:{freeze:2.5}}),
  c_z:S('Phân Thân','summon',28,12,.8,{n:2,dur:10,col:'#d0d8ff'}),
  c_x:S('Phân Thân Nổ','nova',32,9,3.8,{r:140,col:'#e0e8ff',st:{knock:240}}),
  c_c:S('Hoán Đổi','tp',24,8,2.4,{range:380,r:110,col:'#d0d8ff'}),
  c_v:S('Đại Quân Phân Thân','summon',70,28,1,{n:6,dur:13,col:'#d0d8ff'}),
  r_z:S('Cầu Xoáy','nova',20,3.5,4.4,{r:105,col:'#4a9aff',st:{knock:300}}),
  r_x:S('Cầu Xoáy Khổng Lồ','proj',40,9,6.8,{spd:330,r:40,life:1.2,col:'#3a8aff',aoeHit:90,shape:'orb'}),
  r_c:S('Tứ Cầu Xoáy','proj',46,13,3.6,{spd:380,r:20,life:1.2,col:'#58aaff',n:4,spread:.35,shape:'orb'}),
  r_v:S('Siêu Cầu Xoáy','aoe',90,28,16,{r:265,delay:.9,range:460,col:'#2a7aff',st:{knock:360}}),
  g_z:S('Cú Đấm Tiên Nhân','dash',22,4,5,{dist:180,w:70,col:'#ffd070'}),
  g_x:S('Bùn Lầy Tiên Thuật','aoe',40,10,5,{r:190,delay:.4,range:400,col:'#c0a050',st:{slow:4}}),
  g_c:S('Tiên Hồi','heal',50,20,0,{pct:.5,col:'#ffe090'}),
  g_v:S('Tiên Nhân Hóa','buff',80,30,0,{dur:16,dmgm:1.8,spdm:1.25,col:'#ffc050'}),
  k_z:S('Hắc Hỏa','proj',20,2.6,4,{spd:430,r:20,life:1.4,col:'#9a1a5a',st:{burn:5},shape:'orb'}),
  k_x:S('Không Gian Xoắn','pull',44,11,5,{r:270,col:'#8a2a6a'}),
  k_c:S('Giáp Hư Vô','shield',40,20,0,{dur:9,abs:.7,col:'#aa2a6a'}),
  k_v:S('Thiên Thạch','rain',88,28,9,{n:6,r:210,delay:.9,col:'#ff3a6a',st:{burn:4,knock:200}}),
  x_z:S('Vuốt Hồ Ly','cone',24,3.2,5.5,{r:170,ang:120,col:'#ffa030',st:{knock:260}}),
  x_x:S('Vĩ Thú Cầu','proj',54,10,12,{spd:360,r:44,life:1.4,col:'#ff9020',aoeHit:110,shape:'orb'}),
  x_c:S('Tiếng Gầm','nova',50,13,6,{r:285,col:'#ffb040',st:{stun:2.2,knock:300}}),
  x_v:S('Hóa Thú','buff',100,32,0,{dur:20,dmgm:2.2,spdm:1.35,col:'#ff8010'})
};
const JT={
  fire:{n:'Hỏa Độn',rar:'common',col:'#ff6a1a',sk:['f_z','f_x','f_c','f_v'],desc:'Phun lửa thiêu đốt kẻ thù theo thời gian.'},
  water:{n:'Thủy Độn',rar:'common',col:'#4aa8ff',sk:['a_z','a_x','a_c','a_v'],desc:'Điều khiển nước làm chậm và đẩy lùi địch.'},
  earth:{n:'Thổ Độn',rar:'common',col:'#b08850',sk:['e_z','e_x','e_c','e_v'],desc:'Sức mạnh đất đá, choáng và phòng thủ vững.'},
  wind:{n:'Phong Độn',rar:'common',col:'#8affc0',sk:['w_z','w_x','w_c','w_v'],desc:'Lưỡi gió xuyên thấu, lốc xoáy và bão.'},
  lightning:{n:'Lôi Độn',rar:'uncommon',col:'#ffe040',sk:['l_z','l_x','l_c','l_v'],desc:'Tốc độ sấm sét làm choáng mục tiêu.'},
  wood:{n:'Mộc Độn',rar:'uncommon',col:'#5ac05a',sk:['d_z','d_x','d_c','d_v'],desc:'Dây leo trói địch và hồi phục sinh lực.'},
  ice:{n:'Băng Độn',rar:'uncommon',col:'#9fe0ff',sk:['i_z','i_x','i_c','i_v'],desc:'Đóng băng kẻ thù và tạo giáp băng.'},
  clone:{n:'Ảnh Phân Thân',rar:'uncommon',col:'#c8d0ff',sk:['c_z','c_x','c_c','c_v'],desc:'Triệu hồi phân thân chiến đấu cùng bạn.'},
  spiral:{n:'Cầu Xoáy Chakra',rar:'rare',col:'#3a8aff',sk:['r_z','r_x','r_c','r_v'],desc:'Quả cầu chakra xoáy tròn với sức công phá lớn.'},
  sage:{n:'Tiên Thuật',rar:'rare',col:'#ffc050',sk:['g_z','g_x','g_c','g_v'],desc:'Hấp thụ năng lượng thiên nhiên, tăng sức mạnh.'},
  darkeye:{n:'Nhãn Thuật Hắc Ám',rar:'legendary',col:'#c01a5a',sk:['k_z','k_x','k_c','k_v'],desc:'Ngọn lửa đen không tắt và thiên thạch.'},
  fox:{n:'Cửu Vĩ Hồ Ly',rar:'mythical',col:'#ff8a20',sk:['x_z','x_x','x_c','x_v'],desc:'Chakra thú vương, sức mạnh hủy diệt.'}
};
Object.values(JT).forEach(j=>{ j.m=RAR[j.rar].m; });
const SW={
  kunai:{n:'Kunai Sắt',rar:'common',dmg:12,spd:3.2,rng:54,arc:100,col:'#cfd8e0',price:0,sk:['s_dash','s_wave'],desc:'Vũ khí khởi đầu của mọi ninja.'},
  katana:{n:'Katana Thép',rar:'common',dmg:20,spd:2.6,rng:68,arc:110,col:'#e0e8f0',price:900,sk:['s_wave','s_spin'],desc:'Lưỡi kiếm sắc bén, cân bằng.'},
  twin:{n:'Song Đao',rar:'uncommon',dmg:25,spd:3.5,rng:60,arc:130,col:'#bfe0ff',price:4200,sk:['s_dash','s_spin'],desc:'Hai lưỡi đao tốc độ cao.'},
  chain:{n:'Kiếm Xích',rar:'uncommon',dmg:32,spd:2.4,rng:104,arc:90,col:'#d0d0e8',price:11000,sk:['s_wave','s_rain'],desc:'Tầm xa với xích sắt.'},
  great:{n:'Đại Đao Sát Thần',rar:'rare',dmg:60,spd:1.6,rng:96,arc:150,col:'#ff8a8a',price:0,sk:['s_spin','s_wave'],fx:{stun:.4},desc:'Nặng nề nhưng làm choáng địch.'},
  flame:{n:'Hỏa Diệm Kiếm',rar:'rare',dmg:52,spd:2.4,rng:74,arc:110,col:'#ff7a2a',price:0,sk:['s_wave','s_rain'],fx:{burn:3},desc:'Lưỡi kiếm lửa gây bỏng.'},
  thunder:{n:'Lôi Quang Kiếm',rar:'rare',dmg:56,spd:2.8,rng:72,arc:110,col:'#ffe840',price:0,sk:['s_dash','s_wave'],fx:{stun:.6},desc:'Kiếm sấm sét làm choáng.'},
  frost:{n:'Băng Giá Kiếm',rar:'rare',dmg:54,spd:2.5,rng:74,arc:110,col:'#9fe0ff',price:0,sk:['s_wave','s_spin'],fx:{slow:2.5},desc:'Kiếm băng làm chậm kẻ địch.'},
  windgod:{n:'Phong Thần Kiếm',rar:'legendary',dmg:92,spd:3.2,rng:80,arc:130,col:'#8affc0',price:0,sk:['s_dash','s_wave','s_rain'],desc:'Nhanh như gió, chém như bão.'},
  dark:{n:'Hắc Kiếm Huyết Nguyệt',rar:'legendary',dmg:100,spd:2.6,rng:78,arc:120,col:'#c0204a',price:0,sk:['s_spin','s_wave','s_rain'],fx:{life:.06},desc:'Hút máu kẻ địch.'},
  chakra:{n:'Kiếm Chakra Trắng',rar:'mythical',dmg:150,spd:3.2,rng:92,arc:140,col:'#e8f4ff',price:0,sk:['s_dash','s_wave','s_rain'],fx:{life:.04,burn:3},desc:'Thanh kiếm huyền thoại của chakra tinh khiết.'}
};
const MAST=[0,8,25,50];
"""

JS_ENGINE = r"""
// ================= LƯU TRỮ =================
function newSave(){ return {lvl:1,xp:0,pts:0,st:{melee:0,sword:0,jutsu:0,hp:0,ch:0},ryo:300,pot:3,jutsu:{},swords:{kunai:{m:0}},eq:{sword:'kunai',jutsu:null},tool:1,mm:0,quest:null,qcount:{},camps:[0],bossKills:{},x:1000,y:1070,play:0}; }
let SV=newSave();
function loadSave(){ try{ const s=JSON.parse(store.get('nrpg_save_v1')||'null'); if(s&&s.lvl){ SV=Object.assign(newSave(),s); SV.st=Object.assign(newSave().st,s.st||{}); return true; } }catch(e){} return false; }
function saveGame(){ if(!SV) return; SV.x=P.x; SV.y=P.y; store.set('nrpg_save_v1',JSON.stringify(SV)); }
const need=l=>Math.floor(90+l*l*3.2+l*40);
const maxHP=()=>100+SV.lvl*12+SV.st.hp*10;
const maxCH=()=>100+SV.lvl*2+SV.st.ch*6;
const meleeP=()=>8+SV.lvl*1.5+SV.st.melee*2.2;
const swordP=()=>SW[SV.eq.sword].dmg+SV.lvl*1.4+SV.st.sword*2.6;
const jutsuP=()=>{ const j=JT[SV.eq.jutsu]; return (10+SV.lvl*1.8+SV.st.jutsu*3)*(j?j.m:1); };
const hpOf=l=>Math.floor(30+l*22+l*l*.35), atkOf=l=>6+l*1.6;
function mobLv(zid,type){ const z=ZONES[zid], f=MOB[type].lvf; return Math.max(1,Math.round(z.lv[0]+(z.lv[1]-z.lv[0])*f)); }

// ================= THẾ GIỚI =================
const DEC=[], DGRID={}, NPCS=[];
function addDecor(d){ DEC.push(d); const k=Math.floor(d.x/256)+','+Math.floor(d.y/256); (DGRID[k]=DGRID[k]||[]).push(d); }
function genWorld(){
  const R=rng(20240611);
  ZONES.forEach(z=>{
    const n=z.id===0?110:120;
    for(let i=0;i<n;i++){
      const x=z.x+90+R()*1820, y=z.y+90+R()*1820, bp=BOSS[z.boss].pos;
      if(dist(x,y,z.camp[0],z.camp[1])<z.safe+40||dist(x,y,bp[0],bp[1])<140) continue;
      const q=R();
      if(z.id===0){ if(q<.5) addDecor({t:'tree',x,y,r:14,solid:1,v:R()}); else if(q<.65) addDecor({t:'rock',x,y,r:12,solid:1,v:R()}); else addDecor({t:'flower',x,y,r:0,v:R()}); }
      else if(z.id===1){ if(q<.55) addDecor({t:'dtree',x,y,r:16,solid:1,v:R()}); else if(q<.7) addDecor({t:'rock',x,y,r:12,solid:1,v:R()}); else addDecor({t:'mush',x,y,r:0,v:R()}); }
      else if(z.id===2){ if(q<.4) addDecor({t:'cactus',x,y,r:10,solid:1,v:R()}); else if(q<.65) addDecor({t:'rock',x,y,r:12,solid:1,v:R()}); else addDecor({t:'bones',x,y,r:0,v:R()}); }
      else if(z.id===3){ if(q<.45) addDecor({t:'pine',x,y,r:14,solid:1,v:R()}); else if(q<.7) addDecor({t:'crystal',x,y,r:12,solid:1,v:R()}); else addDecor({t:'rock',x,y,r:12,solid:1,v:R()}); }
      else if(z.id===4){ if(q<.3) addDecor({t:'lava',x,y,r:60+R()*50,v:R()}); else if(q<.6) addDecor({t:'spike',x,y,r:12,solid:1,v:R()}); else addDecor({t:'rock',x,y,r:12,solid:1,v:R()}); }
      else { if(q<.45) addDecor({t:'cloud',x,y,r:0,v:R()}); else addDecor({t:'pillar',x,y,r:16,solid:1,v:R()}); }
    }
  });
  [[850,880],[1150,880],[830,1130],[1170,1130],[1000,820]].forEach((p,i)=>addDecor({t:'house',x:p[0],y:p[1],r:46,solid:1,v:i}));
  ZONES.forEach(z=>addDecor({t:'camp',x:z.camp[0],y:z.camp[1],r:0,v:0,zone:z.id}));
  NPCS.push({id:'quest0',type:'quest',x:940,y:985,zone:0,name:'Thầy Nhiệm Vụ'},{id:'shop',type:'shop',x:1065,y:985,zone:0,name:'Thợ Rèn Kiếm'},{id:'gacha',type:'gacha',x:1000,y:1085,zone:0,name:'Thầy Cuộn Nhẫn Thuật'},{id:'st0',type:'statue',x:895,y:1065,zone:0,name:'Tượng Dịch Chuyển'});
  ZONES.forEach(z=>{ if(z.id>0){ NPCS.push({id:'quest'+z.id,type:'quest',x:z.camp[0]-40,y:z.camp[1]+10,zone:z.id,name:'Trưởng Trại'},{id:'st'+z.id,type:'statue',x:z.camp[0]+50,y:z.camp[1]+14,zone:z.id,name:'Tượng Dịch Chuyển'}); } });
}
function solidNear(x,y,r){ const cx=Math.floor(x/256), cy=Math.floor(y/256); for(let i=-1;i<=1;i++) for(let j=-1;j<=1;j++){ const g=DGRID[(cx+i)+','+(cy+j)]; if(!g) continue; for(const d of g){ if(d.solid&&Math.hypot(x-d.x,y-d.y)<d.r+r) return d; } } return null; }
function moveEnt(e,dx,dy,r){ const nx=clamp(e.x+dx,24,WW-24), ny=clamp(e.y+dy,24,WH-24); if(!solidNear(nx,e.y,r)) e.x=nx; if(!solidNear(e.x,ny,r)) e.y=ny; }
function inSafe(x,y){ for(const z of ZONES) if(dist(x,y,z.camp[0],z.camp[1])<z.safe) return z; return null; }

// ================= TRẠNG THÁI =================
const P={x:1000,y:1070,face:0,fx:1,hp:100,ch:100,atkCd:0,combo:0,comboT:0,dashCd:0,dash:null,inv:0,buff:{dmg:1,spd:1,t:0,col:'#fff'},shield:{abs:0,t:0,col:'#fff'},cd:{},swing:0,walk:0,dead:0,hurtT:0,noHit:0,zone:0,kx:0,ky:0,near:null,lunge:null};
let E=[],PR=[],ZN=[],BM=[],FX=[],PA=[],TX=[],AL=[],TOASTS=[],LOOT=null;
let S='MENU', UI={panel:null,tab:0,npc:null,g:null,confirm:false}, K={}, mouseDown=false, MX=450, MY=300, WMX=450, WMY=300, CX=0, CY=0, shakeT=0, TT=0, GT=0, lastHit=0, HIT=[];
function toast(msg,col){ TOASTS.push({m:msg,t:3.2,col:col||'#fff'}); if(TOASTS.length>5) TOASTS.shift(); }
function txt(x,y,s,col,big){ if(TX.length>60) TX.shift(); TX.push({x,y,s:String(s),col:col||'#fff',t:.9,m:.9,big:!!big}); }
function part(x,y,n,col,sp,life,sz){ if(PA.length>380) return; for(let i=0;i<n;i++){ const a=Math.random()*6.283, v=rnd(.3,1)*(sp||120); PA.push({x,y,vx:Math.cos(a)*v,vy:Math.sin(a)*v,l:life||.5,m:life||.5,col,sz:sz||3}); } }
function shake(t){ shakeT=Math.max(shakeT,t); }
const toolMast=()=>SV.tool===1?SV.mm:(SV.tool===2?SV.swords[SV.eq.sword].m:(SV.eq.jutsu?SV.jutsu[SV.eq.jutsu].m:0));
function toolSkills(){ if(SV.tool===1) return ['m_z','m_x','m_c','m_v']; if(SV.tool===2) return SW[SV.eq.sword].sk; return SV.eq.jutsu?JT[SV.eq.jutsu].sk:[]; }
function toolPow(){ return SV.tool===1?meleeP():(SV.tool===2?swordP():jutsuP()); }
function toolCol(sk){ if(sk.sw) return SW[SV.eq.sword].col; return sk.col||'#fff'; }
function gainMast(a){
  const before=toolMast();
  if(SV.tool===1) SV.mm+=a; else if(SV.tool===2) SV.swords[SV.eq.sword].m+=a; else if(SV.eq.jutsu) SV.jutsu[SV.eq.jutsu].m+=a; else return;
  const after=toolMast(), sks=toolSkills(); for(let i=1;i<sks.length;i++) if(before<MAST[i]&&after>=MAST[i]){ toast('Mở khóa kỹ năng '+'ZXCV'[i]+': '+SK[sks[i]].n+'!','#ffd23f'); snd('level'); }
}
function gainXP(x){
  SV.xp+=x;
  while(SV.xp>=need(SV.lvl)&&SV.lvl<300){ SV.xp-=need(SV.lvl); SV.lvl++; SV.pts+=3; P.hp=maxHP(); P.ch=maxCH(); toast('LÊN CẤP '+SV.lvl+'! +3 điểm chỉ số','#ffe040'); snd('level'); part(P.x,P.y-20,30,'#ffe040',200,.8,4); txt(P.x,P.y-60,'LEVEL UP!','#ffe040',true); }
}

// ================= KẺ ĐỊCH =================
let EID=1;
function mkEnemy(type,zid,x,y,o){
  const d=MOB[type], l=(o&&o.lvl)||mobLv(zid,type), hp=hpOf(l);
  return {id:EID++,type,def:d,boss:false,lvl:l,x,y,hx:x,hy:y,hp,mhp:hp,atk:atkOf(l),spd:d.spd,r:d.r,zone:zid,aggro:false,cd:rnd(.5,1.5),wind:0,windT:0,st:{},kx:0,ky:0,dead:0,rs:0,hitT:0,face:1,walk:Math.random()*6,dash:0,dx:0,dy:0,wt:0,minion:!!(o&&o.minion),name:d.n};
}
function mkBoss(key){
  const b=BOSS[key], z=ZONES[b.zone], l=z.lv[1], hp=hpOf(l)*14;
  return {id:EID++,type:key,def:b,boss:true,lvl:l,x:b.pos[0],y:b.pos[1],hx:b.pos[0],hy:b.pos[1],hp,mhp:hp,atk:atkOf(l)*1.6,spd:105,r:b.r,zone:b.zone,aggro:false,cd:2,wind:0,st:{},kx:0,ky:0,dead:0,rs:0,hitT:0,face:1,walk:0,dash:0,dx:0,dy:0,mvT:2.5,pend:null,minion:false,name:b.n,hitCd:0,enr:false};
}
function spawnAll(){
  E=[]; ZONES.forEach(z=>{
    for(let k=0;k<28;k++){ const t=z.mobs[k%2], p=randSpawn(z); E.push(mkEnemy(t,z.id,p[0],p[1])); }
    E.push(mkBoss(z.boss));
  });
}
function randSpawn(z){
  for(let i=0;i<40;i++){ const x=z.x+120+Math.random()*1760, y=z.y+120+Math.random()*1760; if(dist(x,y,z.camp[0],z.camp[1])<z.safe+120) continue; if(solidNear(x,y,20)) continue; const bp=BOSS[z.boss].pos; if(dist(x,y,bp[0],bp[1])<220) continue; return [x,y]; }
  return [z.x+1000,z.y+1000];
}
function applyStatus(e,st,d,ox,oy){
  if(!st) return; const b=e.boss?.25:1;
  if(st.burn) e.st.burn={t:st.burn,dps:Math.max(2,d*.22)};
  if(st.stun) e.st.stun=Math.max(e.st.stun||0,st.stun*b);
  if(st.freeze) e.st.freeze=Math.max(e.st.freeze||0,st.freeze*b);
  if(st.slow) e.st.slow=Math.max(e.st.slow||0,st.slow);
  if(st.root) e.st.root=Math.max(e.st.root||0,st.root*b);
  if(st.knock&&ox!==undefined){ const a=Math.atan2(e.y-oy,e.x-ox), f=st.knock*(e.boss?.15:1); e.kx+=Math.cos(a)*f; e.ky+=Math.sin(a)*f; }
  if(st.pull&&ox!==undefined){ const a=Math.atan2(oy-e.y,ox-e.x), f=st.pull*(e.boss?.2:1); e.kx+=Math.cos(a)*f; e.ky+=Math.sin(a)*f; }
}
function hitEnemy(e,d,o){
  if(e.dead||e.hidden) return; o=o||{};
  const crit=Math.random()<.1; if(crit) d*=1.6; d=Math.max(1,Math.floor(d));
  e.hp-=d; e.hitT=.12; e.aggro=true; e.wt=0;
  txt(e.x+rnd(-8,8),e.y-e.r*1.5-6,d,crit?'#ffe040':'#fff',crit);
  if(o.st) applyStatus(e,o.st,d,o.ox,o.oy);
  if(o.life) P.hp=Math.min(maxHP(),P.hp+d*o.life);
  if(!o.nomast) gainMast(o.mast||.12);
  if(GT-lastHit>.06){ snd(crit?'crit':'hit'); lastHit=GT; }
  part(e.x,e.y-e.r*.5,crit?6:3,o.col||'#fff',90,.3,3);
  if(e.hp<=0) killEnemy(e);
}
function rollDrops(e){
  const b=e.def; if(!b.drop) return;
  for(const id in b.drop.sw){ if(Math.random()<b.drop.sw[id]) giveSword(id,true); }
  for(const id in b.drop.jt){ if(Math.random()<b.drop.jt[id]) giveJutsu(id,true); }
}
function giveSword(id,boss){ const w=SW[id]; if(SV.swords[id]){ SV.swords[id].m+=15; toast('Trùng '+w.n+'! +15 thành thạo','#ffd23f'); return; }
  SV.swords[id]={m:0}; LOOT={t:4,kind:'Vũ khí',name:w.n,col:RAR[w.rar].col,rar:RAR[w.rar].n}; snd(w.rar==='common'||w.rar==='uncommon'?'loot':'rare'); }
function giveJutsu(id,boss){ const j=JT[id]; if(SV.jutsu[id]){ SV.jutsu[id].m+=15; toast('Trùng '+j.n+'! +15 thành thạo','#ffd23f'); return false; }
  SV.jutsu[id]={m:0}; if(!SV.eq.jutsu) SV.eq.jutsu=id; LOOT={t:4,kind:'Nhẫn thuật',name:j.n,col:RAR[j.rar].col,rar:RAR[j.rar].n}; snd(j.rar==='common'||j.rar==='uncommon'?'loot':'rare'); return true; }
function killEnemy(e){
  if(e.dead) return; e.dead=1; e.rs=e.boss?90:(e.minion?.01:14); const l=e.lvl;
  const xp=Math.floor((8+l*5.5)*(e.boss?15:1)), ry=Math.floor((5+l*3)*(e.boss?12:1)*rnd(.85,1.15));
  if(!e.minion){ gainXP(xp); SV.ryo+=ry; txt(e.x,e.y-e.r*2-14,'+'+fmt(xp)+' XP','#ffe040'); txt(e.x,e.y-e.r*2+2,'+'+fmt(ry)+' Ryo','#7ee0ff'); if(!e.boss&&Math.random()<.07){ SV.pot++; txt(e.x,e.y-e.r*2+18,'+1 Thuốc','#ff8a8a'); snd('coin'); } gainMast(e.boss?6:1); }
  part(e.x,e.y-e.r*.5,e.boss?60:14,e.boss?'#ffd23f':'#cfd8e0',e.boss?240:130,.7,4);
  if(e.boss){ SV.bossKills[e.type]=(SV.bossKills[e.type]||0)+1; rollDrops(e); toast('ĐÃ HẠ '+e.name.toUpperCase()+'!','#ffd23f'); snd('level'); shake(.5); }
  questProgress(e);
}
function dmgPlayer(d,src){
  if(P.dead||P.inv>0) return; d=Math.max(1,Math.floor(d*(1-Math.min(.55,SV.st.hp*.003))));
  if(P.shield.t>0&&P.shield.abs>0){ const a=Math.min(P.shield.abs,d); P.shield.abs-=a; d-=a; part(P.x,P.y-20,4,P.shield.col,100,.3,3); if(d<=0) return; }
  P.hp-=d; P.hurtT=.25; P.noHit=0; txt(P.x+rnd(-8,8),P.y-48,'-'+d,'#ff6a6a'); snd('hurt');
  if(P.hp<=0){ P.hp=0; P.dead=3.5; P.dash=null; snd('die'); SV.ryo=Math.floor(SV.ryo*.9); toast('Bạn đã bại trận! Mất 10% Ryo','#ff6a6a'); }
}
function respawn(){
  let best=0,bd=1e9; SV.camps.forEach(id=>{ const z=ZONES[id], d=dist(P.x,P.y,z.camp[0],z.camp[1]); if(d<bd){ bd=d; best=id; } });
  const z=ZONES[best]; P.x=z.camp[0]; P.y=z.camp[1]+60; P.hp=maxHP()*.6; P.ch=maxCH(); P.dead=0; P.inv=2;
}

// ================= NHIỆM VỤ =================
function questList(z){
  const Z=ZONES[z], l0=mobLv(z,Z.mobs[0]), l1=mobLv(z,Z.mobs[1]), lb=Z.lv[1];
  const mk=(k,tgt,n,l,title)=>({k,tgt,n,title,xp:Math.floor((8+l*5.5)*n*(k==='boss'?10:1.6)),ryo:Math.floor((5+l*3)*n*(k==='boss'?9:2.2))});
  return [mk('mob',Z.mobs[0],8,l0,'Hạ 8 '+MOB[Z.mobs[0]].n),mk('mob',Z.mobs[1],10,l1,'Hạ 10 '+MOB[Z.mobs[1]].n),mk('boss',Z.boss,1,lb,'Đánh bại '+BOSS[Z.boss].n),mk('mob',Z.mobs[0],20,l0,'Hạ 20 '+MOB[Z.mobs[0]].n),mk('mob',Z.mobs[1],25,l1,'Hạ 25 '+MOB[Z.mobs[1]].n)];
}
function offerQuest(z){ const L=questList(z); return {z,i:(SV.qcount[z]||0)%L.length,q:L[(SV.qcount[z]||0)%L.length]}; }
function acceptQuest(z){ const o=offerQuest(z); SV.quest={z,i:o.i,p:0}; toast('Nhận nhiệm vụ: '+o.q.title,'#7ee0ff'); snd('ui'); }
function questProgress(e){
  const Q=SV.quest; if(!Q||e.minion) return; const q=questList(Q.z)[Q.i];
  if((q.k==='mob'&&!e.boss&&e.type===q.tgt)||(q.k==='boss'&&e.boss&&e.type===q.tgt)){
    Q.p++; if(Q.p>=q.n){ gainXP(q.xp); SV.ryo+=q.ryo; SV.qcount[Q.z]=(SV.qcount[Q.z]||0)+1; SV.quest=null; toast('Hoàn thành nhiệm vụ! +'+fmt(q.xp)+' XP, +'+fmt(q.ryo)+' Ryo','#7ee0ff'); snd('level'); }
  }
}

// ================= KỸ NĂNG =================
const aimA=()=>Math.atan2(WMY-P.y,WMX-P.x);
function enemiesIn(x,y,r){ const out=[]; for(const e of E){ if(!e.dead&&!e.hidden&&dist(e.x,e.y,x,y)<r+e.r) out.push(e); } return out; }
function segDist(px,py,x1,y1,x2,y2){ const dx=x2-x1, dy=y2-y1, l2=dx*dx+dy*dy||1; let t=clamp(((px-x1)*dx+(py-y1)*dy)/l2,0,1); return Math.hypot(px-(x1+dx*t),py-(y1+dy*t)); }
function dealP(e,d,sk,o){ hitEnemy(e,d,Object.assign({st:sk&&sk.st,ox:P.x,oy:P.y,col:sk?toolCol(sk):'#fff',life:SV.tool===2?(SW[SV.eq.sword].fx||{}).life:0},o||{})); }
function swordFx(){ const f=SW[SV.eq.sword].fx||{}; return {burn:f.burn,stun:f.stun,slow:f.slow}; }
function castKey(i){
  if(P.dead||S!=='PLAY'||UI.panel) return; const sks=toolSkills(), id=sks[i]; if(!id) return;
  const sk=SK[id];
  if(toolMast()<MAST[i]){ toast('Chưa mở khóa: cần thành thạo '+MAST[i]+' (hiện '+Math.floor(toolMast())+')','#ff9a6a'); snd('bad'); return; }
  if((P.cd[id]||0)>0) return;
  if(P.ch<sk.cost){ toast('Không đủ chakra!','#8ac8ff'); snd('bad'); return; }
  P.ch-=sk.cost; P.cd[id]=sk.cd; doSkill(sk); snd('skill'); gainMast(.5);
}
function doSkill(sk){
  const a=aimA(), pw=toolPow(), dmg=sk.dmg*pw*P.buff.dmg, col=toolCol(sk), st=Object.assign({},sk.st||{},sk.sw?swordFx():{});
  switch(sk.k){
    case 'proj': { const n=sk.n||1, sp=sk.spread||0; for(let i=0;i<n;i++){ const aa=a+(n>1?(i-(n-1)/2)*sp:0); PR.push({x:P.x+Math.cos(aa)*20,y:P.y-18+Math.sin(aa)*20,vx:Math.cos(aa)*sk.spd,vy:Math.sin(aa)*sk.spd,r:sk.r||14,dmg,life:sk.life||1,pierce:sk.pierce||0,hit:[],col,shape:sk.shape||'orb',st,owner:'p',homing:sk.homing,aoeHit:sk.aoeHit,a:aa}); } break; }
    case 'beam': { const len=sk.len, x2=P.x+Math.cos(a)*len, y2=P.y+Math.sin(a)*len; BM.push({x1:P.x,y1:P.y-18,x2,y2:y2-18,w:sk.w,t:.35,m:.35,col}); for(const e of E){ if(!e.dead&&!e.hidden&&segDist(e.x,e.y,P.x,P.y,x2,y2)<sk.w/2+e.r) dealP(e,dmg,{st,col:sk.col,sw:sk.sw}); } shake(.12); break; }
    case 'nova': { FX.push({k:'ring',x:P.x,y:P.y,r:sk.r,t:.4,m:.4,col}); for(const e of enemiesIn(P.x,P.y,sk.r)) dealP(e,dmg,{st,col:sk.col,sw:sk.sw}); shake(.1); break; }
    case 'aoe': { const d=Math.min(sk.range||420,dist(P.x,P.y,WMX,WMY)), tx=P.x+Math.cos(a)*d, ty=P.y+Math.sin(a)*d; ZN.push({x:tx,y:ty,r:sk.r,t:sk.delay||.5,m:sk.delay||.5,dmg,st,col,owner:'p',ox:tx,oy:ty}); break; }
    case 'cone': { FX.push({k:'cone',x:P.x,y:P.y,a,r:sk.r,ang:sk.ang*Math.PI/180,t:.3,m:.3,col}); for(const e of E){ if(e.dead||e.hidden) continue; const d=dist(e.x,e.y,P.x,P.y); if(d<sk.r+e.r&&Math.abs(angDiff(Math.atan2(e.y-P.y,e.x-P.x),a))<sk.ang*Math.PI/360) dealP(e,dmg,{st,col:sk.col,sw:sk.sw}); } break; }
    case 'dash': { const sp=sk.dist/.2; P.dash={vx:Math.cos(a)*sp,vy:Math.sin(a)*sp,t:.2,hit:[],dmg,w:sk.w,st,col,sw:sk.sw,sk}; P.inv=Math.max(P.inv,.3); break; }
    case 'tornado': { PR.push({x:P.x,y:P.y,vx:Math.cos(a)*sk.spd,vy:Math.sin(a)*sk.spd,r:sk.r,dmg,life:sk.life,pierce:99,hit:[],col,shape:'tornado',st,owner:'p',tornado:1,pulse:sk.pulse,pt:0}); break; }
    case 'rain': { const d=Math.min(450,dist(P.x,P.y,WMX,WMY)), tx=P.x+Math.cos(a)*d, ty=P.y+Math.sin(a)*d; for(let i=0;i<sk.n;i++){ const aa=Math.random()*6.283, rr=Math.sqrt(Math.random())*sk.r; ZN.push({x:tx+Math.cos(aa)*rr,y:ty+Math.sin(aa)*rr,r:58,t:(sk.delay||.4)+i*.12,m:(sk.delay||.4),dmg,st,col,owner:'p',ox:tx,oy:ty}); } break; }
    case 'lineaoe': { for(let i=0;i<sk.n;i++){ const dd=70+i*sk.gap; ZN.push({x:P.x+Math.cos(a)*dd,y:P.y+Math.sin(a)*dd,r:sk.r,t:.15+i*sk.delay,m:.3,dmg,st,col,owner:'p',ox:P.x,oy:P.y}); } break; }
    case 'barrage': { ZN.push({x:P.x,y:P.y,r:sk.r,t:0,m:.1,dmg,st,col,owner:'p',pulses:sk.hits,iv:.11,ivT:0,follow:1,ox:P.x,oy:P.y}); break; }
    case 'shield': { P.shield={abs:sk.abs*maxHP(),t:sk.dur,col}; FX.push({k:'ring',x:P.x,y:P.y,r:60,t:.4,m:.4,col}); break; }
    case 'heal': { P.hp=Math.min(maxHP(),P.hp+maxHP()*sk.pct); snd('heal'); part(P.x,P.y-20,18,col,100,.7,4); txt(P.x,P.y-56,'+'+Math.floor(maxHP()*sk.pct),'#7aee7a'); break; }
    case 'buff': { P.buff={dmg:sk.dmgm,spd:sk.spdm,t:sk.dur,col}; FX.push({k:'ring',x:P.x,y:P.y,r:90,t:.5,m:.5,col}); shake(.15); break; }
    case 'summon': { for(let i=0;i<sk.n;i++){ AL.push({x:P.x+rnd(-50,50),y:P.y+rnd(-50,50),life:sk.dur,cd:rnd(0,.5),col,dmg:dmg}); } part(P.x,P.y,16,col,120,.5,4); break; }
    case 'tp': { const d=Math.min(sk.range,dist(P.x,P.y,WMX,WMY)); let tx=P.x+Math.cos(a)*d, ty=P.y+Math.sin(a)*d; if(solidNear(tx,ty,14)){ tx=P.x; ty=P.y; } part(P.x,P.y,14,col,130,.4,4); P.x=clamp(tx,24,WW-24); P.y=clamp(ty,24,WH-24); P.inv=.4; FX.push({k:'ring',x:P.x,y:P.y,r:sk.r,t:.35,m:.35,col}); for(const e of enemiesIn(P.x,P.y,sk.r)) dealP(e,dmg,{st,col}); break; }
    case 'pull': { FX.push({k:'swirl',x:P.x,y:P.y,r:sk.r,t:.6,m:.6,col}); for(const e of enemiesIn(P.x,P.y,sk.r)){ applyStatus(e,{pull:520},dmg,P.x,P.y); dealP(e,dmg,{col:sk.col}); } shake(.15); break; }
  }
}
function m1(){
  if(P.atkCd>0||P.dead||UI.panel||S!=='PLAY') return;
  const a=aimA(), t=SV.tool, spd=P.buff.spd;
  P.face=a; P.fx=Math.cos(a)>=0?1:-1; P.swing=.2;
  if(t===1){
    P.combo=P.comboT>0?(P.combo%4)+1:1; P.comboT=.8; const big=P.combo===4, d=meleeP()*P.buff.dmg*(big?1.8:.9);
    FX.push({k:'cone',x:P.x,y:P.y,a,r:66,ang:1.75,t:.18,m:.18,col:big?'#ffd23f':'#fff3c0'});
    for(const e of E){ if(e.dead||e.hidden) continue; const dd=dist(e.x,e.y,P.x,P.y); if(dd<66+e.r&&Math.abs(angDiff(Math.atan2(e.y-P.y,e.x-P.x),a))<.9) hitEnemy(e,d,{st:big?{knock:300}:{knock:90},ox:P.x,oy:P.y,col:'#ffd23f'}); }
    P.atkCd=.3/spd; snd('swing'); P.lunge={a,t:.1,v:big?200:120};
  } else if(t===2){
    const w=SW[SV.eq.sword], d=swordP()*P.buff.dmg*.85, st=swordFx();
    FX.push({k:'cone',x:P.x,y:P.y,a,r:w.rng,ang:w.arc*Math.PI/180,t:.2,m:.2,col:w.col,sw:1});
    for(const e of E){ if(e.dead||e.hidden) continue; const dd=dist(e.x,e.y,P.x,P.y); if(dd<w.rng+e.r&&Math.abs(angDiff(Math.atan2(e.y-P.y,e.x-P.x),a))<w.arc*Math.PI/360) hitEnemy(e,d,{st:Object.assign({knock:80},st),ox:P.x,oy:P.y,col:w.col,life:(w.fx||{}).life}); }
    P.atkCd=1/(w.spd*spd); snd('swing'); P.lunge={a,t:.08,v:90};
  } else {
    const j=SV.eq.jutsu; if(!j){ toast('Chưa trang bị nhẫn thuật! Mở túi đồ (I).','#ff9a6a'); P.atkCd=.5; return; }
    if(P.ch<3){ P.atkCd=.3; return; } P.ch-=3; const jt=JT[j];
    PR.push({x:P.x+Math.cos(a)*18,y:P.y-18+Math.sin(a)*18,vx:Math.cos(a)*520,vy:Math.sin(a)*520,r:11,dmg:jutsuP()*P.buff.dmg*.65,life:.8,pierce:0,hit:[],col:jt.col,shape:'orb',st:null,owner:'p',a});
    P.atkCd=.42/spd; snd('zap');
  }
}

// ================= HỆ THỐNG TÁC DỤNG =================
function updFx(dt){
  for(let i=ZN.length-1;i>=0;i--){
    const z=ZN[i];
    if(z.pulses){ if(z.follow&&z.owner==='p'){ z.x=P.x; z.y=P.y; } z.ivT-=dt; if(z.ivT<=0&&z.pulses>0){ z.pulses--; z.ivT=z.iv; FX.push({k:'ring',x:z.x,y:z.y,r:z.r,t:.15,m:.15,col:z.col}); for(const e of enemiesIn(z.x,z.y,z.r)) hitEnemy(e,z.dmg,{st:z.st,ox:z.x,oy:z.y,col:z.col,nomast:1}); shake(.05); } if(z.pulses<=0) ZN.splice(i,1); continue; }
    if(!z.done){ z.t-=dt; if(z.t<=0){ z.done=true; z.life=.3;
      if(z.owner==='p'){ for(const e of enemiesIn(z.x,z.y,z.r)) hitEnemy(e,z.dmg,{st:z.st,ox:z.ox!==undefined?z.ox:z.x,oy:z.oy!==undefined?z.oy:z.y,col:z.col}); }
      else { const hit=z.line?segDist(P.x,P.y,z.x,z.y,z.x2,z.y2)<z.w/2+12:dist(P.x,P.y,z.x,z.y)<z.r+10; if(hit) dmgPlayer(z.dmg); }
      FX.push({k:'burst',x:z.x,y:z.y,r:z.r,t:.3,m:.3,col:z.col,line:z.line,x2:z.x2,y2:z.y2,w:z.w}); part(z.x,z.y,8,z.col,150,.4,3); shake(.08); } }
    else { z.life-=dt; if(z.life<=0) ZN.splice(i,1); }
  }
  for(let i=BM.length-1;i>=0;i--){ BM[i].t-=dt; if(BM[i].t<=0) BM.splice(i,1); }
  for(let i=FX.length-1;i>=0;i--){ FX[i].t-=dt; if(FX[i].t<=0) FX.splice(i,1); }
  for(let i=PA.length-1;i>=0;i--){ const p=PA[i]; p.l-=dt; p.x+=p.vx*dt; p.y+=p.vy*dt; p.vx*=.96; p.vy*=.96; if(p.l<=0) PA.splice(i,1); }
  for(let i=TX.length-1;i>=0;i--){ TX[i].t-=dt; TX[i].y-=26*dt; if(TX[i].t<=0) TX.splice(i,1); }
  for(let i=TOASTS.length-1;i>=0;i--){ TOASTS[i].t-=dt; if(TOASTS[i].t<=0) TOASTS.splice(i,1); }
  if(LOOT){ LOOT.t-=dt; if(LOOT.t<=0) LOOT=null; }
}
function updProj(dt){
  for(let i=PR.length-1;i>=0;i--){
    const p=PR[i]; p.life-=dt;
    if(p.homing&&p.owner==='p'){ let b=null,bd=380; for(const e of E){ if(e.dead||e.hidden) continue; const d=dist(e.x,e.y,p.x,p.y); if(d<bd){ bd=d; b=e; } } if(b){ const ta=Math.atan2(b.y-p.y,b.x-p.x), ca=Math.atan2(p.vy,p.vx), na=ca+clamp(angDiff(ta,ca),-4*dt,4*dt), sp=Math.hypot(p.vx,p.vy); p.vx=Math.cos(na)*sp; p.vy=Math.sin(na)*sp; } }
    p.x+=p.vx*dt; p.y+=p.vy*dt;
    if(p.tornado){ p.pt-=dt; if(p.pt<=0){ p.pt=p.pulse; for(const e of enemiesIn(p.x,p.y,p.r)){ hitEnemy(e,p.dmg,{st:{pull:120},ox:p.x,oy:p.y,col:p.col,nomast:1}); } } }
    if(p.life<=0||p.x<0||p.y<0||p.x>WW||p.y>WH){ if(p.aoeHit&&p.owner==='p'&&p.life<=0) explodeP(p); PR.splice(i,1); continue; }
    if(p.owner==='p'){
      if(p.tornado) continue;
      let gone=false;
      for(const e of E){ if(e.dead||e.hidden||p.hit.indexOf(e.id)>=0) continue; if(dist(e.x,e.y,p.x,p.y-e.r*.6)<p.r+e.r){ p.hit.push(e.id); hitEnemy(e,p.dmg,{st:p.st,ox:p.x-p.vx*.05,oy:p.y-p.vy*.05,col:p.col}); if(p.aoeHit){ explodeP(p); gone=true; break; } if(p.pierce--<=0){ gone=true; break; } } }
      if(gone) PR.splice(i,1);
    } else {
      if(dist(P.x,P.y-16,p.x,p.y)<p.r+10){ dmgPlayer(p.dmg); part(p.x,p.y,5,p.col,90,.3,3); PR.splice(i,1); }
    }
  }
}
function explodeP(p){ FX.push({k:'burst',x:p.x,y:p.y,r:p.aoeHit,t:.35,m:.35,col:p.col}); for(const e of enemiesIn(p.x,p.y,p.aoeHit)) hitEnemy(e,p.dmg*.6,{st:p.st,ox:p.x,oy:p.y,col:p.col,nomast:1}); shake(.12); snd('boom'); }
function updAllies(dt){
  for(let i=AL.length-1;i>=0;i--){ const a=AL[i]; a.life-=dt; if(a.life<=0){ part(a.x,a.y,8,a.col,90,.3,3); AL.splice(i,1); continue; }
    let b=null,bd=420; for(const e of E){ if(e.dead||e.hidden) continue; const d=dist(e.x,e.y,a.x,a.y); if(d<bd){ bd=d; b=e; } }
    const tx=b?b.x:P.x+Math.cos(i*1.7)*60, ty=b?b.y:P.y+Math.sin(i*1.7)*60, d=dist(a.x,a.y,tx,ty);
    if(d>(b?36:50)){ const an=Math.atan2(ty-a.y,tx-a.x); a.x+=Math.cos(an)*230*dt; a.y+=Math.sin(an)*230*dt; a.fx=Math.cos(an)>=0?1:-1; a.walk=(a.walk||0)+dt*10; }
    a.cd-=dt; if(b&&d<=b.r+40&&a.cd<=0){ a.cd=.7; hitEnemy(b,a.dmg,{col:a.col,nomast:1,st:{knock:60},ox:a.x,oy:a.y}); FX.push({k:'ring',x:a.x,y:a.y,r:30,t:.15,m:.15,col:a.col}); }
  }
}

// ================= AI KẺ ĐỊCH =================
function enemyShoot(e,a,spd,dmg,col){ PR.push({x:e.x,y:e.y-e.r*.8,vx:Math.cos(a)*spd,vy:Math.sin(a)*spd,r:10,dmg,life:2.2,pierce:0,hit:[],col:col||'#ff6a6a',shape:'orb',owner:'e',a}); }
function updEnemies(dt){
  const safe=inSafe(P.x,P.y); let nb=null,nbd=900;
  for(const e of E){
    if(e.dead){ e.rs-=dt; if(e.rs<=0){ respawnEnemy(e); } continue; }
    if(e.hitT>0) e.hitT-=dt;
    const s=e.st;
    if(s.burn){ s.burn.t-=dt; e.hp-=s.burn.dps*dt; e.bt=(e.bt||0)-dt; if(e.bt<=0){ e.bt=.5; txt(e.x,e.y-e.r*1.5,Math.ceil(s.burn.dps*.5),'#ff9a3a'); part(e.x,e.y-e.r,1,'#ff7a1a',40,.4,3); } if(s.burn.t<=0) delete s.burn; if(e.hp<=0){ killEnemy(e); continue; } }
    for(const k of ['stun','freeze','root','slow']) if(s[k]){ s[k]-=dt; if(s[k]<=0) delete s[k]; }
    if(Math.abs(e.kx)>1||Math.abs(e.ky)>1){ moveEnt(e,e.kx*dt,e.ky*dt,e.boss?4:10); e.kx*=.88; e.ky*=.88; }
    const d=dist(e.x,e.y,P.x,P.y);
    if(e.boss){ updBoss(e,dt,d,safe); if(!e.dead&&d<nbd&&d<900){ nbd=d; nb=e; } continue; }
    if(s.stun||s.freeze) continue;
    const df=e.def;
    if(!P.dead&&!safe&&(d<300||e.aggro)) { e.aggro=true; } if(safe||P.dead||dist(e.x,e.y,e.hx,e.hy)>700||d>900){ e.aggro=false; }
    const slow=s.slow?.55:1;
    if(e.windT>0){ e.windT-=dt; if(e.windT<=0) enemyStrike(e,d); continue; }
    if(e.dash>0){ e.dash-=dt; moveEnt(e,e.dx*dt,e.dy*dt,8); if(!P.dead&&dist(e.x,e.y,P.x,P.y)<e.r+16){ dmgPlayer(e.atk*1.2); e.dash=0; } continue; }
    if(!e.aggro){ e.wt-=dt; if(e.wt<=0){ e.wt=rnd(1.5,4); const a=Math.random()*6.283, r=rnd(0,90); e.tx=e.hx+Math.cos(a)*r; e.ty=e.hy+Math.sin(a)*r; } if(e.tx!==undefined&&dist(e.x,e.y,e.tx,e.ty)>6&&!s.root){ const a=Math.atan2(e.ty-e.y,e.tx-e.x); moveEnt(e,Math.cos(a)*df.spd*.35*slow*dt,Math.sin(a)*df.spd*.35*slow*dt,10); e.face=Math.cos(a)>=0?1:-1; e.walk+=dt*5; }
      else if(dist(e.x,e.y,e.hx,e.hy)>40&&!s.root){ const a=Math.atan2(e.hy-e.y,e.hx-e.x); moveEnt(e,Math.cos(a)*df.spd*.7*dt,Math.sin(a)*df.spd*.7*dt,10); } if(e.hp<e.mhp) e.hp=Math.min(e.mhp,e.hp+e.mhp*.02*dt); continue; }
    e.cd-=dt; const a=Math.atan2(P.y-e.y,P.x-e.x); e.face=Math.cos(a)>=0?1:-1;
    if(df.kind==='ranged'){
      if(d>df.rng*.85&&!s.root){ moveEnt(e,Math.cos(a)*df.spd*slow*dt,Math.sin(a)*df.spd*slow*dt,10); e.walk+=dt*7; } else if(d<df.rng*.45&&!s.root){ moveEnt(e,-Math.cos(a)*df.spd*.8*slow*dt,-Math.sin(a)*df.spd*.8*slow*dt,10); e.walk+=dt*7; }
      if(e.cd<=0&&d<df.rng){ e.windT=.5; e.windA=a; e.cd=df.cd*rnd(.9,1.2); }
    } else if(df.kind==='charger'){
      if(d>df.rng*.6&&!s.root){ moveEnt(e,Math.cos(a)*df.spd*.8*slow*dt,Math.sin(a)*df.spd*.8*slow*dt,10); e.walk+=dt*7; }
      if(e.cd<=0&&d<df.rng){ e.windT=.7; e.windA=a; e.cd=df.cd*rnd(.9,1.3); }
    } else {
      if(d>df.rng*.8&&!s.root){ moveEnt(e,Math.cos(a)*df.spd*slow*dt,Math.sin(a)*df.spd*slow*dt,10); e.walk+=dt*8; }
      if(e.cd<=0&&d<df.rng+10){ e.windT=.35; e.windA=a; e.cd=df.cd*rnd(.9,1.2); }
    }
  }
  boss=nb;
}
function enemyStrike(e,d){
  const df=e.def, a=e.windA;
  if(df.kind==='ranged'){ enemyShoot(e,Math.atan2(P.y-e.y,P.x-e.x),270,e.atk*.9,e.type==='fire_nin'||e.type==='lava_beast'?'#ff7a1a':(e.type==='shadow'?'#9aa0c0':'#d8b46a')); snd('zap'); }
  else if(df.kind==='charger'){ e.dash=.38; e.dx=Math.cos(a)*520; e.dy=Math.sin(a)*520; }
  else { if(dist(e.x,e.y,P.x,P.y)<df.rng+24){ dmgPlayer(e.atk); const an=Math.atan2(P.y-e.y,P.x-e.x); P.kx=Math.cos(an)*180; P.ky=Math.sin(an)*180; } FX.push({k:'cone',x:e.x,y:e.y,a,r:df.rng,ang:1.4,t:.15,m:.15,col:'#ff8a8a'}); }
}
function respawnEnemy(e){
  const z=ZONES[e.zone];
  if(e.boss){ e.hp=e.mhp; e.dead=0; e.x=e.hx; e.y=e.hy; e.st={}; e.aggro=false; e.cd=2; e.mvT=2.5; e.pend=null; e.enr=false; return; }
  if(e.minion){ const i=E.indexOf(e); if(i>=0) E.splice(i,1); return; }
  const p=randSpawn(z); e.x=e.hx=p[0]; e.y=e.hy=p[1]; e.hp=e.mhp; e.dead=0; e.st={}; e.aggro=false; e.windT=0; e.dash=0;
}
function bossZone(e,o){ ZN.push(Object.assign({m:o.t,done:false,owner:'e',warn:1,col:'#ff3030'},o)); }
function updBoss(e,dt,d,safe){
  const b=e.def, s=e.st;
  if(!e.aggro){ if(!safe&&!P.dead&&d<520) e.aggro=true; }
  if(safe||P.dead||dist(e.x,e.y,e.hx,e.hy)>1100||d>1300){ if(e.aggro){ e.aggro=false; } }
  if(!e.aggro){ if(dist(e.x,e.y,e.hx,e.hy)>30){ const a=Math.atan2(e.hy-e.y,e.hx-e.x); moveEnt(e,Math.cos(a)*e.spd*dt,Math.sin(a)*e.spd*dt,4); } e.hp=Math.min(e.mhp,e.hp+e.mhp*.05*dt); e.walk+=dt*3; return; }
  if(s.stun||s.freeze){ return; }
  if(!e.enr&&e.hp<e.mhp*.5){ e.enr=true; toast(e.name+' nổi cơn thịnh nộ!','#ff6a6a'); snd('boss'); shake(.4); }
  const sp=e.spd*(e.enr?1.3:1)*(s.slow?.6:1), a=Math.atan2(P.y-e.y,P.x-e.x); e.face=Math.cos(a)>=0?1:-1; e.walk+=dt*6;
  if(e.dash>0){ e.dash-=dt; moveEnt(e,e.dx*dt,e.dy*dt,4); return; }
  if(e.pend){ e.pend.t-=dt; if(e.pend.t<=0){ const mv=e.pend.mv, pa=e.pend.a; e.pend=null; bossFire(e,mv,pa); } return; }
  e.hitCd=(e.hitCd||0)-dt; if(d<e.r+22&&e.hitCd<=0&&!P.dead){ dmgPlayer(e.atk*.5); e.hitCd=1; const an=Math.atan2(P.y-e.y,P.x-e.x); P.kx=Math.cos(an)*240; P.ky=Math.sin(an)*240; }
  if(d>e.r+45&&!s.root) moveEnt(e,Math.cos(a)*sp*dt,Math.sin(a)*sp*dt,4);
  e.mvT-=dt; if(e.mvT<=0){ let mv=b.moves[Math.floor(Math.random()*b.moves.length)]; if(mv==='summon'&&E.filter(x=>x.minion&&!x.dead).length>=5) mv='slam'; bossCast(e,mv); e.mvT=(e.enr?1.8:2.7)*rnd(.9,1.2); }
}
function bossCast(e,mv){
  const a=Math.atan2(P.y-e.y,P.x-e.x), d=e.atk;
  if(mv==='slam'){ bossZone(e,{x:e.x+Math.cos(a)*30,y:e.y+Math.sin(a)*30,r:e.r*2+55,t:.9,dmg:d*1.8}); }
  else if(mv==='nova'){ bossZone(e,{x:e.x,y:e.y,r:250,t:1.1,dmg:d*1.5}); }
  else if(mv==='rain'){ for(let i=0;i<6;i++){ const aa=Math.random()*6.283, rr=Math.random()*150; bossZone(e,{x:P.x+Math.cos(aa)*rr,y:P.y+Math.sin(aa)*rr,r:68,t:.7+i*.22,dmg:d*1.1}); } }
  else if(mv==='charge'){ const L=380; bossZone(e,{x:e.x,y:e.y,x2:e.x+Math.cos(a)*L,y2:e.y+Math.sin(a)*L,w:e.r*1.5,r:0,line:1,t:.85,dmg:d*1.6}); e.pend={t:.85,mv:'chargeGo',a}; return; }
  else if(mv==='beam'){ const L=560; bossZone(e,{x:e.x,y:e.y,x2:e.x+Math.cos(a)*L,y2:e.y+Math.sin(a)*L,w:70,r:0,line:1,t:1.1,dmg:d*2.1}); }
  else if(mv==='fan'||mv==='summon'){ e.pend={t:.6,mv,a}; FX.push({k:'ring',x:e.x,y:e.y,r:e.r+30,t:.6,m:.6,col:'#ffcc40'}); return; }
  e.pend={t:.9,mv:'idle',a};
}
function bossFire(e,mv,pa){
  if(mv==='chargeGo'){ e.dash=.3; e.dx=Math.cos(pa)*1250; e.dy=Math.sin(pa)*1250; return; }
  const a=Math.atan2(P.y-e.y,P.x-e.x);
  if(mv==='fan'){ const n=e.enr?9:7; for(let i=0;i<n;i++){ const aa=a+(i-(n-1)/2)*.17; enemyShoot(e,aa,300,e.atk*.7,'#ff8a3a'); } snd('zap'); }
  else if(mv==='summon'){ const z=ZONES[e.zone]; for(let i=0;i<3;i++){ const t=z.mobs[i%2], m=mkEnemy(t,z.id,e.x+rnd(-80,80),e.y+rnd(-80,80),{minion:true,lvl:Math.max(1,mobLv(z.id,t)-2)}); m.aggro=true; m.rs=1; E.push(m); } part(e.x,e.y,20,'#ffcc40',150,.5,4); }
}
function updMinions(){ for(let i=E.length-1;i>=0;i--){ const e=E[i]; if(e.minion&&e.dead){ E.splice(i,1); } } }

// ================= VÒNG LẶP CHƠI & HÀNH ĐỘNG =================
function evade(){
  if(P.dead||P.dashCd>0||P.dash) return;
  let vx=(K.d||K.arrowright?1:0)-(K.a||K.arrowleft?1:0);
  let vy=(K.s||K.arrowdown?1:0)-(K.w||K.arrowup?1:0);
  const a=(vx||vy)?Math.atan2(vy,vx):aimA();
  P.dash={vx:Math.cos(a)*850,vy:Math.sin(a)*850,t:.16,hit:[]};
  P.dashCd=1.1; P.inv=Math.max(P.inv,.26); snd('dash'); part(P.x,P.y-12,10,'#cfe8ff',120,.35,3);
}
function usePotion(){
  if(P.dead||SV.pot<=0) return;
  if(P.hp>=maxHP()){ toast('Máu đã đầy!','#7aee7a'); return; }
  SV.pot--; const h=Math.floor(maxHP()*.4); P.hp=Math.min(maxHP(),P.hp+h);
  snd('heal'); txt(P.x,P.y-52,'+'+h+' HP','#7aee7a'); part(P.x,P.y-18,14,'#7aee7a',100,.5,3);
}
function interact(){
  if(P.dead||!P.near) return;
  const n=P.near; snd('ui');
  if(n.type==='quest'){ UI.panel='quest'; UI.npc=n; }
  else if(n.type==='shop'){ UI.panel='shop'; }
  else if(n.type==='gacha'){ UI.panel='gacha'; UI.g=null; }
  else if(n.type==='statue'){ UI.panel='tele'; }
}
function updPlay(dt){
  GT+=dt; SV.play=(SV.play||0)+dt;
  if(shakeT>0) shakeT=Math.max(0,shakeT-dt);
  if(ZBAN){ ZBAN.t-=dt; if(ZBAN.t<=0) ZBAN=null; }
  for(const k in P.cd) if(P.cd[k]>0) P.cd[k]=Math.max(0,P.cd[k]-dt);
  if(P.atkCd>0) P.atkCd=Math.max(0,P.atkCd-dt);
  if(P.dashCd>0) P.dashCd=Math.max(0,P.dashCd-dt);
  if(P.comboT>0) P.comboT-=dt; else P.combo=0;
  if(P.inv>0) P.inv-=dt;
  if(P.hurtT>0) P.hurtT-=dt;
  if(P.swing>0) P.swing-=dt;
  if(P.buff.t>0){ P.buff.t-=dt; if(P.buff.t<=0){ P.buff.dmg=1; P.buff.spd=1; } }
  if(P.shield.t>
