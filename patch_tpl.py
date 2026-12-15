import sys
src=sys.argv[1] if len(sys.argv)>1 else "tpl.html"; dst=sys.argv[2] if len(sys.argv)>2 else "tpl2.html"
t=open(src,encoding="utf8").read()
def rt(old,new,c=1):
    global t
    assert t.count(old)==c,(t.count(old),old[:100]); t=t.replace(old,new)
# 1) remove the "where to get" filter
rt('<select id="fi" onchange="S.fi=this.value;save();rInv()"><option value="any">Where to get: any</option><option value="yes">With where-to-get info</option><option value="no">Without where-to-get info</option></select>','')
rt('&&(S.fi=="any"||(S.fi=="yes")==!!x.l)','')
rt('$("fi").value=S.fi;','')
# 2) new item kinds in categories and in the inventory list
rt('ash:"Ash of War"};','ash:"Ash of War",spell:"Spell",cookbook:"Cookbook"};')
rt('+o("k:ash","Ashes of War");','+o("k:ash","Ashes of War")+o("k:spell","All spells")+o("t:Sorceries","Sorceries")+o("t:Incantations","Incantations")+o("k:cookbook","Cookbooks");')
rt('${x.k=="ash"?"":" · "+x.w+" wt"}','${x.k=="ash"||x.k=="cookbook"?"":x.k=="spell"?" · FP "+x.fp+" · "+x.sl+" slot"+(x.sl>1?"s":""):" · "+x.w+" wt"}')
rt('<small>${esc(x.t)}${x.st?','<small>${esc(x.t)}${x.sub?" · "+esc(x.sub):""}${x.st?')
# 3) profiles: 3 characters, each with its own state
i=t.index('let S={fs:"all"'); seed='if(!S.seed){S.own["head|Knight Helm"]=1;S.seed=1}'; j=t.index(seed)+len(seed)
t=t[:i]+r'''const DEF=()=>({fs:"all",gr:"",kt:[],wa:{},seed:1,own:{},att:{VIG:10,MIN:10,END:10,STR:10,DEX:10,INT:10,FAI:10,ARC:10},roll:0.7,eq:{rh:[null,null,null],lh:[null,null,null],head:null,chest:null,arms:null,legs:null,tal:[null,null,null,null]},th:{},q:"",cat:"all",set:"all",sb:"n",sd:1,mode:"type",dt:0,rs:0,pw:0,sp:[],ms:2,as:false,ao:false,cls:""});
let PR={cur:0,names:["Heavy Armor Knight","Character 2","Character 3"],data:[null,null,null]},CT=0;
try{const t=localStorage.getItem("erao4");if(t)Object.assign(PR,JSON.parse(t));else{const o=localStorage.getItem("erao3");if(o)PR.data[0]=JSON.parse(o)}}catch(e){}
let S=Object.assign(DEF(),PR.data[PR.cur]||{});PR.data[PR.cur]=S;'''+t[j:]
rt('localStorage.setItem("erao3",JSON.stringify(S))','PR.data[PR.cur]=S;localStorage.setItem("erao4",JSON.stringify(PR))')
# 4) tabs
i=t.index('function tab(i){'); j=t.index('\n',i)
t=t[:i]+'function tab(i){CT=i;for(let k=0;k<6;k++){$("s"+k).classList.toggle("on",k==i);$("t"+k).classList.toggle("on",k==i)}if(i==0)rChar();if(i==1)rInv();if(i==2)rEq();if(i==3){$("roll").value=S.roll;budTxt()}if(i==4)uFilter();if(i==5)initOpt2()}'+t[j:]
rt('<button id="t4" onclick="tab(4)">Upgrades</button></nav>','<button id="t4" onclick="tab(4)">Upgrades</button><button id="t5" onclick="tab(5)">Best set</button></nav>')
rt('<div class="sec" id="s4">','''<div class="sec" id="s5"><h2>Best armor set in the game</h2>
 <small>Finds the best combination among all armor pieces in the game that fits your equip load, found or not. Pieces you have not found show where to get them.</small>
 <div class="card"><small>Roll type</small>
  <select id="a_roll" onchange="S.roll=+this.value;save();budTxt()"><option value="0.3">Fast roll (up to 30%)</option><option value="0.7">Medium roll (up to 70%)</option><option value="1">Fat roll (up to 100%)</option></select>
  <small>Goal</small>
  <select id="a_mode" onchange="modeUI2()"><option value="type">One damage type</option><option value="phys">Average of physical damage types</option><option value="status">One status resistance</option><option value="poise">Poise</option></select>
  <div id="a_dtw"><small>Damage type</small><select id="a_dt"></select></div>
  <div id="a_rsw"><small>Status resistance</small><select id="a_rs"></select></div>
  <small>Poise weight (0 = ignore; 1 ≈ each poise point counts like 1% negation)</small><input id="a_pw" type="number" step="0.1" value="0">
  <p class="m" id="a_bud"></p><button class="pri" style="width:100%" onclick="run(1)">Find best combination</button></div>
 <div id="a_res"></div></div>
<div class="sec" id="s4">''')
# 5) optimizer works on all armor when asked
rt('function budTxt(){const L=load(true),b=L.max*S.roll-L.used;$("bud").textContent=`Max load ${L.max.toFixed(1)} · weapons and talismans ${L.used.toFixed(1)} · armor budget ${b.toFixed(1)}`}','function budTxt(){const L=load(true),b=L.max*S.roll-L.used,tx=`Max load ${L.max.toFixed(1)} · weapons and talismans ${L.used.toFixed(1)} · armor budget ${b.toFixed(1)}`;$("bud").textContent=tx;if($("a_bud"))$("a_bud").textContent=tx}\nfunction initOpt2(){$("a_roll").value=S.roll;$("a_dt").innerHTML=DT.map((n,i)=>`<option value="${i}">${n}</option>`).join("");$("a_rs").innerHTML=RS.map((n,i)=>`<option value="${i}">${n}</option>`).join("");$("a_mode").value=S.mode;$("a_dt").value=S.dt;$("a_rs").value=S.rs;$("a_pw").value=S.pw;modeUI2();budTxt()}\nfunction modeUI2(){S.mode=$("a_mode").value;$("a_dtw").style.display=S.mode=="type"?"":"none";$("a_rsw").style.display=S.mode=="status"?"":"none";save()}')
rt('function run(){S.mode=$("mode").value;S.dt=+$("dt").value;S.rs=+$("rs").value;S.pw=parseFloat($("pw").value)||0;S.roll=+$("roll").value;save();','function run(all){const P_=all?"a_":"";S.mode=$(P_+"mode").value;S.dt=+$(P_+"dt").value;S.rs=+$(P_+"rs").value;S.pw=parseFloat($(P_+"pw").value)||0;S.roll=+$(P_+"roll").value;save();')
rt('out=$("res"),own=k=>DB.filter(x=>x.k==k&&S.own[x.id]);','out=$(all?"a_res":"res"),own=k=>DB.filter(x=>x.k==k&&(all||S.own[x.id]));')
rt('window.PK=pick;','window.PK=pick;window.PKA=!!all;')
rt('<b>${pick[j]?esc(pick[j].n):"— none —"}</b></div>','<b>${pick[j]?esc(pick[j].n):"— none —"}</b>${all&&pick[j]?`<small class="${S.own[pick[j].id]?"ok":"bad"}">${S.own[pick[j].id]?"✓ found":"not found yet"}</small>${pick[j].l?`<details><summary><small>Where to get</small></summary><small>${esc(pick[j].l)}</small></details>`:""}`:""}</div>')
rt('$("res").insertAdjacentHTML','$(window.PKA?"a_res":"res").insertAdjacentHTML')
# 6) class selector, profile switcher
rt('<div class="sec on" id="s0"><h2>Attributes</h2>','''<div class="sec on" id="s0"><div class="card"><h3>Character profile</h3><div class="bar"><select id="pf" onchange="swProf(+this.value)"></select><input id="pn" placeholder="Character name" oninput="PR.names[PR.cur]=this.value;save();pfOpts()"></div><div class="bar"><select id="cl"></select><button onclick="applyClass()">Apply starting class</button></div><small>Up to 3 characters, each with its own attributes, found items and equipment. Applying a class sets your attributes, marks its starting items as found and equips them.</small></div><h2>Attributes</h2>''')
rt('function rChar(){','function rChar(){pfOpts();')
rt('/* Character */',r'''const CLS={Vagabond:{a:[15,10,11,14,13,9,9,7],rh:["Longsword","Halberd"],lh:["Heater Shield"],arm:["Vagabond Knight Helm","Vagabond Knight Armor","Vagabond Knight Gauntlets","Vagabond Knight Greaves"]},
Warrior:{a:[11,12,11,10,16,10,8,9],rh:["Scimitar"],lh:["Scimitar","Buckler"],arm:["Blue Cloth Cowl","Blue Cloth Vest","Warrior Gauntlets","Warrior Greaves"]},
Hero:{a:[14,9,12,16,9,7,8,11],rh:["Battle Axe"],lh:["Large Leather Shield"],arm:["Champion Headband","Champion Pauldron","Champion Bracers","Champion Gaiters"]},
Bandit:{a:[10,11,10,9,13,9,8,14],rh:["Great Knife","Shortbow"],lh:["Buckler"],arm:["Bandit Mask","Bandit Garb","Bandit Manchettes","Bandit Boots"]},
Astrologer:{a:[9,15,9,8,12,16,7,9],rh:["Astrologer's Staff","Short Sword"],lh:["Scripture Wooden Shield"],arm:["Astrologer Hood","Astrologer Robe","Astrologer Gloves","Astrologer Trousers"],sp:["Glintstone Pebble","Glintstone Arc"]},
Prophet:{a:[10,14,8,11,10,7,16,10],rh:["Short Spear","Finger Seal"],lh:["Rickety Shield"],arm:["Prophet Blindfold","Prophet Robe",null,"Prophet Trousers"],sp:["Heal","Beast Claw"]},
Samurai:{a:[12,11,13,12,15,9,8,8],rh:["Uchigatana","Longbow"],lh:["Red Thorn Roundshield"],arm:["Land of Reeds Helm","Land of Reeds Armor (Altered)","Land of Reeds Gauntlets","Land of Reeds Greaves"]},
Prisoner:{a:[11,12,11,11,14,14,6,9],rh:["Estoc","Glintstone Staff"],lh:["Rift Shield"],arm:["Prisoner Iron Mask","Prisoner Clothing",null,"Prisoner Trousers"],sp:["Magic Glintblade"]},
Confessor:{a:[10,13,10,12,12,9,14,9],rh:["Broadsword","Finger Seal"],lh:["Blue Crest Heater Shield"],arm:["Confessor Hood","Confessor Armor","Confessor Gloves","Confessor Boots"],sp:["Assassin's Approach","Urgent Heal"]},
Wretch:{a:[10,10,10,10,10,10,10,10],rh:["Spiked Club"]}};
const nz=s=>s.toLowerCase().replace(/[^a-z0-9]/g,""),fnd=(k,n)=>DB.find(x=>x.k==k&&nz(x.n)==nz(n));
function pfOpts(){$("pf").innerHTML=PR.names.map((n,i)=>`<option value="${i}" ${i==PR.cur?"selected":""}>${i+1}. ${esc(n||"Character "+(i+1))}</option>`).join("");$("pn").value=PR.names[PR.cur];$("cl").innerHTML='<option value="">Starting class…</option>'+Object.keys(CLS).map(k=>`<option value="${k}" ${k==S.cls?"selected":""}>${k}</option>`).join("")}
function swProf(i){save();PR.cur=i;S=Object.assign(DEF(),PR.data[i]||{});PR.data[i]=S;save();tab(CT)}
function applyClass(){const c=$("cl").value;if(!c||!CLS[c])return;const C=CLS[c];AN.forEach((a,i)=>S.att[a]=C.a[i]);S.cls=c;
 S.eq={rh:[null,null,null],lh:[null,null,null],head:null,chest:null,arms:null,legs:null,tal:[null,null,null,null]};S.th={};S.wa={};S.sp=[];S.ms=2;
 (C.rh||[]).forEach((n,i)=>{const x=fnd("weapon",n)||fnd("shield",n);if(x&&i<3){S.own[x.id]=1;S.eq.rh[i]=x.id}});
 (C.lh||[]).forEach((n,i)=>{const x=fnd("shield",n)||fnd("weapon",n);if(x&&i<3){S.own[x.id]=1;S.eq.lh[i]=x.id}});
 SK.forEach((k,i)=>{const n=C.arm&&C.arm[i],x=n&&fnd(k,n);if(x){S.own[x.id]=1;S.eq[k]=x.id}});
 (C.sp||[]).forEach(n=>{const x=fnd("spell",n);if(x){S.own[x.id]=1;S.sp.push(x.id)}});
 save();rChar()}
/* Character */''')
# 7) spells (memory slots) in the Equipment tab and in the character summary
rt('function rEq(){',r'''const spUsed=()=>S.sp.reduce((a,k)=>a+((M[k]||{}).sl||0),0);
function spellsHTML(){const used=spUsed(),free=S.ms-used,A=att().t;
 const opts=DB.filter(x=>x.k=="spell"&&!S.sp.includes(x.id)&&x.sl<=free&&(S.as||S.own[x.id])).sort(byn).map(x=>`<option value="${x.ix}">${esc(x.n)} (${x.t=="Sorceries"?"Sorcery":"Incantation"}, ${x.sl} slot${x.sl>1?"s":""}, FP ${x.fp})</option>`).join("");
 const need=x=>[x.q[2]>A.INT?"INT "+x.q[2]+" (you "+A.INT+")":"",x.q[3]>A.FAI?"FAI "+x.q[3]+" (you "+A.FAI+")":"",x.q[4]>A.ARC?"ARC "+x.q[4]+" (you "+A.ARC+")":""].filter(Boolean).join(", ");
 return `<h3>Spells</h3><div class="row"><div class="g"><small>Memory slots (2 at the start, +1 per Memory Stone, up to 10)</small><input type="number" min="2" max="10" value="${S.ms}" onchange="S.ms=Math.min(10,Math.max(2,+this.value||2));save();rEq()"></div></div><small>Slots used ${used} / ${S.ms}${used>S.ms?" (over the limit)":""}</small>`
 +S.sp.map((k,i)=>{const x=M[k];if(!x)return"";const n=need(x);return`<div class="row"><div class="g"><b>${esc(x.n)}</b><small>${x.t} · ${x.sub} · ${x.sl} slot${x.sl>1?"s":""} · FP ${x.fp}${reqT(x)}</small><small>${esc(x.e)}</small>${n?`<small class="bad">✗ Cannot cast. Needs ${n}</small>`:'<small class="ok">✓ You can cast this</small>'}</div><button class="x" onclick="S.sp.splice(${i},1);save();rEq()">✕</button></div>`}).join("")
 +`<div class="row"><div class="g"><select onchange="if(this.value!==''){S.sp.push(DB[+this.value].id);save();rEq()}"><option value="">Add a spell…</option>${opts}</select></div></div><label class="sm"><input type="checkbox" ${S.as?"checked":""} onchange="S.as=this.checked;save();rEq()"> Show all spells (ignore found)</label>`}
function rEq(){''')
rt('+hand("Left hand","lh")+"<h3>Armor</h3>"','+hand("Left hand","lh")+spellsHTML()+"<h3>Armor</h3>"')
rt('<td>${M[k]?esc(M[k].n):"—"}</td></tr>`).join("")}</table></div>`','<td>${M[k]?esc(M[k].n):"—"}</td></tr>`).join("")}<tr><td>Spells (${spUsed()}/${S.ms})</td><td>${S.sp.map(k=>M[k]?esc(M[k].n):"").filter(Boolean).join(", ")||"—"}</td></tr></table></div>`')
rt('DB.filter(x=>kinds.includes(x.k)&&S.own[x.id])','DB.filter(x=>kinds.includes(x.k)&&(S.own[x.id]||x.id==cur))')
open(dst,"w",encoding="utf8").write(t); print("patched ->",dst,round(len(t)/1024,1),"KB")
