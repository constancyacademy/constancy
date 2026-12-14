# V310.260 · La pastille « Livre ta première commande · suis la flèche violette » ne se pose plus en travers du téléphone ouvert (Expert 14/12 13h30, capture i18n_agence)
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
a='st.id = "r3css"; st.textContent = "'
assert s.count(a)==1, s.count(a)
s=s.replace(a, a+'body:has(#screen:not(.hidden) .phone) #r3Ban{opacity:0!important;visibility:hidden} /* V310.260 */ ')
open(p,'w').write(s); print("ok")
