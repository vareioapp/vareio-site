#!/usr/bin/env python3
"""Gera o site institucional da Vareio Tecnologia (index/en/es.html).
    python3 gerar.py"""
import html
EMAIL = "vareioapp@gmail.com"
APPS = [
 dict(id="quest", nome="Vareio Quest", site="https://vareioapp.github.io/vareio-quest-site/",
      loja="https://apps.apple.com/app/id6814985636", pag={"pt": "", "en": "en.html", "es": "es.html"},
      tag={"pt": "Hábitos e metas em RPG", "en": "Habits and goals as an RPG", "es": "Hábitos y metas en RPG"},
      txt={"pt": "Sele contratos com você mesmo, cumpra as tarefas do dia e veja cada conquista virar um objeto numa sala 3D. Offline e sem conta.",
           "en": "Seal contracts with yourself, get the day's tasks done and watch each achievement become an object in a 3D hall. Offline, no account.",
           "es": "Sella contratos contigo mismo, cumple las tareas del día y mira cada logro convertirse en un objeto en una sala 3D. Sin conexión y sin cuenta."}),
 dict(id="nutri", nome="Vareio Nutri", site="https://vareioapp.github.io/vareio-nutri-site/",
      loja="https://apps.apple.com/app/id6769094756", pag={"pt": "", "en": "en.html", "es": "es.html"},
      tag={"pt": "Nutrição com controle de verdade", "en": "Nutrition with real control", "es": "Nutrición con control de verdad"},
      txt={"pt": "Calorias, macros, micronutrientes, jejum, água e medicamentos num app só, com uma nota diária que motiva a comer melhor. Offline e sem conta.",
           "en": "Calories, macros, micronutrients, fasting, water and medication in one app, with a daily score that nudges you to eat better. Offline, no account.",
           "es": "Calorías, macros, micronutrientes, ayuno, agua y medicamentos en una sola app, con una nota diaria que motiva a comer mejor. Sin conexión y sin cuenta."}),
 dict(id="finance", nome="Vareio Finance", site="https://vareioapp.github.io/vareio-finance-site/",
      loja=None, pag={"pt": "", "en": "", "es": ""},
      tag={"pt": "Seu dinheiro em caixinhas", "en": "Your money in envelopes", "es": "Tu dinero en sobres"},
      txt={"pt": "Separe o dinheiro por objetivo, acompanhe contas, parcelas e faturas e veja quanto sobra nos próximos meses. Sem cadastro, sem anúncios e sem coleta de dados.",
           "en": "Split your money by goal, track bills, instalments and card statements and see what is left over the coming months. No sign-up, no ads, no data collection.",
           "es": "Separa el dinero por objetivo, sigue cuentas, cuotas y facturas y mira cuánto sobra en los próximos meses. Sin registro, sin anuncios y sin recopilar datos."}),
]
T = {
 "pt": dict(arq="index.html", lang="pt-BR", titulo="Vareio Tecnologia — apps para organizar a vida",
   desc="A Vareio Tecnologia cria apps para iPhone que ajudam a cuidar da rotina, da alimentação e do dinheiro. Offline, sem conta e sem anúncios.",
   h1="Apps para organizar a vida,", h1b="sem abrir mão da privacidade",
   sub="A Vareio Tecnologia cria aplicativos que ajudam a cuidar da rotina, da alimentação e do dinheiro. Tudo funciona no seu aparelho: sem conta, sem anúncios e sem venda de dados.",
   apps="Nossos apps", site="Conhecer o app", loja="Baixar na App Store", breve="Em breve na App Store",
   pq="Como trabalhamos", p=[("Seus dados são seus", "Os apps funcionam offline e guardam tudo no aparelho ou no seu iCloud. Não pedimos cadastro."),
     ("Sem anúncios", "O que sustenta os apps é a assinatura opcional, não a sua atenção."),
     ("Feito para durar", "Atualizações frequentes e suporte direto com quem desenvolve.")],
   contato="Contato", ctxt="Dúvidas, sugestões ou suporte de qualquer um dos apps:", emp="Empresa"),
 "en": dict(arq="en.html", lang="en", titulo="Vareio Tecnologia — apps to organise your life",
   desc="Vareio Tecnologia builds iPhone apps that help you look after your routine, your nutrition and your money. Offline, no account, no ads.",
   h1="Apps to organise your life,", h1b="without giving up your privacy",
   sub="Vareio Tecnologia builds apps that help you look after your routine, your nutrition and your money. Everything runs on your device: no account, no ads and no selling of data.",
   apps="Our apps", site="About the app", loja="Download on the App Store", breve="Coming soon to the App Store",
   pq="How we work", p=[("Your data is yours", "The apps work offline and keep everything on your device or in your own iCloud. No sign-up."),
     ("No ads", "The apps are funded by an optional subscription, not by your attention."),
     ("Built to last", "Frequent updates and direct support from the people who build them.")],
   contato="Contact", ctxt="Questions, suggestions or support for any of the apps:", emp="Company"),
 "es": dict(arq="es.html", lang="es", titulo="Vareio Tecnologia — apps para organizar tu vida",
   desc="Vareio Tecnologia crea apps para iPhone que ayudan a cuidar la rutina, la alimentación y el dinero. Sin conexión, sin cuenta y sin anuncios.",
   h1="Apps para organizar tu vida,", h1b="sin renunciar a tu privacidad",
   sub="Vareio Tecnologia crea aplicaciones que ayudan a cuidar la rutina, la alimentación y el dinero. Todo funciona en tu dispositivo: sin cuenta, sin anuncios y sin venta de datos.",
   apps="Nuestras apps", site="Conocer la app", loja="Descargar en el App Store", breve="Próximamente en el App Store",
   pq="Cómo trabajamos", p=[("Tus datos son tuyos", "Las apps funcionan sin conexión y guardan todo en tu dispositivo o en tu iCloud. Sin registro."),
     ("Sin anuncios", "Las apps se sostienen con una suscripción opcional, no con tu atención."),
     ("Hechas para durar", "Actualizaciones frecuentes y soporte directo de quienes las desarrollan.")],
   contato="Contacto", ctxt="Dudas, sugerencias o soporte de cualquiera de las apps:", emp="Empresa"),
}
CSS = """
:root{--fundo:#F3F4F8;--cartao:#FFFFFF;--borda:#DFE2EC;--texto:#1A2238;--fraco:#5B6480;--ouro:#0090AD;--ciano:#00B8D9}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--fundo);color:var(--texto);font:17px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
a{color:var(--ouro);text-decoration:none}a:hover{text-decoration:underline}
.wrap{max-width:1040px;margin:0 auto;padding:0 20px}
nav{border-bottom:1px solid var(--borda)}.nav-in{display:flex;align-items:center;gap:18px;height:64px}
.marca{display:block;line-height:0}.marca img{display:block;height:40px;width:auto}
.esp{flex:1}.idi a{color:var(--fraco);font-size:14px;margin-left:12px}.idi a.at{color:var(--texto);font-weight:600}
header{padding:72px 0 48px}
h1{font:700 clamp(32px,6vw,54px)/1.12 "New York",Georgia,serif;margin:0 0 20px}h1 em{font-style:normal;color:var(--ouro)}
.sub{max-width:680px;color:var(--fraco);font-size:19px;margin:0}
h2{font:700 28px/1.2 "New York",Georgia,serif;margin:0 0 22px}
section{padding:36px 0}
.grade{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:18px}
.app{background:var(--cartao);border:1px solid var(--borda);border-radius:20px;padding:24px;display:flex;flex-direction:column}
.app img{width:72px;height:72px;border-radius:17px;display:block;margin-bottom:16px}
.app h3{margin:0;font-size:22px}.tag{color:var(--ouro);font-size:14px;font-weight:600;margin:2px 0 12px}
.app p{color:var(--fraco);margin:0 0 20px;flex:1;font-size:16px}
.acoes{display:flex;flex-wrap:wrap;gap:10px;align-items:center}
.bt{display:inline-block;padding:10px 16px;border-radius:12px;font-weight:600;font-size:15px}
.bt.p{background:var(--texto);color:#fff}.bt.s{border:1px solid var(--borda);color:var(--texto)}
.bt:hover{text-decoration:none;filter:brightness(1.08)}
.breve{color:var(--fraco);font-size:14px}
.pq{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:18px}
.pq div{border-top:2px solid var(--ciano);padding-top:14px}.pq b{display:block;margin-bottom:4px}.pq span{color:var(--fraco);font-size:16px}
footer{border-top:1px solid var(--borda);margin-top:36px;padding:28px 0 44px;color:var(--fraco);font-size:14px}
footer b{color:var(--texto)}
"""
def pagina(idi):
    t = T[idi]; e = html.escape
    cartoes = ""
    for a in APPS:
        site = a["site"] + a["pag"][idi]
        loja = (f'<a class="bt p" href="{a["loja"]}">{e(t["loja"])}</a>' if a["loja"]
                else f'<span class="breve">{e(t["breve"])}</span>')
        cartoes += f'''
    <article class="app" id="{a["id"]}">
      <img src="assets/{a["id"]}.png" alt="" width="72" height="72">
      <h3>{e(a["nome"])}</h3>
      <div class="tag">{e(a["tag"][idi])}</div>
      <p>{e(a["txt"][idi])}</p>
      <div class="acoes">{loja}<a class="bt s" href="{site}">{e(t["site"])}</a></div>
    </article>'''
    pq = "".join(f"<div><b>{e(a)}</b><span>{e(b)}</span></div>" for a, b in t["p"])
    idis = "".join(f'<a href="{T[k]["arq"]}"{" class=at" if k == idi else ""}>{k.upper()}</a>' for k in T)
    return f'''<!doctype html>
<html lang="{t["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(t["titulo"])}</title>
<meta name="description" content="{e(t["desc"])}">
<meta property="og:title" content="{e(t["titulo"])}">
<meta property="og:description" content="{e(t["desc"])}">
<meta property="og:type" content="website">
<link rel="icon" type="image/svg+xml" href="marca/vareio-icone.svg">
<link rel="icon" type="image/png" sizes="32x32" href="marca/png/favicon-32.png">
<link rel="apple-touch-icon" href="marca/png/vareio-icone-180.png">
<meta name="theme-color" content="#F3F4F8">
<style>{CSS}</style>
</head>
<body>
<nav><div class="wrap nav-in">
  <a class="marca" href="{t["arq"]}"><img src="marca/vareio-logo-unido.svg" alt="Vareio Tecnologia" width="149" height="40"></a>
  <span class="esp"></span>
  <span class="idi">{idis}</span>
</div></nav>
<header><div class="wrap">
  <h1>{e(t["h1"])}<br><em>{e(t["h1b"])}</em></h1>
  <p class="sub">{e(t["sub"])}</p>
</div></header>
<main>
<section><div class="wrap">
  <h2>{e(t["apps"])}</h2>
  <div class="grade">{cartoes}
  </div>
</div></section>
<section><div class="wrap">
  <h2>{e(t["pq"])}</h2>
  <div class="pq">{pq}</div>
</div></section>
<section id="contato"><div class="wrap">
  <h2>{e(t["contato"])}</h2>
  <p>{e(t["ctxt"])} <a href="mailto:{EMAIL}">{EMAIL}</a></p>
</div></section>
</main>
<footer><div class="wrap">
  <b>VAREIO TECNOLOGIA LTDA</b> · CNPJ 68.726.002/0001-04 · Brasil<br>
  © 2026 Vareio Tecnologia Ltda.
</div></footer>
</body>
</html>
'''
for k in T:
    open(T[k]["arq"], "w", encoding="utf-8").write(pagina(k))
    print(T[k]["arq"], "ok")
