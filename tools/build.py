# -*- coding: utf-8 -*-
"""Gera as páginas do site (home, Linear Z, Fotona) a partir de blocos compartilhados.
Uso:  python tools/build.py     (na raiz do projeto)
"""
import os, io

import hashlib, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'novo')
def _ver():
    h = hashlib.md5()
    for f in ('assets/css/style.css', 'assets/js/main.js'):
        h.update(open(os.path.join(ROOT, f), 'rb').read())
    return h.hexdigest()[:8]
VER = _ver()

SPRITE = """<svg class="sprite" aria-hidden="true" xmlns="http://www.w3.org/2000/svg"><defs>
<symbol id="i-sparkle" viewBox="0 0 24 24"><path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/><path d="M19 16v4M17 18h4"/></symbol>
<symbol id="i-clock" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></symbol>
<symbol id="i-target" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/></symbol>
<symbol id="i-drop" viewBox="0 0 24 24"><path d="M12 3s6 6.2 6 10.5a6 6 0 01-12 0C6 9.2 12 3 12 3z"/></symbol>
<symbol id="i-heart" viewBox="0 0 24 24"><path d="M12 20s-7-4.4-7-10a4 4 0 017-2.6A4 4 0 0119 10c0 5.6-7 10-7 10z"/></symbol>
<symbol id="i-shield" viewBox="0 0 24 24"><path d="M12 3l8 3v6c0 4.5-3.2 7.8-8 9-4.8-1.2-8-4.5-8-9V6z"/><path d="M9 12l2 2 4-4"/></symbol>
<symbol id="i-leaf" viewBox="0 0 24 24"><path d="M5 19c0-8 5-14 14-14 0 9-6 14-14 14z"/><path d="M5 19c3-5 6-8 10-10"/></symbol>
<symbol id="i-wave" viewBox="0 0 24 24"><path d="M2 12c2-6 4-6 6 0s4 6 6 0 4-6 6 0"/><path d="M2 18h20M2 6h20" opacity=".35"/></symbol>
<symbol id="i-face" viewBox="0 0 24 24"><path d="M12 3c-4 0-6 3-6 7 0 5 3 9 6 11 3-2 6-6 6-11 0-4-2-7-6-7z"/><path d="M9.5 10h.01M14.5 10h.01"/><path d="M9.7 15c1.4 1 3.2 1 4.6 0"/></symbol>
<symbol id="i-layers" viewBox="0 0 24 24"><path d="M12 3l9 5-9 5-9-5z"/><path d="M3 12.5l9 5 9-5"/><path d="M3 17l9 5 9-5" opacity=".5"/></symbol>
<symbol id="i-flask" viewBox="0 0 24 24"><path d="M9 3h6M10 3v6l-5 9a2 2 0 002 3h10a2 2 0 002-3l-5-9V3"/><path d="M7.5 15h9"/></symbol>
<symbol id="i-user" viewBox="0 0 24 24"><circle cx="12" cy="8" r="4"/><path d="M4 21c1-5 4-7 8-7s7 2 8 7"/></symbol>
<symbol id="i-pin" viewBox="0 0 24 24"><path d="M12 21s7-6.2 7-11a7 7 0 00-14 0c0 4.8 7 11 7 11z"/><circle cx="12" cy="10" r="2.5"/></symbol>
<symbol id="i-arrow" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></symbol>
<symbol id="i-check" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M8 12.5l3 3 5-6"/></symbol>
<symbol id="i-star" viewBox="0 0 24 24"><path d="M12 3l2.6 5.6 6 .7-4.5 4.1 1.2 6L12 16.4 6.7 19.4l1.2-6L3.4 9.3l6-.7z"/></symbol>
<symbol id="i-wa" viewBox="0 0 24 24"><path d="M12 2a10 10 0 00-8.6 15.1L2 22l5-1.3A10 10 0 1012 2z" fill="currentColor" stroke="none"/><path d="M8.6 8.2c.2-.3.5-.3.7-.3l.5.1.9 2c.1.2 0 .4-.1.5l-.5.6c-.1.2-.2.3 0 .6a6 6 0 002.7 2.3c.3.1.4.1.6-.1l.7-.8c.2-.2.4-.2.6-.1l1.8.9c.2.1.3.2.3.4 0 .5-.4 1.2-1 1.5-.5.3-1.4.4-3 0a9 9 0 01-4.3-3.5c-.8-1.1-1.3-2.2-1-3.3.1-.6.4-1.3.6-1.4z" fill="#fff" stroke="none"/></symbol>
</defs></svg>"""

def ic(name, cls=""):
    return f'<svg class="ic {cls}" aria-hidden="true"><use href="#i-{name}"/></svg>'

WA_MSG = "Olá! Gostaria de agendar uma avaliação com a Dra. Vanessa Barcellos."

SITE = "https://dravanessabarcellos.com.br/"

def head(P, title, desc, og, extra="", path=""):
    return f"""<!DOCTYPE html>
<html lang="pt-BR" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#5b4543">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:site_name" content="Dra. Vanessa Barcellos — Dermatologia em Campinas">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}assets/img/{og}.webp">
<meta name="geo.region" content="BR-SP">
<meta name="geo.placename" content="Campinas">
<link rel="icon" href="{P}assets/logo/favicon.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;0,600;0,700;1,500;1,600&family=Figtree:ital,wght@0,300;0,400;0,500;0,600;1,400;1,500&family=Pinyon+Script&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{P}assets/css/style.css?v={VER}">
{extra}</head>
<body>
{SPRITE}
<a class="skip" href="#conteudo">Ir para o conteúdo</a>
"""

def header(P, links, msg, home_href):
    nav = "\n      ".join(f'<a href="{h}">{t}</a>' for h, t in links)
    return f"""<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{home_href}" aria-label="Dra. Vanessa Barcellos — início"><img src="{P}assets/logo/logo.webp" width="146" height="56" alt="Vanessa Barcellos — Clínica de Dermatologia"></a>
    <button class="menu-toggle" aria-expanded="false" aria-controls="menu" aria-label="Abrir menu"><span></span></button>
    <nav class="nav" id="menu" aria-label="Principal">
      {nav}
      <a class="btn btn--rose" data-wa data-msg="{msg}" href="#agendar">Agendar</a>
    </nav>
  </div>
</header>
"""

IG_POSTS = [("p/DgxlWCxjfGD", "GHK-Cu e ácido hialurônico"), ("reel/DgvXH3ySy5U", "Glow Celebration"), ("reel/Dgs60vyNAMG", "Ruim, bom e ótimo para cada tipo de pele"),
            ("p/DgqOfYtku7B", "Dermato, me indica?"), ("reel/DgkgRPBNSYn", "Equipe da clínica"), ("p/DgiVbVhkQhB", "Tecnologia para o resultado corporal")]

def instagram(P):
    tiles = "".join(
        f'<a class="ig-tile reveal" href="https://www.instagram.com/dravanessabarcellos/{u}/" target="_blank" rel="noopener" aria-label="Post no Instagram: {t}">'
        f'<img src="{P}assets/img/ig-{i}.webp" loading="lazy" alt="{t}"><span class="ig-ov">{IG_ICON}</span></a>'
        for i, (u, t) in enumerate(IG_POSTS, 1))
    return f"""
<section class="section section--ig" id="instagram">
  <div class="wrap">
    <div class="ig-head reveal">
      <div><span class="eyebrow">Instagram</span><h2>Acompanhe <em>nas redes</em></h2></div>
      <a class="ig-handle" href="https://www.instagram.com/dravanessabarcellos/" target="_blank" rel="noopener">@dravanessabarcellos</a>
    </div>
    <div class="ig-grid">{tiles}</div>
  </div>
</section>
"""

IG_ICON = '<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></svg>'

def footer(P, home_href, links, msg):
    li = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in links)
    return f"""</main>

<footer class="site-footer">
  <div class="wrap">
    <div class="top">
      <div><a class="brand" href="{home_href}"><img src="{P}assets/logo/logo-branca.webp" width="193" height="74" alt="Vanessa Barcellos — Clínica de Dermatologia" loading="lazy"></a></div>
      <div><h4>Navegue</h4><ul>{li}</ul></div>
      <div><h4>Contato</h4><ul><li>Rua Dr. Emílio Ribas, 1187<br>Cambuí · Campinas/SP</li><li><a href="https://www.instagram.com/dravanessabarcellos/" target="_blank" rel="noopener">Instagram @dravanessabarcellos</a></li></ul></div>
    </div>
    <p class="legal">Responsável técnica: Dra. Vanessa Barcellos · Dermatologista · CRM-SP 89154 · RQE 48738. As informações deste site têm caráter educativo e não substituem consulta médica. Indicações, protocolos e resultados variam de pessoa para pessoa e dependem de avaliação individual. © <span data-year>2026</span> Dra. Vanessa Barcellos. Todos os direitos reservados.</p>
  </div>
</footer>

<div class="fab"><a class="btn btn--rose" data-wa data-msg="{msg}" href="#agendar">{ic('wa')} Agendar</a></div>
<script src="{P}assets/js/main.js?v={VER}" defer></script>
</body>
</html>
"""

def btn_wa(msg, label="Agendar avaliação", cls="btn--rose", icon=True):
    i = ic('wa') if icon else ''
    return f'<a class="btn {cls}" data-wa data-msg="{msg}" href="#agendar">{i}{label}</a>'

def steps(items):
    out = ""
    for n, (t, d) in enumerate(items, 1):
        out += f'<div class="step reveal"><span class="n">0{n}</span><h3>{t}</h3><p>{d}</p></div>'
    return f'<div class="steps">{out}</div>'

def faq(items):
    return '<div class="faq reveal">' + "".join(
        f'<details><summary>{q}</summary><div class="answer"><p>{a}</p></div></details>' for q, a in items) + '</div>'

def strip(P, imgs):
    return '<div class="strip reveal">' + "".join(
        f'<figure><img src="{P}assets/img/{f}.webp" width="{w}" height="{h}" loading="lazy" alt="{alt}"></figure>'
        for f, w, h, alt in imgs) + '</div>'

CLINIC_STRIP = [
    ("clinica-02", 1086, 1448, "Recepção da clínica com painel dos serviços"),
    ("clinica-03", 1086, 1448, "Sofá rosé e balcão em madeira ripada"),
    ("clinica-08-detalhe", 1080, 1350, "Detalhe da recepção com flores e livros"),
    ("clinica-04", 1086, 1448, "Equipamentos de tecnologia na recepção"),
    ("dra-07-recepcao-corpo", 1054, 1492, "Dra. Vanessa Barcellos na recepção da clínica"),
]

def cta(msg, h2, lead):
    return f"""<section class="section cta" id="agendar">
  <div class="wrap reveal">
    <span class="eyebrow" style="color:var(--rose-300)">Agende sua avaliação</span>
    <h2>{h2}</h2>
    <p class="lead">{lead}</p>
    <div class="btn-row">{btn_wa(msg, 'Agendar pelo WhatsApp', 'btn--light')}</div>
    <p class="small" style="margin-top:1.8rem;margin-bottom:0;opacity:.75">Rua Dr. Emílio Ribas, 1187 · Cambuí · Campinas/SP</p>
  </div>
</section>"""

def pill(icon, b, s):
    return f'<div class="pill reveal"><span class="ic-wrap">{ic(icon)}</span><div><b>{b}</b><span>{s}</span></div></div>'

def icard(icon, t, d):
    return f'<article class="icard reveal"><span class="ic-wrap">{ic(icon)}</span><h3>{t}</h3><p>{d}</p></article>'

def home_tcard(t):
    c = t["card"]; fit = " tc-ph--contain" if t.get("card_fit") == "contain" else ""
    return (f'<a class="tcard reveal" href="tecnologias/{t["slug"]}/"><div class="tc-ph{fit}"><img src="assets/img/{c[0]}.webp" width="{c[1]}" height="{c[2]}" loading="lazy" alt="{t.get("full", t["name"])}"></div>'
            f'<div class="tc-tx"><span class="tg">{t["tag"]}</span><h3>{t["name"]}</h3><p>{t["short"]}</p><span class="go">Saiba mais {ic("arrow")}</span></div></a>')

def tcard(icon, tag, name, desc, href=None, img=None):
    """Card de tecnologia padronizado: área de foto 4:3 com a imagem centralizada (contain)."""
    if img:
        ph = f'<div class="tc-ph"><img src="{img}" loading="lazy" alt="{name}"></div>'
    else:
        ph = f'<div class="tc-ph tc-ph--ic">{ic(icon)}</div>'
    body = f'<div class="tc-tx"><span class="tg">{tag}</span><h3>{name}</h3><p>{desc}</p>'
    if href:
        return f'<a class="tcard reveal" href="{href}">{ph}{body}<span class="go">Ver a página {ic("arrow")}</span></div></a>'
    return f'<article class="tcard reveal">{ph}{body}</div></article>'

def tframe(img, w, h, word, alt, fill=False):
    """Moldura de tecnologia: painel colorido com o nome na vertical e o aparelho saindo do quadro."""
    cls = "tframe tframe--fill" if fill else "tframe"
    if "-photo" in img: cls += " tframe--blend"  # foto com fundo claro, fundida ao painel
    return (f'<figure class="{cls} reveal"><div class="tframe-bg"><span class="tframe-word" aria-hidden="true">{word}</span></div>'
            f'<img src="{img}" width="{w}" height="{h}" loading="lazy" alt="{alt}"></figure>')

def depoimentos(items, titulo, nota="Nosso compromisso é que você se sinta acolhida, ouvida e no centro de cada decisão sobre o seu cuidado."):
    def card(t, n, d, hidden=False):
        ah = ' aria-hidden="true"' if hidden else ''
        return (f'<figure class="quote"{ah}><span class="stars" aria-label="5 estrelas">★★★★★</span>'
                f'<blockquote>{t}</blockquote><figcaption><b>{n}</b>{f"<span>{d}</span>" if d else ""}</figcaption></figure>')
    a = "".join(card(*it) for it in items)
    b = "".join(card(*it, hidden=True) for it in items)
    return f"""
<section class="section section--dark section--quotes" id="depoimentos">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Depoimentos</span><h2>{titulo}</h2></div>
  </div>
  <div class="marquee reveal" aria-label="Depoimentos de pacientes"><div class="marquee-track">{a}{b}</div></div>
  <div class="wrap"><p class="micro reveal" style="text-align:center;margin-top:28px">{nota}</p></div>
</section>
"""

DEP_CLINICA = [
    ("Espaço maravilhoso, atendimento de qualidade. Fiquei totalmente satisfeita com a Dra. e a clínica.", "Bianca O.", "Paciente"),
    ("Atendimento sempre com muita atenção e educação. A Dra. Vanessa é muito atenciosa, explica com clareza e transmite segurança nos diagnósticos e procedimentos.", "Ricardo S.", "Paciente"),
    ("Atendimento excelente, solucionou meu desafio. Estou muito feliz.", "Taniê C.", "Paciente"),
]
DEP_LINEARZ = [
    ("O que me chamou atenção foi justamente a rapidez. Tenho uma rotina corrida e não queria passar horas fazendo um procedimento. Foi muito rápido e ainda consegui seguir meu dia normalmente.", "Larissa G., 46 anos", "Tratamento: Linear Z"),
    ("Meu rosto já é naturalmente mais fino e eu tinha muito receio de fazer um tratamento que pudesse deixar essa característica ainda mais evidente. Gostei muito da avaliação porque o protocolo foi pensado justamente para preservar meu volume.", "Beatriz M., 41 anos", "Tratamento: Linear Z"),
    ("Eu sempre tive muito medo de fazer ultrassom microfocado por causa do desconforto. Foi uma experiência muito mais confortável do que eu imaginava.", "Isabela N., 34 anos", "Tratamento: Linear Z"),
]

DEP_TODOS = DEP_CLINICA + DEP_LINEARZ

# ---------------------------------------------------------------------------
# DEPOIMENTOS DE EXEMPLO (PROVISÓRIOS): só para a página de demonstração.
# Trocar pelos relatos reais das pacientes, com autorização, antes de publicar
# no domínio. Enquanto houver exemplos, as páginas saem com noindex (não vão para o Google).
# ---------------------------------------------------------------------------
def _ex(trat, *txts):
    return [(t, "Paciente", trat) for t in txts]

DEP_EX = {
    "fotona": _ex("Fotona",
        "Eu estava insegura com laser, mas a Dra. explicou cada etapa antes de começar. Me senti acompanhada do início ao fim.",
        "Gostei de a sessão ter sido pensada para a minha pele, sem pressa. Consegui voltar para a rotina no mesmo dia.",
        "A avaliação foi muito detalhada. Saí entendendo o que ia ser feito e por quê."),
    "melasma": _ex("Melasma",
        "Já tinha tentado de tudo por conta própria. Na consulta entendi o que piorava as minhas manchas e como cuidar no dia a dia.",
        "A Dra. foi muito sincera sobre o melasma ser crônico e montou um plano com acompanhamento. Isso me deu tranquilidade.",
        "Gostei das orientações de rotina e de protetor solar. Hoje sei o que fazer em casa entre as sessões."),
    "ultraformer-mpt": _ex("Ultraformer MPT",
        "Tinha receio do desconforto, mas a equipe me explicou tudo e ajustou o atendimento para mim.",
        "O que mais gostei foi a avaliação do rosto antes de qualquer coisa. Nada foi feito no automático.",
        "Atendimento pontual e muito cuidadoso. Voltei para o trabalho logo depois."),
    "laser-co2-fracionado": _ex("Laser de CO₂",
        "A Dra. foi muito clara sobre os dias de recuperação e me passou todas as orientações por escrito.",
        "Me senti segura porque tudo foi planejado com antecedência, inclusive a data, para não atrapalhar minha agenda.",
        "A equipe acompanhou minha recuperação pelo WhatsApp e respondeu todas as minhas dúvidas."),
    "fios-aptos": _ex("Fios Aptos",
        "Eu tinha medo de ficar artificial. A Dra. conversou muito comigo sobre o que eu queria preservar no meu rosto.",
        "O procedimento foi tranquilo e as orientações do pós foram bem explicadas.",
        "Gostei da honestidade na avaliação. Ela me disse exatamente o que os fios podiam e não podiam fazer."),
    "unyque-pro": _ex("Unyque Pro",
        "As sessões foram confortáveis e encaixaram bem na minha rotina corrida.",
        "A avaliação do corpo foi muito cuidadosa, e o plano foi explicado sessão por sessão.",
        "Ambiente acolhedor e equipe muito atenciosa em todas as visitas."),
    "preenchimentos": _ex("Preenchimento",
        "Meu medo era ficar com o rosto diferente. A Dra. priorizou a naturalidade o tempo todo.",
        "Ela explicou as áreas, o produto e os cuidados depois. Me senti muito segura.",
        "Gostei de a consulta ter sido sem pressa, com espaço para todas as minhas perguntas."),
    "toxina-botulinica": _ex("Toxina botulínica",
        "Queria continuar com as minhas expressões, e a Dra. entendeu isso desde a primeira conversa.",
        "Aplicação rápida, orientações claras e retorno agendado para conferir tudo.",
        "Era a minha primeira vez e fui muito bem acolhida. Ela explicou cada detalhe."),
    "luz-intensa-pulsada": _ex("Luz Intensa Pulsada",
        "A Dra. avaliou minha pele antes e me explicou os cuidados com o sol durante o tratamento.",
        "Sessões rápidas e equipe muito atenciosa. Me senti confortável em todas.",
        "Gostei de entender o porquê de cada etapa. Nada foi feito sem explicação."),
    "laser-acroma": _ex("Laser Acroma",
        "Fui muito bem orientada sobre o número de sessões e o intervalo entre elas.",
        "A Dra. foi cuidadosa com a minha pele sensível e ajustou o tratamento para mim.",
        "Atendimento acolhedor do início ao fim, com retorno para acompanhar."),
    "cmslim": _ex("CMSlim",
        "Faço academia, mas sentia falta de firmeza no abdômen. As sessões foram tranquilas e couberam no meu horário de almoço.",
        "A Dra. explicou que não era para emagrecer, e sim para o tônus. Gostei da sinceridade desde a avaliação.",
        "A sensação das contrações é diferente no começo, mas a equipe ajustou tudo para mim."),
    "perfection-mode": _ex("Perfection Mode",
        "Queria algo sem agulhas para a flacidez do rosto. A sessão foi confortável e voltei ao trabalho no mesmo dia.",
        "A Dra. avaliou o rosto e o abdômen e montou um plano por etapas. Me senti muito bem orientada.",
        "O calor é bem controlado o tempo todo. A equipe perguntava como eu estava a cada etapa."),
    "virtue-rf": _ex("Virtue RF",
        "Tinha medo de manchar com laser, e a Dra. me explicou por que o Virtue RF fazia sentido para a minha pele.",
        "Com o anestésico, a sessão foi tranquila. A vermelhidão durou poucos dias, como ela tinha explicado.",
        "Gostei de receber todas as orientações por escrito para os dias seguintes."),
    "pele-cabelo": _ex("Pele e cabelo",
        "Estava preocupada com a queda de cabelo. A Dra. pediu exames e explicou a causa com calma.",
        "Tratei a minha acne com acompanhamento de perto. Ela sempre ajustou o plano nas consultas de retorno.",
        "Consulta sem pressa, com exame cuidadoso da pele e muita clareza nas orientações."),
}

def dep_pagina(chave):
    """Depoimentos de uma página: os do tratamento primeiro, depois os reais sobre o atendimento."""
    return DEP_EX.get(chave, []) + DEP_CLINICA

def dores(P, img, w, h, alt, eyebrow, titulo, frases, ponte, msg):
    """Identificação: a paciente se reconhece nas próprias palavras."""
    lis = "".join(f'<li class="reveal"><span class="q">“</span>{f}</li>' for f in frases)
    return f"""
<section class="section section--pain" id="voce">
  <div class="wrap split">
    <div class="reveal"><div class="frame" style="max-width:440px;margin-inline:auto"><div class="frame-in" style="aspect-ratio:4/5.2"><img src="{P}assets/img/{img}.webp" width="{w}" height="{h}" loading="lazy" alt="{alt}"></div></div></div>
    <div>
      <div class="reveal"><span class="eyebrow no-line">{eyebrow}</span><h2>{titulo}</h2></div>
      <ul class="pains">{lis}</ul>
      <p class="bridge reveal">{ponte}</p>
      <div class="reveal">{btn_wa(msg, 'Quero ser avaliada')}</div>
    </div>
  </div>
</section>
"""

def virada(titulo, hoje, plano, deco=None, nota="Objetivos definidos em conjunto na avaliação. Os resultados variam de pessoa para pessoa."):
    """Do incômodo de hoje ao que buscamos no plano."""
    a = "".join(f'<li>{ic("arrow")}<span>{t}</span></li>' for t in hoje)
    b = "".join(f'<li>{ic("check")}<span>{t}</span></li>' for t in plano)
    return f"""
<section class="section section--cream{' deco' if deco else ''}"{f' style="--deco:url({deco})"' if deco else ''}>
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">O caminho</span><h2>{titulo}</h2></div>
    <div class="turn">
      <div class="turn-col turn-col--now reveal"><span class="turn-tag">Hoje</span><ul>{a}</ul></div>
      <div class="turn-arrow reveal" aria-hidden="true">{ic("arrow")}</div>
      <div class="turn-col turn-col--plan reveal"><span class="turn-tag">O que buscamos no seu plano</span><ul>{b}</ul></div>
    </div>
    <p class="micro reveal" style="text-align:center;margin-top:24px">{nota}</p>
  </div>
</section>
"""

def pcards(P, items):
    """Cards com foto (imagens de composição). items: (img, posição, etiqueta, título, texto)."""
    W = {"comp-1": (736, 987), "comp-2": (736, 736), "comp-3": (975, 1300), "comp-4": (975, 1300), "comp-5": (735, 916), "comp-6": (736, 1104), "comp-7": (729, 1300), "comp-8": (736, 1104), "comp-9": (735, 753), "comp-10": (736, 919), "comp-11": (404, 721), "comp-12": (731, 1300), "comp-13": (736, 977), "comp-14": (736, 1103), "comp-15": (736, 1108), "comp-16": (736, 1030), "comp-17": (736, 1104), "comp-18": (650, 900), "cabelo-1": (736, 1104), "cabelo-2": (675, 1200), "cabelo-3": (735, 1110)}
    out = []
    for img, pos, tag, t, d in items:
        w, h = W[img]
        out.append(f'<div class="dev dev--static reveal"><div class="ph"><img src="{P}assets/img/{img}.webp" width="{w}" height="{h}" loading="lazy" alt="Imagem ilustrativa" style="object-position:{pos}"><span class="tag">{tag}</span></div><div class="tx"><h3>{t}</h3><p>{d}</p></div></div>')
    return f'<div class="pgrid pgrid--{len(items)}">' + "".join(out) + '</div>'

# ---------------------------------------------------------------------------
# ANTES E DEPOIS: imagens oficiais divulgadas pelos fabricantes (não são pacientes da clínica).
# (arquivo, largura, altura, legenda). labels=False quando a imagem já traz "antes/depois" escrito.
# ---------------------------------------------------------------------------
BA = {
    "cmslim": dict(cols=3, labels=True, items=[("ba-cmslim-1", 900, 900, "Abdômen"), ("ba-cmslim-2", 900, 900, "Abdômen"), ("ba-cmslim-3", 900, 900, "Glúteos")]),
    "laser-co2-fracionado": dict(cols=2, labels=True, items=[("ba-co2-1", 800, 600, "Rosto"), ("ba-co2-2", 800, 600, "Rosto"), ("ba-co2-3", 800, 600, "Região dos olhos"), ("ba-co2-4", 800, 600, "Braço")]),
    "perfection-mode": dict(cols=2, labels=True, items=[("ba-perfection-1", 1008, 500, "Abdômen"), ("ba-perfection-2", 1008, 500, "Região dos olhos"), ("ba-perfection-3", 1008, 500, "Rosto"), ("ba-perfection-4", 1008, 500, "Contorno do rosto"),
                                                         ("ba-perfection-5", 1008, 500, "Abdômen"), ("ba-perfection-6", 1008, 500, "Abdômen"), ("ba-perfection-7", 1008, 500, "Cintura"), ("ba-perfection-8", 1008, 500, "Região dos olhos")]),
    "virtue-rf": dict(cols=2, labels=False, items=[("ba-virtue-1", 988, 411, "Contorno do rosto"), ("ba-virtue-2", 988, 411, "Manchas"), ("ba-virtue-3", 988, 411, "Pálpebras"), ("ba-virtue-4", 988, 411, "Linhas ao redor dos olhos")]),
    "fotona": dict(cols=2, labels=True, items=[("ba-fotona-1", 1008, 760, "Rosto"), ("ba-fotona-2", 1008, 760, "Rosto"), ("ba-fotona-3", 1008, 760, "Perfil do rosto"), ("ba-fotona-4", 1008, 760, "Perfil do rosto")]),
    "fios-aptos": dict(cols=2, labels=True, items=[("ba-aptos-1", 1008, 500, "Rosto"), ("ba-aptos-2", 1008, 500, "Rosto"), ("ba-aptos-3", 1008, 500, "Rosto"), ("ba-aptos-4", 1008, 500, "Rosto")]),
    "unyque-pro": dict(cols=2, labels=True, items=[("ba-unyque-1", 1008, 500, "Costas"), ("ba-unyque-2", 1008, 500, "Abdômen"), ("ba-unyque-3", 1008, 500, "Abdômen"), ("ba-unyque-4", 1008, 500, "Coxa e glúteo")]),
    "linear-z": dict(cols=1, labels=True, items=[("ba-linearz-1", 1172, 500, "Contorno do rosto e mandíbula")]),
    "laser-acroma": dict(cols=2, labels=True, items=[("ba-acroma-1", 1008, 500, "Manchas no rosto"), ("ba-acroma-2", 1008, 500, "Manchas nas mãos")]),
}

BA_CARROSSEL = 5  # a partir de quantos pares a seção vira carrossel lateral

def antes_depois(P, chave, nome):
    """Seção de antes e depois com as imagens do fabricante; a mesma na página institucional e na LP."""
    b = BA.get(chave)
    if not b: return ""
    lab = '<span class="ba-tag ba-tag--a">Antes</span><span class="ba-tag ba-tag--d">Depois</span>' if b["labels"] else ""
    car = len(b["items"]) >= BA_CARROSSEL
    cards = "".join(f'<figure class="ba{"" if car else " reveal"}"><div class="ba-img"><img src="{P}assets/img/{f}.webp" width="{w}" height="{h}" loading="lazy" alt="Antes e depois com {nome}: {c.lower()} (imagem do fabricante)">{lab}</div><figcaption>{c}</figcaption></figure>'
                    for f, w, h, c in b["items"])
    return f"""
<section class="section section--rose" id="antes-depois">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Antes e depois</span><h2>Imagens oficiais <em>do fabricante</em></h2><p class="lead">Exemplos divulgados pelo fabricante do {nome}, para você conhecer o tipo de resposta que a tecnologia pode trazer.</p></div>
    {f'<div class="ba-car reveal" data-ba-car><button class="ba-arrow ba-arrow--prev" type="button" aria-label="Imagem anterior">&#8249;</button><div class="ba-track" tabindex="0" aria-label="Imagens de antes e depois, role para os lados">{cards}</div><button class="ba-arrow ba-arrow--next" type="button" aria-label="Próxima imagem">&#8250;</button></div><p class="ba-hint micro">Arraste para o lado para ver mais</p>' if car else f'<div class="ba-grid ba-grid--{b["cols"]}">{cards}</div>'}
    <p class="micro ba-note reveal">Imagens divulgadas pelo fabricante, de pacientes tratados fora desta clínica. Os resultados variam de pessoa para pessoa e dependem de avaliação médica.</p>
  </div>
</section>
"""

def tick(t):
    return f'<li>{ic("check")}<span>{t}</span></li>'

def write(path, html):
    full = os.path.normpath(os.path.join(ROOT, path))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with io.open(full, 'w', encoding='utf8', newline='\n') as f:
        if any(DEP_EX.values()) and 'name="robots"' not in html:
            html = html.replace('<meta name="viewport"', '<meta name="robots" content="noindex, nofollow">\n<meta name="viewport"', 1)
        f.write(html)
    print('ok', path, len(html))

# =====================================================================
# HOME
# =====================================================================
def home():
    P = ""
    msg = WA_MSG
    links = [("#tecnologias", "Tecnologias"), ("#tratamentos", "Tratamentos"), ("#dra", "A Dra."), ("#clinica", "Clínica"), ("#duvidas", "Dúvidas")]
    services = json.dumps([{"@type": "MedicalProcedure", "name": t.get("full", t["name"]), "url": SITE + "tecnologias/" + t["slug"] + "/"} for t in TECHS], ensure_ascii=False)
    h = head(P, "Dermatologista em Campinas | Dra. Vanessa Barcellos — Dermatologia estética e longevidade",
             "Dermatologista em Campinas, no Cambuí: dermatologia clínica, estética e regenerativa, com Linear Z, Fotona, laser de CO₂ Neoxel, Virtue RF, CMSlim, luz intensa pulsada e mais. Avaliação individual com a Dra. Vanessa Barcellos.",
             "hero-dra", path="", extra=f"""<script type="application/ld+json">
{{"@context": "https://schema.org", "@graph": [{{"@type": ["MedicalClinic", "MedicalBusiness"], "@id": "https://dravanessabarcellos.com.br/#clinica", "name": "Clínica Dra. Vanessa Barcellos — Dermatologia", "url": "https://dravanessabarcellos.com.br/", "image": "https://dravanessabarcellos.com.br/assets/img/hero-dra.webp", "medicalSpecialty": "Dermatology", "address": {{"@type": "PostalAddress", "streetAddress": "Rua Dr. Emílio Ribas, 1187", "addressLocality": "Campinas", "addressRegion": "SP", "addressCountry": "BR", "postalCode": ""}}, "areaServed": [{{"@type": "City", "name": "Campinas"}}, {{"@type": "AdministrativeArea", "name": "Região Metropolitana de Campinas"}}], "sameAs": ["https://www.instagram.com/dravanessabarcellos/"], "employee": {{"@id": "https://dravanessabarcellos.com.br/#dra"}}, "availableService": {services}}}, {{"@type": "Physician", "@id": "https://dravanessabarcellos.com.br/#dra", "name": "Dra. Vanessa Barcellos", "medicalSpecialty": "Dermatology", "identifier": "CRM-SP 89154", "worksFor": {{"@id": "https://dravanessabarcellos.com.br/#clinica"}}, "address": {{"@type": "PostalAddress", "addressLocality": "Campinas", "addressRegion": "SP", "addressCountry": "BR"}}}}]}}
</script>
""")
    h += header(P, links, msg, "#topo")
    h += f"""
<main id="conteudo">

<section class="hero hero--photo" id="topo">
  <div class="hero-photo"><img src="assets/img/hero-dra.webp" srcset="assets/img/hero-dra-sm.webp 800w, assets/img/hero-dra.webp 1414w" sizes="(max-width: 1100px) 100vw, 56vw" width="1414" height="2000" alt="Dra. Vanessa Barcellos, dermatologista" fetchpriority="high"></div>
  <div class="wrap">
    <div class="reveal">
      <span class="eyebrow">Dermatologia &amp; Longevidade</span>
      <h1>Uma pele saudável hoje <em>e ao longo da vida.</em></h1>
      <h2 class="hero-sub">Dermatologista em Campinas: dermatologia estética, clínica e regenerativa, com foco em longevidade.</h2>
      <div class="btn-row">{btn_wa(msg)}<a class="btn btn--ghost" href="#tecnologias">Conhecer as tecnologias</a></div>
    </div>
  </div>
</section>

<div class="wrap">
  <div class="pills">
    {pill('layers', 'Estética regenerativa', 'foco da clínica')}
    {pill('target', 'Avaliação individual', 'antes de qualquer protocolo')}
    {pill('star', 'Fellow AAD', 'American Academy of Dermatology')}
    {pill('heart', 'Naturalidade', 'respeito à sua identidade')}
  </div>
</div>
{dores("", "dra-01-branco", 1080, 1350, "Retrato da Dra. Vanessa Barcellos", "Você se reconhece?", "Você cuida da pele, mas o espelho <em>não acompanha.</em>",
  ["Me olho no espelho e pareço mais cansada do que me sinto.", "Já tentei vários cremes e nada muda de verdade.", "Tenho medo de ficar artificial, com cara de procedimento.", "Não sei por onde começar, nem em quem confiar."],
  "Não é só impressão. A pele muda com o tempo e merece um cuidado que <em>entenda você.</em>", msg)}
{virada("Do incômodo de hoje a uma pele <em>que se parece com você</em>",
  ["Manchas e textura irregular", "Firmeza que já não é a mesma", "Cuidados sem direção clara", "Receio de procedimentos"],
  ["Pele com mais viço e uniformidade", "Estímulo do colágeno, com naturalidade", "Um plano claro, feito para você", "A segurança de uma avaliação médica"], deco="../img/comp-7.webp")}


<section class="section">
  <div class="wrap split">
    <div class="collage reveal">
      <div class="rounded a"><img src="assets/img/dra-06-recepcao.webp" srcset="assets/img/dra-06-recepcao-sm.webp 640w, assets/img/dra-06-recepcao.webp 1131w" sizes="(max-width: 860px) 70vw, 380px" width="1131" height="1600" loading="lazy" alt="Dra. Vanessa Barcellos na recepção da clínica" style="object-position:center 30%"></div>
      <div class="rounded b"><img src="assets/img/clinica-08-detalhe-sm.webp" width="640" height="800" loading="lazy" alt="Detalhe da recepção da clínica"></div>
    </div>
    <div class="reveal">
      <span class="eyebrow no-line">Nossa abordagem</span>
      <h2>Resultado bonito é o que <em>ninguém percebe</em> que foi feito.</h2>
      <p class="lead">Dermatologia integrativa, tratamentos internos e tecnologias avançadas para prevenir o envelhecimento precoce de forma global.</p>
      <ul class="ticks">
        {tick('<b>Humanizado:</b> a pessoa no centro de cada conduta')}
        {tick('<b>Natural:</b> respeito à harmonia de cada rosto')}
        {tick('<b>Seguro:</b> indicações criteriosas, baseadas na ciência')}
      </ul>
      <a class="btn btn--ghost" href="#dra">Conheça a Dra. Vanessa</a>
    </div>
  </div>
</section>

<section class="section section--cream" id="tecnologias">
  <div class="wrap">
    <div class="head reveal">
      <span class="eyebrow">Tecnologias</span>
      <h2>Tecnologias em dermatologia estética <em>em Campinas</em></h2>
      <p class="lead">As tecnologias da clínica no Cambuí, em Campinas, escolhidas caso a caso na avaliação.</p>
    </div>
    <div class="grid tech-grid tech-grid--5 tech-grid--12">{"".join(home_tcard(t) for t in TECHS)}</div>
    <a class="derm-band reveal" href="pele-e-cabelo/">
      <div class="ph"><img src="assets/img/pele-cabelo.webp" width="1600" height="1200" loading="lazy" alt="Pele saudável e luminosa" style="object-position:center 35%"></div>
      <div class="tx"><span class="tg">Dermatologia clínica</span><h3>Pele e cabelo</h3><p>Acne, rosácea, melasma, queda de cabelo e outras condições da pele e do couro cabeludo, com diagnóstico cuidadoso.</p><span class="go">Conhecer {ic("arrow")}</span></div>
    </a>
    <p class="micro reveal" style="text-align:center;margin-top:28px">Toda indicação depende de avaliação médica individual. Resultados variam de pessoa para pessoa.</p>
  </div>
</section>

<section class="section section--rose" id="tratamentos">
  <div class="wrap split">
    <div class="reveal">
      <span class="eyebrow no-line">Tratamentos</span>
      <h2>Cuidado completo para a sua <em>pele e longevidade</em></h2>
      <div class="acc" style="margin-top:2rem">
        <details open><summary>{ic('sparkle')} Rejuvenescimento e firmeza</summary><div class="body"><span>Linear Z</span><span>Fotona</span><span>Unyque Pro</span><span>Perfection Mode</span><span>Virtue RF</span><span>Fios Aptos</span><span>Bioestimuladores de colágeno</span></div></details>
        <details><summary>{ic('drop')} Manchas e qualidade da pele</summary><div class="body"><span>Laser CO₂ Neoxel</span><span>Luz Intensa Pulsada (LIP)</span><span>Laser Acroma</span><span>Peeling químico</span><span>Microagulhamento</span><span>Melasma</span><span>Cicatrizes de acne</span></div></details>
        <details><summary>{ic('face')} Injetáveis</summary><div class="body"><span>Botox (toxina botulínica)</span><span>Preenchimentos</span><span>Harmonização facial</span><span>Ácido poli-L-láctico</span></div></details>
        <details><summary>{ic('flask')} Longevidade</summary><div class="body"><span>Soroterapia</span><span>Dermatologia integrativa</span><span>Prevenção do envelhecimento</span></div></details>
        <details><summary>{ic('shield')} Dermatologia clínica</summary><div class="body"><span>Acne</span><span>Rosácea</span><span>Queda de cabelo</span><span>Dermatites</span><span>Prevenção do câncer de pele</span></div></details>
      </div>
    </div>
    <div class="reveal"><div class="frame" style="max-width:460px;margin-inline:auto"><div class="frame-in" style="aspect-ratio:4/5.2"><img src="assets/img/dra-09-atendimento.webp" srcset="assets/img/dra-09-atendimento-sm.webp 640w, assets/img/dra-09-atendimento.webp 1080w" sizes="(max-width: 860px) 80vw, 460px" width="1080" height="1350" loading="lazy" alt="Dra. Vanessa Barcellos em atendimento"></div></div></div>
  </div>
</section>

<section class="section section--cream" id="dra">
  <div class="wrap split split--rev">
    <div class="reveal"><div class="collage-img"><img src="assets/img/dra-colagem.webp" srcset="assets/img/dra-colagem-sm.webp 700w, assets/img/dra-colagem.webp 1400w" sizes="(max-width: 860px) 90vw, 520px" width="1400" height="1960" loading="lazy" alt="Dra. Vanessa Barcellos"></div></div>
    <div class="reveal">
      <span class="eyebrow no-line">Sua médica</span>
      <h2>Dra. Vanessa <em>Barcellos</em></h2>
      <p class="lead">Dermatologista em Campinas, com foco em estética regenerativa e rejuvenescimento natural.</p>
      <ul class="ticks">
        {tick('Graduada em Medicina pela PUC Campinas')}
        {tick('Residência em Clínica Médica e em Dermatologia')}
        {tick('Título de especialista pela SBD e pela AMB (2001)')}
        {tick('Fellow da American Academy of Dermatology')}
      </ul>
      {btn_wa(msg, 'Agendar avaliação')}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Como funciona</span><h2>Primeiro entender. <em>Depois indicar.</em></h2></div>
    {steps([("Conversa", "Você conta o que quer melhorar. Não precisa chegar com um tratamento em mente."), ("Avaliação", "Análise da pele, da estrutura facial e do histórico."), ("Plano", "Indicação das tecnologias, com cada etapa explicada."), ("Acompanhamento", "Orientações e reavaliação para ajustar o plano.")])}
  </div>
</section>

<section class="section section--rose" id="clinica">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">A clínica</span><h2>Um espaço pensado para o seu <em>conforto</em></h2></div>
    {strip(P, CLINIC_STRIP)}
  </div>
</section>

<section class="section" id="equipe">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Equipe</span><h2>Cuidado <em>multidisciplinar</em></h2></div>
    <div class="team reveal">
      <div><span class="ic-wrap">{ic('user')}</span><p style="margin:0"><b>Dra. Vanessa Barcellos</b><span>Dermatologista · CRM-SP 89154 · RQE 48738</span></p></div>
      <div><span class="ic-wrap">{ic('sparkle')}</span><p style="margin:0"><b>Ingrid Baptistella</b><span>Dermatologia avançada · CRM-SP 229486</span></p></div>
      <div><span class="ic-wrap">{ic('heart')}</span><p style="margin:0"><b>Marys Freschi</b><span>Fisioterapia · Crefito 133809-F</span></p></div>
      <div><span class="ic-wrap">{ic('leaf')}</span><p style="margin:0"><b>Dra. Stella Herrmann</b><span>Nutricionista · CRN3 19597</span></p></div>
    </div>
  </div>
</section>

{depoimentos(DEP_TODOS, "O que dizem sobre o <em>atendimento</em>")}
<section class="section section--cream deco deco--left" id="duvidas" style="--deco:url(../img/comp-9.webp)">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Perguntas frequentes</span><h2>Dúvidas antes da <em>primeira consulta</em></h2></div>
    {faq([("Preciso saber qual tratamento quero?", "Não. Na avaliação, a Dra. Vanessa analisa suas queixas e monta um plano personalizado."),
          ("Os procedimentos doem?", "A sensibilidade varia de pessoa para pessoa e conforme a tecnologia. Quando indicado, usamos anestesia tópica e outras medidas de conforto."),
          ("Quando vejo resultado?", "Depende do protocolo e da resposta de cada organismo. Alguns efeitos são rápidos, outros evoluem ao longo de semanas. Os resultados variam de pessoa para pessoa."),
          ("Posso tratar mais de uma queixa no mesmo dia?", "Em muitos casos, sim. A combinação é avaliada na consulta, respeitando os limites do seu corpo."),
          ("A clínica atende homens?", "Sim. Homens e mulheres são bem-vindos.")])}
  </div>
</section>

{cta(msg, 'Vamos conversar sobre o <em>seu momento?</em>', 'Fale com a equipe pelo WhatsApp e agende a sua avaliação.')}

<section class="section" id="contato">
  <div class="wrap">
    <div class="loc reveal">
      <div class="tx">
        <span class="eyebrow no-line">Onde estamos</span>
        <h2 style="font-size:clamp(1.9rem,3.4vw,2.6rem)">No coração do <em>Cambuí</em></h2>
        <div class="row">{ic('pin')}<span>Rua Dr. Emílio Ribas, 1187<br>Cambuí · Campinas/SP</span></div>
        <div class="row">{ic('sparkle')}<span><a href="https://www.instagram.com/dravanessabarcellos/" target="_blank" rel="noopener">@dravanessabarcellos</a></span></div>
        <div style="margin-top:10px">{btn_wa(msg, 'Agendar')}</div>
      </div>
      <iframe title="Mapa: Clínica Dra. Vanessa Barcellos, Cambuí, Campinas" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q=Rua+Dr.+Em%C3%ADlio+Ribas,+1187,+Cambu%C3%AD,+Campinas&amp;output=embed"></iframe>
    </div>
  </div>
</section>
"""
    h += instagram(P)
    h += footer(P, "#topo", [("linear-z/", "Linear Z"), ("fotona/", "Fotona"), ("#tratamentos", "Tratamentos"), ("#dra", "A Dra."), ("#clinica", "Clínica")], msg)
    write("index.html", h)

# =====================================================================
# LINEAR Z
# =====================================================================
DIAGRAM = """<svg viewBox="0 0 520 400" role="img" aria-label="Ilustração esquemática de camadas da pele e foco do ultrassom microfocado">
  <rect x="150" y="0" width="220" height="30" rx="15" fill="#5b4543"/>
  <text x="260" y="20" text-anchor="middle" font-family="Figtree,sans-serif" font-size="13" letter-spacing="3" fill="#f3e5e1">PONTEIRA</text>
  <rect x="40" y="46" width="440" height="34" fill="#f3d9cc"/>
  <rect x="40" y="80" width="440" height="86" fill="#ecc5b9"/>
  <rect x="40" y="166" width="440" height="96" fill="#f7e6d3"/>
  <rect x="40" y="262" width="440" height="70" fill="#cfa5a5"/>
  <g fill="none" stroke="#8a5a5e" stroke-width="1.2" stroke-dasharray="4 5" opacity=".8">
    <path d="M200 30L255 126M320 30L265 126"/>
    <path d="M170 30L240 206M350 30L280 206"/>
    <path d="M140 30L228 296M380 30L292 296"/>
  </g>
  <g fill="#8a5a5e"><rect x="238" y="122" width="44" height="6" rx="3"/><rect x="222" y="202" width="76" height="6" rx="3"/><rect x="208" y="292" width="104" height="6" rx="3"/></g>
  <g font-family="Figtree,sans-serif" font-size="16" font-weight="500" fill="#5b4543">
    <text x="54" y="69">Epiderme</text>
    <text x="54" y="112">Derme e colágeno</text>
    <text x="54" y="200">Camada de gordura</text>
    <text x="54" y="300">Sustentação (SMAS)</text>
  </g>
</svg>"""

def linearz():
    P = "../"
    msg = "Olá! Tenho interesse no Linear Z e gostaria de agendar uma avaliação com a Dra. Vanessa Barcellos."
    links = [("#como-atua", "Como atua"), ("#para-quem", "Para quem"), ("#antes-depois", "Antes e depois"), ("#duvidas", "Dúvidas"), ("../", "Site principal")]
    h = head(P, "Linear Z em Campinas | Nova geração do ultrassom microfocado — Dra. Vanessa Barcellos",
             "Linear Z em Campinas: ultrassom microfocado para flacidez facial, com precisão, rapidez e preservação do volume natural do rosto. Avaliação com a Dra. Vanessa Barcellos, dermatologista em Campinas.",
             "dra-04-rosa", path="linear-z/")
    h += header(P, links, msg, "../")
    h += f"""
<main id="conteudo">

<section class="hero hero--photo hero--lp">
  <div class="hero-photo"><img src="{P}assets/img/dra-04-rosa.webp" srcset="{P}assets/img/dra-04-rosa-sm.webp 640w, {P}assets/img/dra-04-rosa.webp 1080w" sizes="(max-width: 1100px) 100vw, 56vw" width="1080" height="1350" alt="Dra. Vanessa Barcellos em seu consultório" fetchpriority="high"></div>
  <div class="wrap">
    <div class="reveal">
      <span class="eyebrow">Linear Z · Ultrassom microfocado</span>
      <h1>A nova geração do <em>ultrassom microfocado</em> em Campinas.</h1>
      <p class="lead">Conheça o Linear Z. Se você já ouviu falar de Ultraformer, ele é da mesma família de tecnologia, em uma geração pensada para precisão, conforto e preservação do volume do rosto.</p>
      <div class="btn-row">{btn_wa(msg)}<a class="btn btn--ghost" href="#aparelho">Conhecer o aparelho</a></div>
    </div>
  </div>
</section>

<div class="wrap">
  <div class="pills">
    {pill('heart', 'Conforto', 'experiência mais confortável')}
    {pill('clock', 'Rapidez', 'protocolos ágeis')}
    {pill('target', 'Precisão', 'ação por região')}
    {pill('layers', 'Volume', 'colágeno e gordura modulados')}
  </div>
</div>


<section class="section" id="aparelho">
  <div class="wrap split">
    {tframe(P + "assets/img/tc-linearz.webp", 471, 1131, "Linear Z", "Aparelho Linear Z, da Jeisys")}
    <div class="reveal">
      <span class="eyebrow no-line">Linear Z</span>
      <h2>Conheça o <em>Linear Z</em></h2>
      <p class="lead">Ultrassom microfocado de nova geração, desenvolvido pela Jeisys.</p>
      <ul class="ticks">
        {tick('Energia focada em diferentes profundidades da pele')}
        {tick('Estímulo de colágeno para mais firmeza')}
        {tick('Ação modulada para preservar o volume do rosto')}
      </ul>
      {btn_wa(msg, 'Quero uma avaliação')}
    </div>
  </div>
</section>
{dores(P, "comp-6", 736, 1104, "Imagem ilustrativa", "Você se reconhece?", "A flacidez chega <em>em silêncio.</em>",
  ["Meu rosto perdeu definição, principalmente no contorno.", "Tenho receio de sentir dor no ultrassom.", "Meu rosto já é fino e não quero perder volume.", "Minha rotina não tem espaço para longas recuperações."],
  "Cada uma dessas preocupações é levada em conta <em>no seu plano.</em>", msg)}
{virada("Firmeza de volta, <em>sem abrir mão de você</em>",
  ["Contorno menos definido", "Medo de desconforto", "Receio de afinar o rosto", "Pouco tempo na agenda"],
  ["Estímulo de colágeno para mais firmeza", "Uma sessão pensada para o conforto", "Ação modulada para preservar o volume", "Protocolos ágeis, que cabem na rotina"], deco="../img/comp-4.webp")}


<section class="section" id="como-atua">
  <div class="wrap split">
    <div class="reveal">
      <span class="eyebrow no-line">O diferencial</span>
      <h2>Tratar a flacidez sem <em>perder volume.</em></h2>
      <p class="lead">O Linear Z permite modular a ação sobre colágeno e gordura, com mais controle durante o tratamento.</p>
      <ul class="ticks">
        {tick('Ação em camadas profundas, sem cortes')}
        {tick('Personalizado para rostos mais finos')}
        {tick('Direcionado a cada região e necessidade')}
      </ul>
      {btn_wa(msg, 'Quero uma avaliação')}
    </div>
    <figure class="diagram reveal" style="margin:0">
      {DIAGRAM}
      <figcaption>Ilustração esquemática. A profundidade e a aplicação são definidas pela médica.</figcaption>
    </figure>
  </div>
</section>

<section class="section section--dark">
  <div class="wrap split split--rev">
    <div class="reveal"><div class="frame" style="max-width:460px;margin-inline:auto"><div class="frame-in" style="aspect-ratio:4/5.2"><img src="{P}assets/img/dra-09-atendimento.webp" srcset="{P}assets/img/dra-09-atendimento-sm.webp 640w, {P}assets/img/dra-09-atendimento.webp 1080w" sizes="(max-width: 860px) 80vw, 460px" width="1080" height="1350" loading="lazy" alt="Dra. Vanessa Barcellos em atendimento"></div></div></div>
    <div class="reveal">
      <span class="eyebrow no-line">Como a Dra. Vanessa trata</span>
      <h2>Um cuidado que começa <em>antes do procedimento.</em></h2>
      <div class="grid" style="margin-top:1.8rem">
        {icard('user', 'Avaliação', 'Grau de flacidez, estrutura facial e expectativas.')}
        {icard('sparkle', 'Personalização', 'Estratégia ajustada ao seu rosto.')}
      </div>
    </div>
  </div>
</section>

<section class="section" id="para-quem">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Para quem pode ser indicado</span><h2>Um plano desenhado para <em>o seu rosto</em></h2></div>
    {pcards(P, [("comp-14", "center 30%", "Firmeza", "Perda de firmeza", "Para quem percebe o rosto menos sustentado."),
                ("comp-1", "center 25%", "Volume", "Rosto mais fino", "Quando preservar o volume é prioridade."),
                ("comp-15", "center 30%", "Agenda", "Rotina corrida", "Protocolos ágeis, que cabem na agenda."),
                ("comp-5", "center 40%", "Conforto", "Receio de desconforto", "A sessão é pensada para ser confortável.")])}
    <p class="aviso reveal">Nem toda pessoa tem indicação para o procedimento. Contraindicações e alternativas são discutidas na avaliação.</p>
  </div>
</section>
{antes_depois(P, "linear-z", "Linear Z")}

<section class="section section--cream deco" id="consulta" style="--deco:url(../img/comp-11.webp)">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Passo a passo</span><h2>Do primeiro contato ao <em>acompanhamento</em></h2></div>
    {steps([("Avaliação", "Grau de flacidez, estrutura facial e necessidades."), ("Planejamento", "Expectativas alinhadas e regiões definidas."), ("Procedimento", "Ultrassom aplicado conforme o plano."), ("Pós-tratamento", "Orientações de cuidados e acompanhamento.")])}
  </div>
</section>

<section class="section section--rose">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Onde acontece</span><h2>Um espaço criado para o seu <em>bem-estar</em></h2></div>
    {strip(P, CLINIC_STRIP)}
  </div>
</section>

{depoimentos(DEP_LINEARZ + DEP_CLINICA, "Quem já fez o Linear Z <em>conta como foi</em>")}
<section class="section deco deco--left" id="duvidas" style="--deco:url(../img/comp-3.webp)">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Perguntas frequentes</span><h2>Dúvidas sobre o <em>Linear Z</em></h2></div>
    {faq([("O que é o ultrassom microfocado?", "É uma tecnologia que emite energia de ultrassom de forma focalizada em camadas profundas da pele, com o objetivo de estimular o colágeno e melhorar a firmeza. A indicação e a profundidade são definidas pela médica."),
          ("O Linear Z dói?", "A tecnologia foi desenvolvida para oferecer mais conforto, mas a sensibilidade é individual. Na consulta, a Dra. Vanessa explica o que esperar e as medidas de conforto disponíveis."),
          ("Quanto tempo dura a sessão?", "Os protocolos são pensados para serem ágeis. O tempo exato depende das regiões tratadas e é informado na avaliação."),
          ("Quando vejo os resultados?", "A resposta do colágeno é gradual e varia de pessoa para pessoa. Não há garantia de resultado — as expectativas são alinhadas desde a avaliação."),
          ("Linear Z e Ultraformer são a mesma coisa?", "Os dois são aparelhos de ultrassom microfocado, de fabricantes diferentes. O Linear Z permite ajustar o formato e a profundidade da energia, inclusive para preservar o volume do rosto. A escolha da tecnologia é feita na avaliação."),
          ("Serve para quem tem o rosto mais fino?", "O Linear Z permite modular a ação sobre colágeno e gordura, um ponto importante para quem quer preservar o volume. A indicação é sempre definida após avaliação médica.")])}
  </div>
</section>

{cta(msg, 'Recupere a firmeza <em>sem perder a naturalidade.</em>', 'Converse com a equipe pelo WhatsApp e escolha o melhor horário para a sua avaliação.')}
"""
    h += instagram(P)
    h += footer(P, "../", [("../", "Site principal"), ("../fotona/", "Fotona"), ("#duvidas", "Dúvidas")], msg)
    write("linear-z/index.html", h)

# =====================================================================
# FOTONA
# =====================================================================
def fotona():
    P = "../"
    msg = "Olá! Tenho interesse no laser Fotona e gostaria de agendar uma avaliação com a Dra. Vanessa Barcellos."
    links = [("#equipamento", "O laser"), ("#frentes", "Tratamentos"), ("#antes-depois", "Antes e depois"), ("#duvidas", "Dúvidas"), ("../", "Site principal")]
    h = head(P, "Laser Fotona em Campinas | Firmeza e qualidade da pele — Dra. Vanessa Barcellos",
             "Laser Fotona em Campinas: protocolos personalizados para firmeza, qualidade da pele e Fotona íntimo. Avaliação com a Dra. Vanessa Barcellos, dermatologista no Cambuí.",
             "dra-02-vinho", path="fotona/")
    h += header(P, links, msg, "../")
    h += f"""
<main id="conteudo">

<section class="hero hero--photo hero--lp">
  <div class="hero-photo"><img src="{P}assets/img/dra-02-vinho.webp" srcset="{P}assets/img/dra-02-vinho-sm.webp 640w, {P}assets/img/dra-02-vinho.webp 1080w" sizes="(max-width: 1100px) 100vw, 56vw" width="1080" height="1350" alt="Retrato da Dra. Vanessa Barcellos" fetchpriority="high"></div>
  <div class="wrap">
    <div class="reveal">
      <span class="eyebrow">Fotona · Laser de alta performance</span>
      <h1>Uma pele mais firme, com <em>naturalidade.</em></h1>
      <p class="lead">Laser que estimula o colágeno e melhora a qualidade da pele, em protocolos personalizados.</p>
      <div class="btn-row">{btn_wa(msg)}<a class="btn btn--ghost" href="#frentes">Ver tratamentos</a></div>
    </div>
  </div>
</section>

<div class="wrap">
  <div class="pills">
    {pill('layers', 'Firmeza e contorno', 'colágeno em foco')}
    {pill('sparkle', 'Qualidade da pele', 'textura, poros e viço')}
    {pill('drop', 'Renovação', 'estímulo à regeneração')}
    {pill('heart', 'Fotona íntimo', 'saúde e estética íntima')}
  </div>
</div>


<section class="section" id="equipamento">
  <div class="wrap split">
    {tframe(P + "assets/img/tc-fotona-photo.webp", 480, 640, "Fotona", "Plataforma de laser Fotona")}
    <div class="reveal">
      <span class="eyebrow no-line">Na clínica</span>
      <h2>Conheça a <em>Fotona SP Dynamis</em></h2>
      <p class="lead">Uma plataforma de laser de alta performance, conduzida pela Dra. Vanessa em cada etapa.</p>
      <ul class="ticks">
        {tick('Protocolo ajustado ao tipo de pele e à queixa')}
        {tick('Combinável com outras tecnologias, quando indicado')}
        {tick('Orientações claras antes e depois de cada sessão')}
      </ul>
      {btn_wa(msg, 'Quero uma avaliação')}
    </div>
  </div>
</section>
{dores(P, "comp-10", 736, 919, "Imagem ilustrativa", "Você se reconhece?", "“Não era pra estar <em>assim ainda.</em>”",
  ["Algo mudou, e já não me sinto tão jovem quanto antes.", "Mesmo com cuidados diários, não vejo diferença.", "Minha pele perdeu viço, textura e firmeza.", "Me olho no espelho e não me reconheço."],
  "Existe um caminho, com a avaliação e o <em>protocolo certos.</em>", msg)}
{virada("Uma pele que volta a <em>refletir como você se sente</em>",
  ["Pele com menos firmeza", "Textura e poros aparentes", "Viço que se perdeu", "Cuidados sem resposta clara"],
  ["Estímulo de colágeno em camadas profundas", "Foco na textura e na qualidade da pele", "Protocolo individual, sem receita pronta", "Acompanhamento a cada etapa"], deco="../img/comp-1.webp")}


<section class="section" id="frentes">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Frentes de tratamento</span><h2>Um laser, <em>protocolos diferentes</em></h2><p class="lead">O ideal depende do seu tipo de pele, da sua queixa e do seu momento.</p></div>
    {pcards(P, [("comp-3", "center 30%", "Rosto e pescoço", "Firmeza e contorno", "Estímulo de colágeno para sustentação, com foco em preservar os traços."),
                ("comp-7", "center 30%", "Pele", "Qualidade da pele", "Abordagem para textura, poros e viço, ao longo do tempo."),
                ("comp-8", "center 40%", "Sigilo e acolhimento", "Fotona íntimo", "Tecnologia aplicada à saúde e à estética íntima, com indicação em consulta.")])}
    <p class="aviso reveal">Cada frente tem indicações e contraindicações próprias. A Dra. Vanessa explica, na avaliação, o que é adequado ao seu caso.</p>
  </div>
</section>
{antes_depois(P, "fotona", "Fotona")}

<section class="section deco" style="--deco:url(../img/comp-2.webp)">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Entenda a flacidez</span><h2>Não é só a superfície. É a <em>estrutura</em> da pele.</h2><p class="lead">Com o tempo, a pele tende a perder alguns elementos importantes de sustentação.</p></div>
    <div class="grid grid--4">
      {icard('layers', 'Colágeno', 'A base da firmeza da pele.')}
      {icard('wave', 'Elastina', 'Responsável pela elasticidade.')}
      {icard('face', 'Sustentação', 'Estrutura que mantém o contorno.')}
      {icard('drop', 'Hidratação', 'Viço e maciez da superfície.')}
    </div>
  </div>
</section>

<section class="section section--dark" id="consulta">
  <div class="wrap split split--rev">
    <div class="reveal"><div class="frame" style="max-width:460px;margin-inline:auto"><div class="frame-in" style="aspect-ratio:4/5.2"><img src="{P}assets/img/dra-05-bege.webp" srcset="{P}assets/img/dra-05-bege-sm.webp 640w, {P}assets/img/dra-05-bege.webp 1122w" sizes="(max-width: 860px) 80vw, 460px" width="1122" height="1402" loading="lazy" alt="Dra. Vanessa Barcellos no consultório"></div></div></div>
    <div class="reveal">
      <span class="eyebrow no-line">Tratamento personalizado</span>
      <h2>Não é protocolo de prateleira. É <em>o seu plano.</em></h2>
      <ul class="ticks">
        {tick('Avaliação do tipo de pele, da queixa e do histórico')}
        {tick('Escolha do modo e da intensidade conforme a sua necessidade')}
        {tick('Acompanhamento após cada etapa')}
      </ul>
      {btn_wa(msg, 'Agendar avaliação', 'btn--light')}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Passo a passo</span><h2>Primeiro entender. <em>Depois indicar.</em></h2></div>
    {steps([("Agende", "Fale com a equipe pelo WhatsApp e escolha o horário."), ("Avaliação", "A Dra. Vanessa analisa sua pele e ouve sua queixa."), ("Plano", "Protocolo, número de sessões e cuidados definidos."), ("Acompanhamento", "Reavaliação para ajustar o plano.")])}
  </div>
</section>

<section class="section section--rose">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Onde acontece</span><h2>Tecnologia em um espaço <em>acolhedor</em></h2></div>
    {strip(P, CLINIC_STRIP)}
  </div>
</section>

{depoimentos(dep_pagina("fotona"), "Quem já fez o Fotona <em>conta como foi</em>")}
<section class="section deco deco--left" id="duvidas" style="--deco:url(../img/comp-6.webp)">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Perguntas frequentes</span><h2>Dúvidas sobre a <em>Fotona</em></h2></div>
    {faq([("O que é a Fotona?", "É uma plataforma de laser de alta performance usada em dermatologia e estética. Conforme o modo e o protocolo, pode ser aplicada para melhorar a qualidade da pele e estimular o colágeno."),
          ("Para quem é indicada?", "Para quem busca melhorar firmeza, textura e viço, entre outras indicações. Só a avaliação médica confirma se a Fotona é adequada para você."),
          ("Dói? Tem recuperação?", "A sensibilidade e o tempo de recuperação variam conforme o protocolo e a pessoa. Na consulta, a Dra. Vanessa explica o que esperar."),
          ("Quantas sessões são necessárias?", "O número de sessões e o intervalo são definidos no plano individual, conforme sua queixa e a resposta da sua pele."),
          ("O que é o Fotona íntimo?", "É a aplicação da tecnologia na região íntima, com indicações específicas. O atendimento é sigiloso e a indicação é definida em consulta.")])}
  </div>
</section>

{cta(msg, 'Você não precisa mudar quem é. Só <em>cuidar do que sente.</em>', 'Converse com a equipe pelo WhatsApp e agende a sua avaliação com a Dra. Vanessa.')}
"""
    h += instagram(P)
    h += footer(P, "../", [("../", "Site principal"), ("../linear-z/", "Linear Z"), ("#duvidas", "Dúvidas")], msg)
    write("fotona/index.html", h)

def melasma():
    P = "../"
    msg = "Olá! Tenho interesse no tratamento de melasma e manchas e gostaria de agendar uma avaliação com a Dra. Vanessa Barcellos."
    links = [("#tecnologia", "Tecnologia"), ("#manchas", "Tipos de mancha"), ("#antes-depois", "Antes e depois"), ("#duvidas", "Dúvidas"), ("../", "Site principal")]
    h = head(P, "Tratamento de melasma e manchas em Campinas | Dermatologista Dra. Vanessa Barcellos",
             "Tratamento de melasma e manchas na pele em Campinas: diagnóstico dermatológico, Laser Acroma, Luz Intensa Pulsada e plano individual. Avaliação com a Dra. Vanessa Barcellos, no Cambuí.",
             "dra-03-creme", path="melasma-e-manchas/")
    h += header(P, links, msg, "../")
    h += f"""
<main id="conteudo">

<section class="hero hero--photo hero--lp">
  <div class="hero-photo"><img src="{P}assets/img/dra-03-creme.webp" srcset="{P}assets/img/dra-03-creme-sm.webp 512w, {P}assets/img/dra-03-creme.webp 1080w" sizes="(max-width: 1100px) 100vw, 56vw" width="1080" height="1350" alt="Retrato da Dra. Vanessa Barcellos" fetchpriority="high"></div>
  <div class="wrap">
    <div class="reveal">
      <span class="eyebrow">Melasma e manchas na pele</span>
      <h1>Tratamento de melasma e manchas <em>em Campinas.</em></h1>
      <p class="lead">Diagnóstico dermatológico primeiro, tecnologia depois. Um plano para a origem da sua mancha, e não só para a superfície.</p>
      <div class="btn-row">{btn_wa(msg)}<a class="btn btn--ghost" href="#manchas">Tipos de mancha</a></div>
    </div>
  </div>
</section>

<div class="wrap">
  <div class="pills">
    {pill('target', 'Diagnóstico', 'tipo e profundidade da mancha')}
    {pill('leaf', 'Laser Acroma', 'pulsos voltados ao pigmento')}
    {pill('star', 'Luz Intensa Pulsada', 'manchas de sol e melanose')}
    {pill('shield', 'Controle', 'sol, hormônios e barreira da pele')}
  </div>
</div>

<section class="section" id="tecnologia">
  <div class="wrap split">
    {tframe(P + "assets/img/tc-acroma.webp", 495, 1200, "Acroma", "Laser Acroma")}
    <div class="reveal">
      <span class="eyebrow no-line">Na clínica</span>
      <h2>Conheça o <em>Laser Acroma</em></h2>
      <p class="lead">Laser de pulsos ultracurtos, voltado ao pigmento, usado no controle de manchas e do melasma. Quando indicado, é combinado à Luz Intensa Pulsada.</p>
      <ul class="ticks">
        {tick('Pulsos rápidos, com pouco aquecimento ao redor do pigmento')}
        {tick('Parâmetros ajustados ao seu tipo de pele')}
        {tick('Combinado a ativos e fotoproteção no plano')}
      </ul>
      {btn_wa(msg, 'Quero uma avaliação')}
    </div>
  </div>
</section>
{dores(P, "comp-9", 735, 753, "Imagem ilustrativa", "Você se reconhece?", "“Já tentei de tudo, e a mancha <em>sempre volta.</em>”",
  ["Não saio de casa sem base ou corretivo.", "Os cremes clareiam por um tempo, depois volta tudo.", "Depois da gravidez, as manchas não foram mais embora.", "Evito o sol, e mesmo assim a mancha escurece."],
  "Clarear a mancha não é o mesmo que <em>tratar a causa.</em>", msg)}
{virada("Uma pele mais <em>uniforme</em>, com controle de verdade",
  ["Manchas que voltam após o tratamento", "Cremes que só agem na superfície", "Gatilhos que ninguém investigou", "Medo de piorar a mancha"],
  ["Diagnóstico do tipo e da profundidade da mancha", "Tecnologia escolhida para o seu tipo de pele", "Controle de sol, hormônios e barreira da pele", "Manutenção acompanhada ao longo do tempo"], deco="../img/comp-7.webp")}

<section class="section" id="manchas">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">O que tratamos</span><h2>Cada mancha tem uma <em>origem diferente</em></h2><p class="lead">Por isso o tratamento certo começa pelo diagnóstico.</p></div>
    {pcards(P, [("comp-1", "center 25%", "Rosto", "Melasma", "Manchas acastanhadas e simétricas no rosto, ligadas a hormônios, calor e sol."),
                ("comp-8", "center 40%", "Sol", "Manchas solares", "Surgem do sol acumulado ao longo dos anos, no rosto, colo e mãos."),
                ("comp-16", "center 30%", "Hormônios", "Manchas hormonais", "Aparecem com gravidez, anticoncepcional ou oscilações hormonais."),
                ("comp-17", "center 30%", "Pele", "Pós-inflamatória", "Manchas que ficam depois de acne, feridas ou irritações da pele.")])}
  </div>
</section>
{antes_depois(P, "laser-acroma", "Laser Acroma")}

<section class="section deco" style="--deco:url(../img/comp-6.webp)">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">A abordagem completa</span><h2>Quatro pilares para uma <em>pele uniforme</em></h2><p class="lead">A mancha só fica sob controle quando a causa também é tratada.</p></div>
    <div class="grid grid--4">
      {icard('target', 'Diagnóstico', 'Tipo, profundidade e gatilhos da mancha, antes de qualquer procedimento.')}
      {icard('leaf', 'Tecnologia', 'Laser Acroma, Luz Intensa Pulsada ou combinação, conforme a pele.')}
      {icard('shield', 'Controle', 'Fotoproteção, estímulo hormonal e barreira da pele em foco.')}
      {icard('clock', 'Acompanhamento', 'Manutenção para preservar a melhora e ajustar o plano.')}
    </div>
  </div>
</section>

<section class="section section--dark" id="consulta">
  <div class="wrap split split--rev">
    <div class="reveal"><div class="frame" style="max-width:460px;margin-inline:auto"><div class="frame-in" style="aspect-ratio:1054/1492"><img src="{P}assets/img/dra-06-recepcao.webp" srcset="{P}assets/img/dra-06-recepcao-sm.webp 452w, {P}assets/img/dra-06-recepcao.webp 1054w" sizes="(max-width: 860px) 80vw, 460px" width="1054" height="1492" loading="lazy" alt="Dra. Vanessa Barcellos na clínica"></div></div></div>
    <div class="reveal">
      <span class="eyebrow no-line">Tratamento personalizado</span>
      <h2>Não é protocolo de prateleira. É <em>o seu plano.</em></h2>
      <ul class="ticks">
        {tick('Avaliação da mancha, do tipo de pele e do histórico')}
        {tick('Combinação de tecnologia, ativos e fotoproteção')}
        {tick('Reavaliações para ajustar o plano')}
      </ul>
      {btn_wa(msg, 'Agendar avaliação', 'btn--light')}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Passo a passo</span><h2>Primeiro entender. <em>Depois indicar.</em></h2></div>
    {steps([("Agende", "Fale com a equipe pelo WhatsApp e escolha o horário."), ("Avaliação", "A Dra. Vanessa analisa a mancha e os seus gatilhos."), ("Plano", "Tecnologia, sessões, ativos e cuidados definidos."), ("Manutenção", "Acompanhamento para manter a pele sob controle.")])}
  </div>
</section>

<section class="section section--rose">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Onde acontece</span><h2>Tecnologia em um espaço <em>acolhedor</em></h2></div>
    {strip(P, CLINIC_STRIP)}
  </div>
</section>

{depoimentos(dep_pagina("melasma"), "Quem trata as manchas <em>conta como foi</em>")}
<section class="section deco deco--left" id="duvidas" style="--deco:url(../img/comp-11.webp)">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Perguntas frequentes</span><h2>Dúvidas sobre <em>melasma e manchas</em></h2></div>
    {faq([("Melasma tem cura?", "O melasma é uma condição crônica: tende a voltar com sol, calor e hormônios. O tratamento busca controlar e clarear as manchas, com manutenção ao longo do tempo."),
          ("Laser piora o melasma?", "Depende do tipo de laser e dos parâmetros. Por isso a escolha da tecnologia e da intensidade é feita pela dermatologista, depois da avaliação da sua pele."),
          ("Qual a diferença entre Laser Acroma e Luz Intensa Pulsada?", "O Acroma é um laser de pulsos ultracurtos voltado ao pigmento. A Luz Intensa Pulsada é uma luz de amplo espectro, usada sobretudo em manchas de sol e melanose. A indicação depende do tipo de mancha."),
          ("Quantas sessões são necessárias?", "O número de sessões e o intervalo variam conforme a mancha e a resposta da pele, e são definidos no plano individual."),
          ("Posso tratar no verão?", "Alguns tratamentos podem ser feitos o ano todo, com fotoproteção rigorosa. Na consulta, a Dra. Vanessa indica o melhor momento para cada etapa.")])}
  </div>
</section>

{cta(msg, 'Sua pele pode voltar a ser <em>leve de olhar.</em>', 'Converse com a equipe pelo WhatsApp e agende a sua avaliação com a Dra. Vanessa.')}
"""
    h += instagram(P)
    h += footer(P, "../", [("../", "Site principal"), ("../fotona/", "Fotona"), ("#duvidas", "Dúvidas")], msg)
    write("melasma-e-manchas/index.html", h)


def ultraformer():
    P = "../"
    msg = "Olá! Tenho interesse no Ultraformer MPT e gostaria de agendar uma avaliação com a Dra. Vanessa Barcellos."
    links = [("#aparelho", "O aparelho"), ("#areas", "Áreas"), ("#consulta", "A consulta"), ("#duvidas", "Dúvidas"), ("../", "Site principal")]
    h = head(P, "Ultraformer MPT em Campinas | Ultrassom microfocado — Dra. Vanessa Barcellos",
             "Ultraformer MPT em Campinas: ultrassom micro e macrofocado para firmeza e contorno do rosto e do corpo, sem cortes. Avaliação com a dermatologista Dra. Vanessa Barcellos, no Cambuí.",
             "dra-01-branco", path="ultraformer-mpt/")
    h += header(P, links, msg, "../")
    h += f"""
<main id="conteudo">

<section class="hero hero--photo hero--lp">
  <div class="hero-photo"><img src="{P}assets/img/dra-01-branco.webp" srcset="{P}assets/img/dra-01-branco-sm.webp 512w, {P}assets/img/dra-01-branco.webp 1080w" sizes="(max-width: 1100px) 100vw, 56vw" width="1080" height="1350" alt="Retrato da Dra. Vanessa Barcellos" fetchpriority="high"></div>
  <div class="wrap">
    <div class="reveal">
      <span class="eyebrow">Ultrassom microfocado</span>
      <h1>Ultraformer MPT <em>em Campinas.</em></h1>
      <p class="lead">Firmeza e contorno do rosto e do corpo com ultrassom micro e macrofocado, sem cortes e sem afastamento, com indicação da dermatologista.</p>
      <div class="btn-row">{btn_wa(msg)}<a class="btn btn--ghost" href="#aparelho">Conhecer o aparelho</a></div>
    </div>
  </div>
</section>

<div class="wrap">
  <div class="pills">
    {pill('layers', 'Camadas definidas', 'energia na profundidade certa')}
    {pill('face', 'Rosto e corpo', 'ponteiras para cada região')}
    {pill('clock', 'Sem afastamento', 'rotina retomada no mesmo dia')}
    {pill('shield', 'Avaliação médica', 'indicação feita pela dermatologista')}
  </div>
</div>

<section class="section" id="aparelho">
  <div class="wrap split">
    {tframe(P + "assets/img/tc-ultra-photo.webp", 682, 1300, "MPT", "Aparelho Ultraformer MPT")}
    <div class="reveal">
      <span class="eyebrow no-line">Na clínica</span>
      <h2>Conheça o <em>Ultraformer MPT</em></h2>
      <p class="lead">A geração mais recente da linha Ultraformer, da coreana Classys. O ultrassom é concentrado em pontos de calor, em camadas definidas da pele e da sustentação, sem atingir a superfície.</p>
      <ul class="ticks">
        {tick('Ponteiras de profundidades diferentes para cada camada')}
        {tick('Estímulo gradual de colágeno ao longo das semanas')}
        {tick('Protocolos para rosto, pescoço e corpo')}
      </ul>
      {btn_wa(msg, 'Quero uma avaliação')}
    </div>
  </div>
</section>
{dores(P, "comp-2", 736, 736, "Imagem ilustrativa", "Você se reconhece?", "“Meu rosto está perdendo <em>a definição.</em>”",
  ["O contorno da mandíbula já não é o mesmo.", "Não tenho tempo para uma recuperação longa.", "Não quero cirurgia, mas quero cuidar da firmeza.", "Tenho medo de ficar com aparência artificial."],
  "Firmeza não se resolve na superfície: <em>começa nas camadas.</em>", msg)}
{virada("Mais firmeza, <em>sem mudar quem você é</em>",
  ["Contorno menos definido", "Pouco tempo para se afastar da rotina", "Receio de resultado artificial", "Dúvida sobre qual tecnologia escolher"],
  ["Energia nas camadas que dão sustentação", "Cuidado sem cortes e sem afastamento", "Plano que preserva a sua naturalidade", "Indicação médica entre as tecnologias da clínica"], deco="../img/comp-4.webp")}

<section class="section" id="areas">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Onde pode ser indicado</span><h2>Áreas que o <em>Ultraformer</em> trata</h2><p class="lead">A indicação depende da avaliação da sua pele e da sua queixa.</p></div>
    {pcards(P, [("comp-3", "center 30%", "Rosto", "Rosto", "Flacidez, contorno da mandíbula e região dos olhos."),
                ("comp-11", "center 40%", "Pescoço", "Pescoço e papada", "Firmeza da pele do pescoço e definição do contorno."),
                ("comp-12", "center 45%", "Colo", "Colo", "Qualidade e firmeza de uma área muito exposta ao sol."),
                ("comp-18", "center 40%", "Corpo", "Corpo", "Flacidez corporal e gordura localizada, com ponteiras próprias.")])}
  </div>
</section>

<section class="section section--cream deco" style="--deco:url(../img/comp-2.webp)">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Como atua</span><h2>Do ultrassom ao <em>colágeno novo</em></h2><p class="lead">Um processo gradual, que acontece por dentro da pele.</p></div>
    <div class="grid grid--4">
      {icard('target', 'Foco', 'O ultrassom é concentrado em pontos, na profundidade escolhida.')}
      {icard('wave', 'Calor', 'Pequenos pontos de calor contraem os tecidos de sustentação.')}
      {icard('leaf', 'Estímulo', 'A pele responde produzindo colágeno ao longo das semanas.')}
      {icard('clock', 'Evolução', 'A mudança é gradual, avaliada nas consultas de retorno.')}
    </div>
  </div>
</section>

<section class="section section--dark" id="consulta">
  <div class="wrap split split--rev">
    <div class="reveal"><div class="frame" style="max-width:460px;margin-inline:auto"><div class="frame-in" style="aspect-ratio:1054/1492"><img src="{P}assets/img/dra-06-recepcao.webp" srcset="{P}assets/img/dra-06-recepcao-sm.webp 452w, {P}assets/img/dra-06-recepcao.webp 1054w" sizes="(max-width: 860px) 80vw, 460px" width="1054" height="1492" loading="lazy" alt="Dra. Vanessa Barcellos na clínica"></div></div></div>
    <div class="reveal">
      <span class="eyebrow no-line">Tratamento personalizado</span>
      <h2>A tecnologia certa para <em>a sua pele.</em></h2>
      <ul class="ticks">
        {tick('Avaliação da flacidez, da espessura da pele e do contorno')}
        {tick('Escolha entre Ultraformer, Linear Z ou combinação')}
        {tick('Retornos para acompanhar a resposta do colágeno')}
      </ul>
      {btn_wa(msg, 'Agendar avaliação', 'btn--light')}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Passo a passo</span><h2>Primeiro entender. <em>Depois indicar.</em></h2></div>
    {steps([("Agende", "Fale com a equipe pelo WhatsApp e escolha o horário."), ("Avaliação", "A Dra. Vanessa analisa a pele, a firmeza e o contorno."), ("Sessão", "Aplicação com as ponteiras indicadas para cada área."), ("Retorno", "Acompanhamento da evolução ao longo dos meses.")])}
  </div>
</section>

<section class="section section--rose">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Onde acontece</span><h2>Tecnologia em um espaço <em>acolhedor</em></h2></div>
    {strip(P, CLINIC_STRIP)}
  </div>
</section>

{depoimentos(dep_pagina("ultraformer-mpt"), "Quem já fez o Ultraformer <em>conta como foi</em>")}
<section class="section deco deco--left" id="duvidas" style="--deco:url(../img/comp-11.webp)">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Perguntas frequentes</span><h2>Dúvidas sobre o <em>Ultraformer MPT</em></h2></div>
    {faq([("O que significa MPT?", "Refere-se à tecnologia de pulsos micro e macrofocados do aparelho, que permite entregar energia em pontos ou em linhas densas."),
          ("Dói?", "A sensação é de calor e pontadas, e varia de pessoa para pessoa e de área para área. Podem ser usadas medidas de conforto durante a sessão."),
          ("Quando aparecem as mudanças?", "A resposta do colágeno é gradual, ao longo de semanas a meses, e varia de pessoa para pessoa."),
          ("Quantas sessões são necessárias?", "No rosto, em geral uma sessão, com reavaliação. No corpo, podem ser indicadas sessões em série. O plano é definido na consulta."),
          ("Ultraformer e Linear Z são a mesma coisa?", "Os dois usam ultrassom microfocado, de fabricantes diferentes, com ponteiras e modos próprios. A clínica tem os dois, e a escolha é feita pela dermatologista conforme a sua pele.")])}
  </div>
</section>

{cta(msg, 'Firmeza com <em>naturalidade</em> começa na avaliação.', 'Converse com a equipe pelo WhatsApp e agende a sua avaliação com a Dra. Vanessa.')}
"""
    h += instagram(P)
    h += footer(P, "../", [("../", "Site principal"), ("../linear-z/", "Linear Z"), ("#duvidas", "Dúvidas")], msg)
    write("ultraformer-mpt/index.html", h)


def laser_co2():
    P = "../"
    msg = "Olá! Tenho interesse no Laser de CO₂ fracionado e gostaria de agendar uma avaliação com a Dra. Vanessa Barcellos."
    links = [("#aparelho", "O laser"), ("#indicacoes", "Indicações"), ("#recuperacao", "Recuperação"), ("#duvidas", "Dúvidas"), ("../", "Site principal")]
    h = head(P, "Laser de CO₂ fracionado em Campinas | Cicatrizes de acne e textura — Dra. Vanessa Barcellos",
             "Laser de CO₂ fracionado em Campinas para cicatrizes de acne, textura irregular, poros e rugas finas. Avaliação com a dermatologista Dra. Vanessa Barcellos, no Cambuí.",
             "dra-05-bege", path="laser-co2/")
    h += header(P, links, msg, "../")
    h += f"""
<main id="conteudo">

<section class="hero hero--photo hero--lp">
  <div class="hero-photo"><img src="{P}assets/img/dra-05-bege.webp" srcset="{P}assets/img/dra-05-bege-sm.webp 512w, {P}assets/img/dra-05-bege.webp 1122w" sizes="(max-width: 1100px) 100vw, 56vw" width="1122" height="1402" alt="Retrato da Dra. Vanessa Barcellos" fetchpriority="high"></div>
  <div class="wrap">
    <div class="reveal">
      <span class="eyebrow">Laser de CO₂ fracionado</span>
      <h1>Renovação da textura da pele <em>em Campinas.</em></h1>
      <p class="lead">Laser de CO₂ fracionado para cicatrizes de acne, poros e textura irregular, com indicação criteriosa e recuperação planejada pela dermatologista.</p>
      <div class="btn-row">{btn_wa(msg)}<a class="btn btn--ghost" href="#aparelho">Conhecer o laser</a></div>
    </div>
  </div>
</section>

<div class="wrap">
  <div class="pills">
    {pill('layers', 'Textura', 'renovação de microzonas da pele')}
    {pill('sparkle', 'Cicatrizes', 'marcas de acne e irregularidades')}
    {pill('leaf', 'Colágeno', 'remodelação ao longo dos meses')}
    {pill('shield', 'Critério médico', 'intensidade ajustada a cada pele')}
  </div>
</div>

<section class="section" id="aparelho">
  <div class="wrap split">
    {tframe(P + "assets/img/tc-neoxel-photo.webp", 389, 1300, "CO₂", "Laser de CO₂ fracionado Neoxel")}
    <div class="reveal">
      <span class="eyebrow no-line">Na clínica</span>
      <h2>Conheça o <em>Laser de CO₂</em></h2>
      <p class="lead">A clínica usa o CO₂ Neoxel, laser de CO₂ fracionado. Ele cria microcolunas de renovação na pele e preserva áreas íntegras entre elas, o que ajuda a regeneração.</p>
      <ul class="ticks">
        {tick('Profundidade e intensidade ajustadas a cada caso')}
        {tick('Estímulo de colágeno que continua após a sessão')}
        {tick('Preparo e cuidados planejados antes do procedimento')}
      </ul>
      {btn_wa(msg, 'Quero uma avaliação')}
    </div>
  </div>
</section>
{dores(P, "comp-7", 729, 1300, "Imagem ilustrativa", "Você se reconhece?", "“As marcas de acne ainda <em>me incomodam.</em>”",
  ["A acne passou, mas as cicatrizes ficaram.", "A maquiagem não esconde a textura da pele.", "Os poros parecem cada vez mais aparentes.", "Tenho medo de manchar ou de uma recuperação difícil."],
  "Algumas marcas vão além da superfície, e <em>o tratamento também precisa ir.</em>", msg)}
{virada("Uma pele mais <em>lisa e uniforme</em>, com planejamento",
  ["Cicatrizes de acne e marcas", "Textura irregular e poros", "Medo de manchas", "Dúvida sobre a recuperação"],
  ["Renovação da textura em profundidade", "Estímulo de colágeno ao longo dos meses", "Preparo da pele para reduzir riscos", "Recuperação explicada e planejada antes"], deco="../img/comp-5.webp")}

<section class="section" id="indicacoes">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">O que pode ser tratado</span><h2>Quando o <em>CO₂</em> pode ser indicado</h2><p class="lead">A indicação depende do tipo de pele, da queixa e do momento de vida.</p></div>
    {pcards(P, [("comp-9", "center 30%", "Acne", "Cicatrizes de acne", "Marcas deprimidas e irregulares que ficaram depois da acne."),
                ("comp-16", "center 30%", "Textura", "Textura e poros", "Pele com relevo irregular e poros aparentes."),
                ("comp-15", "center 30%", "Linhas", "Rugas finas", "Linhas finas e moderadas, como ao redor dos olhos e da boca."),
                ("comp-6", "center 25%", "Cicatrizes", "Outras cicatrizes", "Algumas cicatrizes cirúrgicas ou de lesões antigas.")])}
  </div>
</section>
{antes_depois(P, "laser-co2-fracionado", "CO₂ Neoxel")}

<section class="section section--cream deco" id="recuperacao" style="--deco:url(../img/comp-1.webp)">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Antes, durante e depois</span><h2>Uma recuperação <em>planejada</em></h2><p class="lead">O CO₂ é um dos tratamentos mais intensos de renovação da pele, por isso cada etapa é combinada antes.</p></div>
    <div class="grid grid--4">
      {icard('shield', 'Preparo', 'Cuidados com a pele e com o sol nas semanas anteriores.')}
      {icard('drop', 'Sessão', 'Com anestésico tópico; pode haver ardor durante e logo depois.')}
      {icard('heart', 'Primeiros dias', 'Vermelhidão e descamação por cerca de 5 a 10 dias, em geral.')}
      {icard('clock', 'Evolução', 'A remodelação do colágeno continua por alguns meses.')}
    </div>
  </div>
</section>

<section class="section section--dark" id="consulta">
  <div class="wrap split split--rev">
    <div class="reveal"><div class="frame" style="max-width:460px;margin-inline:auto"><div class="frame-in" style="aspect-ratio:1131/1600"><img src="{P}assets/img/dra-12-cortina.webp" srcset="{P}assets/img/dra-12-cortina-sm.webp 452w, {P}assets/img/dra-12-cortina.webp 1131w" sizes="(max-width: 860px) 80vw, 460px" width="1131" height="1600" loading="lazy" alt="Dra. Vanessa Barcellos"></div></div></div>
    <div class="reveal">
      <span class="eyebrow no-line">Tratamento personalizado</span>
      <h2>Intensidade certa para <em>a sua pele.</em></h2>
      <ul class="ticks">
        {tick('Avaliação do tipo de pele, das cicatrizes e do risco de manchas')}
        {tick('Escolha entre CO₂ ou outra tecnologia, quando for melhor')}
        {tick('Escolha do melhor momento, longe de sol intenso')}
      </ul>
      {btn_wa(msg, 'Agendar avaliação', 'btn--light')}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Passo a passo</span><h2>Primeiro entender. <em>Depois indicar.</em></h2></div>
    {steps([("Agende", "Fale com a equipe pelo WhatsApp e escolha o horário."), ("Avaliação", "A Dra. Vanessa analisa a pele e define se o CO₂ é indicado."), ("Preparo", "Cuidados e data da sessão planejados com antecedência."), ("Retorno", "Acompanhamento da recuperação e da evolução.")])}
  </div>
</section>

<section class="section section--rose">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Onde acontece</span><h2>Tecnologia em um espaço <em>acolhedor</em></h2></div>
    {strip(P, CLINIC_STRIP)}
  </div>
</section>

{depoimentos(dep_pagina("laser-co2-fracionado"), "Quem já fez o laser de CO₂ <em>conta como foi</em>")}
<section class="section deco deco--left" id="duvidas" style="--deco:url(../img/comp-11.webp)">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Perguntas frequentes</span><h2>Dúvidas sobre o <em>Laser de CO₂</em></h2></div>
    {faq([("Preciso me afastar das atividades?", "Em geral, sim, por alguns dias. Vermelhidão e descamação costumam durar de 5 a 10 dias, e a data da sessão é planejada com antecedência."),
          ("Dói?", "É usado anestésico tópico. Pode haver ardor durante a sessão e logo depois, que diminui nas horas seguintes."),
          ("Quantas sessões são necessárias?", "Em geral de 1 a 3 sessões, com intervalo de 1 a 3 meses. O número depende da pele e da queixa, e é definido no plano."),
          ("O CO₂ pode manchar a pele?", "Existe esse risco, sobretudo em peles mais morenas ou bronzeadas. Por isso a indicação, o preparo da pele e a fotoproteção são definidos pela dermatologista."),
          ("Quem não pode fazer?", "Não é indicado, por exemplo, com pele bronzeada, uso recente de isotretinoína, herpes ativo, tendência a queloide ou durante a gestação. A avaliação confirma cada caso.")])}
  </div>
</section>

{cta(msg, 'Uma pele com <em>nova textura</em> começa na avaliação.', 'Converse com a equipe pelo WhatsApp e agende a sua avaliação com a Dra. Vanessa.')}
"""
    h += instagram(P)
    h += footer(P, "../", [("../", "Site principal"), ("../melasma-e-manchas/", "Melasma e manchas"), ("#duvidas", "Dúvidas")], msg)
    write("laser-co2/index.html", h)


def fios_aptos():
    P = "../"
    msg = "Olá! Tenho interesse nos fios de sustentação Aptos e gostaria de agendar uma avaliação com a Dra. Vanessa Barcellos."
    links = [("#fios", "Os fios"), ("#areas", "Áreas"), ("#antes-depois", "Antes e depois"), ("#duvidas", "Dúvidas"), ("../", "Site principal")]
    h = head(P, "Fios de sustentação Aptos em Campinas | Dermatologista Dra. Vanessa Barcellos",
             "Fios de sustentação Aptos em Campinas: fios absorvíveis para suporte do contorno do rosto e estímulo de colágeno, sem cirurgia. Avaliação com a dermatologista Dra. Vanessa Barcellos, no Cambuí.",
             "dra-12-cortina", path="fios-aptos/")
    h += header(P, links, msg, "../")
    h += f"""
<main id="conteudo">

<section class="hero hero--photo hero--lp">
  <div class="hero-photo"><img src="{P}assets/img/dra-12-cortina.webp" style="--t:.14" srcset="{P}assets/img/dra-12-cortina-sm.webp 452w, {P}assets/img/dra-12-cortina.webp 1131w" sizes="(max-width: 1100px) 100vw, 56vw" width="1131" height="1600" alt="Retrato da Dra. Vanessa Barcellos" fetchpriority="high"></div>
  <div class="wrap">
    <div class="reveal">
      <span class="eyebrow">Fios de sustentação</span>
      <h1>Fios Aptos <em>em Campinas.</em></h1>
      <p class="lead">Suporte ao contorno do rosto com fios absorvíveis, sem cirurgia, planejado pela dermatologista para preservar as suas expressões.</p>
      <div class="btn-row">{btn_wa(msg)}<a class="btn btn--ghost" href="#fios">Conhecer os fios</a></div>
    </div>
  </div>
</section>

<div class="wrap">
  <div class="pills">
    {pill('layers', 'Sustentação', 'suporte aos tecidos do rosto')}
    {pill('leaf', 'Colágeno', 'estímulo ao redor do fio')}
    {pill('clock', 'Recuperação curta', 'inchaço leve por alguns dias')}
    {pill('face', 'Naturalidade', 'expressões preservadas')}
  </div>
</div>

<section class="section" id="fios">
  <div class="wrap split">
    {tframe(P + "assets/img/tc-aptos-photo.webp", 1100, 751, "Aptos", "Fios de sustentação Aptos")}
    <div class="reveal">
      <span class="eyebrow no-line">Na clínica</span>
      <h2>Conheça os <em>Fios Aptos</em></h2>
      <p class="lead">Fios absorvíveis, posicionados sob a pele com agulha ou cânula fina. Dão suporte aos tecidos do rosto e estimulam a produção de colágeno ao redor, enquanto são absorvidos aos poucos.</p>
      <ul class="ticks">
        {tick('Vetores de sustentação planejados para o seu rosto')}
        {tick('Feito com anestesia local, no consultório')}
        {tick('Pode ser associado a tecnologias de firmeza')}
      </ul>
      {btn_wa(msg, 'Quero uma avaliação')}
    </div>
  </div>
</section>
{dores(P, "comp-1", 736, 987, "Imagem ilustrativa", "Você se reconhece?", "“Meu rosto parece <em>cansado e caído.</em>”",
  ["O contorno da mandíbula perdeu a definição.", "Não quero passar por uma cirurgia.", "Tenho medo de ficar com o rosto artificial.", "Tenho receio de sentir os fios sob a pele."],
  "Sustentar o rosto não é o mesmo que <em>mudar quem você é.</em>", msg)}
{virada("Um contorno mais <em>sustentado</em>, com naturalidade",
  ["Contorno menos definido", "Aspecto de cansaço", "Receio de cirurgia", "Medo de artificialidade"],
  ["Suporte ao contorno do rosto", "Recuperação curta, planejada antes", "Expressões naturais preservadas", "Acompanhamento médico próximo"], deco="../img/comp-3.webp")}

<section class="section" id="areas">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Onde pode ser indicado</span><h2>Áreas tratadas com <em>fios</em></h2><p class="lead">A indicação depende do grau de flacidez e da avaliação do seu rosto.</p></div>
    {pcards(P, [("comp-3", "center 30%", "Rosto", "Terço médio", "Suporte às maçãs do rosto e ao sulco ao lado do nariz."),
                ("comp-14", "center 35%", "Contorno", "Mandíbula", "Definição do contorno e da linha do maxilar."),
                ("comp-11", "center 40%", "Pescoço", "Pescoço", "Suporte à flacidez leve do pescoço."),
                ("comp-10", "center 20%", "Olhar", "Sobrancelha", "Leve sustentação da cauda da sobrancelha.")])}
  </div>
</section>
{antes_depois(P, "fios-aptos", "Aptos")}

<section class="section section--cream deco" style="--deco:url(../img/comp-2.webp)">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Como atua</span><h2>Suporte agora, <em>colágeno com o tempo</em></h2><p class="lead">Um procedimento rápido, com efeito que se constrói ao longo dos meses.</p></div>
    <div class="grid grid--4">
      {icard('target', 'Vetores', 'A médica planeja as direções em que o tecido precisa de suporte.')}
      {icard('drop', 'Aplicação', 'O fio é posicionado sob a pele, com anestesia local.')}
      {icard('layers', 'Sustentação', 'Em alguns modelos, pequenas garras ancoram o tecido.')}
      {icard('leaf', 'Colágeno', 'O organismo forma colágeno ao redor do fio, que é absorvido.')}
    </div>
  </div>
</section>

<section class="section section--dark" id="consulta">
  <div class="wrap split split--rev">
    <div class="reveal"><div class="frame" style="max-width:460px;margin-inline:auto"><div class="frame-in" style="aspect-ratio:1054/1492"><img src="{P}assets/img/dra-06-recepcao.webp" srcset="{P}assets/img/dra-06-recepcao-sm.webp 452w, {P}assets/img/dra-06-recepcao.webp 1054w" sizes="(max-width: 860px) 80vw, 460px" width="1054" height="1492" loading="lazy" alt="Dra. Vanessa Barcellos na clínica"></div></div></div>
    <div class="reveal">
      <span class="eyebrow no-line">Tratamento personalizado</span>
      <h2>Fios só quando <em>fazem sentido.</em></h2>
      <ul class="ticks">
        {tick('Avaliação da flacidez, da espessura da pele e do contorno')}
        {tick('Escolha do tipo e da quantidade de fios para o seu caso')}
        {tick('Indicação honesta de outra opção, quando for melhor')}
      </ul>
      {btn_wa(msg, 'Agendar avaliação', 'btn--light')}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Passo a passo</span><h2>Primeiro entender. <em>Depois indicar.</em></h2></div>
    {steps([("Agende", "Fale com a equipe pelo WhatsApp e escolha o horário."), ("Avaliação", "A Dra. Vanessa analisa o rosto e define se os fios são indicados."), ("Procedimento", "Aplicação com anestesia local, no consultório."), ("Retorno", "Reavaliação para acompanhar a evolução.")])}
  </div>
</section>

<section class="section section--rose">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Onde acontece</span><h2>Cuidado em um espaço <em>acolhedor</em></h2></div>
    {strip(P, CLINIC_STRIP)}
  </div>
</section>

{depoimentos(dep_pagina("fios-aptos"), "Quem já fez os fios <em>conta como foi</em>")}
<section class="section deco deco--left" id="duvidas" style="--deco:url(../img/comp-11.webp)">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Perguntas frequentes</span><h2>Dúvidas sobre os <em>fios de sustentação</em></h2></div>
    {faq([("Os fios ficam visíveis?", "A intenção é que não fiquem. Pode haver pequenas irregularidades temporárias, que são avaliadas no retorno."),
          ("Dói?", "O procedimento é feito com anestesia local. Depois, pode haver desconforto leve, inchaço ou roxos por alguns dias."),
          ("Quanto tempo dura?", "Varia com o tipo de fio, a pele e o estilo de vida. A estimativa é feita na consulta."),
          ("Fios substituem uma cirurgia?", "Não. Os fios são indicados para flacidez leve a moderada. Quando a flacidez é muito acentuada, a cirurgia pode ser a opção mais adequada."),
          ("Posso combinar com outros tratamentos?", "Muitas vezes sim, como com tecnologias de firmeza ou bioestimuladores, conforme o planejamento médico.")])}
  </div>
</section>

{cta(msg, 'Um rosto <em>sustentado</em>, com a sua expressão.', 'Converse com a equipe pelo WhatsApp e agende a sua avaliação com a Dra. Vanessa.')}
"""
    h += instagram(P)
    h += footer(P, "../", [("../", "Site principal"), ("../perfection-mode/", "Perfection Mode"), ("#duvidas", "Dúvidas")], msg)
    write("fios-aptos/index.html", h)


def unyque():
    P = "../"
    msg = "Olá! Tenho interesse no Unyque Pro e gostaria de agendar uma avaliação com a Dra. Vanessa Barcellos."
    links = [("#aparelho", "O aparelho"), ("#areas", "Áreas"), ("#antes-depois", "Antes e depois"), ("#duvidas", "Dúvidas"), ("../", "Site principal")]
    h = head(P, "Unyque Pro em Campinas | Flacidez e contorno corporal — Dra. Vanessa Barcellos",
             "Unyque Pro em Campinas: criofrequência e ultrassom focado para flacidez, gordura localizada e contorno do corpo e do rosto, sem cortes. Avaliação com a dermatologista Dra. Vanessa Barcellos, no Cambuí.",
             "dra-07-recepcao-corpo", path="unyque-pro/")
    h += header(P, links, msg, "../")
    h += f"""
<main id="conteudo">

<section class="hero hero--photo hero--lp">
  <div class="hero-photo"><img src="{P}assets/img/dra-07-recepcao-corpo.webp" style="--t:.22;--my:100%" srcset="{P}assets/img/dra-07-recepcao-corpo-sm.webp 452w, {P}assets/img/dra-07-recepcao-corpo.webp 1054w" sizes="(max-width: 1100px) 100vw, 56vw" width="1054" height="1492" alt="Retrato da Dra. Vanessa Barcellos" fetchpriority="high"></div>
  <div class="wrap">
    <div class="reveal">
      <span class="eyebrow">Contorno corporal</span>
      <h1>Unyque Pro <em>em Campinas.</em></h1>
      <p class="lead">Criofrequência e ultrassom focado em uma só plataforma, para flacidez e contorno do corpo e do rosto, sem cortes e sem afastamento.</p>
      <div class="btn-row">{btn_wa(msg)}<a class="btn btn--ghost" href="#aparelho">Conhecer o aparelho</a></div>
    </div>
  </div>
</section>

<div class="wrap">
  <div class="pills">
    {pill('layers', 'Multiterapia', 'tecnologias combinadas em um aparelho')}
    {pill('target', 'Corpo e rosto', 'ponteiras para cada área')}
    {pill('heart', 'Conforto', 'aquece por dentro, resfria a superfície')}
    {pill('clock', 'Sem afastamento', 'rotina retomada no mesmo dia')}
  </div>
</div>

<section class="section" id="aparelho">
  <div class="wrap split">
    {tframe(P + "assets/img/tc-unyque-full.webp", 360, 505, "Unyque", "Aparelho Unyque Pro, da Body Health")}
    <div class="reveal">
      <span class="eyebrow no-line">Na clínica</span>
      <h2>Conheça o <em>Unyque Pro</em></h2>
      <p class="lead">Plataforma da argentina Body Health que reúne, em um só equipamento, a criofrequência e o ultrassom focado, entre outros módulos, para tratar o corpo e o rosto.</p>
      <ul class="ticks">
        {tick('Criofrequência: calor profundo com a superfície resfriada')}
        {tick('Ultrassom focado para camadas mais profundas')}
        {tick('Módulos combinados conforme a área e o objetivo')}
      </ul>
      {btn_wa(msg, 'Quero uma avaliação')}
    </div>
  </div>
</section>
{dores(P, "comp-8", 736, 1104, "Imagem ilustrativa", "Você se reconhece?", "“Faço academia, mas algumas áreas <em>não mudam.</em>”",
  ["Sinto a pele do corpo mais flácida.", "A gordura localizada não sai com dieta e treino.", "Não quero passar por uma cirurgia.", "Preciso de algo que caiba na minha rotina."],
  "Algumas mudanças pedem <em>tecnologia e acompanhamento.</em>", msg)}
{virada("Mais firmeza no corpo, <em>sem cortes</em>",
  ["Flacidez no corpo", "Gordura que não sai", "Receio de cirurgia", "Agenda apertada"],
  ["Cuidado da firmeza sem cortes", "Tecnologias combinadas com critério", "Volta às atividades no mesmo dia", "Acompanhamento em cada etapa"], deco="../img/comp-5.webp")}

<section class="section" id="areas">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Onde pode ser indicado</span><h2>Áreas tratadas com o <em>Unyque Pro</em></h2><p class="lead">A indicação depende da avaliação da sua pele e do seu objetivo.</p></div>
    {pcards(P, [("comp-13", "center 50%", "Corpo", "Corpo", "Abdômen, braços, coxas e glúteos: flacidez, gordura localizada e aspecto da celulite."),
                ("comp-12", "center 45%", "Pescoço", "Pescoço e colo", "Firmeza da pele em áreas delicadas e muito expostas."),
                ("comp-4", "center 40%", "Rosto", "Rosto e papada", "Firmeza e contorno com ponteiras próprias para o rosto.")])}
  </div>
</section>
{antes_depois(P, "unyque-pro", "Unyque Pro")}

<section class="section section--cream deco" style="--deco:url(../img/comp-10.webp)">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Como atua</span><h2>Calor por dentro, <em>conforto por fora</em></h2><p class="lead">Um tratamento em série, que se constrói sessão a sessão.</p></div>
    <div class="grid grid--4">
      {icard('wave', 'Criofrequência', 'Aquece a camada profunda enquanto resfria a superfície da pele.')}
      {icard('leaf', 'Colágeno', 'O aquecimento estimula a contração e a produção de colágeno.')}
      {icard('target', 'Ultrassom', 'Atua em camadas mais profundas, inclusive na gordura localizada.')}
      {icard('clock', 'Série', 'Sessões semanais ou quinzenais, definidas na avaliação.')}
    </div>
  </div>
</section>

<section class="section section--dark" id="consulta">
  <div class="wrap split split--rev">
    <div class="reveal"><div class="frame" style="max-width:460px;margin-inline:auto"><div class="frame-in" style="aspect-ratio:1054/1492"><img src="{P}assets/img/dra-06-recepcao.webp" srcset="{P}assets/img/dra-06-recepcao-sm.webp 452w, {P}assets/img/dra-06-recepcao.webp 1054w" sizes="(max-width: 860px) 80vw, 460px" width="1054" height="1492" loading="lazy" alt="Dra. Vanessa Barcellos na clínica"></div></div></div>
    <div class="reveal">
      <span class="eyebrow no-line">Tratamento personalizado</span>
      <h2>Um plano para <em>o seu corpo.</em></h2>
      <ul class="ticks">
        {tick('Avaliação da flacidez, da gordura localizada e da pele')}
        {tick('Escolha dos módulos e do número de sessões')}
        {tick('Orientação sobre hábitos que ajudam a manter o cuidado')}
      </ul>
      {btn_wa(msg, 'Agendar avaliação', 'btn--light')}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Passo a passo</span><h2>Primeiro entender. <em>Depois indicar.</em></h2></div>
    {steps([("Agende", "Fale com a equipe pelo WhatsApp e escolha o horário."), ("Avaliação", "A Dra. Vanessa analisa as áreas e define o protocolo."), ("Sessões", "Tratamento em série, sem afastamento da rotina."), ("Retorno", "Reavaliação para acompanhar a evolução.")])}
  </div>
</section>

<section class="section section--rose">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Onde acontece</span><h2>Tecnologia em um espaço <em>acolhedor</em></h2></div>
    {strip(P, CLINIC_STRIP)}
  </div>
</section>

{depoimentos(dep_pagina("unyque-pro"), "Quem já fez o Unyque Pro <em>conta como foi</em>")}
<section class="section deco deco--left" id="duvidas" style="--deco:url(../img/comp-11.webp)">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Perguntas frequentes</span><h2>Dúvidas sobre o <em>Unyque Pro</em></h2></div>
    {faq([("O que é criofrequência?", "É a radiofrequência associada ao resfriamento da superfície da pele. O calor age na camada profunda, enquanto o frio traz conforto."),
          ("Dói?", "Em geral é bem tolerado. A sensação é de calor e frio alternados, e o ultrassom pode causar pontadas leves."),
          ("Quantas sessões vou precisar?", "Costuma ser feito em série, com sessões semanais ou quinzenais. O número é definido na consulta, conforme a área e o objetivo."),
          ("Substitui a lipoaspiração?", "Não. São propostas diferentes. A avaliação indica qual caminho faz sentido para o seu caso."),
          ("Quem não pode fazer?", "Não é indicado, por exemplo, na gestação, com marca-passo ou implantes metálicos na área, ou com feridas e doenças de pele no local. A avaliação confirma cada caso.")])}
  </div>
</section>

{cta(msg, 'Cuidar do corpo também é <em>cuidar da pele.</em>', 'Converse com a equipe pelo WhatsApp e agende a sua avaliação com a Dra. Vanessa.')}
"""
    h += instagram(P)
    h += footer(P, "../", [("../", "Site principal"), ("../perfection-mode/", "Perfection Mode"), ("#duvidas", "Dúvidas")], msg)
    write("unyque-pro/index.html", h)


# =====================================================================
# PÁGINAS EXPLICATIVAS DAS TECNOLOGIAS (institucional)
# =====================================================================
from techs import TECHS

def framed(P, im, alt, maxh=600, cls="", eager=False):
    """Moldura que acompanha o formato da imagem: nada é cortado."""
    n, w, hh = im
    maxw = min(460, round(maxh * w / hh))
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<div class="frame reveal {cls}" style="max-width:{maxw}px;margin-inline:auto"><div class="frame-in" style="aspect-ratio:{w}/{hh}">'
            f'<img src="{P}assets/img/{n}.webp" width="{w}" height="{hh}" {load} alt="{alt}" style="object-fit:cover"></div></div>')

def tech_href(P, t):
    return f"{P}tecnologias/{t['slug']}/"

def tech_page(t):
    P = "../../"
    nm = t["name"]; full = t.get("full", nm)
    msg = f"Olá! Gostaria de saber mais sobre {full} e agendar uma avaliação com a Dra. Vanessa Barcellos."
    links = [("#como-funciona", "Como funciona"), ("#indicacoes", "Indicações"), ("#duvidas", "Dúvidas"), ("../../#tecnologias", "Tecnologias"), ("../../", "Início")]
    img = t.get("card")
    url = SITE + f"tecnologias/{t['slug']}/"
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "MedicalWebPage", "url": url, "name": f"{full} em Campinas", "inLanguage": "pt-BR",
         "about": {"@type": "MedicalProcedure", "name": full, "description": t["lead"]},
         "reviewedBy": {"@type": "Physician", "name": "Dra. Vanessa Barcellos", "medicalSpecialty": "Dermatology"},
         "provider": {"@type": "MedicalClinic", "name": "Clínica Dra. Vanessa Barcellos", "address": {"@type": "PostalAddress", "streetAddress": "Rua Dr. Emílio Ribas, 1187", "addressLocality": "Campinas", "addressRegion": "SP", "addressCountry": "BR"}}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Início", "item": SITE},
            {"@type": "ListItem", "position": 2, "name": "Tecnologias", "item": SITE + "#tecnologias"},
            {"@type": "ListItem", "position": 3, "name": full, "item": url}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in t["faq"]]}]}
    h = head(P, f"{full} em Campinas | Dermatologista Dra. Vanessa Barcellos",
             f"{full} em Campinas: o que é, como funciona, indicações, sessões e cuidados. Avaliação com a dermatologista Dra. Vanessa Barcellos, no Cambuí.",
             img[0], path=f"tecnologias/{t['slug']}/", extra='<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>\n')
    h += header(P, links, msg, "../../")
    if t.get("cut"):
        c = t["cut"]; visual = tframe(P + f"assets/img/{c[0]}.webp", c[1], c[2], t.get("mark", nm), f"Equipamento {nm}")
    else:
        visual = framed(P, t["photo"], full, eager=True)
    hi = t["how_img"]; pi = t["pain_img"]
    how = "".join(f"<li>{x}</li>" for x in t["how"])
    chips = "".join(f"<span>{x}</span>" for x in t["ind"])
    care = "".join(tick(x) for x in t["care"])
    f1, f2, f3 = t["facts"]
    others = "".join(f'<a href="{tech_href(P, o)}">{o.get("short_name", o["name"])}{ic("arrow")}</a>' for o in TECHS if o["slug"] != t["slug"])
    h += f"""
<main id="conteudo">

<section class="tp-hero">
  <div class="wrap split">
    <div class="reveal">
      <p class="crumb"><a href="../../">Início</a> · <a href="../../#tecnologias">Tecnologias</a> · {full}</p>
      <span class="eyebrow">{t['tag']}</span>
      <h1>{full} <span class="h1-loc">em Campinas</span></h1>
      <p class="lead">{t['lead']}</p>
      <div class="btn-row">{btn_wa(msg)}<a class="btn btn--ghost" href="#como-funciona">Como funciona</a></div>
    </div>
    {visual}
  </div>
</section>

<div class="wrap">
  <div class="facts">
    <div class="fact reveal"><span class="k">{ic('clock')} Duração</span><p>{f1}</p></div>
    <div class="fact reveal"><span class="k">{ic('heart')} Conforto</span><p>{f2}</p></div>
    <div class="fact reveal"><span class="k">{ic('leaf')} Recuperação</span><p>{f3}</p></div>
  </div>
</div>

<section class="section" id="como-funciona">
  <div class="wrap split split--rev">
    {framed(P, hi, "Ilustração sobre " + full)}
    <div class="reveal">
      <span class="eyebrow no-line">Como funciona</span>
      <h2>O que acontece <em>na sua pele</em></h2>
      <ol class="how">{how}</ol>
    </div>
  </div>
</section>
{dores(P, pi[0], pi[1], pi[2], "Imagem ilustrativa", "Você se reconhece?", "Quando o espelho <em>incomoda</em>", t["dores"], "Cada preocupação é ouvida e considerada <em>no seu plano.</em>", msg)}
{virada("Do incômodo ao <em>cuidado certo</em>", t["hoje"], t["desejos"], deco="../img/" + pi[0] + ".webp")}

<section class="section" id="indicacoes">
  <div class="wrap split">
    <div class="reveal">
      <span class="eyebrow no-line">Indicações</span>
      <h2>Para quem pode <em>ser indicado</em></h2>
      <div class="chips">{chips}</div>
      <p class="micro" style="margin-top:1.4rem">{t['sess']}</p>
    </div>
    <div class="reveal">
      <span class="eyebrow no-line">Antes de indicar</span>
      <h2>O que a médica <em>avalia</em></h2>
      <ul class="ticks">{care}</ul>
      <p class="micro">A lista não é completa. Contraindicações e alternativas são discutidas na consulta.</p>
    </div>
  </div>
</section>
{antes_depois(P, t["slug"], t.get("short_name", nm))}

<section class="section section--cream deco" style="--deco:url(../img/{hi[0]}.webp)">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Passo a passo</span><h2>Primeiro entender. <em>Depois indicar.</em></h2></div>
    {steps([("Avaliação", "A Dra. Vanessa analisa a pele e ouve o que incomoda."), ("Planejamento", "Indicação, número de sessões e cuidados definidos."), ("Sessão", "Aplicação conforme o plano, com orientações claras."), ("Acompanhamento", "Retorno para avaliar e ajustar o plano.")])}
  </div>
</section>

{depoimentos(DEP_LINEARZ + DEP_CLINICA if t["slug"] == "linear-z" else dep_pagina(t["slug"]), "Quem já fez " + {"preenchimentos": "preenchimento", "toxina-botulinica": "toxina botulínica", "fios-aptos": "os Fios Aptos", "luz-intensa-pulsada": "a Luz Intensa Pulsada", "laser-acroma": "o laser Acroma", "laser-co2-fracionado": "o laser de CO₂", "perfection-mode": "o Perfection Mode", "virtue-rf": "o Virtue RF", "cmslim": "o CMSlim"}.get(t["slug"], "o " + nm) + " <em>conta como foi</em>")}
<section class="section deco deco--left" id="duvidas" style="--deco:url(../img/{pi[0]}.webp)">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Perguntas frequentes</span><h2>Dúvidas sobre <em>{full}</em></h2></div>
    {faq(t['faq'])}
  </div>
</section>

<section class="section section--cream">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Outras tecnologias</span><h2>Conheça também</h2></div>
    <div class="more-tech reveal">{others}</div>
  </div>
</section>

{cta(msg, 'A indicação certa começa <em>com uma conversa.</em>', 'Fale com a equipe pelo WhatsApp e agende a sua avaliação com a Dra. Vanessa.')}
"""
    h += instagram(P)
    h += footer(P, "../../", [("../../", "Início"), ("../../#tecnologias", "Tecnologias"), ("../../pele-e-cabelo/", "Pele e cabelo"), ("#duvidas", "Dúvidas")], msg)
    write(f"tecnologias/{t['slug']}/index.html", h)

PELE = ["Acne", "Rosácea", "Melasma", "Manchas", "Dermatite atópica", "Dermatite de contato", "Psoríase", "Vitiligo",
        "Urticária", "Hiperidrose", "Herpes", "Verrugas", "Micoses", "Estrias", "Celulite", "Câncer de pele"]
CABELO = ["Queda de cabelo", "Eflúvio telógeno", "Dermatite seborreica", "Foliculite"]

def pele_cabelo():
    P = "../"
    msg = "Olá! Gostaria de agendar uma consulta dermatológica com a Dra. Vanessa Barcellos."
    links = [("#pele", "Pele"), ("#cabelo", "Cabelo"), ("#duvidas", "Dúvidas"), ("../#tecnologias", "Tecnologias"), ("../", "Início")]
    h = head(P, "Dermatologista em Campinas para pele e cabelo | Dra. Vanessa Barcellos", "Dermatologista em Campinas para pele e cabelo: acne, rosácea, melasma, queda de cabelo e outras condições. Consulta com a Dra. Vanessa Barcellos, no Cambuí.", "dra-09-atendimento", path="pele-e-cabelo/")
    h += header(P, links, msg, "../")
    chips_p = "".join(f"<span>{x}</span>" for x in PELE)
    chips_c = "".join(f"<span>{x}</span>" for x in CABELO)
    h += f"""
<main id="conteudo">
<section class="tp-hero">
  <div class="wrap split">
    <div class="reveal">
      <p class="crumb"><a href="../">Início</a> · Pele e cabelo</p>
      <span class="eyebrow">Dermatologia clínica</span>
      <h1>Pele e cabelo, com <em>diagnóstico</em> cuidadoso.</h1>
      <p class="lead">Antes da estética, a saúde. Consulta para doenças da pele, do cabelo e do couro cabeludo, com escuta e explicação clara.</p>
      <div class="btn-row">{btn_wa(msg, 'Agendar consulta')}<a class="btn btn--ghost" href="#pele">Ver condições</a></div>
    </div>
    <div class="frame reveal" style="max-width:460px;margin-inline:auto"><div class="frame-in" style="aspect-ratio:4/5"><img src="{P}assets/img/dra-09-atendimento.webp" width="1080" height="1350" alt="Dra. Vanessa Barcellos em atendimento" fetchpriority="high"></div></div>
  </div>
</section>
{dores(P, "comp-9", 735, 753, "Imagem ilustrativa", "Você se reconhece?", "Quando a pele ou o cabelo <em>pedem atenção</em>",
  ["Minha pele vive irritada e não sei o motivo.", "Meu cabelo está caindo mais do que o normal.", "Já usei vários produtos por conta própria.", "Tenho uma pinta que mudou e me preocupa."],
  "Sintomas da pele merecem diagnóstico, <em>não tentativa e erro.</em>", msg)}

<section class="section deco" id="pele" style="--deco:url(../img/comp-7.webp)">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Pele</span><h2>Condições que <em>acompanhamos</em></h2><p class="lead">Diagnóstico, tratamento e acompanhamento das principais doenças da pele.</p></div>
    <div class="chips chips--center reveal">{chips_p}</div>
  </div>
</section>

<section class="section section--cream" id="cabelo">
  <div class="wrap split">
    {framed(P, ("cabelo-3", 735, 1110), "Imagem ilustrativa de cabelo saudável", maxh=560)}
    <div class="reveal">
      <span class="eyebrow no-line">Cabelo e couro cabeludo</span>
      <h2>Quando o cabelo <em>dá sinais</em></h2>
      <p class="lead">Queda e alterações do couro cabeludo têm causas diferentes, e a investigação orienta o tratamento.</p>
      <div class="chips">{chips_c}</div>
      <p class="cab-note">A queda pode estar ligada a hormônios, nutrição, estresse, genética ou doenças do couro cabeludo. Por isso a consulta pode incluir exames de sangue antes de definir o tratamento.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap split split--rev">
    {framed(P, ("cabelo-2", 675, 1200), "Imagem ilustrativa de cabelo", maxh=540)}
    <div class="reveal">
      <span class="eyebrow no-line">Queda de cabelo</span>
      <h2>Cair cabelo todo dia é normal. <em>Até certo ponto.</em></h2>
      <p class="lead">Perder alguns fios por dia faz parte do ciclo do cabelo. Vale procurar a dermatologista quando:</p>
      <ul class="ticks">
        {tick('a queda aumenta de repente ou dura mais de alguns meses')}
        {tick('o volume diminui ou aparecem falhas no couro cabeludo')}
        {tick('há coceira, dor, descamação ou vermelhidão')}
      </ul>
      {btn_wa(msg, 'Agendar consulta')}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">A consulta</span><h2>Primeiro entender. <em>Depois tratar.</em></h2></div>
    {steps([("Escuta", "Você conta o que sente, desde quando e o que já tentou."), ("Exame", "Avaliação da pele, do cabelo e do couro cabeludo."), ("Diagnóstico", "Explicação clara do que está acontecendo."), ("Plano", "Tratamento e acompanhamento ajustados a você.")])}
  </div>
</section>

<section class="section section--cream deco deco--left" id="duvidas" style="--deco:url(../img/comp-11.webp)">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Perguntas frequentes</span><h2>Dúvidas sobre a <em>consulta</em></h2></div>
    {faq([("Preciso de encaminhamento?", "Não. Você pode agendar diretamente pelo WhatsApp."),
          ("Queda de cabelo tem tratamento?", "Depende da causa. Por isso a investigação vem antes de qualquer indicação."),
          ("A consulta inclui exame das pintas?", "A avaliação de pintas e lesões pode ser feita na consulta. Mudanças em uma pinta merecem atenção."),
          ("Posso tratar pele e estética na mesma consulta?", "Sim. A Dra. Vanessa avalia a saúde da pele e, se for o caso, conversa sobre os cuidados estéticos.")])}
  </div>
</section>
{depoimentos(dep_pagina("pele-cabelo"), "Quem já passou pela consulta <em>conta como foi</em>")}
{cta(msg, 'Sua pele e seu cabelo <em>merecem atenção.</em>', 'Fale com a equipe pelo WhatsApp e agende a sua consulta com a Dra. Vanessa.')}
"""
    h += instagram(P)
    h += footer(P, "../", [("../", "Início"), ("../#tecnologias", "Tecnologias"), ("#duvidas", "Dúvidas")], msg)
    h = h.replace('section--pain" id="voce"', 'section--pain pain--txt-first" id="voce"', 1)  # no celular, texto antes da foto
    write("pele-e-cabelo/index.html", h)

def pele_cabelo_lp():
    P = "../"
    msg = "Olá! Gostaria de agendar uma consulta dermatológica de pele e cabelo com a Dra. Vanessa Barcellos."
    links = [("#consulta-derm", "A consulta"), ("#queixas", "Queixas"), ("#como", "Como funciona"), ("#duvidas", "Dúvidas"), ("../", "Site principal")]
    h = head(P, "Dermatologista em Campinas | Acne, queda de cabelo e doenças da pele — Dra. Vanessa Barcellos",
             "Dermatologista em Campinas para acne, rosácea, manchas, dermatites e queda de cabelo. Consulta com diagnóstico cuidadoso e plano individual com a Dra. Vanessa Barcellos, no Cambuí.",
             "dra-11-madeira", path="dermatologista-pele-e-cabelo/")
    h += header(P, links, msg, "../")
    h += f"""
<main id="conteudo">

<section class="hero hero--photo hero--lp">
  <div class="hero-photo"><img src="{P}assets/img/dra-11-madeira.webp" style="--t:.13" srcset="{P}assets/img/dra-11-madeira-sm.webp 452w, {P}assets/img/dra-11-madeira.webp 1131w" sizes="(max-width: 1100px) 100vw, 56vw" width="1131" height="1600" alt="Retrato da Dra. Vanessa Barcellos" fetchpriority="high"></div>
  <div class="wrap">
    <div class="reveal">
      <span class="eyebrow">Dermatologia clínica</span>
      <h1>Dermatologista em Campinas <em>para pele e cabelo.</em></h1>
      <p class="lead">Acne, manchas, irritações e queda de cabelo têm causa. A consulta começa por descobrir qual é a sua, para tratar com segurança.</p>
      <div class="btn-row">{btn_wa(msg, 'Agendar consulta')}<a class="btn btn--ghost" href="#queixas">Ver queixas tratadas</a></div>
    </div>
  </div>
</section>

<div class="wrap">
  <div class="pills">
    {pill('target', 'Diagnóstico', 'a causa antes do tratamento')}
    {pill('user', 'Escuta', 'tempo para entender a sua história')}
    {pill('shield', 'Especialista SBD', 'dermatologista titulada')}
    {pill('clock', 'Acompanhamento', 'retornos para ajustar o plano')}
  </div>
</div>

<section class="section" id="consulta-derm">
  <div class="wrap split">
    <div class="reveal"><div class="frame" style="max-width:520px;margin-inline:auto"><div class="frame-in" style="aspect-ratio:1200/630"><img src="{P}assets/img/dra-10-mesa.webp" srcset="{P}assets/img/dra-10-mesa-sm.webp 640w, {P}assets/img/dra-10-mesa.webp 1200w" sizes="(max-width: 860px) 90vw, 520px" width="1200" height="630" loading="lazy" alt="Dra. Vanessa Barcellos no consultório"></div></div></div>
    <div class="reveal">
      <span class="eyebrow no-line">A consulta</span>
      <h2>Uma consulta para <em>entender de verdade</em></h2>
      <p class="lead">Mais de 25 anos de dermatologia clínica. Antes de indicar qualquer produto ou procedimento, a Dra. Vanessa investiga o que está por trás do sintoma.</p>
      <ul class="ticks">
        {tick('Exame da pele, do cabelo e do couro cabeludo')}
        {tick('Pedido de exames quando a causa precisa ser investigada')}
        {tick('Explicação clara do diagnóstico e do tratamento')}
      </ul>
      {btn_wa(msg, 'Quero agendar')}
    </div>
  </div>
</section>
{dores(P, "comp-10", 736, 919, "Imagem ilustrativa", "Você se reconhece?", "“Já tentei de tudo, e <em>nada resolve.</em>”",
  ["A acne voltou depois de adulta e não melhora.", "Meu cabelo está caindo mais do que o normal.", "Minha pele vive irritada, vermelha ou coçando.", "Já usei vários produtos por indicação de internet."],
  "Sintoma sem diagnóstico vira <em>tentativa e erro.</em>", msg)}
{virada("Da dúvida a um <em>tratamento com direção</em>",
  ["Produtos usados por conta própria", "Sintomas que vão e voltam", "Queda de cabelo sem explicação", "Insegurança com a aparência"],
  ["Diagnóstico da causa", "Tratamento indicado para o seu caso", "Investigação da queda, quando necessário", "Acompanhamento até a pele se estabilizar"], deco="../img/comp-7.webp")}

<section class="section" id="queixas">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">O que tratamos</span><h2>Queixas mais comuns <em>no consultório</em></h2><p class="lead">Cada uma tem causas diferentes, e o tratamento depende do diagnóstico.</p></div>
    {pcards(P, [("comp-17", "center 30%", "Pele", "Acne", "Na adolescência e na vida adulta, inclusive a acne hormonal."),
                ("comp-1", "center 25%", "Rosto", "Rosácea", "Vermelhidão, ardor e sensibilidade no rosto."),
                ("comp-9", "center 30%", "Manchas", "Manchas", "Melasma, manchas de sol e manchas após a acne."),
                ("cabelo-1", "center 35%", "Cabelo", "Queda de cabelo", "Investigação da causa da queda e do afinamento dos fios.")])}
    <div style="margin-top:22px">{pcards(P, [("cabelo-3", "center 30%", "Cabelo", "Couro cabeludo", "Caspa, oleosidade, coceira e dermatite seborreica."),
                ("comp-6", "center 25%", "Pele", "Dermatites", "Coceira, descamação e irritação da pele."),
                ("comp-12", "center 40%", "Prevenção", "Pintas e lesões", "Avaliação de pintas, especialmente as que mudaram."),
                ("comp-13", "center 50%", "Pele", "Outras doenças", "Psoríase, vitiligo, urticária, micoses e verrugas.")])}</div>
  </div>
</section>

<section class="section section--cream deco" id="como" style="--deco:url(../img/comp-9.webp)">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Como funciona</span><h2>Quatro etapas para <em>tratar a causa</em></h2><p class="lead">Um caminho claro, do primeiro sintoma ao acompanhamento.</p></div>
    <div class="grid grid--4">
      {icard('user', 'Escuta', 'Você conta o que sente, desde quando e o que já tentou.')}
      {icard('target', 'Exame', 'Avaliação da pele, do cabelo e do couro cabeludo.')}
      {icard('flask', 'Investigação', 'Exames complementares, quando a causa não é clara.')}
      {icard('clock', 'Plano', 'Tratamento, cuidados em casa e retornos programados.')}
    </div>
  </div>
</section>

<section class="section section--dark" id="consulta">
  <div class="wrap split split--rev">
    <div class="reveal"><div class="frame" style="max-width:460px;margin-inline:auto"><div class="frame-in" style="aspect-ratio:1054/1492"><img src="{P}assets/img/dra-06-recepcao.webp" srcset="{P}assets/img/dra-06-recepcao-sm.webp 452w, {P}assets/img/dra-06-recepcao.webp 1054w" sizes="(max-width: 860px) 80vw, 460px" width="1054" height="1492" loading="lazy" alt="Dra. Vanessa Barcellos na clínica"></div></div></div>
    <div class="reveal">
      <span class="eyebrow no-line">Saúde antes da estética</span>
      <h2>Pele saudável é a base de <em>todo cuidado.</em></h2>
      <ul class="ticks">
        {tick('Tratamento clínico das doenças da pele e do cabelo')}
        {tick('Cuidados estéticos só quando a pele está pronta')}
        {tick('Tecnologias da clínica indicadas quando fizerem sentido')}
      </ul>
      {btn_wa(msg, 'Agendar consulta', 'btn--light')}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Passo a passo</span><h2>Agendar é <em>simples</em></h2></div>
    {steps([("Agende", "Fale com a equipe pelo WhatsApp e escolha o horário."), ("Consulta", "A Dra. Vanessa avalia a pele, o cabelo e o histórico."), ("Tratamento", "Plano explicado, com cuidados e, se preciso, exames."), ("Retorno", "Reavaliação para ajustar o tratamento.")])}
  </div>
</section>

<section class="section section--rose">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Onde acontece</span><h2>Consultório no <em>Cambuí, em Campinas</em></h2></div>
    {strip(P, CLINIC_STRIP)}
  </div>
</section>

{depoimentos(dep_pagina("pele-cabelo"), "Quem já passou pela consulta <em>conta como foi</em>")}
<section class="section deco deco--left" id="duvidas" style="--deco:url(../img/comp-11.webp)">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Perguntas frequentes</span><h2>Dúvidas sobre a <em>consulta</em></h2></div>
    {faq([("Preciso de encaminhamento?", "Não. Você pode agendar diretamente pelo WhatsApp."),
          ("Acne em adulto tem tratamento?", "Sim. A acne adulta costuma ter causas hormonais, de rotina ou de produtos, e o tratamento é definido depois da avaliação."),
          ("Queda de cabelo tem tratamento?", "Depende da causa. Por isso a investigação vem antes de qualquer indicação, às vezes com exames de sangue."),
          ("A consulta inclui exame das pintas?", "A avaliação de pintas e lesões pode ser feita na consulta. Mudanças em uma pinta merecem atenção."),
          ("Posso tratar pele e estética na mesma consulta?", "Sim. A Dra. Vanessa avalia a saúde da pele e, se for o caso, conversa sobre os cuidados estéticos.")])}
  </div>
</section>

{cta(msg, 'Sua pele e seu cabelo <em>merecem um diagnóstico.</em>', 'Converse com a equipe pelo WhatsApp e agende a sua consulta com a Dra. Vanessa.')}
"""
    h += instagram(P)
    h += footer(P, "../", [("../", "Site principal"), ("../melasma-e-manchas/", "Melasma e manchas"), ("#duvidas", "Dúvidas")], msg)
    write("dermatologista-pele-e-cabelo/index.html", h)


# ---------------------------------------------------------------------------
# LPs DE ANÚNCIO DAS NOVAS TECNOLOGIAS (mesmo modelo da LP do Laser de CO₂)
# ---------------------------------------------------------------------------
def lp_tech(c):
    P = "../"
    msg = f"Olá! Tenho interesse {c.get('msg_name', 'no ' + c['name'])} e gostaria de agendar uma avaliação com a Dra. Vanessa Barcellos."
    links = [("#aparelho", c["nav"]), ("#indicacoes", "Indicações")] + ([("#antes-depois", "Antes e depois")] if c["key"] in BA else [("#como", c.get("how_nav", "Como funciona"))]) + [("#duvidas", "Dúvidas"), ("../", "Site principal")]
    dv = c.get("device_tframe")
    visual = tframe(P + f"assets/img/{dv[0]}.webp", dv[1], dv[2], dv[3], c["device_alt"]) if dv else framed(P, c["device"], c["device_alt"], maxh=560)
    hi, hw, hh, hsw = c["hero"]
    h = head(P, c["title"], c["desc"], hi, path=c["path"])
    h += header(P, links, msg, "../")
    dimg, dw, dh, dtit, dfr, dponte = c["dores"]
    ci, cw, ch, csw = c["consulta_img"]
    h += f"""
<main id="conteudo">

<section class="hero hero--photo hero--lp">
  <div class="hero-photo"><img src="{P}assets/img/{hi}.webp" srcset="{P}assets/img/{hi}-sm.webp {hsw}w, {P}assets/img/{hi}.webp {hw}w" sizes="(max-width: 1100px) 100vw, 56vw" width="{hw}" height="{hh}" alt="Retrato da Dra. Vanessa Barcellos" fetchpriority="high"></div>
  <div class="wrap">
    <div class="reveal">
      <span class="eyebrow">{c['eyebrow']}</span>
      <h1>{c['h1']}</h1>
      <p class="lead">{c['lead']}</p>
      <div class="btn-row">{btn_wa(msg)}<a class="btn btn--ghost" href="#aparelho">{c['hero_btn']}</a></div>
    </div>
  </div>
</section>

<div class="wrap">
  <div class="pills">{"".join(pill(*x) for x in c['pills'])}</div>
</div>

<section class="section" id="aparelho">
  <div class="wrap split">
    {visual}
    <div class="reveal">
      <span class="eyebrow no-line">{c.get('device_eyebrow', 'Na clínica')}</span>
      <h2>{c.get('device_h2', 'Conheça o <em>' + c['name'] + '</em>')}</h2>
      <p class="lead">{c['device_lead']}</p>
      <ul class="ticks">{"".join(tick(x) for x in c['device_ticks'])}</ul>
      {btn_wa(msg, 'Quero uma avaliação')}
    </div>
  </div>
</section>
{dores(P, dimg, dw, dh, "Imagem ilustrativa", "Você se reconhece?", dtit, dfr, dponte, msg)}
{virada(c['virada'][0], c['virada'][1], c['virada'][2], deco="../img/" + c['virada'][3] + ".webp")}

<section class="section" id="indicacoes">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">O que pode ser tratado</span><h2>{c['ind_h2']}</h2><p class="lead">A indicação depende da avaliação, da queixa e do momento de vida.</p></div>
    {pcards(P, c['pcards'])}
  </div>
</section>
{antes_depois(P, c['key'], c['name'])}
<section class="section section--cream deco" id="como" style="--deco:url(../img/{c['how_deco']}.webp)">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">{c['how_eyebrow']}</span><h2>{c['how_h2']}</h2><p class="lead">{c['how_lead']}</p></div>
    <div class="grid grid--4">{"".join(icard(*x) for x in c['how_cards'])}</div>
  </div>
</section>

<section class="section section--dark" id="consulta">
  <div class="wrap split split--rev">
    <div class="reveal"><div class="frame" style="max-width:460px;margin-inline:auto"><div class="frame-in" style="aspect-ratio:{cw}/{ch}"><img src="{P}assets/img/{ci}.webp" srcset="{P}assets/img/{ci}-sm.webp {csw}w, {P}assets/img/{ci}.webp {cw}w" sizes="(max-width: 860px) 80vw, 460px" width="{cw}" height="{ch}" loading="lazy" alt="Dra. Vanessa Barcellos"></div></div></div>
    <div class="reveal">
      <span class="eyebrow no-line">Tratamento personalizado</span>
      <h2>{c['consulta_h2']}</h2>
      <ul class="ticks">{"".join(tick(x) for x in c['consulta_ticks'])}</ul>
      {btn_wa(msg, 'Agendar avaliação', 'btn--light')}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Passo a passo</span><h2>Primeiro entender. <em>Depois indicar.</em></h2></div>
    {steps(c['steps'])}
  </div>
</section>

<section class="section section--rose">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Onde acontece</span><h2>Tecnologia em um espaço <em>acolhedor</em></h2></div>
    {strip(P, CLINIC_STRIP)}
  </div>
</section>

{depoimentos(dep_pagina(c.get('dep_key', c['key'])), c.get('dep_title', "Quem já fez o " + c['name'] + " <em>conta como foi</em>"))}
<section class="section deco deco--left" id="duvidas" style="--deco:url(../img/{c['faq_deco']}.webp)">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">Perguntas frequentes</span><h2>{c.get('faq_title', 'Dúvidas sobre o <em>' + c['name'] + '</em>')}</h2></div>
    {faq(c['faq'])}
  </div>
</section>

{cta(msg, c['cta'], 'Converse com a equipe pelo WhatsApp e agende a sua avaliação com a Dra. Vanessa.')}
"""
    h += instagram(P)
    h += footer(P, "../", [("../", "Site principal")] + c["footer"] + [("#duvidas", "Dúvidas")], msg)
    write(c["path"] + "index.html", h)

LP_NOVAS = [
  dict(key="cmslim", name="CMSlim", path="cmslim/", nav="O aparelho",
    title="CMSlim em Campinas | Tônus muscular e contorno corporal — Dra. Vanessa Barcellos",
    desc="CMSlim em Campinas: estímulo eletromagnético para tônus do abdômen, glúteos, braços e coxas, sem cortes e sem afastamento. Avaliação com a dermatologista Dra. Vanessa Barcellos, no Cambuí.",
    hero=("dra-06-recepcao", 1054, 1492, 452), eyebrow="Contorno corporal", h1="CMSlim <em>em Campinas.</em>",
    lead="Estímulo eletromagnético que contrai a musculatura em profundidade, para tônus e contorno do abdômen, dos glúteos, dos braços e das coxas, com plano definido pela dermatologista.",
    hero_btn="Conhecer o aparelho",
    pills=[('wave', 'Contração', 'estímulo muscular intenso'), ('layers', 'Tônus', 'abdômen, glúteos, braços e coxas'), ('clock', 'Rotina', 'sem afastamento das atividades'), ('shield', 'Critério médico', 'plano definido na avaliação')],
    device=("tp-cmslim", 1120, 1400), device_alt="Aparelho CMSlim na clínica",
    device_lead="Aparelho da coreana Daeyang Medical. O campo eletromagnético de alta intensidade provoca contrações musculares fortes e repetidas, sem esforço ativo da paciente.",
    device_ticks=["Aplicadores posicionados conforme a área tratada", "Contrações mais intensas do que as de um treino voluntário", "Pode complementar a atividade física e os hábitos"],
    dores=("comp-18", 650, 900, "“Eu treino, mas o abdômen <em>não muda.</em>”",
           ["Faço exercício e mesmo assim sinto o corpo sem firmeza.", "A barriga ficou diferente depois da gestação.", "Não tenho tempo para mais horas de academia.", "Não quero nenhum procedimento com cortes."],
           "O músculo também faz parte do contorno, <em>e pode ser estimulado.</em>"),
    virada=("Mais <em>tônus e firmeza</em>, com orientação", ["Abdômen sem tônus", "Glúteos sem firmeza", "Pouco tempo para treinar", "Receio de cirurgia"],
            ["Fortalecimento muscular com o aparelho", "Sessões que cabem na rotina", "Plano combinado com os hábitos", "Evolução acompanhada pela médica"], "comp-13"),
    ind_h2="Áreas que o <em>CMSlim</em> trata",
    pcards=[("comp-13", "center 40%", "Corpo", "Abdômen", "Tônus da musculatura abdominal e contorno da cintura."),
            ("comp-18", "center 30%", "Corpo", "Glúteos", "Firmeza e contorno da região dos glúteos."),
            ("comp-12", "center 40%", "Corpo", "Braços e coxas", "Estímulo muscular em áreas que pedem mais firmeza.")],
    how_deco="comp-5", how_eyebrow="Como funciona", how_h2="O que acontece <em>no músculo</em>", how_lead="Uma sessão de cerca de 30 minutos por área, deitada e sem esforço.",
    how_cards=[('wave', 'Estímulo', 'O campo eletromagnético ativa os nervos que comandam o músculo.'), ('layers', 'Contração', 'O músculo contrai de forma intensa e repetida.'), ('heart', 'Depois', 'A região pode ficar dolorida como após um treino.'), ('clock', 'Série', 'As sessões são feitas em série, com intervalo de alguns dias.')],
    consulta_img=("dra-07-recepcao-corpo", 1054, 1492, 452), consulta_h2="Um plano para <em>o seu corpo.</em>",
    consulta_ticks=["Avaliação das áreas, do histórico e dos objetivos", "Escolha entre CMSlim, outra tecnologia ou combinação", "Orientação sobre hábitos e atividade física"],
    steps=[("Agende", "Fale com a equipe pelo WhatsApp e escolha o horário."), ("Avaliação", "A Dra. Vanessa avalia as áreas e define se o CMSlim é indicado."), ("Sessões", "Série de sessões conforme o plano."), ("Retorno", "Reavaliação para acompanhar a evolução.")],
    faq_deco="comp-8",
    faq=[("Dói?", "Em geral não. A sensação é de contrações musculares fortes, e a região pode ficar dolorida como depois de um treino."),
         ("Emagrece?", "Não é um tratamento para perder peso. O foco é o tônus muscular e o contorno."),
         ("Substitui a academia?", "Não. Pode complementar a atividade física e os hábitos, que continuam importantes."),
         ("Quantas sessões são necessárias?", "Em geral uma série de sessões, com intervalo de alguns dias. O número depende da área e do objetivo."),
         ("Quem não pode fazer?", "Não é indicado, por exemplo, na gestação, com marca-passo ou implantes metálicos na área, hérnias ou cirurgias recentes. A avaliação confirma cada caso.")],
    cta="Um corpo com <em>mais firmeza</em> começa na avaliação.",
    footer=[("../unyque-pro/", "Unyque Pro")]),

  dict(key="perfection-mode", name="Perfection Mode", path="perfection-mode/", nav="O aparelho",
    title="Perfection Mode em Campinas | Radiofrequência monopolar — Dra. Vanessa Barcellos",
    desc="Perfection Mode em Campinas: radiofrequência monopolar para firmeza da pele do rosto e do corpo, sem agulhas e sem afastamento. Avaliação com a dermatologista Dra. Vanessa Barcellos, no Cambuí.",
    hero=("dra-01-branco", 1080, 1350, 512), eyebrow="Radiofrequência monopolar", h1="Perfection Mode <em>em Campinas.</em>",
    lead="Radiofrequência monopolar que aquece as camadas profundas da pele, para firmeza do rosto e do corpo, sem agulhas e com plano definido pela dermatologista.",
    hero_btn="Conhecer o aparelho",
    pills=[('sparkle', 'Firmeza', 'estímulo de colágeno'), ('layers', 'Profundidade', 'calor nas camadas profundas'), ('clock', 'Rotina', 'em geral, sem afastamento'), ('shield', 'Critério médico', 'temperatura ajustada a cada pele')],
    device=("tp-perfection", 1120, 1400), device_alt="Aparelho Perfection Mode na clínica",
    device_lead="Plataforma de radiofrequência monopolar. A energia passa entre o aplicador e uma placa de retorno e aquece de forma controlada as camadas profundas da pele.",
    device_ticks=["Ponteiras para o rosto e para o corpo", "Temperatura acompanhada durante toda a sessão", "Sem agulhas e sem cortes"],
    dores=("comp-12", 731, 1300, "“Sinto a minha pele <em>mais solta.</em>”",
           ["O contorno do rosto já não é o mesmo.", "A barriga ficou flácida depois da gestação.", "Tenho receio de agulhas.", "Não posso parar a rotina para me recuperar."],
           "A firmeza da pele depende do colágeno, <em>e ele pode ser estimulado.</em>"),
    virada=("Uma pele com <em>mais firmeza</em>, sem agulhas", ["Pele com menos firmeza", "Flacidez no corpo", "Receio de agulhas", "Agenda sem espaço para recuperação"],
            ["Calor controlado nas camadas profundas", "Estímulo de colágeno ao longo dos meses", "Voltar à rotina no mesmo dia", "Evolução acompanhada pela médica"], "comp-3"),
    ind_h2="Áreas que o <em>Perfection Mode</em> trata",
    pcards=[("comp-3", "center 30%", "Rosto", "Rosto e mandíbula", "Firmeza da pele e contorno do rosto."),
            ("comp-11", "center 40%", "Pescoço", "Pescoço", "Pele do pescoço com menos firmeza."),
            ("comp-13", "center 40%", "Corpo", "Abdômen", "Flacidez da pele do abdômen."),
            ("comp-18", "center 30%", "Corpo", "Braços e coxas", "Pele com menos firmeza nos braços e nas coxas.")],
    how_deco="comp-4", how_eyebrow="Como funciona", how_h2="O que acontece <em>na sua pele</em>", how_lead="Uma sessão confortável, com a temperatura controlada do início ao fim.",
    how_cards=[('wave', 'Energia', 'A radiofrequência alcança as camadas profundas da pele.'), ('sparkle', 'Calor', 'O aquecimento contrai as fibras de colágeno existentes.'), ('leaf', 'Colágeno', 'O estímulo continua nas semanas seguintes.'), ('clock', 'Série', 'Sessões em série, com intervalo de algumas semanas.')],
    consulta_img=("dra-12-cortina", 1131, 1600, 452), consulta_h2="Firmeza planejada para <em>a sua pele.</em>",
    consulta_ticks=["Avaliação da pele, da flacidez e do histórico", "Escolha entre Perfection Mode, outra tecnologia ou combinação", "Número de sessões e cuidados definidos no plano"],
    steps=[("Agende", "Fale com a equipe pelo WhatsApp e escolha o horário."), ("Avaliação", "A Dra. Vanessa avalia a pele e define se o Perfection Mode é indicado."), ("Sessões", "Aplicação conforme o plano, com orientações claras."), ("Retorno", "Reavaliação para acompanhar a evolução.")],
    faq_deco="comp-6",
    faq=[("Dói?", "A sensação é de calor intenso, controlado durante toda a sessão e ajustado à sensibilidade de cada pessoa."),
         ("O que é radiofrequência monopolar?", "É uma forma de aplicar a radiofrequência em que a energia percorre o tecido entre o aplicador e uma placa, alcançando camadas mais profundas."),
         ("Preciso me afastar das atividades?", "Em geral, não. Pode haver uma vermelhidão leve, que passa em poucas horas."),
         ("Quando percebo mudanças?", "A produção de colágeno é gradual, ao longo de semanas a meses. A resposta varia de pessoa para pessoa."),
         ("Quem não pode fazer?", "Não é indicado, por exemplo, na gestação, com marca-passo ou implantes metálicos na área, ou com alterações de sensibilidade da pele. A avaliação confirma cada caso.")],
    cta="A firmeza da sua pele <em>começa na avaliação.</em>",
    footer=[("../linear-z/", "Linear Z")]),

  dict(key="virtue-rf", name="Virtue RF", path="virtue-rf/", nav="O aparelho",
    title="Virtue RF em Campinas | Radiofrequência microagulhada — Dra. Vanessa Barcellos",
    desc="Virtue RF em Campinas: radiofrequência microagulhada para textura, poros, cicatrizes de acne e firmeza da pele. Avaliação com a dermatologista Dra. Vanessa Barcellos, no Cambuí.",
    hero=("dra-09-atendimento", 1080, 1350, 512), eyebrow="Radiofrequência microagulhada", h1="Virtue RF <em>em Campinas.</em>",
    lead="Radiofrequência microagulhada para textura, poros, cicatrizes de acne e firmeza da pele, com profundidade ajustada pela dermatologista a cada caso.",
    hero_btn="Conhecer o aparelho",
    pills=[('drop', 'Textura', 'poros e relevo da pele'), ('sparkle', 'Cicatrizes', 'marcas de acne'), ('leaf', 'Colágeno', 'estímulo em profundidade'), ('shield', 'Critério médico', 'ajustado a cada tipo de pele')],
    device=("tp-virtue", 1120, 1400), device_alt="Aparelho Virtue RF na clínica",
    device_lead="Radiofrequência microagulhada da coreana ShenB. Microagulhas muito finas entram na pele e liberam a energia na profundidade escolhida pela médica.",
    device_ticks=["Profundidade ajustada a cada região do rosto", "Ponteiras para áreas delicadas e para o corpo", "Recuperação curta, explicada antes da sessão"],
    dores=("comp-16", 736, 1030, "“A textura da minha pele <em>me incomoda.</em>”",
           ["Meus poros estão cada vez mais aparentes.", "As marcas de acne ainda aparecem na foto.", "Sinto a pele sem viço e sem firmeza.", "Tenho medo de manchar com laser."],
           "A renovação da pele começa por dentro, <em>na profundidade certa.</em>"),
    virada=("Uma pele com <em>textura mais uniforme</em>", ["Poros e textura irregular", "Cicatrizes de acne", "Pele sem firmeza", "Receio de manchar"],
            ["Energia na profundidade escolhida", "Estímulo de colágeno ao longo dos meses", "Recuperação curta e planejada", "Plano pensado para o seu tipo de pele"], "comp-9"),
    ind_h2="Quando o <em>Virtue RF</em> pode ser indicado",
    pcards=[("comp-16", "center 30%", "Textura", "Poros e textura", "Pele com relevo irregular e poros aparentes."),
            ("comp-9", "center 30%", "Acne", "Cicatrizes de acne", "Marcas que ficaram depois da acne."),
            ("comp-17", "center 30%", "Firmeza", "Linhas e flacidez leve", "Linhas finas e pele com menos firmeza."),
            ("comp-12", "center 40%", "Pescoço", "Pescoço e colo", "Textura e firmeza da pele do pescoço e do colo.")],
    how_deco="comp-17", how_eyebrow="Antes, durante e depois", how_h2="Uma recuperação <em>planejada</em>", how_lead="Cada etapa é explicada antes, para você organizar a sua rotina.",
    how_cards=[('shield', 'Preparo', 'Cuidados com a pele e com o sol antes da sessão.'), ('drop', 'Sessão', 'Com anestésico tópico; pode haver ardor.'), ('heart', 'Primeiros dias', 'Vermelhidão por cerca de 1 a 3 dias, em geral.'), ('clock', 'Evolução', 'O colágeno se forma ao longo de semanas a meses.')],
    consulta_img=("dra-11-madeira", 1131, 1600, 452), consulta_h2="A profundidade certa para <em>a sua pele.</em>",
    consulta_ticks=["Avaliação do tipo de pele, das marcas e do risco de manchas", "Escolha entre Virtue RF, laser ou combinação", "Escolha do melhor momento para a sessão"],
    steps=[("Agende", "Fale com a equipe pelo WhatsApp e escolha o horário."), ("Avaliação", "A Dra. Vanessa analisa a pele e define se o Virtue RF é indicado."), ("Sessão", "Aplicação com anestésico tópico e orientações por escrito."), ("Retorno", "Acompanhamento da recuperação e da evolução.")],
    faq_deco="comp-10",
    faq=[("Dói?", "É usado anestésico tópico. Pode haver ardor durante a sessão, que diminui nas horas seguintes."),
         ("Preciso me afastar das atividades?", "Em geral, a vermelhidão dura de 1 a 3 dias, e muitas pessoas voltam à rotina rapidamente."),
         ("Quantas sessões são necessárias?", "Em geral de 2 a 4 sessões, com intervalo de 4 a 6 semanas. O número é definido no plano."),
         ("Pode ser feito em pele morena?", "Pode ser uma opção para vários tipos de pele, sempre após avaliação, porque o risco de manchas é discutido caso a caso."),
         ("Quem não pode fazer?", "Não é indicado, por exemplo, na gestação, com acne inflamada, infecção ou herpes ativo, tendência a queloide ou uso recente de isotretinoína. A avaliação confirma cada caso.")],
    cta="Uma pele com <em>nova textura</em> começa na avaliação.",
    footer=[("../laser-co2/", "Laser de CO₂")]),
]

LP_NOVAS += [
  dict(key="luz-intensa-pulsada", name="Luz Intensa Pulsada", path="luz-intensa-pulsada/", nav="A tecnologia", msg_name="na Luz Intensa Pulsada",
    title="Luz Intensa Pulsada em Campinas | Manchas de sol e vermelhidão — Dra. Vanessa Barcellos",
    desc="Luz Intensa Pulsada (LIP) em Campinas para manchas de sol, sardas, vermelhidão e vasinhos. Avaliação com a dermatologista Dra. Vanessa Barcellos, no Cambuí.",
    hero=("dra-02-vinho", 1080, 1350, 640), eyebrow="Manchas e vermelhidão", h1="Luz Intensa Pulsada <em>em Campinas.</em>",
    lead="Luz de amplo espectro para manchas de sol, sardas, vermelhidão e vasinhos, com filtros e intensidade escolhidos pela dermatologista para cada pele.",
    hero_btn="Conhecer a tecnologia",
    pills=[('star', 'Manchas', 'manchas de sol e sardas'), ('drop', 'Vermelhidão', 'rosácea e vasinhos'), ('clock', 'Rotina', 'sessões rápidas'), ('shield', 'Critério médico', 'filtros ajustados a cada pele')],
    device_tframe=("tc-lip", 501, 1033, "LIP"), device_alt="Aparelho de Luz Intensa Pulsada",
    device_h2="Conheça a <em>Luz Intensa Pulsada</em>",
    device_lead="Não é um laser: é uma luz de amplo espectro. Filtros escolhem os comprimentos de onda para atingir o pigmento das manchas ou os vasinhos.",
    device_ticks=["Filtros escolhidos para cada alvo e tipo de pele", "Resfriamento durante a aplicação", "Sessões rápidas, em geral sem afastamento"],
    dores=("comp-7", 729, 1300, "“As manchas de sol <em>tomaram o meu rosto.</em>”",
           ["As manchas aparecem mais a cada verão.", "Meu rosto vive vermelho.", "Já tentei cremes e não resolveu.", "Tenho medo de manchar mais."],
           "Mancha e vermelhidão têm causa, <em>e a luz certa pode ajudar.</em>"),
    virada=("Um tom de pele <em>mais uniforme</em>", ["Manchas de sol", "Vermelhidão constante", "Cremes sem resposta", "Medo de piorar"],
            ["Luz filtrada para cada alvo", "Sessões rápidas e planejadas", "Orientação de fotoproteção", "Acompanhamento da evolução"], "comp-10"),
    ind_h2="Quando a <em>LIP</em> pode ser indicada",
    pcards=[("comp-17", "center 30%", "Manchas", "Manchas de sol", "Manchas e melanoses do rosto, do colo e das mãos."),
            ("comp-16", "center 30%", "Sardas", "Sardas", "Sardas e pequenas manchas acastanhadas."),
            ("comp-1", "center 30%", "Vermelhidão", "Rosácea e vasinhos", "Vermelhidão persistente e vasinhos do rosto."),
            ("comp-12", "center 40%", "Colo", "Pescoço e colo", "Manchas e vermelhidão do pescoço e do colo.")],
    how_deco="comp-1", how_eyebrow="Como funciona", how_h2="O que acontece <em>na sua pele</em>", how_lead="Sessões de cerca de 20 a 40 minutos, com resfriamento.",
    how_cards=[('star', 'Luz', 'A luz é absorvida pelo pigmento ou pelo sangue dos vasinhos.'), ('drop', 'Manchas', 'O pigmento escurece e descama em 5 a 10 dias.'), ('heart', 'Vasinhos', 'O calor leva à reabsorção dos vasinhos.'), ('clock', 'Série', 'Em geral 3 a 5 sessões, a cada 3 ou 4 semanas.')],
    consulta_img=("dra-12-cortina", 1131, 1600, 452), consulta_h2="A luz certa para <em>a sua pele.</em>",
    consulta_ticks=["Avaliação das manchas e do tipo de pele", "Escolha entre LIP, laser ou combinação", "Orientação de fotoproteção antes e depois"],
    steps=[("Agende", "Fale com a equipe pelo WhatsApp e escolha o horário."), ("Avaliação", "A Dra. Vanessa analisa as manchas e define se a LIP é indicada."), ("Sessões", "Aplicação conforme o plano, com resfriamento."), ("Retorno", "Acompanhamento da evolução entre as sessões.")],
    faq_deco="comp-9", faq_title="Dúvidas sobre a <em>Luz Intensa Pulsada</em>",
    dep_title="Quem já fez a Luz Intensa Pulsada <em>conta como foi</em>",
    faq=[("LIP é laser?", "Não. É uma luz de amplo espectro, filtrada para cada alvo."),
         ("Dói?", "A sensação é de um estalo de elástico na pele, com resfriamento durante a aplicação."),
         ("As manchas escurecem?", "É comum escurecerem antes de descamar, nos dias seguintes à sessão."),
         ("Serve para melasma?", "Exige cautela, porque pode piorar alguns casos. A indicação é individual."),
         ("Preciso evitar o sol?", "Sim, antes e depois das sessões, com fotoproteção diária. Pele bronzeada não deve ser tratada.")],
    cta="Uma pele com <em>tom mais uniforme</em> começa na avaliação.",
    footer=[("../melasma-e-manchas/", "Melasma e manchas")]),

  dict(key="laser-acroma", name="Laser Acroma", path="laser-acroma/", nav="O laser",
    title="Laser Acroma em Campinas | Manchas e melasma — Dra. Vanessa Barcellos",
    desc="Laser Acroma em Campinas para manchas, sardas e controle do melasma, com sessões e acompanhamento da dermatologista Dra. Vanessa Barcellos, no Cambuí.",
    hero=("dra-03-creme", 1080, 1350, 512), eyebrow="Manchas e melasma", h1="Laser Acroma <em>em Campinas.</em>",
    lead="Laser de pulsos ultracurtos voltado ao pigmento, usado no controle de manchas e do melasma, com sessões e acompanhamento da dermatologista.",
    hero_btn="Conhecer o laser",
    pills=[('leaf', 'Pigmento', 'manchas e melasma'), ('sparkle', 'Precisão', 'pulsos ultracurtos'), ('clock', 'Rotina', 'vermelhidão leve por horas'), ('shield', 'Critério médico', 'energia baixa e repetida')],
    device_tframe=("tc-acroma", 495, 1200, "Acroma"), device_alt="Laser Acroma da plataforma Etherea MX",
    device_lead="O Acroma faz parte da plataforma brasileira Etherea MX, da Vydence. Seus pulsos muito rápidos fragmentam o pigmento com pouco aquecimento ao redor.",
    device_ticks=["Dois comprimentos de onda para pigmentos mais profundos ou superficiais", "No melasma, energias baixas em várias sessões", "Combinado com cuidados em casa e fotoproteção"],
    dores=("comp-10", 736, 919, "“As manchas <em>sempre voltam.</em>”",
           ["O melasma não me deixa sair sem maquiagem.", "Já tentei de tudo e as manchas voltam.", "Tenho medo de o laser piorar.", "Cansei de esconder a minha pele."],
           "O melasma é crônico, <em>mas pode ser controlado com método.</em>"),
    virada=("Mais <em>controle sobre as manchas</em>", ["Manchas que voltam", "Maquiagem para esconder", "Medo de piorar", "Tratamentos sem direção"],
            ["Laser em energia segura para o pigmento", "Plano combinado e realista", "Rotina de cuidados em casa", "Acompanhamento contínuo"], "comp-17"),
    ind_h2="Quando o <em>Acroma</em> pode ser indicado",
    pcards=[("comp-10", "center 30%", "Melasma", "Melasma", "Controle do melasma, em tratamento combinado."),
            ("comp-17", "center 30%", "Manchas", "Manchas de sol", "Manchas acastanhadas causadas pelo sol."),
            ("comp-16", "center 30%", "Sardas", "Sardas", "Sardas e pequenas manchas do rosto."),
            ("comp-9", "center 30%", "Inflamação", "Manchas pós-inflamatórias", "Manchas que ficaram depois de espinhas ou lesões.")],
    how_deco="comp-16", how_eyebrow="Como funciona", how_h2="O que acontece <em>na sua pele</em>", how_lead="Sessões curtas, de cerca de 15 a 30 minutos, em geral sem anestesia.",
    how_cards=[('sparkle', 'Pulsos', 'Pulsos muito rápidos fragmentam o pigmento.'), ('leaf', 'Pigmento', 'O organismo remove os fragmentos ao longo do tempo.'), ('heart', 'Depois', 'Vermelhidão leve por algumas horas.'), ('clock', 'Série', 'No melasma, muitas vezes de 5 a 10 sessões, com manutenção.')],
    consulta_img=("dra-11-madeira", 1131, 1600, 452), consulta_h2="Um plano para <em>as suas manchas.</em>",
    consulta_ticks=["Avaliação do tipo de mancha e do tipo de pele", "Combinação de laser, cremes e fotoproteção", "Manutenção planejada ao longo do ano"],
    steps=[("Agende", "Fale com a equipe pelo WhatsApp e escolha o horário."), ("Avaliação", "A Dra. Vanessa avalia as manchas e define o plano."), ("Sessões", "Aplicações em série, com orientações de cuidado."), ("Manutenção", "Acompanhamento para manter o controle.")],
    faq_deco="comp-7",
    faq=[("O laser cura o melasma?", "Não há cura definitiva. O laser pode ajudar no controle, junto com outros cuidados."),
         ("Dói?", "Em geral é bem tolerado, com estalos leves, sem necessidade de anestesia."),
         ("Por que tantas sessões?", "No melasma, usam-se energias baixas e repetidas para reduzir o risco de piora."),
         ("Posso fazer no verão?", "Depende do caso, mas a fotoproteção rigorosa é essencial."),
         ("Quem não pode fazer?", "Pele bronzeada, uso de medicamentos fotossensibilizantes e gestação pedem cuidado. A avaliação confirma cada caso.")],
    cta="O controle das manchas <em>começa na avaliação.</em>",
    footer=[("../melasma-e-manchas/", "Melasma e manchas")]),

  dict(key="preenchimentos", name="Preenchimento", path="preenchimento/", nav="O tratamento", msg_name="em preenchimento facial",
    title="Preenchimento facial em Campinas | Ácido hialurônico — Dra. Vanessa Barcellos",
    desc="Preenchimento facial com ácido hialurônico em Campinas, com foco em naturalidade: volume, contorno e sulcos. Avaliação com a dermatologista Dra. Vanessa Barcellos, no Cambuí.",
    hero=("dra-04-rosa", 1080, 1350, 640), eyebrow="Injetáveis", h1="Preenchimento facial <em>em Campinas.</em>",
    lead="Ácido hialurônico para repor volume, definir contornos e suavizar sulcos, com aplicação planejada pela dermatologista para preservar a naturalidade do rosto.",
    hero_btn="Conhecer o tratamento",
    pills=[('drop', 'Volume', 'reposição com ácido hialurônico'), ('face', 'Contorno', 'queixo, mandíbula e lábios'), ('heart', 'Naturalidade', 'coerente com o seu rosto'), ('shield', 'Critério médico', 'anatomia avaliada antes')],
    device=("tp-preench", 675, 1200), device_alt="Preparação do ácido hialurônico na clínica", device_eyebrow="O tratamento",
    device_h2="Ácido hialurônico, <em>com naturalidade</em>",
    device_lead="O ácido hialurônico já existe na pele. Em forma de gel, ele é aplicado na camada indicada para cada região, repõe volume e dá sustentação. É absorvível e pode ser dissolvido se houver indicação.",
    device_ticks=["Gel de densidade escolhida para cada área", "Aplicação com agulha ou cânula, conforme a região", "Retorno para avaliar e ajustar"],
    dores=("comp-6", 736, 1104, "“Pareço <em>mais cansada</em> do que estou.”",
           ["O rosto perdeu volume com o tempo.", "Os sulcos me deixam com ar de cansaço.", "Tenho medo de ficar com o rosto inchado.", "Não sei se preenchimento é para mim."],
           "Repor volume não é mudar o rosto, <em>é devolver o que o tempo levou.</em>"),
    virada=("Um rosto <em>descansado e natural</em>", ["Volume que o tempo levou", "Aspecto de cansaço", "Medo de exagero", "Dúvida sobre a indicação"],
            ["Reposição discreta e planejada", "Doses pensadas para o seu rosto", "Entender cada etapa antes", "Acompanhamento depois da aplicação"], "comp-14"),
    ind_h2="Onde o <em>preenchimento</em> pode ser indicado",
    pcards=[("comp-6", "center 25%", "Volume", "Maçãs do rosto", "Reposição do volume que diminuiu com o tempo."),
            ("comp-16", "center 30%", "Sulcos", "Sulcos", "Suavização de sulcos ao redor do nariz e da boca."),
            ("comp-7", "center 30%", "Lábios", "Lábios", "Contorno e hidratação, com proporção."),
            ("comp-14", "center 30%", "Contorno", "Queixo e mandíbula", "Definição do contorno e harmonia do perfil.")],
    how_deco="comp-5", how_eyebrow="Antes, durante e depois", how_h2="Cada etapa <em>planejada</em>", how_lead="A aplicação leva de 30 a 60 minutos, com conforto.",
    how_cards=[('face', 'Avaliação', 'Análise da anatomia, das proporções e do histórico.'), ('drop', 'Aplicação', 'Com anestésico tópico; muitos géis já contêm anestésico.'), ('heart', 'Primeiros dias', 'Inchaço ou roxos podem durar alguns dias.'), ('clock', 'Retorno', 'Reavaliação para conferir e ajustar.')],
    consulta_img=("dra-07-recepcao-corpo", 1054, 1492, 452), consulta_h2="Naturalidade em <em>primeiro lugar.</em>",
    consulta_ticks=["Avaliação do rosto como um todo, não só de uma área", "Indicação de preenchimento, bioestimulador ou outra opção", "Explicação de riscos, cuidados e alternativas"],
    steps=[("Agende", "Fale com a equipe pelo WhatsApp e escolha o horário."), ("Avaliação", "A Dra. Vanessa avalia o rosto e define se o preenchimento é indicado."), ("Aplicação", "Procedimento planejado, com orientações claras."), ("Retorno", "Reavaliação para conferir e ajustar.")],
    faq_deco="comp-15", faq_title="Dúvidas sobre o <em>preenchimento</em>",
    dep_title="Quem já fez preenchimento <em>conta como foi</em>",
    faq=[("É reversível?", "O ácido hialurônico pode ser dissolvido com uma enzima, se houver indicação médica."),
         ("Quanto tempo dura?", "Geralmente meses, com variação por região, produto e organismo."),
         ("Dói?", "O desconforto costuma ser tolerável, com anestésico tópico ou no próprio gel."),
         ("Vou ficar com o rosto artificial?", "O plano é feito para manter as proporções do seu rosto. A quantidade e as áreas são combinadas na avaliação."),
         ("Quem não pode fazer?", "Não é indicado, por exemplo, na gestação e na amamentação, com infecção ou herpes ativo no local ou alergia aos componentes. A avaliação confirma cada caso.")],
    cta="Um rosto descansado <em>começa na avaliação.</em>",
    footer=[("../fios-aptos/", "Fios Aptos")]),

  dict(key="toxina-botulinica", name="Toxina botulínica", path="toxina-botulinica/", nav="O tratamento", msg_name="na aplicação de toxina botulínica",
    title="Toxina botulínica em Campinas | Linhas de expressão — Dra. Vanessa Barcellos",
    desc="Aplicação de toxina botulínica em Campinas para suavizar linhas de expressão com naturalidade, com dose individualizada pela dermatologista Dra. Vanessa Barcellos, no Cambuí.",
    hero=("dra-05-bege", 1122, 1402, 512), eyebrow="Linhas de expressão", h1="Toxina botulínica <em>em Campinas.</em>",
    lead="Aplicação médica para suavizar as linhas de expressão e ajudar a preveni-las, com dose individualizada para manter os movimentos naturais do rosto.",
    hero_btn="Conhecer o tratamento",
    pills=[('face', 'Expressão', 'linhas suavizadas'), ('heart', 'Naturalidade', 'movimento preservado'), ('clock', 'Rotina', 'volta às atividades no mesmo dia'), ('shield', 'Critério médico', 'dose individualizada')],
    device=("tp-botox", 736, 1104), device_alt="Preparo da aplicação de toxina botulínica", device_eyebrow="O tratamento",
    device_h2="Como a <em>toxina botulínica</em> age",
    device_lead="É um medicamento de prescrição e aplicação médica. Ele relaxa por um tempo músculos específicos, e a pele sobre eles vinca menos. O efeito é gradual e reversível.",
    device_ticks=["Pontos e doses definidos para cada rosto", "Efeito completo em cerca de duas semanas", "Retorno para avaliar e ajustar"],
    dores=("comp-8", 736, 1104, "“Pareço <em>brava ou preocupada</em> sem estar.”",
           ["As linhas da testa ficam marcadas nas fotos.", "Tenho rugas entre as sobrancelhas.", "Tenho medo de ficar com a cara congelada.", "Tenho receio de a sobrancelha cair."],
           "Suavizar não é apagar a expressão, <em>é deixá-la mais leve.</em>"),
    virada=("Uma expressão <em>mais leve</em>, com movimento", ["Linhas marcadas", "Expressão de cansaço", "Medo de congelar", "Dúvida sobre a dose"],
            ["Linhas suavizadas com naturalidade", "Dose individualizada", "Entender o que é indicado", "Retorno para ajustes"], "comp-9"),
    ind_h2="Onde a <em>toxina botulínica</em> pode ser indicada",
    pcards=[("comp-9", "center 30%", "Testa", "Testa", "Linhas horizontais da testa."),
            ("comp-10", "center 30%", "Olhar", "Entre as sobrancelhas e pés de galinha", "Linhas da região dos olhos e da glabela."),
            ("comp-11", "center 40%", "Pescoço", "Pescoço", "Bandas do pescoço, em casos selecionados."),
            ("comp-15", "center 30%", "Terapêutico", "Suor excessivo", "Hiperidrose das axilas, das mãos ou dos pés.")],
    how_deco="comp-3", how_eyebrow="Antes, durante e depois", how_h2="Simples, <em>com critério</em>", how_lead="A aplicação leva de 15 a 30 minutos, com agulha muito fina.",
    how_cards=[('face', 'Avaliação', 'Análise da mímica e das linhas de cada pessoa.'), ('drop', 'Aplicação', 'Agulha muito fina; em geral sem anestesia.'), ('clock', 'Efeito', 'Começa em alguns dias e se completa em duas semanas.'), ('heart', 'Retorno', 'Reavaliação em cerca de 15 dias.')],
    consulta_img=("dra-06-recepcao", 1054, 1492, 452), consulta_h2="Movimento preservado, <em>linhas suavizadas.</em>",
    consulta_ticks=["Avaliação da mímica e do que incomoda você", "Dose e pontos definidos para o seu rosto", "Retorno incluído no acompanhamento"],
    steps=[("Agende", "Fale com a equipe pelo WhatsApp e escolha o horário."), ("Avaliação", "A Dra. Vanessa avalia a mímica e define a indicação."), ("Aplicação", "Procedimento rápido, com orientações claras."), ("Retorno", "Reavaliação em cerca de 15 dias.")],
    faq_deco="comp-14", faq_title="Dúvidas sobre a <em>toxina botulínica</em>",
    dep_title="Quem já fez toxina botulínica <em>conta como foi</em>",
    faq=[("Vou perder a expressão?", "A dose e os pontos são planejados para suavizar, preservando a mímica, conforme o objetivo combinado."),
         ("Quando aparece o efeito?", "Começa em alguns dias e se estabiliza em cerca de duas semanas."),
         ("Quanto tempo dura?", "Em geral de 3 a 6 meses, com variação de pessoa para pessoa."),
         ("É seguro?", "É um medicamento aprovado pela Anvisa para uso médico. Riscos e cuidados são discutidos na consulta."),
         ("Quem não pode fazer?", "Não é indicado, por exemplo, na gestação e na amamentação, em doenças neuromusculares ou com infecção no local. A avaliação confirma cada caso.")],
    cta="Uma expressão mais leve <em>começa na avaliação.</em>",
    footer=[("../preenchimento/", "Preenchimento")]),
]

if __name__ == "__main__":
    if any(DEP_EX.values()): print('AVISO: há depoimentos de exemplo (DEP_EX). Trocar pelos reais antes de publicar no domínio.')
    home(); linearz(); fotona(); melasma(); laser_co2(); fios_aptos(); unyque(); pele_cabelo(); pele_cabelo_lp()
    for c in LP_NOVAS: lp_tech(c)
    for t in TECHS: tech_page(t)
    urls = ["", "pele-e-cabelo/", "linear-z/", "fotona/", "melasma-e-manchas/", "laser-co2/", "fios-aptos/", "unyque-pro/", "dermatologista-pele-e-cabelo/", "cmslim/", "perfection-mode/", "virtue-rf/", "luz-intensa-pulsada/", "laser-acroma/", "preenchimento/", "toxina-botulinica/"] + [f"tecnologias/{t['slug']}/" for t in TECHS]
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{SITE}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\nDisallow: /propostas/\n\nSitemap: {SITE}sitemap.xml\n")
