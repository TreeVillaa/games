# Creaky with the same wet ink as Walter: preview only (tom_ink.js)
s=open('tom.js').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
r("const body=new T.SkinnedMesh(skinned(bodyD),skin);","""// his skin is ink now: the same wet black, thicker in some places than others and always on its way down
const inkT={value:0},dry=skin.onBeforeCompile;{const base=skin.onBeforeCompile,HF=`uniform float uIt;float hK(vec3 p){p=fract(p*.3183+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}float nK(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(hK(i),hK(i+vec3(1,0,0)),f.x),mix(hK(i+vec3(0,1,0)),hK(i+vec3(1,1,0)),f.x),f.y),mix(mix(hK(i+vec3(0,0,1)),hK(i+vec3(1,0,1)),f.x),mix(hK(i+vec3(0,1,1)),hK(i+vec3(1,1,1)),f.x),f.y),f.z);}
float inkK(vec3 p){p.y+=uIt*.055;return nK(vec3(p.x*38.,p.y*4.6,p.z*38.))*.62+nK(vec3(p.x*84.,p.y*13.,p.z*84.))*.28+nK(p*20.)*.3;}`;
skin.sheen=0;skin.envMapIntensity=1.25;skin.onBeforeCompile=s=>{base(s);s.uniforms.uIt=inkT;
s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\\n'+HF).replace('#include <begin_vertex>','#include <begin_vertex>\\n{float lim=mix(.3,1.,smoothstep(2.42,2.2,position.y))*smoothstep(1.16,1.0,abs(position.x));transformed+=objectNormal*(inkK(position)*.024-.006)*lim;}');
s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\\n'+HF).replace('diffuseColor.rgb=sc*mix(.22,1.,vS.a);','float inkA=1.-smoothstep(.10,.17,vS.r-.5*(vS.g+vS.b));diffuseColor.rgb=mix(sc*mix(.22,1.,vS.a),vec3(.0045),1.);')
.replace('float roughnessFactor=mix(.7,.47,gWet)+.1*n3(vB*260.);','float roughnessFactor=mix(.10,.34,nK(vB*45.));')
.replace('{float h=hgt(vB);','{float h=inkK(vB)*.013;').replace('normal=normalize(abs(dt)*normal-gr*.75);','normal=normalize(abs(dt)*normal-gr*.9);')
.replace('reflectedLight.indirectSpecular*=vS.a*vS.a;','reflectedLight.indirectSpecular*=mix(.35,1.,vS.a);')};skin.customProgramCacheKey=()=>'inkskin'}
const body=new T.SkinnedMesh(skinned(bodyD),skin);""")
# the gloves stay, but it is coming out of the cuffs and running down them
r("cloth.onBeforeCompile=s=>{skin.onBeforeCompile(s);","const wx=J.wr[0].toFixed(3),wy=J.wr[1].toFixed(3);cloth.onBeforeCompile=s=>{dry(s);")
r("gWet=0.;'+f.slice(b))","{float al=(abs(vB.x)-'+wx+')*.814-(vB.y-'+wy+')*.581,ac=(abs(vB.x)-'+wx+')*.581+(vB.y-'+wy+')*.814;float n=n3(vec3(al*5.,ac*42.,vB.z*42.));float k=smoothstep(.02,-.01,al-(n-.42)*.42)+smoothstep(.69,.73,n3(vB*24.+9.))+smoothstep(.16,.24,al-.04-n*.14)*smoothstep(.45,.6,n3(vB*vec3(30.)+3.));k=min(k,1.);sc=mix(sc,vec3(.0045),k);gWet=k;}'+f.slice(b))")
r("'float hgt(vec3 p){return n3(p*vec3(60.,60.,60.))*.003+","'float hgt(vec3 p){return n3(p*vec3(60.,60.,60.))*.003*(1.-gWet*.6)+")
s=s.replace("cloth.customProgramCacheKey=()=>'cloth';","cloth.customProgramCacheKey=()=>'clothInk';")
r("Object.assign(A,{B,skin,","""// strings of it off his chin, his elbows, his fingers. They always hang straight down, whatever he is doing
const strings=[];function stringUp(){const im=new T.MeshStandardMaterial({color:0x050505,roughness:.12,envMapIntensity:1.3});let q=77;const R=()=>(q=q*16807%2147483647)/2147483647;A.snapPose('stand');A.x=A.y=A.z=A.h=0;A.tick(0,.016,V(0,2,4));A.tick(.1,.016,V(0,2,4));
const hang=(p,L,b,k)=>{const m=new T.Mesh(new T.LatheGeometry([[.0004,0],[.005,.003],[.0066,.009],[.005,.017],[.0021,.03],[.0016,L*.62],[.0038,L*.88],[.013,L]].map(a=>new T.Vector2(a[0]*k,a[1]-L)),9),im);m.position.copy(p);m.castShadow=true;m.frustumCulled=false;holder.updateMatrixWorld(true);m.updateMatrixWorld(true);B[b].attach(m);strings.push(m)};
const lo={},g=body.geometry.attributes,p=V();for(let i=0;i<g.position.count;i+=2){const b=bones[g.skinIndex.getX(i)].name;let key=null;if(b==='jaw')key='jaw';else if(b==='head'&&g.position.getY(i)<HC[1])key='jaw';else if(/^el/.test(b)||/^sh/.test(b))key='e'+b[2];else if(b==='pelvis')key='p';if(!key)continue;body.getVertexPosition(i,p);p.applyMatrix4(body.matrixWorld);if(key==='jaw'){if(p.z<.06||Math.abs(p.x)>.13)continue;key='j'+Math.round(p.x/.03)}else if(key==='p')key='p'+Math.round(p.x/.05);else{const e=B['el'+key[1]].getWorldPosition(tmp);if(p.distanceTo(e)>.09)continue}if(!lo[key]||p.y<lo[key].y)lo[key]=p.clone()}
for(const k in lo){const a=lo[k];a.y+=.004;const f=k[0];hang(a,f==='j'?.05+R()*.2:f==='e'?.12+R()*.1:.05+R()*.14,f==='j'?'jaw':f==='e'?'el'+k[1]:'pelvis',.8+R()*.7)}
for(const s of 'RL')for(let i=0;i<5;i++){const n='f'+i+'2'+s,a=B[n].getWorldPosition(V());hang(a,.09+R()*.16,n,.7+R()*.5)}A.on=false;holder.visible=false}
const hq=Q(),hp=V(),hs=V();Object.assign(A,{B,skin,inkT,strings,""")
r("tick(t,dt,eye){moved=0;","tick(t,dt,eye){inkT.value=t;moved=0;")
r("holder.updateMatrixWorld(true);return moved*A.s},","holder.updateMatrixWorld(true);for(const m of strings){m.parent.matrixWorld.decompose(hp,hq,hs);m.quaternion.copy(hq.invert());m.updateMatrixWorld(true)}return moved*A.s},")
r("holder.visible=false;return A;","holder.visible=false;stringUp();return A;")
open('../m4b/h/tom.js','w').write(s)
