A=/home/user/m/assets/3d; V=../tripo/vendeur_f.glb; G=../tripo/gardien_f.glb; F=The\ person\ stands
M="montre=$F in place facing forward@0-3.9*D"; K="cles=$F facing forward and holds out@0-3.9"; D="defi=$F with arms crossed@0-3.9"; R="remet=$F facing forward holding@0-3.9"; B='abri=The person crouches@0.2-3.8~'
q() { node geste.mjs "$@" 2>&1 | grep -i "absent\|error" ; }
q $A/client_responsable.glb $V g/client_vendeur.glb --clips 'greet_big=greet_big;thumb=thumb*D;idle=idle~;walk=walk!~;talk=talk~;wait=wait~' --garde "presente=$F facing forward like@0-3.9,cles=$F facing forward and holds out@0-3.9" --doigts 0 --tris 7500 --tex 512
q $V $G g0.glb --clips "$M;approche=$F facing forward and beckons@0.2-3.7~"
q $A/client_conductrice.glb g0.glb g1.glb --clips 'phone=phone~' --garde 'montre,approche'
q $A/client_soignante.glb g1.glb g2.glb --clips 'run=run!~' --garde 'montre,approche,phone'
q $A/client_repartitrice.glb g2.glb g/client_gardienne.glb --clips 'greet_big=greet_big;thumb=thumb*D;idle=idle~;walk=walk!~;talk=talk~;talkie=talkie~' --garde 'montre=montre*D,approche,run,phone' --doigts 0 --tris 7500 --tex 512
H() { k=$1; rm -f t1.glb t2.glb; q $2 $A/$k.glb t1.glb --clips "$3" --doigts 0 --os 1; if [ -n "$4" ]; then q $5 t1.glb t2.glb --clips "$4" --garde "$6" --doigts 0 --os 1; mv t2.glb t1.glb; fi; node anim_seule.mjs t1.glb g/gestes_${k#client_}.glb "$7" | tail -1; }
H client_repartitrice $V "$M;$K" 'phone=phone~' $A/client_conductrice.glb "montre=montre*D,cles" montre,cles,phone
H client_chefcrew $V "$D;$M" 'talk=talk~' $A/client_responsable.glb "montre=montre*D,defi" defi,montre,talk
H client_responsable $V "$R" "" "" "" remet
H client_josette $V "$M" 'talk=talk~' $A/client_repartitrice.glb "montre=montre*D" montre,talk
for k in touriste grandpere conductrice; do H client_$k $V "$B" 'run=run!~' $A/client_soignant.glb "abri" abri,run; done
