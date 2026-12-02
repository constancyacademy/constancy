# V310.158 (BUSINESS 2/12 21h15, priorité n°1 : constancy.fr, 52 arrivées en 9 jours, 18 touchent « Jouer », 10 finissent le miroir)
# Venu d'un réseau (Instagram, TikTok, YouTube…) sans partie : après « Touchez pour jouer », l'intro « Constancy » de 3,1 s ne passe plus avant le voile du rêve (1 s suffit au flash) · une étape d'attente de moins entre le toucher et le rêve
import sys
p = sys.argv[1]; s = open(p).read()
a = """  const introPlayed = gate.then(() => new Promise(ok => setTimeout(ok, 3100)));"""
assert s.count(a) == 1
s = s.replace(a, """  const introPlayed = gate.then(() => new Promise(ok => setTimeout(ok, (() => { try { return SOCIAL_DIRECT() ? 1000 : 3100; } catch (e) { return 3100; } })()))); /* V310.158 (BUSINESS 21h15 : constancy.fr, la moitié des joueurs partent entre le toucher et le miroir) : venu d'un réseau, 1 s au lieu de 3,1 s avant le voile du rêve */""")
open(p, 'w').write(s); print('OK social', p)
