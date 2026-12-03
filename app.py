import streamlit as st

st.set_page_config(page_title="Ninja Chakra Online - Expanded", page_icon="🥷", layout="wide")
st.markdown("""
<style>
.stApp{background:radial-gradient(circle at top,#26364b,#101722 65%);color:#f4f7fb}
.block-container{max-width:1250px;padding-top:1rem;padding-bottom:1rem}
h1{text-align:center;color:#ff9b42;text-shadow:0 3px 16px #d65b20}
small,.stCaption{color:#b9c7d8}
</style>
""", unsafe_allow_html=True)
st.markdown("# 🥷 NINJA CHAKRA ONLINE — EXPANDED EDITION")
st.caption("Hai chế độ: PHIÊU LƯU THEO TẬP (720 màn, mỗi tập một nhiệm vụ) và CHIẾN ĐẤU TỰ DO (đánh quái, đánh boss, nhẫn thuật, vũ khí).")
st.info("**Chế độ tập:** WASD / mũi tên hoặc bấm chuột để di chuyển · E hoặc SPACE tương tác · ESC chọn tập · M bật/tắt nhạc · G bật/tắt hiệu ứng.   "
        "**Chiến đấu tự do:** J nhiệm vụ (phím 0 nhận cốt truyện) · WASD di chuyển · chuột trái đánh · Z/X/C/V kỹ năng · Space né · E thuốc · F NPC · I túi đồ · M bản đồ · P tạm dừng · N vùng kế · H chọn nhân vật · F1–F4 đổi nhân vật · T biến thân · Y nhãn thuật · B gọi boss Akatsuki.")

html = r"""
<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<style>
*{box-sizing:border-box}html,body{margin:0;background:#0b111b;color:#eef5ff;font-family:Arial,sans-serif}
#shell{max-width:1120px;margin:0 auto;padding:8px;position:relative}
#game{width:100%;height:auto;display:block;border:1px solid #e8c17b;border-radius:18px;background:#172b25;touch-action:none;cursor:crosshair;box-shadow:0 18px 55px #000b,0 0 0 5px #ffffff0a;outline:none}
#help{padding:9px;text-align:center;color:#b9c7d8;font-size:12px;line-height:1.7}
#menuButtons{display:flex;justify-content:center;gap:12px;flex-wrap:wrap;padding:12px 8px 4px}
.menuBtn{border:1px solid #f5cc83;border-radius:12px;padding:13px 24px;color:#fff;font-weight:900;letter-spacing:.5px;background:linear-gradient(135deg,#d96a2b,#8c251f);box-shadow:0 7px 20px #0008;cursor:pointer;font-size:15px}
.menuBtn.secondary{background:linear-gradient(135deg,#344f70,#17283d)}
.menuBtn.green{background:linear-gradient(135deg,#2f9e5b,#145a35)}
.menuBtn:hover{filter:brightness(1.2);transform:translateY(-1px)}
</style></head><body><div id="shell">
<canvas id="game" width="1000" height="650" tabindex="0" aria-label="Naruto game"></canvas>
<div id="menuButtons">
<button class="menuBtn" id="startBtn">⚔ BẮT ĐẦU CHƠI</button>
<button class="menuBtn secondary" id="episodeBtn">📜 CHỌN TẬP</button>
<button class="menuBtn" id="playEpisodeBtn" style="display:none">▶ VÀO MÀN CHƠI</button>
<button class="menuBtn green" id="battleBtn">🥷 CHIẾN ĐẤU TỰ DO</button>
</div>
<div id="help">BẤM VÀO KHUNG GAME 1 LẦN · SPACE bắt đầu/tiếp tục · WASD hoặc bấm chuột để di chuyển · E tương tác · ESC chọn tập · M nhạc</div>
</div><script>
(()=>{
'use strict';
const canvas=document.getElementById('game'),ctx=canvas.getContext('2d');
if(!ctx.roundRect){CanvasRenderingContext2D.prototype.roundRect=function(x,y,w,h,r){r=Array.isArray(r)?r[0]:r;r=Math.min(r||0,w/2,h/2);this.moveTo(x+r,y);this.arcTo(x+w,y,x+w,y+h,r);this.arcTo(x+w,y+h,x,y+h,r);this.arcTo(x,y+h,x,y,r);this.arcTo(x,y,x+w,y,r);this.closePath();};}
const W=canvas.width,H=canvas.height,TAU=Math.PI*2;
const STORE_KEY='ninja_chakra_expanded_v2';
const input={keys:Object.create(null),mouse:{x:W/2,y:H/2,down:false}};
let lastTime=0,paused=false,gameOver=false,screen='game',toastText='',toastTime=0,shake=0,clock=0;
let episodeMode=true,episodeNumber=1,musicOn=false,sfxOn=true,audioCtx=null,musicTimer=null;
let startScreen=true,episodeSelect=false;
const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
const rand=(a,b)=>a+Math.random()*(b-a);
const irand=(a,b)=>Math.floor(rand(a,b+1));
const choose=a=>a[Math.floor(Math.random()*a.length)];
const fmt=n=>Math.floor(n).toLocaleString('vi-VN');
function notify(t){toastText=t;toastTime=2.8;}
function safeSave(){try{localStorage.setItem(STORE_KEY,JSON.stringify(save));}catch(e){}}
function loadSave(){try{return JSON.parse(localStorage.getItem(STORE_KEY)||'null')}catch(e){return null}}

// ========================= DỮ LIỆU KHU VỰC =========================
const ZONES=[
{id:0,name:'Làng Khởi Đầu',short:'Làng Lá',level:[1,10],bg:'#527c49',ground:'#648e55',accent:'#b8d7a0',camp:{x:500,y:330},mobs:['bandit','wolf'],boss:'bandit_chief',description:'Nơi bắt đầu hành trình ninja.'},
{id:1,name:'Rừng Bóng Tối',short:'Rừng Tử Thần',level:[10,30],bg:'#244c39',ground:'#315b42',accent:'#7ab879',camp:{x:1500,y:330},mobs:['shadow','spider'],boss:'fox_spirit',description:'Khu rừng đầy nhện độc và ninja ẩn thân.'},
{id:2,name:'Sa Mạc Cát Đỏ',short:'Làng Cát',level:[30,60],bg:'#b68b4d',ground:'#c9a568',accent:'#f0d18b',camp:{x:2500,y:330},mobs:['sand_nin','scorpion'],boss:'sand_colossus',description:'Vùng cát khắc nghiệt với bọ cạp và ninja cát.'},
{id:3,name:'Núi Tuyết Băng',short:'Núi Tuyết',level:[60,100],bg:'#9eb8ce',ground:'#c9d9e8',accent:'#ffffff',camp:{x:3500,y:330},mobs:['ice_puppet','snow_wolf'],boss:'ice_queen',description:'Băng giá làm chậm mọi bước chân.'},
{id:4,name:'Đảo Núi Lửa',short:'Núi Lửa',level:[100,150],bg:'#4a2a2a',ground:'#63352c',accent:'#ff9a45',camp:{x:4500,y:330},mobs:['lava_beast','fire_nin'],boss:'lava_dragon',description:'Dung nham nóng bỏng và quái thú lửa.'},
{id:5,name:'Cung Điện Mây',short:'Điện Mây',level:[150,200],bg:'#667da9',ground:'#8298c2',accent:'#e9efff',camp:{x:5500,y:330},mobs:['cloud_samurai','thunder_hawk'],boss:'sky_lord',description:'Thử thách cuối cùng giữa tầng mây.'}
];
function zoneById(id){return ZONES[clamp(id,0,ZONES.length-1)]}

// ========================= ĐỘ HIẾM VÀ VẬT PHẨM =========================
const RARITY={
common:{name:'Thường',color:'#c7d0dc',weight:58,mult:1},
uncommon:{name:'Hiếm',color:'#58d477',weight:25,mult:1.15},
rare:{name:'Quý',color:'#4ca8ff',weight:11,mult:1.4},
legendary:{name:'Huyền Thoại',color:'#ffb52e',weight:5,mult:1.8},
mythical:{name:'Thần Thoại',color:'#ed55bd',weight:1,mult:2.5}};
const SWORDS={
kunai:{name:'Kunai cơ bản',rarity:'common',damage:8,speed:1.25,range:65,price:0,color:'#cbd5e1',desc:'Vũ khí khởi đầu nhanh và nhẹ.'},
katana:{name:'Katana',rarity:'common',damage:15,speed:1.05,range:82,price:180,color:'#d8e5f5',desc:'Kiếm ninja cân bằng.'},
twin:{name:'Song Kiếm',rarity:'uncommon',damage:22,speed:1.25,range:78,price:420,color:'#76d7c4',desc:'Hai lưỡi kiếm tấn công liên tục.'},
flame:{name:'Hỏa Kiếm',rarity:'rare',damage:35,speed:1,range:92,price:900,color:'#ff783b',effect:'burn',desc:'Có cơ hội thiêu đốt mục tiêu.'},
chain:{name:'Xích Kiếm',rarity:'rare',damage:31,speed:.95,range:125,price:850,color:'#bd8bff',effect:'slow',desc:'Tầm đánh xa, làm chậm đối thủ.'},
great:{name:'Đại Kiếm Sa Thần',rarity:'legendary',damage:58,speed:.72,range:115,price:1800,color:'#e9bd70',effect:'stun',desc:'Sát thương lớn, tốc độ chậm.'},
frost:{name:'Băng Kiếm',rarity:'legendary',damage:64,speed:1.05,range:100,price:2200,color:'#9fe8ff',effect:'freeze',desc:'Có thể đóng băng kẻ địch.'},
thunder:{name:'Lôi Đao',rarity:'legendary',damage:70,speed:1.15,range:105,price:2500,color:'#ffe45e',effect:'stun',desc:'Đòn đánh mang sức mạnh sấm sét.'},
dark:{name:'Hắc Kiếm',rarity:'mythical',damage:105,speed:1.12,range:120,price:5000,color:'#d35aff',effect:'burn',desc:'Thanh kiếm bí ẩn cấp Thần Thoại.'},
windgod:{name:'Phong Thần Kiếm',rarity:'mythical',damage:125,speed:1.25,range:135,price:6500,color:'#a9ffe0',effect:'slow',desc:'Kiếm tối thượng của phong độn.'}};
const JUTSUS={
fire:{name:'Hỏa Độn',rarity:'common',color:'#ff7138',desc:'Thiêu đốt kẻ địch bằng lửa.'},
water:{name:'Thủy Độn',rarity:'common',color:'#4aa8ff',desc:'Làm chậm và đẩy lùi đối thủ.'},
earth:{name:'Thổ Độn',rarity:'common',color:'#c59a62',desc:'Phòng thủ và khống chế.'},
wind:{name:'Phong Độn',rarity:'common',color:'#9fffd0',desc:'Tốc độ và sát thương diện rộng.'},
lightning:{name:'Lôi Độn',rarity:'uncommon',color:'#ffe45e',desc:'Sấm sét có khả năng làm choáng.'},
wood:{name:'Mộc Độn',rarity:'uncommon',color:'#67cb70',desc:'Trói chân và hồi phục.'},
ice:{name:'Băng Độn',rarity:'rare',color:'#a9eaff',desc:'Đóng băng và làm chậm.'},
clone:{name:'Ảnh Phân Thân',rarity:'rare',color:'#d5ddff',desc:'Triệu hồi phân thân hỗ trợ.'},
rasengan:{name:'Rasengan',rarity:'legendary',color:'#54aaff',desc:'Quả cầu chakra tập trung.'},
sage:{name:'Tiên Nhân Thuật',rarity:'legendary',color:'#ffd477',desc:'Tăng sức mạnh và hồi phục.'},
sharingan:{name:'Sharingan',rarity:'mythical',color:'#ff5c62',desc:'Nhãn thuật mạnh mẽ.'},
nine:{name:'Chakra Cửu Vĩ',rarity:'mythical',color:'#ff9b32',desc:'Giải phóng chakra vĩ thú.'}};
const SKILL_DATA={
z:{name:'Kỹ năng 1',cost:18,cd:2.5,kind:'projectile',damage:1.5},
x:{name:'Kỹ năng 2',cost:28,cd:6,kind:'burst',damage:2.4},
c:{name:'Kỹ năng 3',cost:34,cd:10,kind:'clone',damage:1.1},
v:{name:'Kỹ năng 4',cost:55,cd:22,kind:'transform',damage:0}};

// ========================= QUÁI VÀ BOSS =========================
const MOBS={
bandit:{name:'Sơn Tặc',hp:55,atk:7,speed:76,range:48,color:'#9c7044',xp:12,ryo:8,kind:'melee'},
wolf:{name:'Sói Rừng',hp:72,atk:9,speed:112,range:45,color:'#9da5ae',xp:17,ryo:10,kind:'charger'},
shadow:{name:'Ninja Bóng Đêm',hp:105,atk:13,speed:88,range:230,color:'#5e607e',xp:24,ryo:18,kind:'ranged'},
spider:{name:'Nhện Độc',hp:120,atk:15,speed:96,range:52,color:'#8652a8',xp:28,ryo:20,kind:'melee'},
sand_nin:{name:'Ninja Cát',hp:180,atk:22,speed:90,range:250,color:'#c5a16b',xp:42,ryo:32,kind:'ranged'},
scorpion:{name:'Bọ Cạp Cát',hp:230,atk:26,speed:105,range:58,color:'#c17b36',xp:48,ryo:38,kind:'charger'},
ice_puppet:{name:'Con Rối Băng',hp:360,atk:34,speed:68,range:58,color:'#b9e4f6',xp:70,ryo:55,kind:'melee'},
snow_wolf:{name:'Sói Tuyết',hp:300,atk:32,speed:130,range:48,color:'#edf7ff',xp:66,ryo:50,kind:'charger'},
lava_beast:{name:'Quái Dung Nham',hp:520,atk:48,speed:74,range:240,color:'#dc6139',xp:105,ryo:80,kind:'ranged'},
fire_nin:{name:'Ninja Hỏa',hp:460,atk:44,speed:98,range:260,color:'#d84c36',xp:96,ryo:75,kind:'ranged'},
cloud_samurai:{name:'Võ Sĩ Mây',hp:760,atk:65,speed:108,range:70,color:'#e4eaff',xp:145,ryo:110,kind:'melee'},
thunder_hawk:{name:'Diều Hâu Sấm',hp:620,atk:60,speed:145,range:220,color:'#e9d34c',xp:132,ryo:100,kind:'charger'}};
const BOSSES={
bandit_chief:{name:'Thủ Lĩnh Sơn Tặc',hp:900,atk:22,speed:62,color:'#8b332e',moves:['slam','charge','fan'],reward:350},
fox_spirit:{name:'Hồ Yêu Rừng Sâu',hp:2400,atk:42,speed:85,color:'#e97827',moves:['slam','nova','fan','summon'],reward:900},
sand_colossus:{name:'Sa Thần Khổng Lồ',hp:5200,atk:70,speed:55,color:'#c5a15c',moves:['slam','rain','nova','summon'],reward:1800},
ice_queen:{name:'Nữ Hoàng Băng Giá',hp:9800,atk:105,speed:78,color:'#9fe8ff',moves:['beam','fan','rain','nova'],reward:3200},
lava_dragon:{name:'Hỏa Long Núi Lửa',hp:18000,atk:155,speed:88,color:'#e84b26',moves:['charge','fan','slam','beam'],reward:6000},
sky_lord:{name:'Thiên Tôn Mây',hp:32000,atk:230,speed:102,color:'#b8c9ff',moves:['beam','rain','nova','fan','summon'],reward:12000}};

// ========================= CHIẾN DỊCH THEO MẠCH TRUYỆN =========================
const CAMPAIGN=[
{arc:'NARUTO',title:'Ngày đầu làm Genin',desc:'Nhận nhiệm vụ đầu tiên tại Làng Lá, làm quen với đội 7.',kind:'kill',target:3,zone:0},
{arc:'NARUTO',title:'Nhiệm vụ Sóng Quốc',desc:'Bảo vệ Tazuna và đối đầu những ninja đánh thuê.',kind:'boss',target:1,zone:0},
{arc:'NARUTO',title:'Kỳ thi Chuunin',desc:'Vượt qua vòng sinh tồn trong Rừng Tử Thần.',kind:'kill',target:8,zone:1},
{arc:'NARUTO',title:'Cuộc xâm lăng Làng Lá',desc:'Bảo vệ làng trước cuộc tấn công của địch.',kind:'boss',target:1,zone:1},
{arc:'NARUTO',title:'Truy tìm Tsunade',desc:'Rèn luyện Rasengan và tìm kiếm Hokage Đệ Ngũ.',kind:'kill',target:10,zone:2},
{arc:'NARUTO',title:'Giải cứu Sasuke',desc:'Truy đuổi nhóm ninja âm thanh và đối đầu thủ lĩnh.',kind:'boss',target:1,zone:2},
{arc:'SHIPPUDEN',title:'Giải cứu Kazekage',desc:'Giải cứu Gaara khỏi tổ chức Akatsuki.',kind:'boss',target:1,zone:2},
{arc:'SHIPPUDEN',title:'Cầu Tenchi và Orochimaru',desc:'Điều tra căn cứ Orochimaru, kiểm soát sức mạnh Cửu Vĩ.',kind:'kill',target:12,zone:3},
{arc:'SHIPPUDEN',title:'Hidan và Kakuzu',desc:'Đối đầu hai thành viên nguy hiểm của Akatsuki.',kind:'boss',target:1,zone:3},
{arc:'SHIPPUDEN',title:'Cuộc tấn công của Pain',desc:'Bảo vệ Làng Lá trước sức mạnh Lục Đạo Pain.',kind:'boss',target:1,zone:4},
{arc:'SHIPPUDEN',title:'Đại chiến Ninja lần thứ tư',desc:'Chiến đấu trên chiến trường liên minh Ngũ Đại Quốc.',kind:'kill',target:18,zone:5},
{arc:'SHIPPUDEN',title:'Trận chiến cuối cùng',desc:'Đối đầu Madara, Kaguya và khép lại hành trình Naruto.',kind:'boss',target:1,zone:5}];
const QUESTS=[
{title:'Tập sự ninja',kind:'kill',target:8,rewardXP:90,rewardRyo:80,desc:'Đánh bại 8 kẻ địch.'},
{title:'Bảo vệ khu rừng',kind:'kill',target:12,rewardXP:180,rewardRyo:140,desc:'Đánh bại 12 kẻ địch.'},
{title:'Thử thách sa mạc',kind:'kill',target:15,rewardXP:300,rewardRyo:250,desc:'Hạ 15 kẻ địch.'},
{title:'Thợ săn Boss',kind:'boss',target:1,rewardXP:500,rewardRyo:500,desc:'Đánh bại một Boss bất kỳ.'},
{title:'Thu thập chiến lợi phẩm',kind:'collect',target:5,rewardXP:220,rewardRyo:180,desc:'Nhặt 5 vật phẩm rơi ra từ quái.'},
{title:'Kiếm sĩ tập sự',kind:'sword',target:10,rewardXP:260,rewardRyo:220,desc:'Đánh trúng kẻ địch bằng kiếm 10 lần.'}];

// ========================= DỮ LIỆU LƯU =========================
const DEFAULT_SAVE={level:1,xp:0,ryo:250,kills:0,bosses:0,zone:0,potions:5,storyIndex:0,storyAccepted:false,storyProgress:0,unlocked:[0],ownedSwords:['kunai'],ownedJutsu:['fire','water','earth','wind'],sword:'kunai',jutsu:'fire',inventory:[],quest:null,questProgress:0,questDone:[],gachaCount:0,playTime:0,settings:{music:false,sfx:true},stats:{damage:0,skillUses:0,deaths:0,crit:0},achievements:[]};
let save=Object.assign({},DEFAULT_SAVE,loadSave()||{});
for(const k of Object.keys(DEFAULT_SAVE))if(save[k]===undefined)save[k]=DEFAULT_SAVE[k];
episodeNumber=clamp(Number(save.episodeNumber||1),1,720);

let player={x:500,y:330,hp:150,maxHp:150,ch:120,maxCh:120,baseSpeed:220,inv:0,attackCd:0,dashCd:0,dash:null,combo:0,comboTimer:0,shield:0,buff:0,cloneTimer:0,clones:[],cooldowns:{z:0,x:0,c:0,v:0},face:0};
let enemies=[],projectiles=[],effects=[],particles=[],floating=[],drops=[],npcs=[],boss=null,spawnTimer=0,bossSpawnedForZone=-1,nearNpc=null;
let questMenu=false,inventoryMenu=false,mapMenu=false,shopMenu=false,gachaMenu=false,teleMenu=false,settingsMenu=false;

// ========================= KHỞI TẠO THẾ GIỚI =========================
function setupNpcs(){
npcs=[];const base=zoneById(save.zone);
npcs.push({x:base.camp.x-120,y:base.camp.y,type:'quest',name:'Trưởng Làng',color:'#e8c27a'});
npcs.push({x:base.camp.x+100,y:base.camp.y,type:'shop',name:'Thương Nhân',color:'#8ed3a8'});
npcs.push({x:base.camp.x,y:base.camp.y+100,type:'gacha',name:'Nhà Sưu Tầm',color:'#c8a5ff'});
npcs.push({x:base.camp.x+180,y:base.camp.y+80,type:'teleport',name:'Trụ Dịch Chuyển',color:'#77cfff'});}
function spawnMob(type,x,y,options={}){
const d=MOBS[type],scale=1+save.zone*.48+(save.level*.025);
return {id:Math.random().toString(36).slice(2),type,name:d.name,x,y,hp:d.hp*scale,maxHp:d.hp*scale,atk:d.atk*scale,speed:d.speed,range:d.range,r:options.minion?12:17,color:d.color,xp:d.xp,ryo:d.ryo,kind:d.kind,cd:rand(.4,1.4),flash:0,aggro:false,dead:false,stun:0,slow:0,burn:0,minion:!!options.minion,homeX:x,homeY:y};}
function spawnBoss(){
if(boss)return;const d=BOSSES[zoneById(save.zone).boss];
const scale=1+save.zone*.2+Math.max(0,save.level-zoneById(save.zone).level[0])*.012;
boss={id:'boss_'+save.zone,name:d.name,x:500,y:180,hp:d.hp*scale,maxHp:d.hp*scale,atk:d.atk*scale,speed:d.speed,r:42,color:d.color,cd:2,moves:d.moves,phase:0,windup:0,move:null,dead:false};
notify('⚠ BOSS XUẤT HIỆN: '+boss.name);}
function randomSpawn(){const z=zoneById(save.zone),type=choose(z.mobs);return spawnMob(type,rand(80,920),rand(60,570));}
function resetZone(){enemies=[];projectiles=[];effects=[];drops=[];boss=null;bossSpawnedForZone=-1;player.x=500;player.y=330;setupNpcs();spawnTimer=.4;}
setupNpcs();

// ========================= CHỈ SỐ VÀ TIẾN TRÌNH =========================
function swordData(){return SWORDS[save.sword]||SWORDS.kunai}
function jutsuData(){return JUTSUS[save.jutsu]||JUTSUS.fire}
function maxHp(){return 150+(save.level-1)*18}
function maxChakra(){return 120+(save.level-1)*12}
function playerDamage(){return (10+save.level*3+swordData().damage)*RARITY[swordData().rarity].mult}
function gainXp(amount){
save.xp+=Math.floor(amount);
while(save.xp>=save.level*100){save.xp-=save.level*100;save.level++;player.maxHp=maxHp();player.maxChakra=maxChakra();player.hp=maxHp();player.ch=maxChakra();notify('🎉 LÊN CẤP '+save.level+'! Chỉ số đã tăng.');}
safeSave();}
function addRyo(n){save.ryo+=Math.floor(n);safeSave()}
function currentStory(){return CAMPAIGN[clamp(save.storyIndex,0,CAMPAIGN.length-1)];}
function progressStory(kind,amount=1){
if(!save.storyAccepted||save.storyIndex>=CAMPAIGN.length)return;
const ch=currentStory();if(ch.kind!==kind)return;
save.storyProgress+=amount;
if(save.storyProgress>=ch.target){
save.storyAccepted=false;save.storyProgress=0;
if(save.storyIndex<CAMPAIGN.length-1){save.storyIndex++;notify('📖 Hoàn thành chương! Mở: '+currentStory().title+' — nhấn J rồi phím 0 để nhận tiếp.');}
else{save.storyIndex=CAMPAIGN.length;notify('🏆 HOÀN THÀNH HÀNH TRÌNH NARUTO SHIPPUDEN!');}}
safeSave();}
function acceptStory(){
if(save.storyIndex>=CAMPAIGN.length){notify('Bạn đã hoàn thành toàn bộ cốt truyện!');return;}
if(save.storyAccepted){notify('Bạn đang thực hiện nhiệm vụ cốt truyện.');return;}
save.storyAccepted=true;save.storyProgress=0;
const targetZone=currentStory().zone;
if(targetZone!==save.zone){save.zone=targetZone;if(!save.unlocked.includes(targetZone))save.unlocked.push(targetZone);resetZone();}
notify('📜 Đã nhận nhiệm vụ: '+currentStory().title);safeSave();}
function updateQuest(kind,amount=1){
if(save.quest===null||save.quest===undefined)return;
const q=QUESTS[save.quest];if(!q||q.kind!==kind)return;
save.questProgress+=amount;
if(save.questProgress>=q.target){save.questDone.push(save.quest);gainXp(q.rewardXP);addRyo(q.rewardRyo);notify('Hoàn thành nhiệm vụ: '+q.title+'!');save.quest=null;save.questProgress=0;}
safeSave();}
function acceptQuest(index){
if(save.quest!==null&&save.quest!==undefined){notify('Bạn đang có nhiệm vụ. Hoàn thành trước nhé!');return;}
if(save.questDone.includes(index)){notify('Nhiệm vụ này đã hoàn thành.');return;}
save.quest=index;save.questProgress=0;notify('Đã nhận: '+QUESTS[index].title);safeSave();}
function randomRarity(){let r=Math.random()*100;for(const [k,v] of Object.entries(RARITY)){r-=v.weight;if(r<=0)return k;}return 'common';}
function rollLoot(){
const r=randomRarity();const pool=Object.keys(SWORDS).filter(k=>SWORDS[k].rarity===r);
if(pool.length){const item=choose(pool);save.inventory.push({type:'sword',id:item});notify('Nhận được '+SWORDS[item].name+' ['+RARITY[r].name+']');updateQuest('collect');return;}
if(Math.random()<.5)save.potions++;else addRyo(100);}
function dropLoot(x,y){
if(Math.random()<.24)drops.push({x,y,type:'loot',t:15});
if(Math.random()<.1)drops.push({x:x+rand(-12,12),y:y+rand(-12,12),type:'potion',t:15});}
function killEnemy(e){
if(e.dead)return;e.dead=true;save.kills++;gainXp(e.xp);addRyo(e.ryo);dropLoot(e.x,e.y);
updateQuest('kill');progressStory('kill');
if(Math.random()<.035)rollLoot();save.stats.damage+=1;safeSave();}
function killBoss(){
if(!boss)return;const reward=BOSSES[zoneById(save.zone).boss].reward;
save.bosses++;addRyo(reward);gainXp(500+save.zone*450);updateQuest('boss');progressStory('boss');
notify('🏆 ĐÃ HẠ BOSS! +'+fmt(reward)+' Ryo');rollLoot();
if(save.zone<5&&!save.unlocked.includes(save.zone+1)){save.unlocked.push(save.zone+1);notify('Mở khóa khu vực mới: '+ZONES[save.zone+1].name);}
boss=null;safeSave();}

// ========================= HIỆU ỨNG VÀ SÁT THƯƠNG =========================
function particle(x,y,color,count=8){for(let i=0;i<count;i++){const a=rand(0,TAU),s=rand(35,180);particles.push({x,y,vx:Math.cos(a)*s,vy:Math.sin(a)*s,t:rand(.2,.55),life:.55,color,r:rand(2,5)});}}
function floatText(x,y,text,color='#fff'){floating.push({x,y,text,color,t:.85});}
function ring(x,y,r,color){effects.push({x,y,r,t:.32,life:.32,color,kind:'ring'});}
function damageEnemy(e,damage,options={}){
if(!e||e.dead)return;let final=damage;
if(Math.random()<.06){final*=1.7;save.stats.crit++;floatText(e.x,e.y-28,'CRIT!','#ffe36a');}
e.hp-=final;e.flash=.13;
if(options.burn)e.burn=3;if(options.slow)e.slow=2;if(options.stun)e.stun=.7;
save.stats.damage+=Math.floor(final);floatText(e.x,e.y-18,'-'+fmt(final),options.color||'#fff');particle(e.x,e.y,options.color||'#fff',5);
if(e.hp<=0)killEnemy(e);}
function damagePlayer(amount){
if(player.inv>0||gameOver)return;let d=amount;
if(player.shield>0){const block=Math.min(player.shield,d*.55);player.shield-=block;d-=block;}
player.hp-=d;player.inv=.55;shake=8;floatText(player.x,player.y-32,'-'+fmt(d),'#ff7777');
if(player.hp<=0){player.hp=0;gameOver=true;save.stats.deaths++;safeSave();notify('Bạn đã bị đánh bại! Nhấn R để hồi sinh.');}}
function nearestEnemy(x=player.x,y=player.y,max=500){
let best=null,bd=max;
for(const e of enemies.concat(boss?[boss]:[])){if(e.dead)continue;const d=Math.hypot(e.x-x,e.y-y);if(d<bd){bd=d;best=e;}}
return best;}
function hitTargets(x,y,r,dmg,opts={}){for(const e of enemies.concat(boss?[boss]:[])){if(!e.dead&&Math.hypot(e.x-x,e.y-y)<r+e.r)damageEnemy(e,dmg,opts);}}
function angleDiff(a,b){return Math.atan2(Math.sin(a-b),Math.cos(a-b));}
function attack(){
if(player.attackCd>0||gameOver||paused||screen!=='game'||episodeMode)return;
const a=Math.atan2(input.mouse.y-player.y,input.mouse.x-player.x),s=swordData(),dmg=playerDamage();
player.face=a;player.combo=(player.combo%4)+1;player.comboTimer=.8;player.attackCd=.34/s.speed;
ring(player.x+Math.cos(a)*42,player.y+Math.sin(a)*42,s.range,s.color);
for(const e of enemies.concat(boss?[boss]:[])){
if(e.dead)continue;
const d=Math.hypot(e.x-player.x,e.y-player.y),da=Math.atan2(e.y-player.y,e.x-player.x);
if(d<s.range+e.r&&Math.abs(angleDiff(da,a))<.95){
damageEnemy(e,dmg*(player.combo===4?1.8:1),{color:s.color,burn:s.effect==='burn',slow:s.effect==='slow'||s.effect==='freeze',stun:s.effect==='stun'});
updateQuest('sword');}}}

// ========================= KỸ NĂNG NHẪN THUẬT =========================
function castSkill(key){
if(gameOver||paused||screen!=='game')return;
const base=SKILL_DATA[key],j=jutsuData(),cd=player.cooldowns[key]||0;
if(cd>0)return;
if(player.ch<base.cost){notify('Không đủ Chakra!');return;}
player.ch-=base.cost;player.cooldowns[key]=base.cd;save.stats.skillUses++;
const a=Math.atan2(input.mouse.y-player.y,input.mouse.x-player.x),dmg=playerDamage()*base.damage,col=j.color;
if(key==='z')projectiles.push({x:player.x,y:player.y-10,vx:Math.cos(a)*470,vy:Math.sin(a)*470,r:15,damage:dmg*1.6,t:1.5,color:col,aoe:0,kind:'orb'});
if(key==='x'){const tx=player.x+Math.cos(a)*155,ty=player.y+Math.sin(a)*155;ring(tx,ty,145,col);hitTargets(tx,ty,145,dmg*1.25,{color:col,burn:save.jutsu==='fire'});}
if(key==='c'){player.cloneTimer=9;player.clones=[{x:player.x-25,y:player.y+18,cd:.2},{x:player.x+25,y:player.y+18,cd:.5}];notify('Ảnh phân thân hỗ trợ chiến đấu!');}
if(key==='v'){player.buff=12;player.shield+=maxHp()*.18;player.hp=Math.min(maxHp(),player.hp+maxHp()*.18);player.ch=Math.min(maxChakra(),player.ch+20);ring(player.x,player.y,170,col);notify('Giải phóng sức mạnh '+j.name+'!');}
ring(player.x,player.y,55,col);safeSave();}
function usePotion(){
if(save.potions<=0){notify('Bạn đã hết thuốc hồi máu.');return;}
if(player.hp>=maxHp()){notify('HP đang đầy.');return;}
save.potions--;const heal=maxHp()*.42;player.hp=Math.min(maxHp(),player.hp+heal);
floatText(player.x,player.y-38,'+'+fmt(heal),'#7ff0a2');particle(player.x,player.y,'#7ff0a2',15);safeSave();}
function dodge(){
if(player.dashCd>0||player.dash)return;
let dx=(input.keys.d||input.keys.arrowright?1:0)-(input.keys.a||input.keys.arrowleft?1:0),dy=(input.keys.s||input.keys.arrowdown?1:0)-(input.keys.w||input.keys.arrowup?1:0);
if(!dx&&!dy){dx=Math.cos(player.face);dy=Math.sin(player.face);}
const l=Math.hypot(dx,dy)||1;player.dash={vx:dx/l*850,vy:dy/l*850,t:.18};player.dashCd=1.2;player.inv=.35;particle(player.x,player.y,'#cdeaff',10);}

// ========================= AI QUÁI THƯỜNG =========================
function shootEnemy(e,a){projectiles.push({x:e.x,y:e.y,vx:Math.cos(a)*250,vy:Math.sin(a)*250,r:9,damage:e.atk*.8,t:2,color:'#ff7979',owner:'enemy'});}
function updateEnemies(dt){
for(const e of enemies){
if(e.dead)continue;
e.flash=Math.max(0,e.flash-dt);e.stun=Math.max(0,e.stun-dt);e.slow=Math.max(0,e.slow-dt);e.burn=Math.max(0,e.burn-dt);
if(e.burn>0&&Math.random()<dt*3)damageEnemy(e,4,{color:'#ff8645'});
if(e.dead)continue;
if(e.stun>0)continue;
const d=Math.hypot(player.x-e.x,player.y-e.y),a=Math.atan2(player.y-e.y,player.x-e.x),speed=e.speed*(e.slow>0?.55:1);
e.aggro=d<420;
if(!e.aggro){
const homeD=Math.hypot(e.homeX-e.x,e.homeY-e.y);
if(homeD>8){const ha=Math.atan2(e.homeY-e.y,e.homeX-e.x);e.x+=Math.cos(ha)*speed*.35*dt;e.y+=Math.sin(ha)*speed*.35*dt;}
continue;}
e.cd-=dt;
if(e.kind==='ranged'){
if(d>e.range*.8){e.x+=Math.cos(a)*speed*dt;e.y+=Math.sin(a)*speed*dt;}
if(e.cd<=0&&d<e.range){shootEnemy(e,a);e.cd=1.8;}}
else if(e.kind==='charger'){
if(d>55){e.x+=Math.cos(a)*speed*dt;e.y+=Math.sin(a)*speed*dt;}
if(e.cd<=0&&d<230){e.x+=Math.cos(a)*240*dt;e.y+=Math.sin(a)*240*dt;if(d<60)damagePlayer(e.atk);e.cd=1.6;}}
else if(d>e.range){e.x+=Math.cos(a)*speed*dt;e.y+=Math.sin(a)*speed*dt;}
else if(e.cd<=0){damagePlayer(e.atk);e.cd=1.15;}}
enemies=enemies.filter(e=>!e.dead);}

// ========================= AI BOSS =========================
function bossAttack(dt){
if(!boss)return;
boss.cd-=dt;boss.windup=Math.max(0,boss.windup-dt);
const d=Math.hypot(player.x-boss.x,player.y-boss.y),a=Math.atan2(player.y-boss.y,player.x-boss.x);
if(boss.hp<boss.maxHp*.5&&boss.phase===0){boss.phase=1;boss.speed*=1.3;boss.atk*=1.25;notify(boss.name+' bước vào trạng thái cuồng nộ!');ring(boss.x,boss.y,180,'#ff4242');}
if(d>boss.r+50){boss.x+=Math.cos(a)*boss.speed*dt;boss.y+=Math.sin(a)*boss.speed*dt;}
if(boss.cd<=0){boss.move=choose(boss.moves);boss.windup=.7;boss.cd=boss.phase?2.2:3;ring(boss.x,boss.y,boss.r+30,'#ffdc68');}
if(boss.move&&boss.windup<=0){
const move=boss.move;boss.move=null;
if(move==='slam'){if(Math.hypot(player.x-boss.x,player.y-boss.y)<160+12)damagePlayer(boss.atk*1.5);ring(boss.x,boss.y,160,'#ff6a6a');}
else if(move==='nova'){if(Math.hypot(player.x-boss.x,player.y-boss.y)<245+12)damagePlayer(boss.atk*1.25);ring(boss.x,boss.y,245,'#ff5c8a');}
else if(move==='fan'){for(let i=-3;i<=3;i++)shootEnemy(boss,a+i*.19);}
else if(move==='rain'){for(let i=0;i<6;i++){const x=clamp(player.x+rand(-140,140),20,W-20),y=clamp(player.y+rand(-120,120),20,H-20);effects.push({x,y,r:52,t:.6,life:.6,color:'#ff6a6a',kind:'warning',damage:boss.atk});}}
else if(move==='beam'){effects.push({x:boss.x,y:boss.y,x2:boss.x+Math.cos(a)*500,y2:boss.y+Math.sin(a)*500,t:.5,life:.5,color:'#ff4b4b',kind:'beam',damage:boss.atk*1.8});}
else if(move==='charge'){boss.x=clamp(boss.x+Math.cos(a)*260,30,W-30);boss.y=clamp(boss.y+Math.sin(a)*260,30,H-30);if(Math.hypot(player.x-boss.x,player.y-boss.y)<90)damagePlayer(boss.atk*1.4);}
else if(move==='summon'){for(let i=0;i<3;i++)enemies.push(spawnMob(choose(zoneById(save.zone).mobs),clamp(boss.x+rand(-100,100),30,W-30),clamp(boss.y+rand(-100,100),30,H-30),{minion:true}));}}
if(boss&&boss.hp<=0)killBoss();}

// ========================= ĐẠN, VÙNG SÁT THƯƠNG =========================
function updateProjectiles(dt){
for(let i=projectiles.length-1;i>=0;i--){
const p=projectiles[i];p.x+=p.vx*dt;p.y+=p.vy*dt;p.t-=dt;
if(p.owner==='enemy'){
if(Math.hypot(p.x-player.x,p.y-player.y)<p.r+12){damagePlayer(p.damage);projectiles.splice(i,1);continue;}}
else{
let hit=false;
for(const e of enemies.concat(boss?[boss]:[])){
if(!e.dead&&Math.hypot(p.x-e.x,p.y-e.y)<p.r+e.r){
damageEnemy(e,p.damage,{color:p.color,burn:save.jutsu==='fire'});
if(p.aoe)hitTargets(p.x,p.y,p.aoe,p.damage*.55,{color:p.color});
hit=true;break;}}
if(hit){projectiles.splice(i,1);continue;}}
if(p.t<=0||p.x<-20||p.x>W+20||p.y<-20||p.y>H+20)projectiles.splice(i,1);}}
function segmentDistance(px,py,x1,y1,x2,y2){const dx=x2-x1,dy=y2-y1,l=dx*dx+dy*dy||1,t=clamp(((px-x1)*dx+(py-y1)*dy)/l,0,1);return Math.hypot(px-(x1+dx*t),py-(y1+dy*t));}
function updateEffects(dt){
for(let i=effects.length-1;i>=0;i--){
const f=effects[i];f.t-=dt;
if(f.kind==='warning'&&f.t<=0&&Math.hypot(player.x-f.x,player.y-f.y)<f.r+12)damagePlayer(f.damage);
if(f.kind==='beam'&&f.t<=0){const d=segmentDistance(player.x,player.y,f.x,f.y,f.x2,f.y2);if(d<22)damagePlayer(f.damage);}
if(f.t<=0)effects.splice(i,1);}
for(let i=particles.length-1;i>=0;i--){const p=particles[i];p.x+=p.vx*dt;p.y+=p.vy*dt;p.vx*=.94;p.vy*=.94;p.t-=dt;if(p.t<=0)particles.splice(i,1);}
for(let i=floating.length-1;i>=0;i--){floating[i].y-=30*dt;floating[i].t-=dt;if(floating[i].t<=0)floating.splice(i,1);}
for(const d of drops)d.t-=dt;
drops=drops.filter(d=>d.t>0);}
function updateDrops(){
for(let i=drops.length-1;i>=0;i--){
const d=drops[i];
if(Math.hypot(player.x-d.x,player.y-d.y)<28){
if(d.type==='potion'){save.potions++;notify('Nhặt được thuốc hồi máu!');}
else{save.inventory.push({type:'material',id:'chakra_shard'});addRyo(20);updateQuest('collect');notify('Nhặt được mảnh Chakra và 20 Ryo!');}
drops.splice(i,1);safeSave();}}}
function updateClones(dt){
if(player.cloneTimer>0){
player.cloneTimer-=dt;
for(const c of player.clones){
c.cd-=dt;const e=nearestEnemy(c.x,c.y,380);
if(e){
const a=Math.atan2(e.y-c.y,e.x-c.x),d=Math.hypot(e.x-c.x,e.y-c.y);
if(d>35){c.x+=Math.cos(a)*190*dt;c.y+=Math.sin(a)*190*dt;}
if(c.cd<=0&&d<55){damageEnemy(e,playerDamage()*.45,{color:'#cbdcff'});c.cd=.8;}}}
if(player.cloneTimer<=0)player.clones=[];}}

// ========================= NPC, TƯƠNG TÁC, DỊCH CHUYỂN =========================
function findNpc(){nearNpc=null;let best=60;for(const n of npcs){const d=Math.hypot(player.x-n.x,player.y-n.y);if(d<best){best=d;nearNpc=n;}}}
function interactNpc(){
if(!nearNpc){notify('Không có NPC ở gần.');return;}
if(nearNpc.type==='quest')questMenu=true;
if(nearNpc.type==='shop')shopMenu=true;
if(nearNpc.type==='gacha')gachaMenu=true;
if(nearNpc.type==='teleport')teleMenu=true;}
function teleportZone(id){
if(!save.unlocked.includes(id)){notify('Khu vực này chưa mở khóa.');return;}
save.zone=id;resetZone();teleMenu=false;mapMenu=false;notify('Đã dịch chuyển đến '+ZONES[id].name);safeSave();}
function nextZone(){
const id=save.zone+1;
if(id>=ZONES.length){notify('Bạn đã đến khu vực cuối cùng!');return;}
if(!save.unlocked.includes(id)){notify('Hãy đánh bại Boss khu vực hiện tại trước.');return;}
teleportZone(id);}

// ========================= CỬA HÀNG VÀ GACHA =========================
function buySword(id){
const s=SWORDS[id];if(!s)return;
if(save.ownedSwords.includes(id)){save.sword=id;notify('Đã trang bị '+s.name);safeSave();return;}
if(save.ryo<s.price){notify('Không đủ Ryo!');return;}
save.ryo-=s.price;save.ownedSwords.push(id);save.sword=id;notify('Mua thành công '+s.name);safeSave();}
function buyPotion(){if(save.ryo<80){notify('Cần 80 Ryo để mua thuốc.');return;}save.ryo-=80;save.potions++;notify('Đã mua 1 thuốc hồi máu.');safeSave();}
function buyJutsu(id){
const j=JUTSUS[id];if(!j)return;
if(save.ownedJutsu.includes(id)){save.jutsu=id;notify('Đã trang bị '+j.name);safeSave();return;}
const cost=({lightning:650,wood:700,ice:1100,clone:1300,rasengan:2200,sage:2600,sharingan:5000,nine:6500})[id]||400;
if(save.ryo<cost){notify('Không đủ Ryo ('+cost+').');return;}
save.ryo-=cost;save.ownedJutsu.push(id);save.jutsu=id;notify('Đã học '+j.name);safeSave();}
function gacha(){
const cost=350;
if(save.ryo<cost){notify('Gacha cần 350 Ryo.');return;}
save.ryo-=cost;save.gachaCount++;
const rarity=randomRarity(),options=Object.keys(SWORDS).filter(k=>SWORDS[k].rarity===rarity);
if(options.length){const id=choose(options);save.inventory.push({type:'sword',id});notify('🎁 Gacha: '+SWORDS[id].name+' — '+RARITY[rarity].name);}
else{const id=choose(Object.keys(JUTSUS));save.inventory.push({type:'jutsu',id});notify('🎁 Gacha: '+JUTSUS[id].name);}
safeSave();}
function equipOwnedSword(id){if(!save.ownedSwords.includes(id))return;save.sword=id;notify('Đã trang bị '+SWORDS[id].name);safeSave();}
function equipOwnedJutsu(id){if(!save.ownedJutsu.includes(id))return;save.jutsu=id;notify('Đã trang bị '+JUTSUS[id].name);safeSave();}

// ========================= CẬP NHẬT GAME (CHIẾN ĐẤU) =========================
function update(dt){
if(paused||gameOver||screen!=='game')return;
clock+=dt;save.playTime+=dt;
player.attackCd=Math.max(0,player.attackCd-dt);player.dashCd=Math.max(0,player.dashCd-dt);player.inv=Math.max(0,player.inv-dt);
player.comboTimer-=dt;if(player.comboTimer<=0)player.combo=0;
player.buff=Math.max(0,player.buff-dt);player.shield=Math.max(0,player.shield-dt*3);
player.ch=Math.min(maxChakra(),player.ch+dt*(4+(player.buff>0?4:0)));
player.hp=Math.min(maxHp(),player.hp+dt*.4);
for(const k of Object.keys(player.cooldowns))player.cooldowns[k]=Math.max(0,player.cooldowns[k]-dt);
let dx=(input.keys.d||input.keys.arrowright?1:0)-(input.keys.a||input.keys.arrowleft?1:0),dy=(input.keys.s||input.keys.arrowdown?1:0)-(input.keys.w||input.keys.arrowup?1:0),len=Math.hypot(dx,dy)||1;
const speed=player.baseSpeed*(player.buff>0?1.28:1);
player.x=clamp(player.x+dx/len*speed*dt,20,W-20);player.y=clamp(player.y+dy/len*speed*dt,45,H-20);
if(player.dash){player.x=clamp(player.x+player.dash.vx*dt,20,W-20);player.y=clamp(player.y+player.dash.vy*dt,20,H-20);player.dash.t-=dt;if(player.dash.t<=0)player.dash=null;}
if(input.mouse.down&&!questMenu&&!inventoryMenu&&!shopMenu&&!gachaMenu&&!teleMenu&&!mapMenu&&!settingsMenu)attack();
spawnTimer-=dt;
if(save.storyAccepted&&currentStory().kind==='kill'&&spawnTimer<=0&&enemies.length<10){for(let i=0;i<2;i++)enemies.push(randomSpawn());spawnTimer=2.2;}
if(save.storyAccepted&&currentStory().kind==='boss'&&!boss&&bossSpawnedForZone!==save.storyIndex){spawnBoss();bossSpawnedForZone=save.storyIndex;}
updateEnemies(dt);bossAttack(dt);updateProjectiles(dt);updateEffects(dt);updateClones(dt);updateDrops();findNpc();
if(toastTime>0)toastTime-=dt;
shake=Math.max(0,shake-dt*22);}

// ========================= VẼ CƠ BẢN =========================
function rect(x,y,w,h,color){ctx.fillStyle=color;ctx.fillRect(x,y,w,h);}
function text(str,x,y,size=14,color='#fff',align='left'){ctx.fillStyle=color;ctx.font='bold '+size+'px Arial';ctx.textAlign=align;ctx.fillText(str,x,y);}
function wrapText(str,x,y,maxW,lh,size,color){
ctx.font='bold '+size+'px Arial';ctx.fillStyle=color;ctx.textAlign='left';
const words=String(str).split(' ');let line='';
for(const w of words){const t=line?line+' '+w:w;if(ctx.measureText(t).width>maxW&&line){ctx.fillText(line,x,y);y+=lh;line=w;}else line=t;}
if(line)ctx.fillText(line,x,y);}
function bar(x,y,w,h,value,max,color){rect(x,y,w,h,'#101722');rect(x,y,w*clamp(value/(max||1),0,1),h,color);ctx.strokeStyle='#ffffff88';ctx.strokeRect(x,y,w,h);}
function drawNinja(x,y,color='#f39b48',scale=1,face=1){
ctx.save();ctx.translate(x,y);ctx.scale(scale,scale);
const bob=Math.sin(clock*9+x*.03)*1.8;
ctx.fillStyle='#07110db0';ctx.beginPath();ctx.ellipse(0,13,23,9,0,0,TAU);ctx.fill();
ctx.translate(0,bob);
ctx.lineCap='round';ctx.strokeStyle='#202638';ctx.lineWidth=8;ctx.beginPath();ctx.moveTo(-6,5);ctx.lineTo(-9,20);ctx.moveTo(6,5);ctx.lineTo(10,20);ctx.stroke();
ctx.strokeStyle='#d7b18d';ctx.lineWidth=5;ctx.beginPath();ctx.moveTo(-10,20);ctx.lineTo(-16,22);ctx.moveTo(10,20);ctx.lineTo(16,22);ctx.stroke();
ctx.fillStyle='#b83d35';ctx.beginPath();ctx.moveTo(-8,-8);ctx.quadraticCurveTo(-27,-5,-29,7);ctx.quadraticCurveTo(-15,5,-7,1);ctx.fill();
ctx.fillStyle='#172236';ctx.beginPath();ctx.roundRect(-13,-13,26,25,7);ctx.fill();
ctx.fillStyle=color;ctx.beginPath();ctx.roundRect(-11,-14,22,23,6);ctx.fill();
ctx.fillStyle='#f4d5a1';ctx.fillRect(-2,-12,4,18);
ctx.strokeStyle='#20283a';ctx.lineWidth=7;ctx.beginPath();ctx.moveTo(-10,-8);ctx.lineTo(-19,3);ctx.moveTo(10,-8);ctx.lineTo(19,1);ctx.stroke();
ctx.fillStyle='#e9bd9c';ctx.beginPath();ctx.arc(-19,4,4,0,TAU);ctx.arc(19,2,4,0,TAU);ctx.fill();
ctx.fillStyle='#d99e79';ctx.fillRect(-5,-20,10,9);
ctx.fillStyle='#e9bd9c';ctx.beginPath();ctx.ellipse(0,-27,11,12,0,0,TAU);ctx.fill();
ctx.fillStyle='#202433';ctx.beginPath();ctx.moveTo(-11,-29);ctx.lineTo(-13,-39);ctx.lineTo(-5,-34);ctx.lineTo(0,-43);ctx.lineTo(4,-34);ctx.lineTo(12,-38);ctx.lineTo(10,-25);ctx.closePath();ctx.fill();
ctx.fillStyle='#27364c';ctx.beginPath();ctx.roundRect(-13,-33,26,7,3);ctx.fill();
ctx.fillStyle='#c9d4df';ctx.beginPath();ctx.roundRect(-7,-33,14,6,2);ctx.fill();
ctx.strokeStyle='#687b91';ctx.lineWidth=1;ctx.beginPath();ctx.moveTo(-3,-30);ctx.lineTo(3,-30);ctx.stroke();
ctx.fillStyle='#27212a';ctx.fillRect(-6,-26,3,2);ctx.fillRect(3,-26,3,2);
ctx.fillStyle='#b83d35';ctx.beginPath();ctx.moveTo(12,-31);ctx.lineTo(19,-28);ctx.lineTo(17,-24);ctx.fill();
ctx.restore();}
function drawMob(e){
ctx.save();ctx.translate(e.x,e.y);
ctx.fillStyle='#07110d99';ctx.beginPath();ctx.ellipse(0,e.r*.78,e.r*1.15,e.r*.38,0,0,TAU);ctx.fill();
ctx.globalAlpha=.22;ctx.strokeStyle=e.color;ctx.lineWidth=5;ctx.beginPath();ctx.arc(0,0,e.r+5+Math.sin(clock*5+e.x)*2,0,TAU);ctx.stroke();ctx.globalAlpha=1;
ctx.fillStyle=e.flash>0?'#fff':e.color;ctx.beginPath();ctx.arc(0,0,e.r,0,TAU);ctx.fill();
ctx.fillStyle='#ffffff30';ctx.beginPath();ctx.ellipse(-e.r*.3,-e.r*.35,e.r*.42,e.r*.25,-.5,0,TAU);ctx.fill();
ctx.fillStyle='#17131a';ctx.beginPath();ctx.ellipse(0,-e.r*.08,e.r*.68,e.r*.48,0,Math.PI,TAU);ctx.fill();
ctx.fillStyle='#fff1a5';ctx.shadowBlur=8;ctx.shadowColor='#ffcf62';ctx.fillRect(-7,-4,4,3);ctx.fillRect(4,-4,4,3);ctx.shadowBlur=0;
ctx.strokeStyle='#1d1820';ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(-e.r*.45,e.r*.5);ctx.lineTo(0,e.r*.72);ctx.lineTo(e.r*.45,e.r*.5);ctx.stroke();
ctx.restore();bar(e.x-e.r,e.y-e.r-13,e.r*2,5,e.hp,e.maxHp,'#ef5264');}
function drawBoss(){
if(!boss)return;ctx.save();ctx.translate(boss.x,boss.y);
const pulse=1+Math.sin(clock*4)*.035;
ctx.globalAlpha=.24;ctx.fillStyle=boss.color;ctx.beginPath();ctx.arc(0,0,boss.r*1.55*pulse,0,TAU);ctx.fill();ctx.globalAlpha=1;
ctx.strokeStyle='#ffe08a';ctx.lineWidth=4;ctx.setLineDash([10,7]);ctx.beginPath();ctx.arc(0,0,boss.r+9,clock*-.5,TAU+clock*-.5);ctx.stroke();ctx.setLineDash([]);
ctx.fillStyle=boss.color;ctx.shadowBlur=22;ctx.shadowColor=boss.color;ctx.beginPath();ctx.arc(0,0,boss.r*pulse,0,TAU);ctx.fill();ctx.shadowBlur=0;
ctx.fillStyle='#211b29';ctx.beginPath();ctx.ellipse(-boss.r*.25,-boss.r*.12,boss.r*.18,boss.r*.28,-.2,0,TAU);ctx.ellipse(boss.r*.25,-boss.r*.12,boss.r*.18,boss.r*.28,.2,0,TAU);ctx.fill();
ctx.fillStyle='#fff0a6';ctx.beginPath();ctx.arc(-boss.r*.25,-boss.r*.12,4,0,TAU);ctx.arc(boss.r*.25,-boss.r*.12,4,0,TAU);ctx.fill();ctx.restore();
text(boss.name,boss.x,boss.y-boss.r-25,16,'#fff','center');bar(250,18,500,14,boss.hp,boss.maxHp,'#e83d53');text('BOSS',500,14,12,'#ffd5d5','center');
if(boss.move)text('⚠ '+boss.move.toUpperCase(),boss.x,boss.y-boss.r-42,12,'#ffe06b','center');}
function drawBackground(){
const z=zoneById(save.zone),id=save.zone;
const grad=ctx.createLinearGradient(0,0,0,H);grad.addColorStop(0,z.bg);grad.addColorStop(1,z.ground);rect(0,0,W,H,grad);
ctx.globalAlpha=.18;for(let i=0;i<7;i++){ctx.fillStyle=id===2?'#f6d79a':id===3?'#fff':'#071b19';ctx.beginPath();ctx.ellipse(i*190-40,90+(i%3)*25,150,50,0,0,TAU);ctx.fill();}ctx.globalAlpha=1;
for(let i=0;i<115;i++){const x=(i*137+31)%W,y=(i*83+19)%H;ctx.globalAlpha=.12+(i%4)*.035;ctx.fillStyle=i%2?'#fff':'#15251c';ctx.beginPath();ctx.ellipse(x,y,2+(i%4),1+(i%3),i*.7,0,TAU);ctx.fill();}ctx.globalAlpha=1;
ctx.save();ctx.lineCap='round';ctx.strokeStyle=id===2?'#e4bd7c':id===3?'#eaf4fa':id===4?'#38201d':'#9a9368';ctx.globalAlpha=.5;ctx.lineWidth=118;ctx.beginPath();ctx.moveTo(-40,470);ctx.bezierCurveTo(210,390,360,540,570,430);ctx.bezierCurveTo(760,330,850,460,1050,360);ctx.stroke();ctx.globalAlpha=.22;ctx.strokeStyle='#fff';ctx.lineWidth=3;ctx.setLineDash([16,18]);ctx.beginPath();ctx.moveTo(-40,470);ctx.bezierCurveTo(210,390,360,540,570,430);ctx.bezierCurveTo(760,330,850,460,1050,360);ctx.stroke();ctx.restore();
for(let i=0;i<10;i++){const x=(i*127+35)%W,y=75+(i*97)%480;
if(id===0||id===1){ctx.fillStyle=id===0?'#244b32':'#102f29';ctx.beginPath();ctx.moveTo(x,y-55);ctx.lineTo(x-35,y+18);ctx.lineTo(x+35,y+18);ctx.closePath();ctx.fill();ctx.fillStyle='#6b4b32';ctx.fillRect(x-5,y+12,10,28);}
else if(id===2){ctx.fillStyle='#8e6539';ctx.beginPath();ctx.moveTo(x-40,y+20);ctx.lineTo(x-10,y-35);ctx.lineTo(x+15,y-5);ctx.lineTo(x+45,y+20);ctx.closePath();ctx.fill();}
else if(id===3){ctx.fillStyle='#e7f3fa';ctx.beginPath();ctx.moveTo(x-48,y+25);ctx.lineTo(x-12,y-48);ctx.lineTo(x+2,y-15);ctx.lineTo(x+23,y-38);ctx.lineTo(x+53,y+25);ctx.closePath();ctx.fill();}
else if(id===4){ctx.fillStyle='#2c1718';ctx.beginPath();ctx.moveTo(x-50,y+20);ctx.lineTo(x-10,y-45);ctx.lineTo(x+5,y-10);ctx.lineTo(x+35,y-30);ctx.lineTo(x+55,y+20);ctx.closePath();ctx.fill();ctx.globalAlpha=.55;ctx.fillStyle='#ff7738';ctx.fillRect(x-2,y-5,5,30);ctx.globalAlpha=1;}
else{ctx.fillStyle='#d8e6f7';ctx.globalAlpha=.55;ctx.beginPath();ctx.ellipse(x,y,55,18,0,0,TAU);ctx.fill();ctx.globalAlpha=1;}}
if(id===0){ctx.fillStyle='#60402d';ctx.fillRect(70,165,18,100);ctx.fillRect(188,165,18,100);ctx.fillStyle='#a94c36';ctx.beginPath();ctx.moveTo(48,170);ctx.lineTo(129,125);ctx.lineTo(228,170);ctx.lineTo(210,180);ctx.lineTo(65,180);ctx.fill();ctx.fillStyle='#f1d59a';ctx.fillRect(103,178,52,5);}
const v=ctx.createRadialGradient(W/2,H/2,180,W/2,H/2,650);v.addColorStop(0,'#00000000');v.addColorStop(1,'#07101b77');ctx.fillStyle=v;ctx.fillRect(0,0,W,H);
for(const n of npcs){ctx.save();ctx.translate(n.x,n.y);ctx.fillStyle='#07110d88';ctx.beginPath();ctx.ellipse(0,14,18,7,0,0,TAU);ctx.fill();ctx.fillStyle=n.color;ctx.beginPath();ctx.moveTo(-13,-12);ctx.lineTo(-10,-25);ctx.lineTo(10,-25);ctx.lineTo(14,12);ctx.lineTo(-14,12);ctx.fill();ctx.fillStyle='#eac3a2';ctx.beginPath();ctx.arc(0,-31,10,0,TAU);ctx.fill();ctx.fillStyle='#29354a';ctx.fillRect(-11,-39,22,5);ctx.fillStyle='#cdd8e5';ctx.fillRect(-4,-39,8,4);ctx.restore();text(n.name,n.x,n.y+30,11,'#fff','center');}}
function drawEffects(){
for(const f of effects){
ctx.globalAlpha=clamp(f.t/(f.life||.32),0,1);ctx.strokeStyle=f.color;ctx.lineWidth=f.kind==='warning'?3:5;ctx.beginPath();
if(f.kind==='beam'){ctx.moveTo(f.x,f.y);ctx.lineTo(f.x2,f.y2);}
else ctx.arc(f.x,f.y,f.r*(1.1-f.t/(f.life||.32)),0,TAU);
ctx.stroke();ctx.globalAlpha=1;}
for(const p of particles){ctx.globalAlpha=clamp(p.t/p.life,0,1);ctx.fillStyle=p.color;ctx.beginPath();ctx.arc(p.x,p.y,p.r,0,TAU);ctx.fill();ctx.globalAlpha=1;}
for(const f of floating)text(f.text,f.x,f.y,13,f.color,'center');
for(const p of projectiles){ctx.fillStyle=p.color;ctx.shadowBlur=14;ctx.shadowColor=p.color;ctx.beginPath();ctx.arc(p.x,p.y,p.r,0,TAU);ctx.fill();ctx.shadowBlur=0;}
for(const d of drops)text(d.type==='potion'?'🧪':'✦',d.x,d.y,17,'#fff','center');}
function drawHud(){
rect(12,12,250,116,'#101722dd');
text('🥷 Ninja cấp '+save.level,24,34,17,'#fff');
bar(24,45,220,13,player.hp,maxHp(),'#ec5b68');text('HP '+fmt(player.hp)+' / '+fmt(maxHp()),26,56,11,'#fff');
bar(24,70,220,11,player.ch,maxChakra(),'#4aa8ff');text('Chakra '+fmt(player.ch)+' / '+fmt(maxChakra()),26,81,11,'#fff');
text('Ryo: '+fmt(save.ryo)+'   🧪 '+save.potions,24,108,13,'#ffdf91');
rect(W-250,12,238,75,'#101722dd');
text(zoneById(save.zone).name,W-22,35,15,'#fff','right');
text('Hạ quái: '+save.kills+'   Boss: '+save.bosses,W-22,57,12,'#cbd8e8','right');
text('Kiếm: '+swordData().name,W-22,76,11,swordData().color,'right');
rect(12,H-45,420,31,'#101722dd');
text('Z/X kỹ năng · C phân thân · V biến thân · Space né · E thuốc · I túi · J nhiệm vụ',22,H-25,11,'#e4eaf4');
if(nearNpc){rect(W/2-115,H-80,230,27,'#101722dd');text('Nhấn F để nói chuyện: '+nearNpc.name,W/2,H-61,12,'#ffe08a','center');}
if(toastTime>0){rect(W/2-300,140,600,34,'#111827ee');text(toastText,W/2,162,14,'#ffe08a','center');}}

// ========================= BẢNG GIAO DIỆN =========================
function panel(title,subtitle){
rect(150,70,700,510,'#111a29f2');ctx.strokeStyle='#d79d4c';ctx.lineWidth=2;ctx.strokeRect(150,70,700,510);
text(title,500,108,25,'#ffcb78','center');text(subtitle,500,132,12,'#b9c7d8','center');text('ESC để đóng',820,96,11,'#b9c7d8','right');}
function drawQuestMenu(){
panel('📜 BẢNG NHIỆM VỤ','Chiến dịch Naruto → Naruto Shippuden · nhận nhiệm vụ trước khi chiến đấu');
if(save.storyIndex<CAMPAIGN.length){const ch=currentStory();
rect(170,145,660,92,save.storyAccepted?'#254b45':'#3b3448');
text('CỐT TRUYỆN '+(save.storyIndex+1)+'/'+CAMPAIGN.length+' · '+ch.arc,190,165,11,'#ffd27e');
text(ch.title,190,188,17,'#fff');text(ch.desc,190,207,11,'#c9d7e8');
text(save.storyAccepted?'ĐANG LÀM '+save.storyProgress+'/'+ch.target:'NHẤN PHÍM 0 ĐỂ NHẬN',800,185,12,save.storyAccepted?'#8ff0b2':'#ffd27e','right');}
else text('✓ ĐÃ HOÀN THÀNH TOÀN BỘ CỐT TRUYỆN',500,180,18,'#8ff0b2','center');
let y=270;
QUESTS.forEach((q,i)=>{
const done=save.questDone.includes(i),active=save.quest===i;
rect(180,y-22,640,54,active?'#32435b':'#202d40');
text((done?'✓ ':active?'▶ ':'')+q.title,195,y,15,done?'#8ee6a8':'#fff');
text(q.desc,195,y+18,11,'#bdc9d8');
text('XP '+q.rewardXP+' · '+q.rewardRyo+' Ryo',800,y,12,'#ffda87','right');
if(!done&&!active)text('Nhấn '+(i+1),770,y+18,10,'#8acbff','right');
y+=62;});
if(save.quest!==null&&save.quest!==undefined){const q=QUESTS[save.quest];text('Đang làm: '+q.title+' ('+save.questProgress+'/'+q.target+')',500,570,14,'#9ed8ff','center');}}
function drawInventory(){
panel('🎒 TÚI ĐỒ','Nhấn số để trang bị');
text('KIẾM ĐANG SỞ HỮU',190,175,14,'#ffd98c');
let y=200;
save.ownedSwords.forEach((id,i)=>{const s=SWORDS[id];rect(180,y-17,300,35,save.sword===id?'#3b4b5d':'#202d40');text((save.sword===id?'✓ ':'')+s.name,194,y+5,13,s.color);text('Nhấn '+(i+1),460,y+5,11,'#b8cce8','right');y+=42;});
text('NHẪN THUẬT',530,175,14,'#ffd98c');
y=200;
save.ownedJutsu.forEach((id,i)=>{const j=JUTSUS[id];rect(520,y-17,300,35,save.jutsu===id?'#3b4b5d':'#202d40');text((save.jutsu===id?'✓ ':'')+j.name,534,y+5,13,j.color);text('Nhấn '+(i+1+save.ownedSwords.length),800,y+5,11,'#b8cce8','right');y+=42;});
text('Vật phẩm trong túi: '+save.inventory.length,500,565,13,'#cbd8e8','center');}
function drawShop(){
panel('🛒 CỬA HÀNG','Mua kiếm (phím số), nhẫn thuật (phím chữ) và thuốc hồi máu');
let y=174;text('KIẾM',190,y,14,'#ffd98c');y+=26;
Object.entries(SWORDS).forEach(([id,s],i)=>{text((save.ownedSwords.includes(id)?'✓ ':'')+s.name,190,y,13,s.color);text(s.price+' Ryo  ·  nhấn '+((i+1)%10),480,y,12,'#fff','right');y+=30;});
text('NHẪN THUẬT (giá thay đổi)',540,174,14,'#ffd98c');
y=200;
Object.entries(JUTSUS).forEach(([id,j],i)=>{if(i>=9)return;text((save.ownedJutsu.includes(id)?'✓ ':'')+j.name,540,y,12,j.color);text('nhấn '+String.fromCharCode(65+i),815,y,11,'#fff','right');y+=25;});
text('Thuốc hồi máu: 80 Ryo · nhấn P',540,535,12,'#a8efb7');}
function drawGacha(){
panel('🎰 GACHA VẬT PHẨM','350 Ryo / lượt · vật phẩm có độ hiếm khác nhau');
text('THƯỜNG 58%   HIẾM 25%   QUÝ 11%   HUYỀN THOẠI 5%   THẦN THOẠI 1%',500,245,14,'#ffe0a1','center');
text('Đã quay: '+save.gachaCount+' lần · Ryo: '+fmt(save.ryo),500,300,17,'#fff','center');
text('Nhấn G để quay một lượt',500,370,19,'#91d8ff','center');}
function drawTeleport(){
panel('🌀 DỊCH CHUYỂN','Chỉ có thể đến khu vực đã mở khóa');
let y=190;
ZONES.forEach((z,i)=>{const ok=save.unlocked.includes(i);rect(210,y-23,580,52,ok?'#263c4a':'#1a202b');text((ok?'✓ ':'🔒 ')+z.name,230,y+5,15,ok?'#fff':'#77808d');text(ok?'Nhấn '+(i+1):'Chưa mở khóa',770,y+5,12,ok?'#a9e5b7':'#87909e','right');y+=64;});}
function drawMap(){
panel('🗺️ BẢN ĐỒ THẾ GIỚI','Các vùng được mở theo tiến trình đánh Boss');
let y=190;
ZONES.forEach((z,i)=>{const ok=save.unlocked.includes(i);rect(210,y-23,580,52,z.id===save.zone?'#40566a':'#263447');text(z.name,230,y+5,15,z.id===save.zone?'#ffe08a':'#fff');text('Cấp '+z.level[0]+'–'+z.level[1],600,y+5,12,'#b8c9dd');text(ok?'Đã mở':'Khóa',770,y+5,12,ok?'#8ee6a8':'#ff8b8b','right');y+=64;});}
function drawSettings(){
panel('⚙️ CÀI ĐẶT','Tiến trình tự động lưu trong trình duyệt');
text('Nhấn Delete để xóa dữ liệu và chơi lại từ đầu.',500,295,14,'#ff9b9b','center');
text('Thời gian chơi: '+Math.floor(save.playTime/60)+' phút',500,360,14,'#ffe08a','center');}
function drawPanels(){
if(questMenu)drawQuestMenu();if(inventoryMenu)drawInventory();if(shopMenu)drawShop();if(gachaMenu)drawGacha();if(teleMenu)drawTeleport();if(mapMenu)drawMap();if(settingsMenu)drawSettings();
if(paused||gameOver){rect(0,0,W,H,'#05080dcc');text(gameOver?'BẠN ĐÃ GỤC NGÃ':'TẠM DỪNG',W/2,H/2-18,36,'#fff','center');text(gameOver?'Nhấn R để hồi sinh · Tiến trình vẫn được lưu':'Nhấn P hoặc ESC để tiếp tục',W/2,H/2+22,16,'#ffe08a','center');}}
function render(){
ctx.save();if(shake>0)ctx.translate(rand(-shake,shake),rand(-shake,shake));
drawBackground();for(const e of enemies)drawMob(e);drawBoss();drawEffects();
for(const c of player.clones)drawNinja(c.x,c.y,'#c5d9ff',.82);
drawNinja(player.x,player.y,player.buff>0?'#ffc85a':'#f39b48',1);
drawHud();ctx.restore();drawPanels();}
function loop(t){
const dt=Math.min(.033,(t-lastTime)/1000||0);lastTime=t;
try{update(dt);render();}catch(err){console.error(err);}
requestAnimationFrame(loop);}

// ========================= PHÍM, CHUỘT (CHIẾN ĐẤU) =========================
function closePanels(){questMenu=inventoryMenu=mapMenu=shopMenu=gachaMenu=teleMenu=settingsMenu=false;}
function keyDown(e){
const k=e.key.toLowerCase();input.keys[k]=true;
if([' ','arrowup','arrowdown','arrowleft','arrowright'].includes(k))e.preventDefault();
if(k==='z'||k==='x'||k==='c'||k==='v')castSkill(k);
if(k==='e')usePotion();
if(k===' ')dodge();
if(k==='p')paused=!paused;
if(k==='escape'){if(questMenu||inventoryMenu||mapMenu||shopMenu||gachaMenu||teleMenu||settingsMenu)closePanels();else paused=!paused;}
if(k==='i'){closePanels();inventoryMenu=true;}
if(k==='j'){closePanels();questMenu=true;}
if(k==='m'){closePanels();mapMenu=true;}
if(k==='f')interactNpc();
if(k==='n')nextZone();
if(k==='r'&&gameOver)revive();
if(k==='g'&&gachaMenu)gacha();
if(k==='delete'&&settingsMenu)resetGame();
if(questMenu&&k==='0')acceptStory();
if(questMenu&&'123456'.includes(k))acceptQuest(Number(k)-1);
if(inventoryMenu&&'123456789'.includes(k)){
const i=Number(k)-1;
if(i<save.ownedSwords.length)equipOwnedSword(save.ownedSwords[i]);
else if(i-save.ownedSwords.length<save.ownedJutsu.length)equipOwnedJutsu(save.ownedJutsu[i-save.ownedSwords.length]);}
if(teleMenu&&'123456'.includes(k))teleportZone(Number(k)-1);
if(shopMenu&&'1234567890'.includes(k)){const i=(Number(k)+9)%10,id=Object.keys(SWORDS)[i];if(id)buySword(id);}
if(shopMenu&&'abcdefghi'.includes(k)){const id=Object.keys(JUTSUS)['abcdefghi'.indexOf(k)];if(id)buyJutsu(id);}
if(shopMenu&&k==='p')buyPotion();}
function keyUp(e){input.keys[e.key.toLowerCase()]=false;}
function pointer(e){const r=canvas.getBoundingClientRect();input.mouse.x=(e.clientX-r.left)*W/r.width;input.mouse.y=(e.clientY-r.top)*H/r.height;}
// dùng hàm "đến muộn" để các bản ghi đè (keyDown mới) vẫn hoạt động
window.addEventListener('keydown',e=>keyDown(e));
window.addEventListener('keyup',e=>keyUp(e));
canvas.addEventListener('pointermove',pointer);
canvas.addEventListener('pointerdown',e=>{pointer(e);input.mouse.down=true;if(!episodeMode&&!questMenu&&!inventoryMenu&&!shopMenu&&!gachaMenu&&!teleMenu&&!mapMenu&&!settingsMenu)attack();});
canvas.addEventListener('pointerup',()=>input.mouse.down=false);
window.addEventListener('blur',()=>{input.keys=Object.create(null);input.mouse.down=false;});
function revive(){gameOver=false;player.hp=maxHp()*.65;player.ch=maxChakra()*.5;player.x=500;player.y=330;player.inv=2;enemies=[];boss=null;spawnTimer=1;notify('Bạn đã hồi sinh tại điểm an toàn.');safeSave();}
function resetGame(){
if(!confirm('Xóa toàn bộ tiến trình và chơi lại?'))return;
save=JSON.parse(JSON.stringify(DEFAULT_SAVE));episodeNumber=1;player.hp=maxHp();player.ch=maxChakra();closePanels();resetZone();gameOver=false;safeSave();notify('Đã tạo hành trình mới.');}
window.addEventListener('beforeunload',safeSave);
setInterval(safeSave,5000);

// ========================= NHÂN VẬT, BIẾN THÂN, AKATSUKI =========================
const CHARACTERS={
naruto:{name:'Naruto Uzumaki',color:'#f39b32',bonus:1.12,style:'Nhẫn thuật Rasengan và chakra Cửu Vĩ'},
sasuke:{name:'Sasuke Uchiha',color:'#6d91d9',bonus:1.18,style:'Sharingan, Chidori và Susanoo'},
kakashi:{name:'Kakashi Hatake',color:'#b8c5d8',bonus:1.1,style:'Ninja sao chép, Lôi Thiết và chiến thuật'},
itachi:{name:'Itachi Uchiha',color:'#bd5360',bonus:1.2,style:'Ảo thuật, Mangekyou Sharingan và Hắc Hỏa'}};
const AKATSUKI_BOSSES=[
{name:'Pain (Thiên Đạo)',hp:14500,atk:125,color:'#b94d55',moves:['slam','nova','fan','beam'],reward:4500},
{name:'Itachi Uchiha',hp:17500,atk:145,color:'#a9324c',moves:['beam','fan','nova','rain'],reward:6000},
{name:'Kisame Hoshigaki',hp:20500,atk:165,color:'#397b9c',moves:['slam','charge','fan','rain'],reward:7200},
{name:'Obito Uchiha',hp:28000,atk:210,color:'#693c85',moves:['beam','charge','nova','summon'],reward:10000}];
const STORY=[
{title:'Chương 1 — Tốt nghiệp Học viện',desc:'Hạ 5 kẻ địch để chứng minh năng lực ninja.',kind:'kill',need:5,reward:180},
{title:'Chương 2 — Nhiệm vụ bảo vệ làng',desc:'Đánh bại 12 kẻ địch ở khu vực đầu tiên.',kind:'kill',need:12,reward:350},
{title:'Chương 3 — Kỳ thi Chunin',desc:'Đánh bại Boss đầu tiên.',kind:'boss',need:1,reward:600},
{title:'Chương 4 — Dấu vết Akatsuki',desc:'Đánh bại Pain trong trận Akatsuki Raid (phím B).',kind:'raid',need:1,reward:1200},
{title:'Chương 5 — Cuộc chiến nhẫn giả',desc:'Đánh bại Itachi, Kisame và Obito.',kind:'raid',need:3,reward:3500}];
let currentCharacter='naruto',transformation='',eyeMode='',akatsukiIndex=0,raidDefeated=0,storyIndex=0,storyProgress=0,characterMenu=false;
function characterData(){return CHARACTERS[currentCharacter]||CHARACTERS.naruto;}
const basePlayerDamage=playerDamage;
playerDamage=function(){
let mult=characterData().bonus;
if(transformation==='nine')mult*=1.8;
if(transformation==='susanoo')mult*=1.65;
if(eyeMode==='sharingan')mult*=1.18;
if(eyeMode==='mangekyo')mult*=1.38;
if(eyeMode==='rinnegan')mult*=1.55;
return basePlayerDamage()*mult;};
function chooseCharacter(id){if(!CHARACTERS[id])return;currentCharacter=id;characterMenu=false;notify('Đã chọn nhân vật: '+CHARACTERS[id].name);}
function activateTransformation(){
if(transformation){transformation='';notify('Đã tắt biến thân.');return;}
if(currentCharacter==='naruto'){transformation='nine';notify('🦊 Naruto giải phóng chakra Cửu Vĩ!');}
else if(currentCharacter==='sasuke'||currentCharacter==='itachi'){transformation='susanoo';notify('🛡️ Susanoo được kích hoạt!');}
else{transformation='sage';notify('Kích hoạt trạng thái chiến đấu đặc biệt!');}
player.buff=16;player.shield+=maxHp()*.25;ring(player.x,player.y,210,'#ff9b42');}
function cycleEye(){
const modes=['','sharingan','mangekyo','rinnegan'];
eyeMode=modes[(modes.indexOf(eyeMode)+1)%modes.length];
notify(eyeMode?'Nhãn thuật: '+eyeMode.toUpperCase():'Đã tắt nhãn thuật.');
player.ch=Math.max(0,player.ch-12);}
function spawnAkatsuki(index=akatsukiIndex){
if(boss){notify('Hãy hạ Boss hiện tại trước.');return;}
if(index>=AKATSUKI_BOSSES.length){notify('Bạn đã hoàn thành toàn bộ Akatsuki Raid!');return;}
const d=AKATSUKI_BOSSES[index];
boss={id:'akatsuki_'+index,name:d.name,x:500,y:165,hp:d.hp,maxHp:d.hp,atk:d.atk,speed:95,r:46,color:d.color,cd:1.8,moves:d.moves,phase:0,windup:0,move:null,dead:false,raid:true,raidIndex:index,reward:d.reward};
notify('☁ AKATSUKI RAID: '+d.name+' xuất hiện!');}
const oldKillBoss=killBoss;
killBoss=function(){
if(boss&&boss.raid){
const defeated=boss;raidDefeated++;akatsukiIndex=Math.max(akatsukiIndex,defeated.raidIndex+1);
addRyo(defeated.reward);gainXp(1800+defeated.raidIndex*900);updateQuest('boss');progressStory('boss');
notify('Đã đánh bại '+defeated.name+'! +'+fmt(defeated.reward)+' Ryo');
boss=null;storyEvent('raid');rollLoot();safeSave();return;}
oldKillBoss();storyEvent('boss');};
function storyEvent(kind){
if(storyIndex>=STORY.length)return;
const q=STORY[storyIndex];if(q.kind!==kind)return;
storyProgress++;
if(storyProgress>=q.need){addRyo(q.reward);gainXp(q.reward);notify('📖 Hoàn thành '+q.title+'!');storyIndex++;storyProgress=0;safeSave();}}
const oldKillEnemy=killEnemy;
killEnemy=function(e){oldKillEnemy(e);storyEvent('kill');};
function drawCharacterMenu(){
panel('🧑‍🎤 CHỌN NHÂN VẬT','F1 Naruto · F2 Sasuke · F3 Kakashi · F4 Itachi');
let y=210;
Object.entries(CHARACTERS).forEach(([id,ch],i)=>{rect(220,y-30,560,65,currentCharacter===id?'#3c536b':'#202d40');text('F'+(i+1)+'  '+ch.name,245,y,18,ch.color);text(ch.style,245,y+22,12,'#cbd8e8');y+=82;});}
function drawExtraHud(){
if(save.storyIndex<CAMPAIGN.length){const ch=currentStory();rect(12,134,365,48,'#101a2bdc');text('CHƯƠNG '+(save.storyIndex+1)+' · '+ch.arc,24,152,10,'#ffd27e');text(ch.title,24,170,13,'#fff');text(save.storyAccepted?(save.storyProgress+'/'+ch.target):'NHẤN J ĐỂ NHẬN',365,170,10,'#9ed8ff','right');}
else text('🏆 CỐT TRUYỆN ĐÃ HOÀN THÀNH',24,150,13,'#ffd27e');
text('Nhân vật: '+characterData().name,24,200,12,characterData().color);
if(transformation)text('Biến thân: '+(transformation==='nine'?'CỬU VĨ':transformation==='susanoo'?'SUSANOO':'TIÊN THUẬT'),24,217,12,'#ffcf70');
if(eyeMode)text('Nhãn thuật: '+eyeMode.toUpperCase(),24,234,11,'#ff6d7a');
if(boss&&boss.raid)text('AKATSUKI RAID',500,42,12,'#f08a9b','center');
if(storyIndex<STORY.length){const q=STORY[storyIndex];rect(W-290,H-105,278,48,'#101722dd');text(q.title,W-278,H-84,11,'#ffdc8a');text(q.desc.slice(0,48),W-278,H-66,10,'#d5e1ef');}}
const oldRender=render;
render=function(){oldRender();drawExtraHud();if(characterMenu)drawCharacterMenu();};
const oldKeyDown=keyDown;
keyDown=function(e){
oldKeyDown(e);
const k=e.key.toLowerCase();
if(k==='h'){closePanels();characterMenu=!characterMenu;}
if(k==='f1'){e.preventDefault();chooseCharacter('naruto');}
if(k==='f2'){e.preventDefault();chooseCharacter('sasuke');}
if(k==='f3'){e.preventDefault();chooseCharacter('kakashi');}
if(k==='f4'){e.preventDefault();chooseCharacter('itachi');}
if(k==='t')activateTransformation();
if(k==='y')cycleEye();
if(k==='b'&&!boss)spawnAkatsuki();
if(characterMenu&&k==='escape')characterMenu=false;};
const oldClosePanels=closePanels;
closePanels=function(){oldClosePanels();characterMenu=false;};

// ========================= CHẾ ĐỘ PHIÊU LƯU TỪNG TẬP =========================
const EPISODE_ARCS=[
{start:1,end:5,name:'Khởi đầu: Naruto Uzumaki',place:'Làng Lá',summary:'Naruto tìm cách được công nhận và bắt đầu con đường ninja.'},
{start:6,end:19,name:'Đội 7 và Sóng Quốc',place:'Sóng Quốc',summary:'Đội 7 thực hiện nhiệm vụ hộ tống, đối mặt những ninja nguy hiểm và học ý nghĩa đồng đội.'},
{start:20,end:67,name:'Kỳ thi Chuunin',place:'Làng Lá và Rừng Tử Thần',summary:'Các ninja trẻ vượt qua thử thách về kỹ năng, lòng can đảm và tinh thần đồng đội.'},
{start:68,end:80,name:'Cuộc xâm lăng Làng Lá',place:'Làng Lá',summary:'Các ninja bảo vệ quê hương trước cuộc tấn công bất ngờ.'},
{start:81,end:100,name:'Tìm kiếm Tsunade',place:'Hành trình ngoài làng',summary:'Naruto rèn luyện nhẫn thuật và tham gia hành trình tìm Hokage Đệ Ngũ.'},
{start:101,end:135,name:'Nhiệm vụ giải cứu Sasuke',place:'Thung lũng Tận Cùng',summary:'Naruto và đồng đội cố gắng đưa Sasuke trở về.'},
{start:136,end:220,name:'Những chuyến hành trình cuối Naruto',place:'Nhiều địa điểm',summary:'Các nhiệm vụ anime mở rộng thế giới ninja trước thời kỳ Shippuden.'},
{start:221,end:252,name:'Giải cứu Kazekage',place:'Làng Cát',summary:'Naruto trở về sau thời gian huấn luyện và cùng đồng đội giải cứu Kazekage.'},
{start:253,end:289,name:'Cầu Tenchi và cuộc truy đuổi',place:'Hỏa Quốc',summary:'Đội Kakashi điều tra dấu vết Orochimaru và tìm kiếm Sasuke.'},
{start:290,end:310,name:'Những sự kiện xen kẽ',place:'Rừng và hồ',summary:'Các nhiệm vụ phụ và biến cố đan xen trong hành trình.'},
{start:311,end:342,name:'Hidan, Kakuzu và Itachi',place:'Nhiều địa điểm',summary:'Akatsuki trở thành mối đe dọa lớn; Sasuke tiến gần sự thật về Itachi.'},
{start:343,end:375,name:'Trận chiến anh em Uchiha',place:'Nơi ẩn náu Uchiha',summary:'Sasuke đối diện quá khứ và những bí mật của gia tộc.'},
{start:376,end:395,name:'Pain tấn công Làng Lá',place:'Làng Lá',summary:'Làng Lá đối mặt cuộc tấn công của Pain và câu hỏi về thù hận.'},
{start:396,end:450,name:'Hội nghị Ngũ Kage',place:'Thiết Quốc',summary:'Các làng ninja bước vào thời kỳ căng thẳng và chuẩn bị cho chiến tranh.'},
{start:451,end:479,name:'Đại chiến Ninja lần thứ tư',place:'Chiến trường liên minh',summary:'Liên minh Shinobi chiến đấu trong cuộc đại chiến.'},
{start:480,end:720,name:'Kết thúc Shippuden và những ngày sau',place:'Thung lũng Tận Cùng',summary:'Những trận chiến cuối cùng khép lại hành trình chính của Naruto Shippuden.'}];
function episodeArc(n){return EPISODE_ARCS.find(a=>n>=a.start&&n<=a.end)||EPISODE_ARCS[EPISODE_ARCS.length-1];}
function episodeLabel(n){return n<=220?'NARUTO':'NARUTO SHIPPUDEN';}
function episodeSummary(n){const a=episodeArc(n);return {arc:a,title:'Tập '+n+' · '+a.name,desc:a.summary,place:a.place};}
function saveEpisode(){save.episodeNumber=episodeNumber;safeSave();}
function nextEpisode(delta){episodeNumber=clamp(episodeNumber+delta,1,720);saveEpisode();playSfx('page');}
function playSfx(kind){if(!sfxOn)return;try{audioCtx=audioCtx||new(window.AudioContext||window.webkitAudioContext)();const o=audioCtx.createOscillator(),g=audioCtx.createGain();o.type='triangle';o.frequency.value=kind==='page'?520:kind==='select'?740:kind==='success'?880:260;g.gain.setValueAtTime(.045,audioCtx.currentTime);g.gain.exponentialRampToValueAtTime(.001,audioCtx.currentTime+.16);o.connect(g);g.connect(audioCtx.destination);o.start();o.stop(audioCtx.currentTime+.17);}catch(e){}}
function toggleMusic(){musicOn=!musicOn;if(musicOn){try{audioCtx=audioCtx||new(window.AudioContext||window.webkitAudioContext)();audioCtx.resume();startOriginalMusic();notify('Nhạc nền: BẬT');}catch(e){musicOn=false;}}else{if(musicTimer)clearInterval(musicTimer);musicTimer=null;notify('Nhạc nền: TẮT');}}
function startOriginalMusic(){if(musicTimer)clearInterval(musicTimer);let step=0;const notes=[196,220,261.63,293.66,261.63,220,174.61,196];musicTimer=setInterval(()=>{if(!musicOn||!audioCtx)return;try{const o=audioCtx.createOscillator(),g=audioCtx.createGain();o.type='sine';o.frequency.value=notes[step++%notes.length];g.gain.setValueAtTime(.0001,audioCtx.currentTime);g.gain.linearRampToValueAtTime(.025,audioCtx.currentTime+.08);g.gain.exponentialRampToValueAtTime(.0001,audioCtx.currentTime+1.05);o.connect(g);g.connect(audioCtx.destination);o.start();o.stop(audioCtx.currentTime+1.1);}catch(e){}},650);}

let episodePlaying=false,episodeDone=false,episodeStep=0,episodeDialog=false,episodeDialogText='',episodeActionLock=0;
let episodeItems=[],episodePatrol=[],episodeNpc={x:760,y:350,name:'Kakashi'},episodePortal={x:880,y:520},episodeTarget=null;
let episodePlayer={x:150,y:440};
const EP_TASK_TEMPLATES=[
{name:'Gặp người giao nhiệm vụ',hint:'Đến gần nhân vật có vòng sáng rồi nhấn E hoặc SPACE.',kind:'talk',count:1},
{name:'Điều tra dấu vết',hint:'Đi qua các dấu vết phát sáng để thu thập manh mối.',kind:'clue',count:3},
{name:'Thu thập cuộn thư',hint:'Di chuyển đến các cuộn thư phát sáng để nhặt.',kind:'scroll',count:3},
{name:'Luyện tập điều khiển chakra',hint:'Đứng gần vòng sáng và nhấn E / SPACE đủ số lần.',kind:'train',count:3},
{name:'Đến điểm hẹn',hint:'Đi đến cổng nhiệm vụ phát sáng ở phía bên phải bản đồ.',kind:'reach',count:1},
{name:'Tuần tra khu vực',hint:'Đi qua lần lượt các cột mốc đánh số theo thứ tự.',kind:'patrol',count:3},
{name:'Báo cáo kết quả',hint:'Thu thập các tài liệu, sau đó quay lại gặp đồng đội và nhấn E.',kind:'deliver',count:3},
{name:'Kiểm tra kỹ năng',hint:'Đứng gần bãi tập và nhấn E / SPACE đủ số lần.',kind:'practice',count:4},
{name:'Tìm vật chứng',hint:'Tìm những vật chứng rải rác trên bản đồ.',kind:'clue',count:4},
{name:'Hỗ trợ đồng đội',hint:'Tìm đồng đội được đánh dấu rồi nhấn E để hỗ trợ.',kind:'talk',count:1},
{name:'Thu hồi hồ sơ mật',hint:'Thu hồi các hồ sơ phát sáng trong khu vực.',kind:'scroll',count:4},
{name:'Vượt qua đường tuần tra',hint:'Đi đến các cột mốc theo thứ tự để mở đường.',kind:'patrol',count:4}];
function episodeTaskFor(n){
const idx=(n*7+Math.floor(n/11)*3+Math.floor(n/37))%EP_TASK_TEMPLATES.length;
const base=EP_TASK_TEMPLATES[idx];
return Object.assign({},base,{episode:n,count:base.count+(n%4===0?1:0),variant:Math.floor((n-1)/EP_TASK_TEMPLATES.length)+1});}
let episodeTask=episodeTaskFor(1);
function beginEpisode(){
episodePlaying=true;episodeDone=false;episodeStep=0;episodeTarget=null;
episodePlayer={x:130,y:450};player.x=130;player.y=450;
const ep=episodeSummary(episodeNumber);episodeTask=episodeTaskFor(episodeNumber);
const k=episodeTask.kind;
episodeNpc={x:k==='talk'?760:k==='deliver'?850:500,y:350,name:episodeNumber<=220?'Đồng đội':'Đồng minh'};
episodePortal={x:900,y:510};episodeItems=[];episodePatrol=[];
if(['clue','scroll','deliver'].includes(k)){for(let i=0;i<episodeTask.count;i++)episodeItems.push({x:230+(i%4)*210,y:245+Math.floor(i/4)*170+(i%2)*35,got:false,type:k});}
if(k==='patrol'){for(let i=0;i<episodeTask.count;i++)episodePatrol.push({x:220+i*(650/Math.max(1,episodeTask.count-1)),y:i%2?260:475,got:false});}
episodeActionLock=0;saveEpisode();playSfx('select');
episodeDialogText='TẬP '+episodeNumber+': '+ep.arc.name+'. '+ep.desc+' Mục tiêu của màn này: '+episodeTask.name+'. '+episodeTask.hint;
episodeDialog=true;}
function episodeComplete(){
if(episodeDone)return;
episodeDone=true;episodeDialog=false;
save.completedEpisodes=Array.isArray(save.completedEpisodes)?save.completedEpisodes:[];
if(!save.completedEpisodes.includes(episodeNumber))save.completedEpisodes.push(episodeNumber);
episodeDialogText='Hoàn thành nhiệm vụ của tập '+episodeNumber+'! Tiến trình đã được lưu. Nhấn SPACE để sang tập tiếp theo hoặc ESC để chọn tập khác.';
playSfx('success');saveEpisode();}
function episodeInteract(){
if(!episodePlaying)return;
if(episodeDone){nextEpisode(1);beginEpisode();return;}
if(episodeDialog){episodeDialog=false;return;}
if(episodeActionLock>0)return;
const t=episodeTask.kind,nearNpcEp=Math.hypot(episodePlayer.x-episodeNpc.x,episodePlayer.y-episodeNpc.y)<95;
if(t==='talk'||t==='deliver'){
if(!nearNpcEp){notify('Hãy đến gần '+episodeNpc.name+' (vòng sáng) rồi nhấn E.');return;}
if(t==='deliver'&&episodeStep<episodeTask.count){notify('Bạn chưa thu thập đủ tài liệu! ('+episodeStep+'/'+episodeTask.count+')');return;}
episodeStep=episodeTask.count;playSfx('select');episodeComplete();}
else if(t==='train'||t==='practice'){
if(Math.hypot(episodePlayer.x-episodeNpc.x,episodePlayer.y-episodeNpc.y)<135){episodeStep++;episodeActionLock=.25;playSfx('select');if(episodeStep>=episodeTask.count)episodeComplete();}
else notify('Hãy đứng gần vòng sáng ở giữa bãi tập rồi nhấn E / SPACE.');}
else if(t==='reach'){if(Math.hypot(episodePlayer.x-episodePortal.x,episodePlayer.y-episodePortal.y)<100)episodeComplete();else notify('Đi đến cổng phát sáng ở bên phải.');}
else if(t==='clue'||t==='scroll'){
const item=episodeItems.find(o=>!o.got&&Math.hypot(episodePlayer.x-o.x,episodePlayer.y-o.y)<58);
if(item){item.got=true;episodeStep++;playSfx('page');if(episodeStep>=episodeTask.count)episodeComplete();}}
else if(t==='patrol'){
const point=episodePatrol[episodeStep];
if(point&&Math.hypot(episodePlayer.x-point.x,episodePlayer.y-point.y)<65){point.got=true;episodeStep++;playSfx('page');if(episodeStep>=episodeTask.count)episodeComplete();}}}
function updateEpisode(dt){
if(toastTime>0)toastTime-=dt;
if(!episodePlaying||episodeDialog||episodeDone)return;
const k=input.keys;
let dx=(k.d||k.arrowright?1:0)-(k.a||k.arrowleft?1:0),dy=(k.s||k.arrowdown?1:0)-(k.w||k.arrowup?1:0);
if(dx||dy)episodeTarget=null;
else if(episodeTarget){
const tx=episodeTarget.x-episodePlayer.x,ty=episodeTarget.y-episodePlayer.y,td=Math.hypot(tx,ty);
if(td<8)episodeTarget=null;else{dx=tx/td;dy=ty/td;}}
const len=Math.hypot(dx,dy)||1;
episodePlayer.x=clamp(episodePlayer.x+dx/len*245*dt,45,W-45);
episodePlayer.y=clamp(episodePlayer.y+dy/len*245*dt,160,H-55);
player.x=episodePlayer.x;player.y=episodePlayer.y;
episodeActionLock=Math.max(0,episodeActionLock-dt);
if(episodeTask.kind==='reach'&&Math.hypot(episodePlayer.x-episodePortal.x,episodePlayer.y-episodePortal.y)<58)episodeComplete();
if(['clue','scroll','deliver'].includes(episodeTask.kind)){
for(const item of episodeItems){
if(!item.got&&Math.hypot(episodePlayer.x-item.x,episodePlayer.y-item.y)<34){item.got=true;episodeStep++;playSfx('page');
if(episodeStep>=episodeTask.count&&episodeTask.kind!=='deliver'){episodeComplete();break;}}}}
if(episodeTask.kind==='patrol'){
const point=episodePatrol[episodeStep];
if(point&&Math.hypot(episodePlayer.x-point.x,episodePlayer.y-point.y)<42){point.got=true;episodeStep++;playSfx('page');if(episodeStep>=episodeTask.count)episodeComplete();}}}
function drawEpisodeScene(){
const ep=episodeSummary(episodeNumber),t=episodeTask;
const palettes=[['#213e55','#3b604d','#172c2a','#55764b','#294d3e','#345a45'],['#284b69','#46718a','#1d3448','#6b8790','#31576d','#3c6b7c'],['#6c5137','#b18a54','#3c3025','#b99a68','#765737','#96734b'],['#263b59','#536b83','#17283c','#879bb0','#344d68','#45617c'],['#392b42','#71506a','#241b31','#684b56','#49344d','#61445d'],['#182c45','#435c76','#111d30','#52677b','#263c55','#354f6a']];
const pal=palettes[Math.min(5,Math.floor((episodeNumber-1)/120))];
const g=ctx.createLinearGradient(0,0,0,H);g.addColorStop(0,pal[0]);g.addColorStop(.55,pal[1]);g.addColorStop(1,pal[2]);rect(0,0,W,H,g);
for(let i=0;i<9;i++){const x=i*135-25;ctx.fillStyle=i%2?pal[4]:pal[5];ctx.beginPath();ctx.moveTo(x,300);ctx.lineTo(x+65,120+(i%3)*35);ctx.lineTo(x+130,300);ctx.fill();}
rect(0,300,W,350,pal[3]);
for(let i=0;i<34;i++){ctx.fillStyle='#e8f2ff18';ctx.fillRect((i*83)%W,320+(i%5)*61,2,18);}
ctx.strokeStyle='#b39a6b';ctx.lineWidth=95;ctx.beginPath();ctx.moveTo(0,500);ctx.bezierCurveTo(280,420,620,590,1000,470);ctx.stroke();
const glowX=t.kind==='reach'?episodePortal.x:episodeNpc.x,glowY=t.kind==='reach'?episodePortal.y:episodeNpc.y-28;
if(['reach','talk','deliver','train','practice'].includes(t.kind)){ctx.fillStyle='#e6b65b';ctx.shadowColor='#ffd56a';ctx.shadowBlur=22;ctx.beginPath();ctx.arc(glowX,glowY,24+Math.sin(clock*4)*4,0,TAU);ctx.fill();ctx.shadowBlur=0;}
if(t.kind!=='reach'){drawNinja(episodeNpc.x,episodeNpc.y,'#8fc8ef',1,1);text(episodeNpc.name,episodeNpc.x,episodeNpc.y-52,13,'#fff','center');}
else text('CỔNG',episodePortal.x,episodePortal.y-48,13,'#fff','center');
for(const it of episodeItems){if(it.got)continue;ctx.save();ctx.translate(it.x,it.y);ctx.rotate(clock*1.2);ctx.fillStyle=it.type==='clue'?'#7df4ff':'#f2d27a';ctx.shadowColor=ctx.fillStyle;ctx.shadowBlur=18;ctx.fillRect(-12,-12,24,24);ctx.restore();}
for(let i=0;i<episodePatrol.length;i++){const pt=episodePatrol[i];if(pt.got)continue;ctx.beginPath();ctx.arc(pt.x,pt.y,18+Math.sin(clock*4)*3,0,TAU);ctx.strokeStyle=i===episodeStep?'#8cecff':'#ffffff55';ctx.lineWidth=4;ctx.stroke();text(String(i+1),pt.x,pt.y+5,14,'#fff','center');}
if(episodeTarget){ctx.strokeStyle='#ffffff77';ctx.lineWidth=2;ctx.beginPath();ctx.arc(episodeTarget.x,episodeTarget.y,10+Math.sin(clock*8)*2,0,TAU);ctx.stroke();}
drawNinja(episodePlayer.x,episodePlayer.y,'#f39b48',1,1);
rect(18,16,964,104,'#071321d9');text(episodeLabel(episodeNumber)+'  ·  TẬP '+episodeNumber+'/720',38,45,17,'#ffd58b');text(ep.arc.name,38,72,16,'#fff');text('Địa điểm: '+ep.place,38,96,13,'#9fd6ff');
rect(18,565,964,68,'#071321e8');text('NHIỆM VỤ: '+t.name,38,592,17,'#ffe1a0');text(t.hint,38,616,13,'#dce8f2');
rect(835,25,128,36,'#263d51');text('TIẾN ĐỘ '+episodeStep+'/'+t.count,899,48,12,'#fff','center');
const nearTalk=['talk','deliver','train','practice'].includes(t.kind)&&Math.hypot(episodePlayer.x-episodeNpc.x,episodePlayer.y-episodeNpc.y)<(t.kind==='train'||t.kind==='practice'?135:95);
if(nearTalk&&!episodeDialog&&!episodeDone){rect(W/2-140,520,280,30,'#071321ee');text('Nhấn E hoặc SPACE để tương tác',W/2,541,13,'#ffe08a','center');}
if(toastTime>0&&!episodeDialog){rect(W/2-300,130,600,32,'#111827ee');text(toastText,W/2,152,14,'#ffe08a','center');}
if(episodeDialog||episodeDone){
rect(115,185,770,260,'#071321f2');ctx.strokeStyle='#e9c17c';ctx.lineWidth=2;ctx.strokeRect(115,185,770,260);
text(episodeDone?'HOÀN THÀNH TẬP CHƠI':'ĐỐI THOẠI / NHIỆM VỤ',W/2,225,20,'#ffd58b','center');
wrapText(episodeDialogText,160,275,680,27,17,'#fff');
rect(340,375,320,48,'#a65d2b');text(episodeDone?'SPACE — TẬP KẾ TIẾP':'SPACE / E — TIẾP TỤC',W/2,405,16,'#fff','center');}
text('BẤM chuột để di chuyển · WASD / ←↑↓→ di chuyển · E hoặc SPACE tương tác · ESC chọn tập · M nhạc',W/2,640,12,'#dbe6ee','center');}
function sharinganIcon(cx,cy,r,rot){
ctx.save();ctx.translate(cx,cy);ctx.rotate(rot);ctx.shadowColor='#ff263b';ctx.shadowBlur=24;ctx.fillStyle='#b90f27';ctx.beginPath();ctx.arc(0,0,r,0,TAU);ctx.fill();ctx.shadowBlur=0;ctx.strokeStyle='#170b18';ctx.lineWidth=5;ctx.stroke();
ctx.fillStyle='#f3c6ad';ctx.beginPath();ctx.arc(0,0,r*.72,0,TAU);ctx.fill();ctx.fillStyle='#bd102b';ctx.beginPath();ctx.arc(0,0,r*.62,0,TAU);ctx.fill();
ctx.fillStyle='#130d18';ctx.beginPath();ctx.arc(0,0,r*.2,0,TAU);ctx.fill();
for(let i=0;i<3;i++){const a=i*TAU/3;ctx.fillStyle='#170d18';ctx.beginPath();ctx.arc(Math.cos(a)*r*.43,Math.sin(a)*r*.43,r*.11,0,TAU);ctx.fill();}
ctx.restore();}
function drawEpisodeScreen(){
if(startScreen){
const g=ctx.createLinearGradient(0,0,W,H);g.addColorStop(0,'#101b35');g.addColorStop(.48,'#38202d');g.addColorStop(1,'#090f1d');rect(0,0,W,H,g);
for(let i=0;i<55;i++){const x=(i*113+clock*13)%W,y=(i*67)%H;ctx.fillStyle='#ffffff20';ctx.beginPath();ctx.arc(x,y,1+i%3,0,TAU);ctx.fill();}
sharinganIcon(155,260,94,clock*.15);sharinganIcon(845,260,94,-clock*.15);
for(let i=0;i<9;i++){const x=95+i*102,y=475+Math.sin(clock*1.8+i)*8;ctx.fillStyle=i%2?'#e87935':'#d94b32';ctx.globalAlpha=.16;ctx.beginPath();ctx.arc(x,y,25+i%3*4,0,TAU);ctx.fill();for(let tt=0;tt<2+i%3;tt++){ctx.strokeStyle='#ff9b4b';ctx.globalAlpha=.22;ctx.lineWidth=7;ctx.beginPath();ctx.moveTo(x,y+10);ctx.quadraticCurveTo(x+(tt-1)*30,y-40,x+(tt-1)*43,y-82);ctx.stroke();}}ctx.globalAlpha=1;
text('忍 NARUTO',W/2,135,28,'#f3bd71','center');text('THE NINJA CHRONICLES',W/2,205,43,'#fff','center');text('HÀNH TRÌNH NHẪN GIẢ · SHARINGAN · VĨ THÚ',W/2,250,17,'#ffd18b','center');
rect(280,310,440,92,'#080f1de8');ctx.strokeStyle='#e6b15f';ctx.lineWidth=2;ctx.strokeRect(280,310,440,92);
text('BẤM NÚT “BẮT ĐẦU CHƠI” BÊN DƯỚI',W/2,348,19,'#fff','center');text('Hoặc nhấn SPACE / ENTER',W/2,380,15,'#9edcff','center');
text('720 màn lựa chọn · Làng Lá · Akatsuki · Đại chiến Ninja',W/2,535,15,'#f3bd71','center');text('Hoặc bấm “CHIẾN ĐẤU TỰ DO” để đánh quái, đánh boss, nhận nhẫn thuật',W/2,565,14,'#d1dfeb','center');
if(toastTime>0)text(toastText,W/2,610,13,'#ffe08a','center');
return;}
if(episodeSelect){
const g=ctx.createLinearGradient(0,0,W,H);g.addColorStop(0,'#294e65');g.addColorStop(1,'#111925');rect(0,0,W,H,g);
text('CHỌN TẬP MUỐN CHƠI',W/2,95,30,'#fff','center');
rect(190,145,620,320,'#0c1725df');ctx.strokeStyle='#d4a45e';ctx.lineWidth=2;ctx.strokeRect(190,145,620,320);
text('TẬP '+episodeNumber+' / 720',W/2,205,38,'#ffd58b','center');text(episodeLabel(episodeNumber),W/2,245,21,'#fff','center');
const ep=episodeSummary(episodeNumber);text(ep.arc.name,W/2,285,18,'#9fd6ff','center');text('Bối cảnh: '+ep.place,W/2,318,15,'#d8e4ef','center');
const task=episodeTaskFor(episodeNumber);text('Nhiệm vụ: '+task.name,W/2,348,14,'#ffe1a0','center');
text('Đã hoàn thành: '+(Array.isArray(save.completedEpisodes)?save.completedEpisodes.length:0)+'/720'+((Array.isArray(save.completedEpisodes)&&save.completedEpisodes.includes(episodeNumber))?'   ✓ tập này đã xong':''),W/2,378,13,'#9fd6ff','center');
text('← / → đổi tập  ·  ↑ / ↓ đổi 10 tập  ·  J nhập số tập',W/2,408,14,'#b8c8d9','center');
rect(330,415,340,48,'#b56b32');ctx.strokeStyle='#ffe0a3';ctx.strokeRect(330,415,340,48);text('SPACE — CHƠI TẬP NÀY',W/2,445,17,'#fff','center');
text('ESC quay lại màn hình đầu  ·  M bật/tắt nhạc',W/2,540,13,'#9db0c5','center');return;}
drawEpisodeScene();}
const episodeBaseRender=render;
render=function(){if(episodeMode){drawEpisodeScreen();return;}episodeBaseRender();};
const episodeBaseUpdate=update;
update=function(dt){if(episodeMode){clock+=dt;updateEpisode(dt);return;}episodeBaseUpdate(dt);};
function chooseEpisodePrompt(){const n=prompt('Nhập số tập muốn chơi (1–720):',String(episodeNumber));if(n!==null&&/^\d+$/.test(n)){episodeNumber=clamp(Number(n),1,720);saveEpisode();playSfx('select');}}
function episodeKeyHandler(e){
if(!episodeMode)return;
const k=e.key.toLowerCase();
if([' ','arrowup','arrowdown','arrowleft','arrowright'].includes(k))e.preventDefault();
if(startScreen){
if(k===' '||k==='enter'){startScreen=false;episodeSelect=true;playSfx('select');}
else if(k==='m')toggleMusic();
e.stopImmediatePropagation();return;}
if(episodeSelect){
if(k===' '||k==='enter'){episodeSelect=false;beginEpisode();}
else if(k==='arrowright')nextEpisode(1);
else if(k==='arrowleft')nextEpisode(-1);
else if(k==='arrowup'){episodeNumber=clamp(episodeNumber+10,1,720);saveEpisode();}
else if(k==='arrowdown'){episodeNumber=clamp(episodeNumber-10,1,720);saveEpisode();}
else if(k==='j')chooseEpisodePrompt();
else if(k==='escape'){episodeSelect=false;startScreen=true;}
else if(k==='m')toggleMusic();
e.stopImmediatePropagation();return;}
if(k==='escape'){episodePlaying=false;episodeSelect=true;episodeDialog=false;}
else if(k===' '||k==='enter'||k==='e'){episodeInteract();}
else if(k==='j'){episodePlaying=false;episodeSelect=true;}
else if(k==='m')toggleMusic();
else if(k==='g'){sfxOn=!sfxOn;notify('Hiệu ứng âm thanh: '+(sfxOn?'BẬT':'TẮT'));playSfx('select');}
else if(['arrowright','arrowleft','arrowup','arrowdown','w','a','s','d'].includes(k)){input.keys[k]=true;}
e.stopImmediatePropagation();}
document.addEventListener('keydown',episodeKeyHandler,true);
document.addEventListener('keyup',e=>{input.keys[e.key.toLowerCase()]=false;},true);

// ========================= NÚT BẤM VÀ CHUYỂN CHẾ ĐỘ =========================
function showEpisodeSelect(){episodeMode=true;startScreen=false;episodeSelect=true;episodePlaying=false;paused=false;canvas.focus();playSfx('select');}
function startBattleMode(){episodeMode=false;startScreen=false;episodeSelect=false;episodePlaying=false;paused=false;gameOver=false;closePanels();input.keys=Object.create(null);canvas.focus();notify('Chế độ chiến đấu: nhấn J rồi phím 0 để nhận nhiệm vụ cốt truyện, quái sẽ xuất hiện sau đó.');}
document.getElementById('startBtn').addEventListener('click',showEpisodeSelect);
document.getElementById('episodeBtn').addEventListener('click',showEpisodeSelect);
document.getElementById('battleBtn').addEventListener('click',startBattleMode);
document.getElementById('playEpisodeBtn').addEventListener('click',()=>{if(episodeSelect){episodeSelect=false;beginEpisode();canvas.focus();}});
function syncMenuButtons(){
const show=(id,v)=>{const el=document.getElementById(id);if(el)el.style.display=v?'inline-block':'none';};
show('startBtn',episodeMode&&startScreen);
show('episodeBtn',!(episodeMode&&episodeSelect)&&!(episodeMode&&startScreen));
show('playEpisodeBtn',episodeMode&&episodeSelect);
show('battleBtn',episodeMode);}
const oldEpisodeRender=render;
render=function(){oldEpisodeRender();syncMenuButtons();};
canvas.addEventListener('click',e=>{
canvas.focus();
if(!episodeMode)return;
const r=canvas.getBoundingClientRect(),x=(e.clientX-r.left)*W/r.width,y=(e.clientY-r.top)*H/r.height;
if(startScreen){startScreen=false;episodeSelect=true;playSfx('select');return;}
if(episodeSelect){
if(y>415&&y<463&&x>330&&x<670){episodeSelect=false;beginEpisode();}
else if(x<330)nextEpisode(-1);
else if(x>670)nextEpisode(1);
return;}
if(episodeDialog||episodeDone){episodeInteract();return;}
if(Math.hypot(x-episodeNpc.x,y-(episodeNpc.y-15))<45||Math.hypot(x-episodePortal.x,y-episodePortal.y)<45){episodeTarget={x,y};episodeInteract();return;}
episodeTarget={x:clamp(x,45,W-45),y:clamp(y,160,H-55)};});
document.addEventListener('pointerdown',()=>{try{window.focus();canvas.focus();}catch(e){}},{passive:true});


// ========================= CÁC TRẬN ĐÁNH THEO CỐT TRUYỆN =========================
// Những tập dưới đây chuyển thành màn chiến đấu có boss, HP, chakra và phần thưởng.
const STORY_BATTLES = {
  19:{name:'Zabuza Momochi',arc:'SÓNG QUỐC',hp:720,atk:13,color:'#547c91',intro:'Đội 7 đối đầu Zabuza trên cây cầu. Hãy bảo vệ Tazuna!'},
  67:{name:'Orochimaru',arc:'KỲ THI CHUUNIN',hp:850,atk:16,color:'#a8c7a0',intro:'Một kẻ địch đáng sợ xuất hiện trong Rừng Tử Thần!'},
  80:{name:'Gaara — Nhất Vĩ',arc:'XÂM LĂNG LÀNG LÁ',hp:980,atk:18,color:'#c49a65',intro:'Chặn đứng Gaara trước khi sức mạnh Shukaku mất kiểm soát!'},
  135:{name:'Sasuke Uchiha',arc:'THUNG LŨNG TẬN CÙNG',hp:1150,atk:20,color:'#6688ce',intro:'Naruto phải đối đầu người bạn thân Sasuke.'},
  252:{name:'Deidara',arc:'GIẢI CỨU KAZEKAGE',hp:1250,atk:22,color:'#b7a58c',intro:'Truy đuổi Deidara để giải cứu Kazekage Gaara!'},
  342:{name:'Itachi Uchiha',arc:'ANH EM UCHIHA',hp:1450,atk:24,color:'#a83e50',intro:'Sasuke cuối cùng cũng đối mặt với Itachi.'},
  375:{name:'Pain — Thiên Đạo',arc:'PAIN TẤN CÔNG LÀNG LÁ',hp:1750,atk:27,color:'#bd5360',intro:'Bảo vệ Làng Lá trước sức mạnh Lục Đạo Pain!'},
  479:{name:'Obito — Thập Vĩ',arc:'ĐẠI CHIẾN NINJA',hp:2100,atk:30,color:'#75518e',intro:'Liên minh Shinobi bước vào trận chiến quyết định!'},
  720:{name:'Sasuke — Trận chiến cuối',arc:'KẾT THÚC HÀNH TRÌNH',hp:2400,atk:34,color:'#5578ba',intro:'Trận chiến cuối cùng để khép lại hành trình Naruto.'}
};
let episodeBattle = null;
const originalEpisodeTaskFor = episodeTaskFor;
episodeTaskFor = function(n){
  const battle = STORY_BATTLES[n];
  if(battle) return {name:'TRẬN CHIẾN: '+battle.name,hint:'K — đánh thường · Q — Rasengan/nhẫn thuật · né đòn bằng WASD · hạ boss để hoàn thành.',kind:'battle',count:1,episode:n};
  return originalEpisodeTaskFor(n);
};
const originalBeginEpisode = beginEpisode;
beginEpisode = function(){
  originalBeginEpisode();
  const data = STORY_BATTLES[episodeNumber];
  episodeBattle = data ? {data,hp:data.hp,maxHp:data.hp,attackTimer:1.1,inv:0,chakra:100,done:false,flash:0,attackAnim:0} : null;
  if(episodeBattle){
    episodeNpc={x:760,y:350,name:'Đồng đội'};
    episodeDialogText='⚔ '+data.arc+'\\n'+data.intro+'\\n\\nK — đánh thường · Q — nhẫn thuật chakra · WASD di chuyển.';
    episodeDialog=true;
  }
};
function episodeBattleAttack(special=false){
  const b=episodeBattle;
  if(!episodeMode||!b||b.done||episodeDialog||episodeDone||paused)return;
  const px=episodePlayer.x,py=episodePlayer.y;
  const dx=760-px,dy=350-py,dist=Math.hypot(dx,dy);
  if(special){
    if(b.chakra<25){notify('Không đủ Chakra!');return;}
    b.chakra-=25;
    const damage=245+Math.floor(Math.random()*45);
    b.hp-=damage;b.flash=.22;b.attackAnim=.32;
    floatText(760,300,'RASENGAN! -'+damage,'#71c9ff');
    ring(760,350,120,'#55baff');particle(760,350,'#55baff',28);
  }else{
    if(dist>190){notify('Đến gần đối thủ hơn để đánh!');return;}
    const damage=85+Math.floor(Math.random()*35);
    b.hp-=damage;b.flash=.15;b.attackAnim=.18;
    floatText(760,300,'-'+damage,'#ffe08a');
    particle(760,350,'#ffe08a',12);ring(760,350,55,'#ffd16b');
  }
  if(b.hp<=0){
    b.hp=0;b.done=true;episodeStep=1;episodeComplete();
    save.ryo+=350;gainXp(250);safeSave();
    notify('🏆 Hạ '+b.data.name+'! Nhận 350 Ryo và 250 XP.');
  }
}
const originalUpdateEpisode = updateEpisode;
updateEpisode = function(dt){
  originalUpdateEpisode(dt);
  const b=episodeBattle;
  if(!episodeMode||!b||b.done||episodeDialog||episodeDone)return;
  b.inv=Math.max(0,b.inv-dt);b.flash=Math.max(0,b.flash-dt);b.attackAnim=Math.max(0,b.attackAnim-dt);
  b.attackTimer-=dt;b.chakra=Math.min(100,b.chakra+dt*7);
  if(b.attackTimer<=0){
    b.attackTimer=1.45;
    const d=Math.hypot(episodePlayer.x-760,episodePlayer.y-350);
    if(d<250&&b.inv<=0){
      const damage=b.data.atk;
      player.hp=Math.max(0,player.hp-damage);b.inv=.65;
      floatText(episodePlayer.x,episodePlayer.y-30,'-'+damage,'#ff7777');
      shake=5;particle(episodePlayer.x,episodePlayer.y,'#ff7777',9);
      if(player.hp<=0){
        player.hp=maxHp()*.55;episodePlayer.x=130;episodePlayer.y=450;
        notify('Bạn bị đánh bật lùi! Đã hồi lại một phần HP.');
      }
    }
  }
};
const originalDrawEpisodeScene = drawEpisodeScene;
drawEpisodeScene = function(){
  originalDrawEpisodeScene();
  const b=episodeBattle;
  if(!b)return;
  // Vẽ đối thủ riêng trên nền cảnh của tập.
  const x=760,y=350,r=42;
  ctx.save();ctx.translate(x,y);
  ctx.globalAlpha=.22;ctx.fillStyle=b.data.color;ctx.beginPath();ctx.arc(0,0,65+Math.sin(clock*5)*4,0,TAU);ctx.fill();ctx.globalAlpha=1;
  ctx.fillStyle=b.flash>0?'#fff':b.data.color;ctx.beginPath();ctx.arc(0,0,r,0,TAU);ctx.fill();
  ctx.fillStyle='#20202a';ctx.beginPath();ctx.ellipse(-13,-5,8,12,0,0,TAU);ctx.ellipse(13,-5,8,12,0,0,TAU);ctx.fill();
  ctx.fillStyle='#fff';ctx.fillRect(-16,-7,5,3);ctx.fillRect(11,-7,5,3);
  ctx.strokeStyle='#211d2a';ctx.lineWidth=5;ctx.beginPath();ctx.moveTo(-25,-30);ctx.lineTo(-45,-47);ctx.moveTo(25,-30);ctx.lineTo(45,-47);ctx.stroke();
  ctx.restore();
  rect(300,128,400,12,'#101722');bar(300,128,400,12,b.hp,b.maxHp,'#e84b5d');
  text(b.data.name,500,119,15,'#fff','center');
  rect(18,485,205,48,'#071321dd');text('HP '+Math.ceil(player.hp)+' / '+maxHp(),30,505,12,'#ff9999');
  text('CHAKRA '+Math.floor(b.chakra)+'%',30,523,12,'#83caff');
  rect(730,485,252,48,'#071321dd');text('K: ĐÁNH THƯỜNG',856,505,12,'#ffe08a','center');
  text('Q: NHẪN THUẬT CHAKRA',856,523,12,'#83caff','center');
};
const originalEpisodeKeyDown = keyDown;
keyDown = function(e){
  originalEpisodeKeyDown(e);
  if(!episodeMode)return;
  const k=e.key.toLowerCase();
  if(k==='k')episodeBattleAttack(false);
  if(k==='q')episodeBattleAttack(true);
};
canvas.addEventListener('pointerdown',e=>{
  if(episodeMode&&episodeBattle&&!episodeBattle.done&&!episodeDialog&&!episodeDone){
    const r=canvas.getBoundingClientRect();
    const x=(e.clientX-r.left)*W/r.width,y=(e.clientY-r.top)*H/r.height;
    if(x>360)episodeBattleAttack(false);
  }
});

// ========================= KHỞI ĐỘNG =========================
resetZone();
player.hp=maxHp();player.ch=maxChakra();
if(save.zone>0&&!save.unlocked.includes(save.zone))save.zone=0;
notify('Nhấn SPACE hoặc ENTER để bắt đầu; bấm vào khung game nếu bàn phím chưa nhận.');
// cho phép kiểm thử tự động (không ảnh hưởng khi chơi)
window.__ninjaTest={get ep(){return episodeNumber},set ep(v){episodeNumber=v},begin:beginEpisode,interact:episodeInteract,update:updateEpisode,render:()=>render(),get task(){return episodeTask},get done(){return episodeDone},get step(){return episodeStep},get items(){return episodeItems},get patrol(){return episodePatrol},get npc(){return episodeNpc},get portal(){return episodePortal},pl:()=>episodePlayer,tick:dt=>{update(dt);render();},startBattle:startBattleMode,keyDown:e=>keyDown(e),get enemies(){return enemies},get boss(){return boss},get save(){return save},accept:acceptStory,showSelect:showEpisodeSelect,get dialog(){return episodeDialog},nextEp:()=>{episodeInteract()}};
requestAnimationFrame(loop);
})();
</script></body></html>
"""

if hasattr(st, "iframe"):
    # Streamlit mới (>= 1.56): components.html đã bị deprecated -> dùng st.iframe
    st.iframe(html, height=860)
else:
    from streamlit.components.v1 import html as _components_html
    _components_html(html, height=860, scrolling=False)

st.markdown("### Hai chế độ chơi")
st.write("• **Phiêu lưu theo tập**: 720 số tập, mỗi tập một nhiệm vụ riêng (trò chuyện, điều tra, thu thập, luyện tập, tuần tra, đến điểm hẹn). WASD hoặc bấm chuột để di chuyển, E/SPACE tương tác. Tiến trình lưu trong trình duyệt. "
         "• **Chiến đấu tự do**: bấm nút xanh “CHIẾN ĐẤU TỰ DO”, nhấn J → phím 0 để nhận nhiệm vụ cốt truyện, quái và boss sẽ xuất hiện; có kiếm, nhẫn thuật, gacha, cửa hàng, biến thân và Akatsuki Raid (phím B).")
st.caption("Fan-made, không chính thức. Nhiệm vụ được thiết kế để chơi theo từng số tập và bối cảnh các arc; đây không phải danh mục tiêu đề/tình tiết chính thức đầy đủ của cả 720 tập anime.")
