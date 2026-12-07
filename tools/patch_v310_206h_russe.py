# V310.206h (GamePush lot 1, point 1 « russe complet ») : 2e dictionnaire russe (assets/i18n/ru.json, 1 963 textes traduits de l'anglais),
# choisi par ?lang=ru ou un navigateur en russe, sur toutes les plateformes · nombres au format russe (1 150 $)
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:70], s.count(a)); s = s.replace(a, b)
rep('const q = /[?&]lang=(es|pt|de)\\b/.exec(location.search);', 'const q = /[?&]lang=(es|pt|de|ru)\\b/.exec(location.search);')
rep('const m = /^(es|pt|de)/.exec(L);', 'const m = /^(es|pt|de|ru)/.exec(L);')
rep('{ es: "es-ES", pt: "pt-BR", de: "de-DE" }[LANG2]', '{ es: "es-ES", pt: "pt-BR", de: "de-DE", ru: "ru-RU" }[LANG2]', 2)
open(p, "w", encoding="utf-8").write(s); print("206h OK")
