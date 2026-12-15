import os,sys,json
exec(open('/root/w/nj/kin.py').read().split('\nif __name__')[0])
RIDER=("{const Wr=window.__W(),m=Wr.meMesh,j=window.__JM[0];if(m&&j){if(m.__h){delete m.visible;m.__h=0;}m.visible=true;m.position.set(j.position.x+Math.sin(hh)*(window.__RF||-0.35),j.position.y+0.42,j.position.z+Math.cos(hh)*(window.__RF||-0.35));m.rotation.set(0,hh,0);"
 "if(m.userData.clip!=='Driving_Loop'){try{Wr.setClip(m,'Driving_Loop',1,0.05);}catch(e){}}}}")
def POSE(sp,ua,la,ub=0.0):
  # rotations autour de l'axe « droite » du pilote, en monde, appliquées après l'animation
  return ("{window.__FRN=T;const Wp=window.__W(),m=Wp.meMesh;if(m){m.updateMatrixWorld(true);const ax=new THREE.Vector3(Math.cos(hh),0,-Math.sin(hh));"
          "const rw=(n,a,axx)=>{const b=m.getObjectByName(n);if(!b||!a)return;const ud=b.userData;if(ud.__qa&&b.quaternion.equals(ud.__qa)&&ud.__fr!==window.__FRN){b.quaternion.copy(ud.__qb);}if(ud.__fr!==window.__FRN){ud.__qb=b.quaternion.clone();ud.__fr=window.__FRN;}const pq=new THREE.Quaternion();b.parent.getWorldQuaternion(pq);const wq=new THREE.Quaternion().setFromAxisAngle(axx||ax,a);"
          "const lq=pq.clone().invert().multiply(wq).multiply(pq);b.quaternion.premultiply(lq);ud.__qa=b.quaternion.clone();b.updateMatrixWorld(true);};"
          "rw('spine_01',%f);rw('spine_02',%f);rw('upperarm_l',%f);rw('upperarm_r',%f);rw('lowerarm_l',%f);rw('lowerarm_r',%f);"
          "const up=new THREE.Vector3(0,1,0);rw('upperarm_l',%f,up);rw('upperarm_r',%f,up);}}")%(sp/2,sp/2,ua,ua,la,la,ub,-ub)
VAR=json.loads(sys.argv[3])
sh=[JD("x",CAMS["F"],1,10,[1.0,1.0,1])]
for i,(sp,ua,la,ub) in enumerate(VAR):
  sh.append(JD("x",CAMS["F"],1,10,[1.0,1.0,1]))
  body="window.__RF=%s;"%os.environ.get("RF","-0.35")+KIN(40)+RIDER+POSE(sp,ua,la,ub)+RJ("-0.4","6.5","1.6","-0.4","0","1.3","50")
  s=JD("P%d"%i,body,1,40,[1.0,1.0,1]); s["js"]=s["js"].replace("({fwd:1,","({fwd:0,"); sh.append(s)
print(run(sh,sys.argv[2],w=540,h=960,name=os.path.basename(sys.argv[2])))
