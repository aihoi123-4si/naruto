import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Ninja Chakra Online - Expanded", page_icon="🥷", layout="wide")
st.markdown("""
<style>
.stApp{background:radial-gradient(circle at top,#26364b,#101722 65%);color:#f4f7fb}
.block-container{max-width:1250px;padding-top:1rem;padding-bottom:1rem}
h1{text-align:center;color:#ff9b42;text-shadow:0 3px 16px #d65b20}
small,.stCaption{color:#b9c7d8}
</style>
""",unsafe_allow_html=True)
st.markdown("# 🥷 NINJA CHAKRA ONLINE — EXPANDED EDITION")
st.caption("Bản mở rộng dựa trên cấu trúc code bạn gửi: bản đồ 6 khu, quái/Boss, kiếm, nhẫn thuật, nhiệm vụ, NPC, shop, gacha, túi đồ và lưu tiến trình.")
st.info("Điều khiển: WASD di chuyển · Chuột trái đánh · Z/X/C/V kỹ năng · Space né · E thuốc · F NPC · I túi đồ · J nhiệm vụ · M bản đồ · P tạm dừng · N vùng tiếp theo · H chọn nhân vật · F1–F4 đổi Naruto/Sasuke/Kakashi/Itachi · T biến thân Cửu Vĩ/Susanoo · Y đổi Sharingan/Mangekyou/Rinnegan · B gọi Boss Akatsuki.")

html = r"""
<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<style>
*{box-sizing:border-box}html,body{margin:0;background:#0b111b;color:#eef5ff;font-family:Arial,sans-serif}
#shell{max-width:1120px;margin:0 auto;padding:8px}#game{width:100%;height:auto;display:block;border:2px solid #d69b4a;border-radius:12px;background:#172b25;touch-action:none;cursor:crosshair}
#help{padding:9px;text-align:center;color:#b9c7d8;font-size:12px;line-height:1.7}
</style></head><body><div id="shell"><canvas id="game" width="1000" height="650"></canvas><div id="help">WASD di chuyển · Click đánh · Z/X/C/V kỹ năng · Space né · E thuốc · I túi đồ · J nhiệm vụ · M bản đồ · P tạm dừng · N khu tiếp theo</div></div><script>

(()=>{

'use strict';

const canvas=document.getElementById('game'),ctx=canvas.getContext('2d');

const W=canvas.width,H=canvas.height,TAU=Math.PI*2;

const STORE_KEY='ninja_chakra_expanded_v2';

const input={

keys:Object.create(null),mouse:{

x:W/2,y:H/2,down:false}

}

;

let lastTime=0,paused=false,gameOver=false,screen='game',toastText='',toastTime=0,shake=0,clock=0;

const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));

const rand=(a,b)=>a+Math.random()*(b-a);

const irand=(a,b)=>Math.floor(rand(a,b+1));

const dist=(a,b)=>Math.hypot(a.x-b.x,a.y-b.y);

const angle=(a,b)=>Math.atan2(b.y-a.y,b.x-a.x);

const angleDiff=(a,b)=>Math.atan2(Math.sin(a-b),Math.cos(a-b));

const choose=a=>a[Math.floor(Math.random()*a.length)];

const fmt=n=>Math.floor(n).toLocaleString('vi-VN');

function notify(t){

toastText=t;

toastTime=2.6;

}

function safeSave(){

try{

localStorage.setItem(STORE_KEY,JSON.stringify(save));

}

catch(e){

}

}

function loadSave(){

try{

return JSON.parse(localStorage.getItem(STORE_KEY)||'null')}

catch(e){

return null}

}

// ========================= DỮ LIỆU KHU VỰC =========================
const ZONES=[
{

id:0,name:'Làng Khởi Đầu',short:'Làng Lá',level:[1,10],bg:'#527c49',ground:'#648e55',accent:'#b8d7a0',camp:{

x:500,y:330}

,mobs:['bandit','wolf'],boss:'bandit_chief',description:'Nơi bắt đầu hành trình ninja.'}

,
{

id:1,name:'Rừng Bóng Tối',short:'Rừng Tử Thần',level:[10,30],bg:'#244c39',ground:'#315b42',accent:'#7ab879',camp:{

x:1500,y:330}

,mobs:['shadow','spider'],boss:'fox_spirit',description:'Khu rừng đầy nhện độc và ninja ẩn thân.'}

,
{

id:2,name:'Sa Mạc Cát Đỏ',short:'Làng Cát',level:[30,60],bg:'#b68b4d',ground:'#c9a568',accent:'#f0d18b',camp:{

x:2500,y:330}

,mobs:['sand_nin','scorpion'],boss:'sand_colossus',description:'Vùng cát khắc nghiệt với bọ cạp và ninja cát.'}

,
{

id:3,name:'Núi Tuyết Băng',short:'Núi Tuyết',level:[60,100],bg:'#9eb8ce',ground:'#c9d9e8',accent:'#ffffff',camp:{

x:3500,y:330}

,mobs:['ice_puppet','snow_wolf'],boss:'ice_queen',description:'Băng giá làm chậm mọi bước chân.'}

,
{

id:4,name:'Đảo Núi Lửa',short:'Núi Lửa',level:[100,150],bg:'#4a2a2a',ground:'#63352c',accent:'#ff9a45',camp:{

x:4500,y:330}

,mobs:['lava_beast','fire_nin'],boss:'lava_dragon',description:'Dung nham nóng bỏng và quái thú lửa.'}

,
{

id:5,name:'Cung Điện Mây',short:'Điện Mây',level:[150,200],bg:'#667da9',ground:'#8298c2',accent:'#e9efff',camp:{

x:5500,y:330}

,mobs:['cloud_samurai','thunder_hawk'],boss:'sky_lord',description:'Thử thách cuối cùng giữa tầng mây.'}

];

const WORLD_W=6000,WORLD_H=1200;

function zoneById(id){

return ZONES[clamp(id,0,ZONES.length-1)]}

function zoneAt(x){

return clamp(Math.floor(x/1000),0,5)}

// ========================= ĐỘ HIẾM VÀ VẬT PHẨM =========================
const RARITY={

common:{

name:'Thường',color:'#c7d0dc',weight:58,mult:1}

,
uncommon:{

name:'Hiếm',color:'#58d477',weight:25,mult:1.15}

,
rare:{

name:'Quý',color:'#4ca8ff',weight:11,mult:1.4}

,
legendary:{

name:'Huyền Thoại',color:'#ffb52e',weight:5,mult:1.8}

,
mythical:{

name:'Thần Thoại',color:'#ed55bd',weight:1,mult:2.5}

}

;

const SWORDS={

kunai:{

name:'Kunai cơ bản',rarity:'common',damage:8,speed:1.25,range:65,price:0,color:'#cbd5e1',desc:'Vũ khí khởi đầu nhanh và nhẹ.'}

,
katana:{

name:'Katana',rarity:'common',damage:15,speed:1.05,range:82,price:180,color:'#d8e5f5',desc:'Kiếm ninja cân bằng.'}

,
twin:{

name:'Song Kiếm',rarity:'uncommon',damage:22,speed:1.25,range:78,price:420,color:'#76d7c4',desc:'Hai lưỡi kiếm tấn công liên tục.'}

,
flame:{

name:'Hỏa Kiếm',rarity:'rare',damage:35,speed:1,range:92,price:900,color:'#ff783b',effect:'burn',desc:'Có cơ hội thiêu đốt mục tiêu.'}

,
chain:{

name:'Xích Kiếm',rarity:'rare',damage:31,speed:.95,range:125,price:850,color:'#bd8bff',effect:'slow',desc:'Tầm đánh xa, làm chậm đối thủ.'}

,
great:{

name:'Đại Kiếm Sa Thần',rarity:'legendary',damage:58,speed:.72,range:115,price:1800,color:'#e9bd70',effect:'stun',desc:'Sát thương lớn, tốc độ chậm.'}

,
frost:{

name:'Băng Kiếm',rarity:'legendary',damage:64,speed:1.05,range:100,price:2200,color:'#9fe8ff',effect:'freeze',desc:'Có thể đóng băng kẻ địch.'}

,
thunder:{

name:'Lôi Đao',rarity:'legendary',damage:70,speed:1.15,range:105,price:2500,color:'#ffe45e',effect:'stun',desc:'Đòn đánh mang sức mạnh sấm sét.'}

,
dark:{

name:'Hắc Kiếm',rarity:'mythical',damage:105,speed:1.12,range:120,price:5000,color:'#d35aff',effect:'burn',desc:'Thanh kiếm bí ẩn cấp Thần Thoại.'}

,
windgod:{

name:'Phong Thần Kiếm',rarity:'mythical',damage:125,speed:1.25,range:135,price:6500,color:'#a9ffe0',effect:'slow',desc:'Kiếm tối thượng của phong độn.'}

}

;

const JUTSUS={

fire:{

name:'Hỏa Độn',rarity:'common',color:'#ff7138',skills:['Fireball','Hỏa Long','Biển Lửa','Đại Hỏa Cầu'],desc:'Thiêu đốt kẻ địch bằng lửa.'}

,
water:{

name:'Thủy Độn',rarity:'common',color:'#4aa8ff',skills:['Thủy Đạn','Sóng Nước','Thủy Long','Ngục Thủy'],desc:'Làm chậm và đẩy lùi đối thủ.'}

,
earth:{

name:'Thổ Độn',rarity:'common',color:'#c59a62',skills:['Đá Ném','Gai Đất','Tường Đất','Địa Chấn'],desc:'Phòng thủ và khống chế.'}

,
wind:{

name:'Phong Độn',rarity:'common',color:'#9fffd0',skills:['Lưỡi Gió','Lốc Xoáy','Cuồng Phong','Bão Tố'],desc:'Tốc độ và sát thương diện rộng.'}

,
lightning:{

name:'Lôi Độn',rarity:'uncommon',color:'#ffe45e',skills:['Lôi Tiễn','Lôi Thiểm','Sấm Rền','Lôi Long'],desc:'Sấm sét có khả năng làm choáng.'}

,
wood:{

name:'Mộc Độn',rarity:'uncommon',color:'#67cb70',skills:['Dây Leo','Rừng Rậm','Hồi Sinh Mộc','Thần Mộc'],desc:'Trói chân và hồi phục.'}

,
ice:{

name:'Băng Độn',rarity:'rare',color:'#a9eaff',skills:['Băng Tiễn','Băng Hàn','Giáp Băng','Bão Tuyết'],desc:'Đóng băng và làm chậm.'}

,
clone:{

name:'Ảnh Phân Thân',rarity:'rare',color:'#d5ddff',skills:['Phân Thân','Phân Thân Nổ','Hoán Đổi','Đại Quân'],desc:'Triệu hồi phân thân hỗ trợ.'}

,
rasengan:{

name:'Rasengan',rarity:'legendary',color:'#54aaff',skills:['Cầu Xoáy','Đại Cầu Xoáy','Tứ Cầu Xoáy','Siêu Cầu Xoáy'],desc:'Quả cầu chakra tập trung.'}

,
sage:{

name:'Tiên Nhân Thuật',rarity:'legendary',color:'#ffd477',skills:['Cú Đấm Tiên','Bùn Lầy','Tiên Hồi','Tiên Nhân Hóa'],desc:'Tăng sức mạnh và hồi phục.'}

,
sharingan:{

name:'Sharingan',rarity:'mythical',color:'#ff5c62',skills:['Hắc Hỏa','Ảo Thuật','Giáp Hư Vô','Thiên Thạch'],desc:'Nhãn thuật mạnh mẽ.'}

,
nine:{

name:'Chakra Cửu Vĩ',rarity:'mythical',color:'#ff9b32',skills:['Vuốt Hồ Ly','Vĩ Thú Cầu','Tiếng Gầm','Hóa Thú'],desc:'Giải phóng chakra vĩ thú.'}

}

;

const SKILL_DATA={

z:{

name:'Kỹ năng 1',cost:18,cd:2.5,kind:'projectile',damage:1.5}

,
x:{

name:'Kỹ năng 2',cost:28,cd:6,kind:'burst',damage:2.4}

,
c:{

name:'Kỹ năng 3',cost:34,cd:10,kind:'clone',damage:1.1}

,
v:{

name:'Kỹ năng 4',cost:55,cd:22,kind:'transform',damage:0}

}

;

// ========================= QUÁI VÀ BOSS =========================
const MOBS={

bandit:{

name:'Sơn Tặc',hp:55,atk:7,speed:76,range:48,color:'#9c7044',xp:12,ryo:8,kind:'melee'}

,
wolf:{

name:'Sói Rừng',hp:72,atk:9,speed:112,range:45,color:'#9da5ae',xp:17,ryo:10,kind:'charger'}

,
shadow:{

name:'Ninja Bóng Đêm',hp:105,atk:13,speed:88,range:230,color:'#5e607e',xp:24,ryo:18,kind:'ranged'}

,
spider:{

name:'Nhện Độc',hp:120,atk:15,speed:96,range:52,color:'#8652a8',xp:28,ryo:20,kind:'melee'}

,
sand_nin:{

name:'Ninja Cát',hp:180,atk:22,speed:90,range:250,color:'#c5a16b',xp:42,ryo:32,kind:'ranged'}

,
scorpion:{

name:'Bọ Cạp Cát',hp:230,atk:26,speed:105,range:58,color:'#c17b36',xp:48,ryo:38,kind:'charger'}

,
ice_puppet:{

name:'Con Rối Băng',hp:360,atk:34,speed:68,range:58,color:'#b9e4f6',xp:70,ryo:55,kind:'melee'}

,
snow_wolf:{

name:'Sói Tuyết',hp:300,atk:32,speed:130,range:48,color:'#edf7ff',xp:66,ryo:50,kind:'charger'}

,
lava_beast:{

name:'Quái Dung Nham',hp:520,atk:48,speed:74,range:240,color:'#dc6139',xp:105,ryo:80,kind:'ranged'}

,
fire_nin:{

name:'Ninja Hỏa',hp:460,atk:44,speed:98,range:260,color:'#d84c36',xp:96,ryo:75,kind:'ranged'}

,
cloud_samurai:{

name:'Võ Sĩ Mây',hp:760,atk:65,speed:108,range:70,color:'#e4eaff',xp:145,ryo:110,kind:'melee'}

,
thunder_hawk:{

name:'Diều Hâu Sấm',hp:620,atk:60,speed:145,range:220,color:'#e9d34c',xp:132,ryo:100,kind:'charger'}

}

;

const BOSSES={

bandit_chief:{

name:'Thủ Lĩnh Sơn Tặc',hp:900,atk:22,speed:62,color:'#8b332e',moves:['slam','charge','fan'],reward:350}

,
fox_spirit:{

name:'Hồ Yêu Rừng Sâu',hp:2400,atk:42,speed:85,color:'#e97827',moves:['slam','nova','fan','summon'],reward:900}

,
sand_colossus:{

name:'Sa Thần Khổng Lồ',hp:5200,atk:70,speed:55,color:'#c5a15c',moves:['slam','rain','nova','summon'],reward:1800}

,
ice_queen:{

name:'Nữ Hoàng Băng Giá',hp:9800,atk:105,speed:78,color:'#9fe8ff',moves:['beam','fan','rain','nova'],reward:3200}

,
lava_dragon:{

name:'Hỏa Long Núi Lửa',hp:18000,atk:155,speed:88,color:'#e84b26',moves:['charge','fan','slam','beam'],reward:6000}

,
sky_lord:{

name:'Thiên Tôn Mây',hp:32000,atk:230,speed:102,color:'#b8c9ff',moves:['beam','rain','nova','fan','summon'],reward:12000}

}

;

// ========================= DỮ LIỆU NHIỆM VỤ =========================
const QUESTS=[
{

title:'Tập sự ninja',kind:'kill',target:8,rewardXP:90,rewardRyo:80,desc:'Đánh bại 8 Sơn Tặc hoặc Sói Rừng.'}

,
{

title:'Bảo vệ khu rừng',kind:'kill',target:12,rewardXP:180,rewardRyo:140,desc:'Đánh bại 12 kẻ địch trong Rừng Bóng Tối.'}

,
{

title:'Thử thách sa mạc',kind:'kill',target:15,rewardXP:300,rewardRyo:250,desc:'Hạ 15 kẻ địch ở Sa Mạc.'}

,
{

title:'Thợ săn Boss',kind:'boss',target:1,rewardXP:500,rewardRyo:500,desc:'Đánh bại một Boss bất kỳ.'}

,
{

title:'Thu thập chiến lợi phẩm',kind:'collect',target:5,rewardXP:220,rewardRyo:180,desc:'Nhặt 5 vật phẩm rơi ra từ quái.'}

,
{

title:'Kiếm sĩ tập sự',kind:'sword',target:10,rewardXP:260,rewardRyo:220,desc:'Đánh trúng kẻ địch bằng kiếm 10 lần.'}

];

// ========================= DỮ LIỆU LƯU =========================
const DEFAULT_SAVE={

level:1,xp:0,ryo:250,kills:0,bosses:0,zone:0,potions:5,unlocked:[0],ownedSwords:['kunai'],ownedJutsu:['fire','water','earth','wind'],sword:'kunai',jutsu:'fire',inventory:[],quest:null,questProgress:0,questDone:[],gachaCount:0,playTime:0,settings:{

music:false,sfx:true}

,stats:{

damage:0,skillUses:0,deaths:0,crit:0}

,achievements:[]}

;

let save=Object.assign({

}

,DEFAULT_SAVE,loadSave()||{

}

);

for(const k of Object.keys(DEFAULT_SAVE))if(save[k]===undefined)save[k]=DEFAULT_SAVE[k];

let player={

x:500,y:330,hp:150,maxHp:150,ch:120,maxCh:120,baseSpeed:220,inv:0,attackCd:0,dashCd:0,dash:null,combo:0,comboTimer:0,shield:0,buff:0,cloneTimer:0,clones:[],cooldowns:{

z:0,x:0,c:0,v:0}

,face:0}

;

let enemies=[],projectiles=[],effects=[],particles=[],floating=[],drops=[],npcs=[],boss=null,spawnTimer=0,bossSpawnedForZone=-1,nearNpc=null;

let questMenu=false,inventoryMenu=false,mapMenu=false,shopMenu=false,gachaMenu=false,teleMenu=false,settingsMenu=false;

// ========================= KHỞI TẠO THẾ GIỚI =========================
function setupNpcs(){

npcs=[];

const base=zoneById(save.zone);

npcs.push({

x:base.camp.x-120,y:base.camp.y,type:'quest',name:'Trưởng Làng',color:'#e8c27a'}

);

npcs.push({

x:base.camp.x+100,y:base.camp.y,type:'shop',name:'Thương Nhân',color:'#8ed3a8'}

);

npcs.push({

x:base.camp.x,y:base.camp.y+100,type:'gacha',name:'Nhà Sưu Tầm',color:'#c8a5ff'}

);

npcs.push({

x:base.camp.x+180,y:base.camp.y+80,type:'teleport',name:'Trụ Dịch Chuyển',color:'#77cfff'}

);

}

function worldPlayerX(){

return player.x+save.zone*1000}

function localX(worldX){

return worldX-save.zone*1000}

function spawnMob(type,x,y,options={

}

){

const d=MOBS[type],scale=1+save.zone*.48+(save.level*.025);

return {

id:Math.random().toString(36).slice(2),type,name:d.name,x,y,hp:d.hp*scale,maxHp:d.hp*scale,atk:d.atk*scale,speed:d.speed,range:d.range,r:options.minion?12:17,color:d.color,xp:d.xp,ryo:d.ryo,kind:d.kind,cd:rand(.4,1.4),flash:0,aggro:false,dead:false,stun:0,slow:0,burn:0,minion:!!options.minion,homeX:x,homeY:y}

;

}

function spawnBoss(){

if(boss||save.bosses<=save.zone-1)return;

const d=BOSSES[zoneById(save.zone).boss];

const scale=1+save.zone*.2+Math.max(0,save.level-zoneById(save.zone).level[0])*.012;

boss={

id:'boss_'+save.zone,name:d.name,x:save.zone*1000+500,y:180,hp:d.hp*scale,maxHp:d.hp*scale,atk:d.atk*scale,speed:d.speed,r:42,color:d.color,cd:2,moves:d.moves,phase:0,windup:0,move:null,dead:false}

;

notify('⚠ BOSS XUẤT HIỆN: '+boss.name);

}

function randomSpawn(){

const z=zoneById(save.zone),type=choose(z.mobs);

return spawnMob(type,rand(80,920),rand(60,570));

}

function resetZone(){

enemies=[];

projectiles=[];

effects=[];

drops=[];

boss=null;

bossSpawnedForZone=-1;

player.x=500;

player.y=330;

setupNpcs();

spawnTimer=.4;

}

setupNpcs();

// ========================= CHỈ SỐ VÀ TIẾN TRÌNH =========================
function swordData(){

return SWORDS[save.sword]||SWORDS.kunai}

function jutsuData(){

return JUTSUS[save.jutsu]||JUTSUS.fire}

function maxHp(){

return 150+(save.level-1)*18}

function maxChakra(){

return 120+(save.level-1)*12}

function playerDamage(){

return (10+save.level*3+swordData().damage)*RARITY[swordData().rarity].mult}

function gainXp(amount){

save.xp+=Math.floor(amount);

while(save.xp>=save.level*100){

save.xp-=save.level*100;

save.level++;

player.maxHp=maxHp();

player.maxChakra=maxChakra();

player.hp=player.maxHp;

player.ch=player.maxChakra;

notify('🎉 LÊN CẤP '+save.level+'! Chỉ số đã tăng.');

}

safeSave();

}

function addRyo(n){

save.ryo+=Math.floor(n);

safeSave()}

function updateQuest(kind,amount=1){

if(!save.quest)return;

const q=QUESTS[save.quest];

if(!q||q.kind!==kind)return;

save.questProgress+=amount;

if(save.questProgress>=q.target){

save.questDone.push(save.quest);

gainXp(q.rewardXP);

addRyo(q.rewardRyo);

notify('Hoàn thành nhiệm vụ: '+q.title+'!');

save.quest=null;

save.questProgress=0;

}

safeSave();

}

function acceptQuest(index){

if(save.quest!==null){

notify('Bạn đang có nhiệm vụ. Hoàn thành trước nhé!');

return;

}

if(save.questDone.includes(index)){

notify('Nhiệm vụ này đã hoàn thành.');

return;

}

save.quest=index;

save.questProgress=0;

notify('Đã nhận: '+QUESTS[index].title);

safeSave();

}

function randomRarity(){

let r=Math.random()*100;

for(const [k,v] of Object.entries(RARITY)){

r-=v.weight;

if(r<=0)return k;

}

return 'common';

}

function rollLoot(){

const r=randomRarity();

const pool=Object.keys(SWORDS).filter(k=>SWORDS[k].rarity===r);

if(pool.length){

const item=choose(pool);

save.inventory.push({

type:'sword',id:item}

);

notify('Nhận được '+SWORDS[item].name+' ['+RARITY[r].name+']');

updateQuest('collect');

return;

}

const med=Math.random()<.5;

 if(med)save.potions++;

else addRyo(100);

}

function dropLoot(x,y){

if(Math.random()<.24)drops.push({

x,y,type:'loot',t:15}

);

if(Math.random()<.1)drops.push({

x:x+rand(-12,12),y:y+rand(-12,12),type:'potion',t:15}

);

}

function killEnemy(e){

if(e.dead)return;

e.dead=true;

save.kills++;

gainXp(e.xp);

addRyo(e.ryo);

dropLoot(e.x,e.y);

updateQuest('kill');

if(Math.random()<.035)rollLoot();

save.stats.damage+=1;

safeSave();

}

function killBoss(){

if(!boss)return;

const reward=BOSSES[zoneById(save.zone).boss].reward;

save.bosses++;

addRyo(reward);

gainXp(500+save.zone*450);

updateQuest('boss');

notify('🏆 ĐÃ HẠ BOSS! +'+fmt(reward)+' Ryo');

rollLoot();

if(save.zone<5&&!save.unlocked.includes(save.zone+1)){

save.unlocked.push(save.zone+1);

notify('Mở khóa khu vực mới: '+ZONES[save.zone+1].name);

}

boss=null;

safeSave();

}

// ========================= HIỆU ỨNG VÀ SÁT THƯƠNG =========================
function particle(x,y,color,count=8){

for(let i=0;

i<count;

i++){

const a=rand(0,TAU),s=rand(35,180);

particles.push({

x,y,vx:Math.cos(a)*s,vy:Math.sin(a)*s,t:rand(.2,.55),life:.55,color,r:rand(2,5)}

);

}

}

function floatText(x,y,text,color='#fff'){

floating.push({

x,y,text,color,t:.85}

);

}

function ring(x,y,r,color){

effects.push({

x,y,r,t:.32,life:.32,color,kind:'ring'}

);

}

function damageEnemy(e,damage,options={

}

){

if(!e||e.dead)return;

let final=damage;

if(Math.random()<.06){

final*=1.7;

save.stats.crit++;

floatText(e.x,e.y-28,'CRIT!','#ffe36a');

}

e.hp-=final;

e.flash=.13;

if(options.burn)e.burn=3;

if(options.slow)e.slow=2;

if(options.stun)e.stun=.7;

save.stats.damage+=Math.floor(final);

floatText(e.x,e.y-18,'-'+fmt(final),options.color||'#fff');

particle(e.x,e.y,options.color||'#fff',5);

if(e.hp<=0)killEnemy(e);

}

function damagePlayer(amount){

if(player.inv>0||gameOver)return;

let d=amount;

if(player.shield>0){

const block=Math.min(player.shield,d*.55);

player.shield-=block;

d-=block;

}

player.hp-=d;

player.inv=.55;

shake=8;

floatText(player.x,player.y-32,'-'+fmt(d),'#ff7777');

if(player.hp<=0){

player.hp=0;

gameOver=true;

save.stats.deaths++;

safeSave();

notify('Bạn đã bị đánh bại! Nhấn R để hồi sinh.');

}

}

function nearestEnemy(x=player.x,y=player.y,max=500){

let best=null,bd=max;

for(const e of enemies.concat(boss?[boss]:[])){

if(e.dead)continue;

const d=Math.hypot(e.x-x,e.y-y);

if(d<bd){

bd=d;

best=e;

}

}

return best;

}

function hitTargets(x,y,r,dmg,opts={

}

){

for(const e of enemies.concat(boss?[boss]:[])){

if(!e.dead&&Math.hypot(e.x-x,e.y-y)<r+e.r)damageEnemy(e,dmg,opts);

}

}

function attack(){

if(player.attackCd>0||gameOver||paused||screen!=='game')return;

const a=Math.atan2(input.mouse.y-player.y,input.mouse.x-player.x),s=swordData(),dmg=playerDamage();

player.face=a;

player.combo=(player.combo%4)+1;

player.comboTimer=.8;

player.attackCd=.34/s.speed;

ring(player.x+Math.cos(a)*42,player.y+Math.sin(a)*42,s.range,s.color);

for(const e of enemies.concat(boss?[boss]:[])){

if(e.dead)continue;

const d=Math.hypot(e.x-player.x,e.y-player.y),da=Math.atan2(e.y-player.y,e.x-player.x);

if(d<s.range+e.r&&Math.abs(angleDiff(da,a))<.95){

damageEnemy(e,dmg*(player.combo===4?1.8:1),{

color:s.color,burn:s.effect==='burn',slow:s.effect==='slow',stun:s.effect==='stun'}

);

updateQuest('sword');

}

}

}

// ========================= KỸ NĂNG NHẪN THUẬT =========================
function castSkill(key){

if(gameOver||paused||screen!=='game')return;

const base=SKILL_DATA[key],j=jutsuData(),cd=player.cooldowns[key]||0;

if(cd>0)return;

if(player.ch<base.cost){

notify('Không đủ Chakra!');

return;

}

player.ch-=base.cost;

player.cooldowns[key]=base.cd;

save.stats.skillUses++;

const a=Math.atan2(input.mouse.y-player.y,input.mouse.x-player.x),dmg=playerDamage()*base.damage;

const col=j.color;

if(key==='z'){

projectiles.push({

x:player.x,y:player.y-10,vx:Math.cos(a)*470,vy:Math.sin(a)*470,r:15,damage:dmg*1.6,t:1.5,color:col,aoe:0,kind:'orb'}

);

}

if(key==='x'){

const tx=player.x+Math.cos(a)*155,ty=player.y+Math.sin(a)*155;

ring(tx,ty,145,col);

hitTargets(tx,ty,145,dmg*1.25,{

color:col,burn:save.jutsu==='fire'}

);

}

if(key==='c'){

player.cloneTimer=9;

player.clones=[{

x:player.x-25,y:player.y+18,cd:.2}

,{

x:player.x+25,y:player.y+18,cd:.5}

];

notify('Ảnh phân thân hỗ trợ chiến đấu!');

}

if(key==='v'){

player.buff=12;

player.shield+=maxHp()*.18;

player.hp=Math.min(maxHp(),player.hp+maxHp()*.18);

player.ch=Math.min(maxChakra(),player.ch+20);

ring(player.x,player.y,170,col);

notify('Giải phóng sức mạnh '+j.name+'!');

}

ring(player.x,player.y,55,col);

safeSave();

}

function usePotion(){

if(save.potions<=0){

notify('Bạn đã hết thuốc hồi máu.');

return;

}

if(player.hp>=maxHp()){

notify('HP đang đầy.');

return;

}

save.potions--;

const heal=maxHp()*.42;

player.hp=Math.min(maxHp(),player.hp+heal);

floatText(player.x,player.y-38,'+'+fmt(heal),'#7ff0a2');

particle(player.x,player.y,'#7ff0a2',15);

safeSave();

}

function dodge(){

if(player.dashCd>0||player.dash)return;

let dx=(input.keys.d||input.keys.arrowright?1:0)-(input.keys.a||input.keys.arrowleft?1:0),dy=(input.keys.s||input.keys.arrowdown?1:0)-(input.keys.w||input.keys.arrowup?1:0);

if(!dx&&!dy){

dx=Math.cos(player.face);

dy=Math.sin(player.face);

}

const l=Math.hypot(dx,dy)||1;

player.dash={

vx:dx/l*850,vy:dy/l*850,t:.18}

;

player.dashCd=1.2;

player.inv=.35;

particle(player.x,player.y,'#cdeaff',10);

}

// ========================= AI QUÁI THƯỜNG =========================
function shootEnemy(e,a){

projectiles.push({

x:e.x,y:e.y,vx:Math.cos(a)*250,vy:Math.sin(a)*250,r:9,damage:e.atk*.8,t:2,color:'#ff7979',owner:'enemy'}

);

}

function updateEnemies(dt){

for(const e of enemies){

if(e.dead)continue;

e.flash=Math.max(0,e.flash-dt);

e.stun=Math.max(0,e.stun-dt);

e.slow=Math.max(0,e.slow-dt);

e.burn=Math.max(0,e.burn-dt);

if(e.burn>0&&Math.random()<dt*3)damageEnemy(e,4,{

color:'#ff8645'}

);

if(e.stun>0)continue;

const d=Math.hypot(player.x-e.x,player.y-e.y),a=Math.atan2(player.y-e.y,player.x-e.x),speed=e.speed*(e.slow>0?.55:1);

e.aggro=d<420;

if(!e.aggro){

const homeD=Math.hypot(e.homeX-e.x,e.homeY-e.y);

if(homeD>8){

e.x+=Math.cos(Math.atan2(e.homeY-e.y,e.homeX-e.x))*speed*.35*dt;

e.y+=Math.sin(Math.atan2(e.homeY-e.y,e.homeX-e.x))*speed*.35*dt;

}

continue;

}

e.cd-=dt;

if(e.kind==='ranged'){

if(d>e.range*.8){

e.x+=Math.cos(a)*speed*dt;

e.y+=Math.sin(a)*speed*dt;

}

if(e.cd<=0&&d<e.range){

shootEnemy(e,a);

e.cd=1.8;

}

}

else if(e.kind==='charger'){

if(d>55){

e.x+=Math.cos(a)*speed*dt;

e.y+=Math.sin(a)*speed*dt;

}

if(e.cd<=0&&d<230){

e.x+=Math.cos(a)*240*dt;

e.y+=Math.sin(a)*240*dt;

e.cd=2;

}

}

else if(d>e.range){

e.x+=Math.cos(a)*speed*dt;

e.y+=Math.sin(a)*speed*dt;

}

else if(e.cd<=0){

damagePlayer(e.atk);

e.cd=1.15;

}

}

enemies=enemies.filter(e=>!e.dead);

}

// ========================= AI BOSS =========================
function bossAttack(dt){

if(!boss)return;

boss.cd-=dt;

boss.windup=Math.max(0,boss.windup-dt);

const d=Math.hypot(player.x-boss.x,player.y-boss.y),a=Math.atan2(player.y-boss.y,player.x-boss.x);

if(boss.hp<boss.maxHp*.5&&boss.phase===0){

boss.phase=1;

boss.speed*=1.3;

boss.atk*=1.25;

notify(boss.name+' bước vào trạng thái cuồng nộ!');

ring(boss.x,boss.y,180,'#ff4242');

}

if(d>boss.r+50){

boss.x+=Math.cos(a)*boss.speed*dt;

boss.y+=Math.sin(a)*boss.speed*dt;

}

if(boss.cd<=0){

const move=choose(boss.moves);

boss.move=move;

boss.windup=.7;

boss.cd=boss.phase?2.2:3;

ring(boss.x,boss.y,boss.r+30,'#ffdc68');

}

if(boss.move&&boss.windup<=0){

const move=boss.move;

boss.move=null;

if(move==='slam'){

hitTargets(boss.x,boss.y,160,boss.atk*1.5,{

color:'#ff6a6a'}

);

}

else if(move==='nova'){

hitTargets(boss.x,boss.y,245,boss.atk*1.25,{

color:'#ff5c8a'}

);

}

else if(move==='fan'){

for(let i=-3;

i<=3;

i++)shootEnemy(boss,a+i*.19);

}

else if(move==='rain'){

for(let i=0;

i<6;

i++){

const x=clamp(player.x+rand(-140,140),20,W-20),y=clamp(player.y+rand(-120,120),20,H-20);

effects.push({

x,y,r:52,t:.6,life:.6,color:'#ff6a6a',kind:'warning',damage:boss.atk}

);

}

}

else if(move==='beam'){

effects.push({

x:boss.x,y:boss.y,x2:boss.x+Math.cos(a)*500,y2:boss.y+Math.sin(a)*500,t:.5,life:.5,color:'#ff4b4b',kind:'beam',damage:boss.atk*1.8}

);

}

else if(move==='charge'){

boss.x=clamp(boss.x+Math.cos(a)*260,30,W-30);

boss.y=clamp(boss.y+Math.sin(a)*260,30,H-30);

if(d<320)damagePlayer(boss.atk*1.4);

}

else if(move==='summon'){

for(let i=0;

i<3;

i++)enemies.push(spawnMob(choose(zoneById(save.zone).mobs),clamp(boss.x+rand(-100,100),30,W-30),clamp(boss.y+rand(-100,100),30,H-30),{

minion:true}

));

}

}

if(boss.hp<=0)killBoss();

}

// ========================= ĐẠN, VÙNG SÁT THƯƠNG, HIỆU ỨNG =========================
function updateProjectiles(dt){

for(let i=projectiles.length-1;

i>=0;

i--){

const p=projectiles[i];

p.x+=p.vx*dt;

p.y+=p.vy*dt;

p.t-=dt;

if(p.owner==='enemy'){

if(Math.hypot(p.x-player.x,p.y-player.y)<p.r+12){

damagePlayer(p.damage);

projectiles.splice(i,1);

continue;

}

}

else{

let hit=false;

for(const e of enemies.concat(boss?[boss]:[])){

if(!e.dead&&Math.hypot(p.x-e.x,p.y-e.y)<p.r+e.r){

damageEnemy(e,p.damage,{

color:p.color,burn:save.jutsu==='fire'}

);

if(p.aoe)hitTargets(p.x,p.y,p.aoe,p.damage*.55,{

color:p.color}

);

hit=true;

break;

}

}

if(hit){

projectiles.splice(i,1);

continue;

}

}

if(p.t<=0||p.x<-20||p.x>W+20||p.y<-20||p.y>H+20)projectiles.splice(i,1);

}

}

function updateEffects(dt){

for(let i=effects.length-1;

i>=0;

i--){

const f=effects[i];

f.t-=dt;

if(f.kind==='warning'&&f.t<=0&&Math.hypot(player.x-f.x,player.y-f.y)<f.r+12)damagePlayer(f.damage);

if(f.kind==='beam'&&f.t<=0){

const d=segmentDistance(player.x,player.y,f.x,f.y,f.x2,f.y2);

if(d<22)damagePlayer(f.damage);

}

if(f.t<=0)effects.splice(i,1);

}

for(let i=particles.length-1;

i>=0;

i--){

const p=particles[i];

p.x+=p.vx*dt;

p.y+=p.vy*dt;

p.vx*=.94;

p.vy*=.94;

p.t-=dt;

if(p.t<=0)particles.splice(i,1);

}

for(let i=floating.length-1;

i>=0;

i--){

floating[i].y-=30*dt;

floating[i].t-=dt;

if(floating[i].t<=0)floating.splice(i,1);

}

for(const d of drops)d.t-=dt;

drops=drops.filter(d=>d.t>0);

}

function segmentDistance(px,py,x1,y1,x2,y2){

const dx=x2-x1,dy=y2-y1,l=dx*dx+dy*dy||1,t=clamp(((px-x1)*dx+(py-y1)*dy)/l,0,1);

return Math.hypot(px-(x1+dx*t),py-(y1+dy*t));

}

function updateDrops(){

for(let i=drops.length-1;

i>=0;

i--){

const d=drops[i];

if(Math.hypot(player.x-d.x,player.y-d.y)<28){

if(d.type==='potion'){

save.potions++;

notify('Nhặt được thuốc hồi máu!');

}

else{

save.inventory.push({

type:'material',id:'chakra_shard'}

);

addRyo(20);

updateQuest('collect');

notify('Nhặt được mảnh Chakra và 20 Ryo!');

}

drops.splice(i,1);

safeSave();

}

}

}

// ========================= PHÂN THÂN HỖ TRỢ =========================
function updateClones(dt){

if(player.cloneTimer>0){

player.cloneTimer-=dt;

for(const c of player.clones){

c.cd-=dt;

const e=nearestEnemy(c.x,c.y,380);

if(e){

const a=Math.atan2(e.y-c.y,e.x-c.x),d=Math.hypot(e.x-c.x,e.y-c.y);

if(d>35){

c.x+=Math.cos(a)*190*dt;

c.y+=Math.sin(a)*190*dt;

}

if(c.cd<=0&&d<55){

damageEnemy(e,playerDamage()*.45,{

color:'#cbdcff'}

);

c.cd=.8;

}

}

}

if(player.cloneTimer<=0)player.clones=[];

}

}

// ========================= NPC, TƯƠNG TÁC, DỊCH CHUYỂN =========================
function findNpc(){

nearNpc=null;

let best=60;

for(const n of npcs){

const d=Math.hypot(player.x-n.x,player.y-n.y);

if(d<best){

best=d;

nearNpc=n;

}

}

}

function interactNpc(){

if(!nearNpc){

notify('Không có NPC ở gần.');

return;

}

if(nearNpc.type==='quest')questMenu=true;

if(nearNpc.type==='shop')shopMenu=true;

if(nearNpc.type==='gacha')gachaMenu=true;

if(nearNpc.type==='teleport')teleMenu=true;

}

function teleportZone(id){

if(!save.unlocked.includes(id)){

notify('Khu vực này chưa mở khóa.');

return;

}

save.zone=id;

resetZone();

teleMenu=false;

mapMenu=false;

notify('Đã dịch chuyển đến '+ZONES[id].name);

safeSave();

}

function nextZone(){

const id=save.zone+1;

if(id>=ZONES.length){

notify('Bạn đã đến khu vực cuối cùng!');

return;

}

if(!save.unlocked.includes(id)){

notify('Hãy đánh bại Boss khu vực hiện tại trước.');

return;

}

teleportZone(id);

}

// ========================= CỬA HÀNG VÀ GACHA =========================
function buySword(id){

const s=SWORDS[id];

if(!s)return;

if(save.ownedSwords.includes(id)){

save.sword=id;

notify('Đã trang bị '+s.name);

safeSave();

return;

}

if(save.ryo<s.price){

notify('Không đủ Ryo!');

return;

}

save.ryo-=s.price;

save.ownedSwords.push(id);

save.sword=id;

notify('Mua thành công '+s.name);

safeSave();

}

function buyPotion(){

if(save.ryo<80){

notify('Cần 80 Ryo để mua thuốc.');

return;

}

save.ryo-=80;

save.potions++;

notify('Đã mua 1 thuốc hồi máu.');

safeSave();

}

function buyJutsu(id){

const j=JUTSUS[id];

if(!j)return;

if(save.ownedJutsu.includes(id)){

save.jutsu=id;

notify('Đã trang bị '+j.name);

safeSave();

return;

}

const cost=({

lightning:650,wood:700,ice:1100,clone:1300,rasengan:2200,sage:2600,sharingan:5000,nine:6500}

)[id]||400;

if(save.ryo<cost){

notify('Không đủ Ryo.');

return;

}

save.ryo-=cost;

save.ownedJutsu.push(id);

save.jutsu=id;

notify('Đã học '+j.name);

safeSave();

}

function gacha(){

const cost=350;

if(save.ryo<cost){

notify('Gacha cần 350 Ryo.');

return;

}

save.ryo-=cost;

save.gachaCount++;

const rarity=randomRarity();

const options=Object.keys(SWORDS).filter(k=>SWORDS[k].rarity===rarity);

if(options.length){

const id=choose(options);

save.inventory.push({

type:'sword',id}

);

notify('🎁 Gacha: '+SWORDS[id].name+' — '+RARITY[rarity].name);

}

else{

const id=choose(Object.keys(JUTSUS));

save.inventory.push({

type:'jutsu',id}

);

notify('🎁 Gacha: '+JUTSUS[id].name);

}

safeSave();

}

// ========================= TÚI ĐỒ VÀ TRANG BỊ =========================
function equipInventory(index){

const item=save.inventory[index];

if(!item)return;

if(item.type==='sword'){

if(!save.ownedSwords.includes(item.id))save.ownedSwords.push(item.id);

save.sword=item.id;

notify('Đã trang bị '+SWORDS[item.id].name);

}

else if(item.type==='jutsu'){

if(!save.ownedJutsu.includes(item.id))save.ownedJutsu.push(item.id);

save.jutsu=item.id;

notify('Đã trang bị '+JUTSUS[item.id].name);

}

save.inventory.splice(index,1);

safeSave();

}

function equipOwnedSword(id){

if(!save.ownedSwords.includes(id))return;

save.sword=id;

notify('Đã trang bị '+SWORDS[id].name);

safeSave();

}

function equipOwnedJutsu(id){

if(!save.ownedJutsu.includes(id))return;

save.jutsu=id;

notify('Đã trang bị '+JUTSUS[id].name);

safeSave();

}

// ========================= CẬP NHẬT GAME =========================
function update(dt){

if(paused||gameOver||screen!=='game')return;

clock+=dt;

save.playTime+=dt;

player.attackCd=Math.max(0,player.attackCd-dt);

player.dashCd=Math.max(0,player.dashCd-dt);

player.inv=Math.max(0,player.inv-dt);

player.comboTimer-=dt;

if(player.comboTimer<=0)player.combo=0;

player.buff=Math.max(0,player.buff-dt);

player.shield=Math.max(0,player.shield-dt*3);

player.ch=Math.min(maxChakra(),player.ch+dt*(4+(player.buff>0?4:0)));

player.hp=Math.min(maxHp(),player.hp+dt*.4);

for(const k of Object.keys(player.cooldowns))player.cooldowns[k]=Math.max(0,player.cooldowns[k]-dt);

let dx=(input.keys.d||input.keys.arrowright?1:0)-(input.keys.a||input.keys.arrowleft?1:0),dy=(input.keys.s||input.keys.arrowdown?1:0)-(input.keys.w||input.keys.arrowup?1:0),len=Math.hypot(dx,dy)||1;

const speed=player.baseSpeed*(player.buff>0?1.28:1);

player.x=clamp(player.x+dx/len*speed*dt,20,W-20);

player.y=clamp(player.y+dy/len*speed*dt,45,H-20);

if(player.dash){

player.x=clamp(player.x+player.dash.vx*dt,20,W-20);

player.y=clamp(player.y+player.dash.vy*dt,20,H-20);

player.dash.t-=dt;

if(player.dash.t<=0)player.dash=null;

}

spawnTimer-=dt;

if(spawnTimer<=0&&enemies.length<10){

for(let i=0;

i<2;

i++)enemies.push(randomSpawn());

spawnTimer=2.2;

}

if(!boss&&save.bosses<=save.zone&&save.kills>=(save.zone+1)*18&&bossSpawnedForZone!==save.zone){

spawnBoss();

bossSpawnedForZone=save.zone;

}

updateEnemies(dt);

bossAttack(dt);

updateProjectiles(dt);

updateEffects(dt);

updateClones(dt);

updateDrops();

findNpc();

if(toastTime>0)toastTime-=dt;

shake=Math.max(0,shake-dt*22);

if(Math.floor(clock)%12===0)safeSave();

}

// ========================= VẼ HÌNH CƠ BẢN =========================
function rect(x,y,w,h,color){

ctx.fillStyle=color;

ctx.fillRect(x,y,w,h);

}

function text(str,x,y,size=14,color='#fff',align='left'){

ctx.fillStyle=color;

ctx.font='bold '+size+'px Arial';

ctx.textAlign=align;

ctx.fillText(str,x,y);

}

function bar(x,y,w,h,value,max,color){

rect(x,y,w,h,'#101722');

rect(x,y,w*clamp(value/(max||1),0,1),h,color);

ctx.strokeStyle='#ffffff88';

ctx.strokeRect(x,y,w,h);

}

function drawNinja(x,y,color='#f39b48',scale=1,face=1){

ctx.save();

ctx.translate(x,y);

ctx.scale(scale,scale);

ctx.fillStyle='#171d2b';

ctx.beginPath();

ctx.ellipse(0,8,14,18,0,0,TAU);

ctx.fill();

rect(-12,-9,24,23,color);

ctx.fillStyle='#e9bd9c';

ctx.beginPath();

ctx.arc(0,-19,12,0,TAU);

ctx.fill();

rect(-14,-30,28,8,'#202938');

rect(-7,-27,14,3,'#cbd7e5');

rect(-9,-20,5,3,'#17202c');

rect(4,-20,5,3,'#17202c');

ctx.strokeStyle='#e9bd9c';

ctx.lineWidth=5;

ctx.beginPath();

ctx.moveTo(-10,1);

ctx.lineTo(-18,13);

ctx.moveTo(10,1);

ctx.lineTo(18,13);

ctx.stroke();

ctx.restore();

}

function drawMob(e){

ctx.save();

ctx.translate(e.x,e.y);

ctx.fillStyle=e.flash>0?'#fff':e.color;

ctx.beginPath();

ctx.arc(0,0,e.r,0,TAU);

ctx.fill();

ctx.fillStyle='#fff0a0';

ctx.fillRect(-7,-5,4,3);

ctx.fillRect(4,-5,4,3);

ctx.restore();

bar(e.x-e.r,e.y-e.r-10,e.r*2,5,e.hp,e.maxHp,'#ed6666');

}

function drawBoss(){

if(!boss)return;

ctx.fillStyle=boss.color;

ctx.beginPath();

ctx.arc(boss.x,boss.y,boss.r,0,TAU);

ctx.fill();

ctx.strokeStyle='#ffe08a';

ctx.lineWidth=4;

ctx.stroke();

text(boss.name,boss.x,boss.y-boss.r-20,15,'#fff','center');

bar(270,18,460,13,boss.hp,boss.maxHp,'#e83d53');

text('BOSS',500,14,12,'#ffd5d5','center');

if(boss.move)text('⚠ '+boss.move.toUpperCase(),boss.x,boss.y-boss.r-35,12,'#ffe06b','center');

}

function drawBackground(){

const z=zoneById(save.zone);

rect(0,0,W,H,z.bg);

ctx.globalAlpha=.22;

for(let x=0;

x<W;

x+=50){

ctx.strokeStyle=z.accent;

ctx.beginPath();

ctx.moveTo(x,0);

ctx.lineTo(x,H);

ctx.stroke();

}

for(let y=0;

y<H;

y+=50){

ctx.strokeStyle=z.accent;

ctx.beginPath();

ctx.moveTo(0,y);

ctx.lineTo(W,y);

ctx.stroke();

}

ctx.globalAlpha=1;

for(let i=0;

i<18;

i++){

const x=(i*173+53)%W,y=(i*97+75)%H;

ctx.fillStyle=z.ground;

ctx.beginPath();

ctx.arc(x,y,9+(i%4)*3,0,TAU);

ctx.fill();

}

for(const n of npcs){

ctx.fillStyle=n.color;

ctx.fillRect(n.x-11,n.y-20,22,34);

ctx.fillStyle='#f2c6a0';

ctx.beginPath();

ctx.arc(n.x,n.y-25,10,0,TAU);

ctx.fill();

text(n.name,n.x,n.y+28,11,'#fff','center');

}

}

function drawEffects(){

for(const f of effects){

ctx.globalAlpha=clamp(f.t/(f.life||.32),0,1);

ctx.strokeStyle=f.color;

ctx.lineWidth=f.kind==='warning'?3:5;

ctx.beginPath();

if(f.kind==='beam'){

ctx.moveTo(f.x,f.y);

ctx.lineTo(f.x2,f.y2);

}

else ctx.arc(f.x,f.y,f.r*(1.1-f.t/(f.life||.32)),0,TAU);

ctx.stroke();

ctx.globalAlpha=1;

}

for(const p of particles){

ctx.globalAlpha=clamp(p.t/p.life,0,1);

ctx.fillStyle=p.color;

ctx.beginPath();

ctx.arc(p.x,p.y,p.r,0,TAU);

ctx.fill();

ctx.globalAlpha=1;

}

for(const f of floating){

text(f.text,f.x,f.y,13,f.color,'center');

}

for(const p of projectiles){

ctx.fillStyle=p.color;

ctx.shadowBlur=14;

ctx.shadowColor=p.color;

ctx.beginPath();

ctx.arc(p.x,p.y,p.r,0,TAU);

ctx.fill();

ctx.shadowBlur=0;

}

for(const d of drops){

text(d.type==='potion'?'🧪':'✦',d.x,d.y,17,'#fff','center');

}

}

function drawHud(){

rect(12,12,250,116,'#101722dd');

text('🥷 Ninja cấp '+save.level,24,34,17,'#fff');

bar(24,45,220,13,player.hp,maxHp(),'#ec5b68');

text('HP '+fmt(player.hp)+' / '+fmt(maxHp()),26,56,11,'#fff');

bar(24,70,220,11,player.ch,maxChakra(),'#4aa8ff');

text('Chakra '+fmt(player.ch)+' / '+fmt(maxChakra()),26,81,11,'#fff');

text('Ryo: '+fmt(save.ryo)+'   🧪 '+save.potions,24,108,13,'#ffdf91');

rect(W-250,12,238,75,'#101722dd');

text(zoneById(save.zone).name,W-22,35,15,'#fff','right');

text('Hạ quái: '+save.kills+'   Boss: '+save.bosses,W-22,57,12,'#cbd8e8','right');

text('Kiếm: '+swordData().name,W-22,76,11,swordData().color,'right');

rect(12,H-45,360,31,'#101722dd');

text('Z '+SKILL_DATA.z.cost+' Chakra  ·  X '+SKILL_DATA.x.cost+'  ·  C phân thân  ·  V biến thân',22,H-25,12,'#e4eaf4');

if(nearNpc){

rect(W/2-115,H-80,230,27,'#101722dd');

text('Nhấn F để nói chuyện: '+nearNpc.name,W/2,H-61,12,'#ffe08a','center');

}

if(toastTime>0){

rect(W/2-250,140,500,34,'#111827ee');

text(toastText,W/2,162,15,'#ffe08a','center');

}

}

// ========================= GIAO DIỆN CÁC BẢNG =========================
function panel(title,subtitle){

rect(150,70,700,510,'#111a29f2');

ctx.strokeStyle='#d79d4c';

ctx.lineWidth=2;

ctx.strokeRect(150,70,700,510);

text(title,500,108,25,'#ffcb78','center');

text(subtitle,500,132,12,'#b9c7d8','center');

text('ESC để đóng',820,96,11,'#b9c7d8','right');

}

function drawQuestMenu(){

panel('📜 BẢNG NHIỆM VỤ','Chọn nhiệm vụ để nhận XP và Ryo');

let y=178;

QUESTS.forEach((q,i)=>{

const done=save.questDone.includes(i),active=save.quest===i;

rect(180,y-22,640,54,active?'#32435b':'#202d40');

text((done?'✓ ':active?'▶ ':'')+q.title,195,y,15,done?'#8ee6a8':'#fff');

text(q.desc,195,y+18,11,'#bdc9d8');

text('XP '+q.rewardXP+' · '+q.rewardRyo+' Ryo',800,y,12,'#ffda87','right');

if(!done&&!active)text('Nhấn '+(i+1),770,y+18,10,'#8acbff','right');

y+=62;

}

);

if(save.quest!==null){

const q=QUESTS[save.quest];

text('Đang làm: '+q.title+' ('+save.questProgress+'/'+q.target+')',500,550,14,'#9ed8ff','center');

}

}

function drawInventory(){

panel('🎒 TÚI ĐỒ','Chọn vật phẩm để trang bị');

text('KIẾM ĐANG SỞ HỮU',190,175,14,'#ffd98c');

let y=200;

save.ownedSwords.forEach((id,i)=>{

const s=SWORDS[id];

rect(180,y-17,300,35,save.sword===id?'#3b4b5d':'#202d40');

text((save.sword===id?'✓ ':'')+s.name,194,y+5,13,s.color);

text('Nhấn '+(i+1),460,y+5,11,'#b8cce8','right');

y+=42;

}

);

text('NHẪN THUẬT',530,175,14,'#ffd98c');

y=200;

save.ownedJutsu.forEach((id,i)=>{

const j=JUTSUS[id];

rect(520,y-17,300,35,save.jutsu===id?'#3b4b5d':'#202d40');

text((save.jutsu===id?'✓ ':'')+j.name,534,y+5,13,j.color);

text('Nhấn '+(i+1),800,y+5,11,'#b8cce8','right');

y+=42;

}

);

text('Vật phẩm trong túi: '+save.inventory.length,500,545,13,'#cbd8e8','center');

}

function drawShop(){

panel('🛒 CỬA HÀNG','Mua kiếm, nhẫn thuật và thuốc hồi máu');

let y=174;

text('KIẾM',190,y,14,'#ffd98c');

y+=26;

Object.entries(SWORDS).forEach(([id,s],i)=>{

text((save.ownedSwords.includes(id)?'✓ ':'')+s.name,190,y,13,s.color);

text(s.price+' Ryo  ·  nhấn '+(i+1),480,y,12,'#fff','right');

y+=30;

}

);

text('NHẪN THUẬT',540,174,14,'#ffd98c');

y=200;

Object.entries(JUTSUS).forEach(([id,j],i)=>{

text((save.ownedJutsu.includes(id)?'✓ ':'')+j.name,540,y,12,j.color);

text('nhấn '+String.fromCharCode(65+i),815,y,11,'#fff','right');

y+=25;

}

);

text('Thuốc hồi máu: 80 Ryo · nhấn P',540,535,12,'#a8efb7');

}

function drawGacha(){

panel('🎰 GACHA VẬT PHẨM','350 Ryo / lượt · vật phẩm có độ hiếm khác nhau');

text('THƯỜNG 58%   HIẾM 25%   QUÝ 11%   HUYỀN THOẠI 5%   THẦN THOẠI 1%',500,245,14,'#ffe0a1','center');

text('Đã quay: '+save.gachaCount+' lần',500,300,17,'#fff','center');

text('Nhấn G để quay một lượt',500,370,19,'#91d8ff','center');

}

function drawTeleport(){

panel('🌀 DỊCH CHUYỂN','Chỉ có thể đến khu vực đã mở khóa');

let y=190;

ZONES.forEach((z,i)=>{

const ok=save.unlocked.includes(i);

rect(210,y-23,580,52,ok?'#263c4a':'#1a202b');

text((ok?'✓ ':'🔒 ')+z.name,230,y+5,15,ok?'#fff':'#77808d');

text(ok?'Nhấn '+(i+1):'Chưa mở khóa',770,y+5,12,ok?'#a9e5b7':'#87909e','right');

y+=64;

}

);

}

function drawMap(){

panel('🗺️ BẢN ĐỒ THẾ GIỚI','Các vùng được mở theo tiến trình đánh Boss');

let y=190;

ZONES.forEach((z,i)=>{

const ok=save.unlocked.includes(i);

rect(210,y-23,580,52,z.id===save.zone?'#40566a':'#263447');

text(z.name,230,y+5,15,z.id===save.zone?'#ffe08a':'#fff');

text('Cấp '+z.level[0]+'–'+z.level[1],600,y+5,12,'#b8c9dd');

text(ok?'Đã mở':'Khóa',770,y+5,12,ok?'#8ee6a8':'#ff8b8b','right');

y+=64;

}

);

}

function drawSettings(){

panel('⚙️ CÀI ĐẶT','Tiến trình tự động lưu trong trình duyệt');

text('Nhấn S để bật/tắt hiệu ứng âm thanh (bản mở rộng dùng âm thanh hình ảnh).',500,245,14,'#dbe6f3','center');

text('Nhấn Delete để xóa dữ liệu và chơi lại từ đầu.',500,295,14,'#ff9b9b','center');

text('Thời gian chơi: '+Math.floor(save.playTime/60)+' phút',500,360,14,'#ffe08a','center');

}

function drawPanels(){

if(questMenu)drawQuestMenu();

if(inventoryMenu)drawInventory();

if(shopMenu)drawShop();

if(gachaMenu)drawGacha();

if(teleMenu)drawTeleport();

if(mapMenu)drawMap();

if(settingsMenu)drawSettings();

if(paused||gameOver){

rect(0,0,W,H,'#05080dcc');

text(gameOver?'BẠN ĐÃ GỤC NGÃ':'TẠM DỪNG',W/2,H/2-18,36,'#fff','center');

text(gameOver?'Nhấn R để hồi sinh · Tiến trình vẫn được lưu':'Nhấn P hoặc ESC để tiếp tục',W/2,H/2+22,16,'#ffe08a','center');

}

}

// ========================= VẼ TOÀN BỘ KHUNG CHƠI =========================
function render(){

ctx.save();

if(shake>0)ctx.translate(rand(-shake,shake),rand(-shake,shake));

drawBackground();

for(const e of enemies)drawMob(e);

drawBoss();

drawEffects();

for(const c of player.clones)drawNinja(c.x,c.y,'#c5d9ff',.82);

drawNinja(player.x,player.y,player.buff>0?'#ffc85a':'#f39b48',1);

drawHud();

ctx.restore();

drawPanels();

}

function loop(t){

const dt=Math.min(.033,(t-lastTime)/1000||0);

lastTime=t;

update(dt);

render();

requestAnimationFrame(loop);

}

// ========================= PHÍM ĐIỀU KHIỂN VÀ CHUỘT =========================
function closePanels(){

questMenu=inventoryMenu=mapMenu=shopMenu=gachaMenu=teleMenu=settingsMenu=false;

}

function keyDown(e){

const k=e.key.toLowerCase();

input.keys[k]=true;

if([' ','arrowup','arrowdown','arrowleft','arrowright'].includes(k))e.preventDefault();

if(k==='z'||k==='x'||k==='c'||k==='v')castSkill(k);

if(k==='e')usePotion();

if(k===' '){

dodge();

}

if(k==='p')paused=!paused;

if(k==='escape'){

if(questMenu||inventoryMenu||mapMenu||shopMenu||gachaMenu||teleMenu||settingsMenu)closePanels();

else paused=!paused;

}

if(k==='i'){

closePanels();

inventoryMenu=true;

}

if(k==='j'){

closePanels();

questMenu=true;

}

if(k==='m'){

closePanels();

mapMenu=true;

}

if(k==='f')interactNpc();

if(k==='n')nextZone();

if(k==='r'&&gameOver)revive();

if(k==='g'&&gachaMenu)gacha();

if(k==='s'&&settingsMenu)notify('Cài đặt âm thanh đã được cập nhật.');

if(k==='delete'&&settingsMenu)resetGame();

if(questMenu&&'123456'.includes(k))acceptQuest(Number(k)-1);

if(inventoryMenu&&'123456789'.includes(k)){

const i=Number(k)-1;

if(i<save.ownedSwords.length)equipOwnedSword(save.ownedSwords[i]);

else if(i- save.ownedSwords.length<save.ownedJutsu.length)equipOwnedJutsu(save.ownedJutsu[i-save.ownedSwords.length]);

}

if(teleMenu&&'123456'.includes(k))teleportZone(Number(k)-1);

if(shopMenu&&'123456789'.includes(k)){

const i=Number(k)-1,id=Object.keys(SWORDS)[i];

if(id)buySword(id);

}

if(shopMenu&&'abcdefghi'.includes(k)){

const id=Object.keys(JUTSUS)['abcdefghi'.indexOf(k)];

if(id)buyJutsu(id);

}

if(shopMenu&&k==='p')buyPotion();

}

function keyUp(e){

input.keys[e.key.toLowerCase()]=false;

}

function pointer(e){

const r=canvas.getBoundingClientRect();

input.mouse.x=(e.clientX-r.left)*W/r.width;

input.mouse.y=(e.clientY-r.top)*H/r.height;

}

window.addEventListener('keydown',keyDown);

window.addEventListener('keyup',keyUp);

canvas.addEventListener('pointermove',pointer);

canvas.addEventListener('pointerdown',e=>{

pointer(e);

input.mouse.down=true;

if(!questMenu&&!inventoryMenu&&!shopMenu&&!gachaMenu&&!teleMenu&&!mapMenu&&!settingsMenu)attack();

}

);

canvas.addEventListener('pointerup',()=>input.mouse.down=false);

window.addEventListener('blur',()=>{

input.keys=Object.create(null);

input.mouse.down=false;

}

);

// ========================= HỒI SINH, RESET, LƯU GAME =========================
function revive(){

gameOver=false;

player.hp=maxHp()*.65;

player.ch=maxChakra()*.5;

player.x=500;

player.y=330;

player.inv=2;

enemies=[];

boss=null;

spawnTimer=1;

notify('Bạn đã hồi sinh tại điểm an toàn.');

safeSave();

}

function resetGame(){

if(!confirm('Xóa toàn bộ tiến trình và chơi lại?'))return;

save=JSON.parse(JSON.stringify(DEFAULT_SAVE));

player.hp=maxHp();

player.ch=maxChakra();

closePanels();

resetZone();

gameOver=false;

safeSave();

notify('Đã tạo hành trình mới.');

}

window.addEventListener('beforeunload',safeSave);

setInterval(safeSave,5000);

// ========================= NHÂN VẬT, HUYẾT KẾ VÀ BIẾN THÂN =========================
const CHARACTERS={

naruto:{
name:'Naruto Uzumaki',color:'#f39b32',bonus:1.12,style:'Nhẫn thuật Rasengan và chakra Cửu Vĩ'}
,
sasuke:{
name:'Sasuke Uchiha',color:'#6d91d9',bonus:1.18,style:'Sharingan, Chidori và Susanoo'}
,
kakashi:{
name:'Kakashi Hatake',color:'#b8c5d8',bonus:1.1,style:'Ninja sao chép, Lôi Thiết và chiến thuật'}
,
itachi:{
name:'Itachi Uchiha',color:'#bd5360',bonus:1.2,style:'Ảo thuật, Mangekyou Sharingan và Hắc Hỏa'}

}
;

const AKATSUKI_BOSSES=[
{
name:'Pain (Thiên Đạo)',hp:14500,atk:125,color:'#b94d55',moves:['slam','nova','fan','beam'],reward:4500}
,
{
name:'Itachi Uchiha',hp:17500,atk:145,color:'#a9324c',moves:['beam','fan','nova','rain'],reward:6000}
,
{
name:'Kisame Hoshigaki',hp:20500,atk:165,color:'#397b9c',moves:['slam','charge','fan','rain'],reward:7200}
,
{
name:'Obito Uchiha',hp:28000,atk:210,color:'#693c85',moves:['beam','charge','nova','summon'],reward:10000}

];

const STORY=[
{
title:'Chương 1 — Tốt nghiệp Học viện',desc:'Hạ 5 kẻ địch để chứng minh năng lực ninja.',kind:'kill',need:5,reward:180}
,
{
title:'Chương 2 — Nhiệm vụ bảo vệ làng',desc:'Đánh bại 12 kẻ địch ở khu vực đầu tiên.',kind:'kill',need:12,reward:350}
,
{
title:'Chương 3 — Kỳ thi Chunin',desc:'Đánh bại Boss đầu tiên.',kind:'boss',need:1,reward:600}
,
{
title:'Chương 4 — Dấu vết Akatsuki',desc:'Đánh bại Pain trong trận Akatsuki Raid.',kind:'raid',need:1,reward:1200}
,
{
title:'Chương 5 — Cuộc chiến nhẫn giả',desc:'Đánh bại Itachi, Kisame và Obito.',kind:'raid',need:3,reward:3500}

];

let currentCharacter='naruto',transformation='',eyeMode='',akatsukiIndex=0,raidDefeated=0,storyIndex=0,storyProgress=0,characterMenu=false;

function characterData(){
return CHARACTERS[currentCharacter]||CHARACTERS.naruto;
}

const basePlayerDamage=playerDamage;

playerDamage=function(){
let mult=characterData().bonus;
if(transformation==='nine')mult*=1.8;
if(transformation==='susanoo')mult*=1.65;
if(eyeMode==='sharingan')mult*=1.18;
if(eyeMode==='mangekyo')mult*=1.38;
if(eyeMode==='rinnegan')mult*=1.55;
return basePlayerDamage()*mult;
}
;

function chooseCharacter(id){
if(!CHARACTERS[id])return;
currentCharacter=id;
characterMenu=false;
notify('Đã chọn nhân vật: '+CHARACTERS[id].name);
}

function activateTransformation(){
if(transformation){
transformation='';
notify('Đã tắt biến thân.');
return;
}
if(currentCharacter==='naruto'){
transformation='nine';
notify('🦊 Naruto giải phóng chakra Cửu Vĩ!');
}
else if(currentCharacter==='sasuke'||currentCharacter==='itachi'){
transformation='susanoo';
notify('🛡️ Susanoo được kích hoạt!');
}
else{
transformation='sage';
notify('Kích hoạt trạng thái chiến đấu đặc biệt!');
}
player.buff=16;
player.shield+=maxHp()*.25;
ring(player.x,player.y,210,'#ff9b42');
}

function cycleEye(){
const modes=['','sharingan','mangekyo','rinnegan'];
const i=modes.indexOf(eyeMode);
eyeMode=modes[(i+1)%modes.length];
notify(eyeMode?'Nhãn thuật: '+eyeMode.toUpperCase():'Đã tắt nhãn thuật.');
player.ch=Math.max(0,player.ch-12);
}

function spawnAkatsuki(index=akatsukiIndex){
if(boss){
notify('Hãy hạ Boss hiện tại trước.');
return;
}
if(index>=AKATSUKI_BOSSES.length){
notify('Bạn đã hoàn thành toàn bộ Akatsuki Raid!');
return;
}
const d=AKATSUKI_BOSSES[index];
boss={
id:'akatsuki_'+index,name:d.name,x:500,y:165,hp:d.hp,maxHp:d.hp,atk:d.atk,speed:95,r:46,color:d.color,cd:1.8,moves:d.moves,phase:0,windup:0,move:null,dead:false,raid:true,raidIndex:index,reward:d.reward}
;
notify('☁ AKATSUKI RAID: '+d.name+' xuất hiện!');
}

const oldKillBoss=killBoss;

killBoss=function(){
if(boss&&boss.raid){
const defeated=boss;
raidDefeated++;
akatsukiIndex=Math.max(akatsukiIndex,defeated.raidIndex+1);
addRyo(defeated.reward);
gainXp(1800+defeated.raidIndex*900);
updateQuest('boss');
notify('Đã đánh bại '+defeated.name+'! +'+fmt(defeated.reward)+' Ryo');
boss=null;
storyEvent('raid');
rollLoot();
safeSave();
return;
}
oldKillBoss();
storyEvent('boss');
}
;

function storyEvent(kind){
if(storyIndex>=STORY.length)return;
const q=STORY[storyIndex];
if(q.kind!==kind)return;
storyProgress++;
if(storyProgress>=q.need){
addRyo(q.reward);
gainXp(q.reward);
notify('📖 Hoàn thành '+q.title+'!');
storyIndex++;
storyProgress=0;
safeSave();
}
}

const oldKillEnemy=killEnemy;

killEnemy=function(e){
oldKillEnemy(e);
storyEvent('kill');
}
;

function drawCharacterMenu(){
panel('🧑‍🎤 CHỌN NHÂN VẬT','F1 Naruto · F2 Sasuke · F3 Kakashi · F4 Itachi');
let y=210;
Object.entries(CHARACTERS).forEach(([id,ch],i)=>{
rect(220,y-30,560,65,currentCharacter===id?'#3c536b':'#202d40');
text('F'+(i+1)+'  '+ch.name,245,y,18,ch.color);
text(ch.style,245,y+22,12,'#cbd8e8');
y+=82;
}
);
}

function drawExtraHud(){
text('Nhân vật: '+characterData().name,24,146,12,characterData().color);
if(transformation)text('Biến thân: '+(transformation==='nine'?'CỬU VĨ':transformation==='susanoo'?'SUSANOO':'TIÊN THUẬT'),24,163,12,'#ffcf70');
if(eyeMode)text('Nhãn thuật: '+eyeMode.toUpperCase(),24,180,11,'#ff6d7a');
if(boss&&boss.raid)text('AKATSUKI RAID',500,42,12,'#f08a9b','center');
if(storyIndex<STORY.length){
const q=STORY[storyIndex];
rect(W-290,H-105,278,48,'#101722dd');
text(q.title,W-278,H-84,11,'#ffdc8a');
text(q.desc,W-278,H-66,10,'#d5e1ef');
}
}

const oldRender=render;

render=function(){
oldRender();
drawExtraHud();
if(characterMenu)drawCharacterMenu();
}
;

const oldKeyDown=keyDown;

keyDown=function(e){
oldKeyDown(e);
const k=e.key.toLowerCase();
if(k==='h'){
closePanels();
characterMenu=!characterMenu;
}
if(k==='f1')chooseCharacter('naruto');
if(k==='f2')chooseCharacter('sasuke');
if(k==='f3')chooseCharacter('kakashi');
if(k==='f4')chooseCharacter('itachi');
if(k==='t')activateTransformation();
if(k==='y')cycleEye();
if(k==='b'&&!boss)spawnAkatsuki();
if(characterMenu&&k==='escape')characterMenu=false;
}
;

const oldClosePanels=closePanels;

closePanels=function(){
oldClosePanels();
characterMenu=false;
}
;

// ========================= KHỞI ĐỘNG =========================
resetZone();

player.hp=maxHp();

player.ch=maxChakra();

if(save.zone>0&&!save.unlocked.includes(save.zone))save.zone=0;

notify('Chào mừng đến Ninja Chakra Online! Hãy gặp Trưởng Làng nhận nhiệm vụ.');

requestAnimationFrame(loop);

}

)();

</script></body></html>
"""
components.html(html,height=760,scrolling=False)
st.markdown("### Hệ thống đã có trong bản mở rộng")
st.write("• 6 khu vực, 12 loại quái và 6 Boss chính. • 10 thanh kiếm, 12 nhẫn thuật, 5 bậc độ hiếm. • Chọn Naruto/Sasuke/Kakashi/Itachi, Cửu Vĩ, Susanoo, Sharingan/Mangekyou/Rinnegan. • Akatsuki Raid: Pain, Itachi, Kisame, Obito. • Nhiệm vụ cốt truyện, NPC, shop, gacha, dịch chuyển, túi đồ và lưu tiến trình.")
st.caption("Fan-made game lấy cảm hứng từ thế giới ninja/Naruto; không phải sản phẩm chính thức.")
