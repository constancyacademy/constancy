# V310.204 · AIDE AUX COMMANDES À 2 S SUR TÉLÉPHONE (file de l'Expert jeu, 7/12 4h00 · réserve 3 : 102 joueurs de V310.195 finissent « En jeu » sans toucher les commandes)
# Téléphone : l'aide (rond qui pulse, main qui glisse vers le haut) arrive 2 s après l'entrée en jeu sans toucher, au lieu de 4 s · ordinateur inchangé (4 s)
import sys
P = sys.argv[1] if len(sys.argv) > 1 else 'index.html'; s = open(P, encoding='utf-8').read()
a = 'if (n - AIDC.t0 > 4000) aidcShow(); } catch (e) {} }'
if s.count(a) != 1: sys.exit('ancre aidcTick')
s = s.replace(a, 'if (n - AIDC.t0 > (TOUCH_DEV() ? 2000 : 4000)) aidcShow(); /* V310.204 : 2 s sur téléphone */ } catch (e) {} }')
s = s.replace('const GAME_V = "310.203";', 'const GAME_V = "310.204";')
open(P, 'w', encoding='utf-8').write(s); print('V310.204 (aide 2 s) appliqué')
