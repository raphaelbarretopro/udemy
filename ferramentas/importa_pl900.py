# Passa o lote revisado (materiais/banco-questoes/pl900-lote-23.json, fora do GitHub) para ferramentas/simulado_pl900.py
import json, re, pprint
def t(s): return re.sub(r"\s*\n+\s*", " ", s).strip().replace("<p>", " ")
qs = []
for x in json.load(open("materiais/banco-questoes/pl900-lote-23.json", encoding="utf8")):
    tp, p, ex, d = x["tipo"], t(x["texto"]), t(x["explicacao"]), x["dominio"]
    b = dict(assunto=d, pergunta=p, expl=ex, fonte=[u for u in x["link"].split() if u.startswith("http")])
    if tp in ("unica", "multipla"):
        c = x["respostas"] if tp == "multipla" else [x["resposta"]]
        b.update(tipo=tp, ops=[(t(o), i in c, "") for i, o in enumerate(x["opcoes"])])
    elif tp == "simnao": b.update(tipo="simnao", itens=[(t(a), r, "") for a, r in zip(x["afirmacoes"], x["respostas"])])
    elif tp == "combobox":
        perg, frase = p.split(" Selecione a resposta que completa corretamente a frase: ")
        b.update(tipo="lista", pergunta=perg, frase=frase.replace("<combobox>", "___"), ops=x["opcoes"], certa=x["resposta"], porques=[""] * len(x["opcoes"]))
    elif tp == "comboboxs": b.update(tipo="listas", itens=[(t(q["requisito"]).rstrip(".:"), q["opcoes"], q["resposta"], "") for q in x["pares"]])
    else: b.update(tipo="arrastar", alvos=[(g.rstrip("."), x["respostas"][g][0], "") for g in x["grupos"]], pecas=[i["label"] for i in x["itens"]])
    qs.append(b)
open("ferramentas/simulado_pl900.py", "w", encoding="utf8").write("# Simulado grátis da PL-900, gerado por importa_pl900.py\nPL900 = " + pprint.pformat(qs, width=180, sort_dicts=False) + "\n")
print(len(qs))
