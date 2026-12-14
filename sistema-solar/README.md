# Sistema Solar de Bolso: Realidade Aumentada

Projeto Final "Camadas do Real", UC Realidade Virtual e Aumentada, CTeSP DTAM 2026/27
Tecnologia: **MindAR + A-Frame + JavaScript** (WebAR, corre no browser do telemóvel)

## Conceito
Três cartões impressos (Terra, Marte e Saturno) parecem simples ilustrações. Com a câmara do telemóvel, cada cartão revela uma "camada" escondida: o planeta em 3D, as suas luas, o seu som, os seus dados e a forma como se compara com os outros. A RA transforma um cartão estático numa pequena exploração do planeta.

## Como experimentar
1. Imprime `imprimir/cartoes_para_imprimir.pdf` (A4 horizontal, a cores) ou abre os PNG de `assets/targets/` noutro ecrã.
2. Publica o projeto num endereço **https** (ver abaixo) e abre-o no telemóvel.
3. Carrega em **Começar**, permite a câmara e aponta para um cartão.

> A câmara só funciona em **https** (ou em `localhost`). Abrir o `index.html` diretamente no computador não chega.

## Publicar no GitHub Pages
1. Cria um repositório novo (ex.: `sistema-solar-ra`) e faz upload de **todo o conteúdo desta pasta** (o `index.html` tem de ficar na raiz).
2. Em *Settings → Pages*, escolhe *Branch: main* e */ (root)* e guarda.
3. Ao fim de 1 ou 2 minutos fica disponível em `https://<utilizador>.github.io/sistema-solar-ra/`.
4. Opcional: gera um QR code com o link e põe-no na folha dos cartões.

## Requisitos do enunciado → onde estão
| Requisito | Implementação |
|---|---|
| 2 ou mais imagens distintas | 3 cartões (`assets/targets/targets.mind`, índices 0, 1, 2) |
| Modelo 3D GLB | `assets/models/terra.glb`, `marte.glb`, `saturno.glb` (Saturno com anel) |
| Animações/transformações | Rotação dos planetas, órbita da Lua e de Fobos e Deimos, animação de entrada elástica (`pop-in`), mudança de escala e posição na comparação |
| 2 ou mais tipos de multimédia | Modelos 3D, **áudio** (som de cada planeta), **texto** (ficha e curiosidade), **imagem** (mapa da superfície) |
| 3 ou mais interações | 1) Parar/rodar, 2) Dados do planeta, 3) Ouvir o som, 4) Calculadora "Quanto pesavas lá?", 5) Comparar tamanhos |
| Interface para smartphone | Ecrã inicial com os 3 planetas à escala, visor "aponta para um cartão", barra de ferramentas fixa no fundo com ícones próprios, painéis de dados e de peso |
| Relação conceptual | Cada cartão mostra o planeta que a RA "abre" em camadas: forma, movimento, som, dados, escala |

## Estrutura
```
index.html            cena A-Frame + MindAR e interface HTML
css/style.css         estilos da interface (mobile-first)
js/data.js            conteúdos de cada planeta (textos, gravidade, raio…)
js/components.js      componentes A-Frame próprios: spin, pop-in, planet-target
js/app.js             lógica da interface e das 5 interações
libs/                 A-Frame 1.5.0 e MindAR 1.2.5 (cópias locais)
assets/targets/       cartões-alvo (PNG) + targets.mind compilado
assets/models/        modelos GLB
assets/textures/      texturas dos planetas (também usadas como "mapa" na ficha)
assets/audio/         sons ambiente (MP3, 20 s em loop)
imprimir/             PDF com os 3 cartões para imprimir
ferramentas/          scripts Python usados para gerar texturas, modelos, sons e cartões
```

## Como alterar
- **Textos e dados:** edita `js/data.js`.
- **Mudar ou acrescentar cartões:** usa o compilador oficial (https://hiukim.github.io/mind-ar-js-doc/tools/compile), carrega as imagens **pela ordem** Terra, Marte, Saturno, descarrega o `targets.mind` e substitui o de `assets/targets/`.
- **Usar modelos do Sketchfab:** descarrega em GLB, põe em `assets/models/` e muda o `src` em `<a-assets>`. Indica a licença no relatório.
- **Narração:** podes gravar a tua voz a ler a curiosidade (MP3) e trocar os ficheiros de `assets/audio/`.

## Testes feitos (para o relatório)
- Reconhecimento: cada cartão foi testado em 3 perspetivas diferentes, com 9/9 corretos e sem confusões entre cartões. Na 1.ª versão, Terra e Marte eram confundidos porque partilhavam demasiado design (textos dos dados, títulos com as mesmas letras, molduras iguais). A solução foi tirar os dados dos cartões e dar a cada um uma tipografia, um padrão geométrico (hexágonos, triângulos, retângulos) e uma constelação próprios.
- App completa testada em Chrome com câmara simulada: deteção dos 3 cartões, ficha, calculadora (55 kg → 20,9 kg em Marte), som e escala.
- **Falta:** testar no iPhone (Safari) com os cartões impressos e com diferentes luzes.

## Créditos
Texturas, modelos 3D, sons e cartões gerados proceduralmente para este projeto (scripts em `ferramentas/`). Bibliotecas: A-Frame (MIT), MindAR (MIT). Tipos de letra: Bricolage Grotesque e Atkinson Hyperlegible (SIL Open Font License), incluídos em `assets/fonts/`.
