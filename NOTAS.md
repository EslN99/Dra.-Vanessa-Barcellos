# Site Dra. Vanessa Barcellos — notas do projeto

## Estrutura
```
novo/
├── index.html              site principal
├── linear-z/index.html     landing page Linear Z
├── fotona/index.html       landing page Fotona
└── assets/ (css, js, logo, img)
tools/build.py             gera as 3 páginas (editar textos/blocos aqui e rodar: python tools/build.py)
antigo/paginas/            HTML e texto das páginas antigas (só consulta)
```
Ver localmente: `python -m http.server 8765 --directory novo` e abrir http://127.0.0.1:8765/
(abrir o index.html direto do disco também funciona, mas o mapa e as fontes pedem internet)

## Identidade
- **Logo: o original do site antigo** (`assets/logo/logo.webp` e `logo-branca.webp`), sem alterações.
- Cores derivadas do logo: rosé #B08683 / #CFA5A5, mauve #6B4E52, creme #F8F2EC; ameixa #35193A só como contraste escuro (o roxo que a Dra. gosta).
- Fontes: Cormorant Garamond (títulos), Jost (texto), Pinyon Script (marca d'água decorativa).

## Pendências (precisam de confirmação da clínica)
1. **RQE** da Dra. Vanessa (CFM exige). Há um `TODO` no rodapé das 3 páginas.
2. **WhatsApp**: o site antigo mostra (19) 98437-0800 e os botões antigos abriam 55 19 99974-0400. Está em `assets/js/main.js` (`WHATSAPP`).
3. **Foto do Linear Z**: não há foto do aparelho. Se existir, trocar na página do Linear Z. O aparelho "ovo" branco da foto da clínica não foi usado porque não sei qual é.
4. **Aparelhos identificados nas fotos pelos rótulos**: Fotona SP Dynamis, Virtue RF, Body Health.
5. **Equipe**: conferir nomes e registros.

## Conformidade (Resolução CFM 2.336/2023)
Removido: "zero dor", "+30.000 clientes", "50.000 pacientes", depoimentos de resultado, "referência na cidade". Mantido: "resultados variam", avaliação antes da indicação, sem preços, sem antes/depois.

## Instagram (@dravanessabarcellos) — próximas landing pages
Longevidade/regenerativo, Luz Intensa Pulsada, Fios e bioestimuladores, Laser CO₂, Botox e Preenchimento.
