# CardioSport – Quiz de Cardiologia Desportiva (Android)

Versão 3.10.0. App de estudo de cardiologia desportiva, atualizada segundo as diretrizes internacionais em vigor (dezembro de 2026). Funciona sem internet.

## O que tem
- **667 questões em 15 temas** (118 com imagem), incluindo **31 casos clínicos por fases** (27 de desporto e 4 de cardiologia pediátrica) (ECG de 12 derivações e traçados do atleta, painéis de extrassístoles em 4 derivações, esquemas de eco, RMC, angio-TC e DAE). Toque numa imagem para a ampliar.
- **Modos**: casos clínicos, treino diário (20 questões com repetição espaçada), desafio ECG, exame simulado (40 questões em 50 min), por tema e revisão de erros.
- **Atlas de ECG** (v3.8): os 50 traçados da app com semáforo IC25 e atitude, com filtros.
- **Guia SAV e fármacos**, **fichas de 86 fármacos** e **25 doenças cardíacas** com tratamento por fases.
- **11 lições animadas com legendas**: coração de atleta vs MCH, semáforo IC25, origem das EV, PCR em campo, TVPC na prova de esforço, regresso ao desporto após miocardite, WPW no atleta, ECG do atleta jovem e três de SAV.
- **Gamificação**: mascote animada (o Batimento), XP, níveis, sequência de dias, medalhas, confettis e sons.
- **Progresso**: acerto por tema, gráfico dos últimos 14 dias e histórico de notas.
- **Atlas 3D do coração** (v3.4): modelo anatómico real (BodyParts3D, © 2008 DBCLS, CC BY-SA 2.1 JP — ver `LICENSE-BodyParts3D.txt`) com quiz de localização por casos clínicos.
- O **Quiz Harrison (v2)**, de cardiologia geral, continua disponível a partir do ecrã inicial.
- Lembrete diário às 21h00.

## Fontes
Manual de Cardiologia Desportiva do COI · Consenso EAPC 2025 (achados anormais do ECG) · Consenso FIFA 2026 · ACC/AHA 2026 (atleta tático) · Consenso EAPC/AEPC 2026 (atletas pediátricos) · ERC 2025 (ressuscitação) · Consenso HRS 2024 (arritmias no atleta) e artigos da Heart Rhythm 2024 · Zorzi et al. 2023 (EV em atletas, SIC Sport) · Critérios Internacionais de ECG 2025 (IC25) · AHA/ACC 2025 (desporto competitivo) · ESC 2025 (miocardite/pericardite) · EAPC/ACC 2026 (atletas masters) · ESC 2020/2022/2023/2024. A lista completa está na app, em *Mais → Diretrizes e fontes*.

## Como obter o APK
Cada envio (push) para a branch `main` compila o APK automaticamente no GitHub Actions (3–5 min):
1. Abra o separador **Releases** do repositório e descarregue `CardioSport.apk` da versão mais recente. Também está na branch `apk`.
2. No telemóvel, abra o ficheiro e autorize "Instalar apps de origem desconhecida".

Instalar por cima da versão anterior mantém o progresso guardado.

## PC (Windows, Mac, Linux)
Na página **Releases** do repositório (versão mais recente):
| Sistema | Ficheiro | Notas |
|---|---|---|
| Windows | `CardioSport-Windows-Instalador-x.y.z.exe` | Instala com atalho no ambiente de trabalho. Se o SmartScreen avisar: **Mais informações → Executar mesmo assim**. |
| Windows (sem instalar) | `CardioSport-Windows-Portatil-x.y.z.exe` | Abre diretamente, por exemplo a partir de uma pen. |
| Mac | `CardioSport-Mac-x.y.z.dmg` | Arrastar para Aplicações. Na 1.ª vez: botão direito → **Abrir**. Se disser "danificada": `xattr -cr /Applications/CardioSport.app` no Terminal. |
| Linux | `CardioSport-Linux-x.y.z.AppImage` | `chmod +x` e abrir. |

As apps de PC não têm assinatura digital paga, por isso o sistema mostra um aviso na primeira abertura.

## iPhone / iPad
Os iPhones não instalam APK. A app está disponível como app web instalável:
1. No iPhone, abra no **Safari**: https://mahulaantonio-sudo.github.io/QuizCardio-private-create-repository/
2. Toque em **Partilhar** (quadrado com seta) e depois em **Adicionar ao ecrã principal**.
3. Abra-a pelo ícone do Batimento. Funciona em ecrã inteiro e sem internet, e o progresso fica guardado no iPhone.

Cada atualização na `main` atualiza também esta versão.

## Estrutura do projeto
```
src/                  código da app (editar aqui)
  app.js              lógica: modos, XP, repetição espaçada, ecrãs
  engine.js           ECG do atleta, painéis de EV, ilustrações, mascote
  lessons.js          lições animadas
  sav.js              guia de consulta SAV e fármacos (v3.6)
  farmacos.js         fichas de fármacos cardiovasculares (v3.7)
  doencas.js          doenças cardíacas e tratamento por fases (v3.7)
  style.css, index.tpl.html
tools/
  bank_texto.py       questões escritas
  bank_casos.py       casos clínicos por fases e reforço de temas (v3.3)
  bank_v35.py         consenso pediátrico 2026, ERC 2025 e 7 casos (v3.5)
  bank_v36.py         tema 14: SAV e farmacologia cardiovascular (v3.6)
  bank_v38.py         EAPC 2025 (ECG anormal), FIFA 2026, atleta tático e 5 casos (v3.8)
  bank_pediatria.py   cardiologia pediátrica e congénita, 4 casos pediátricos (v3.9)
  bank_ic26.py        regras do IC25 de 2026 (BJSM) para o semáforo do ECG (v3.10)
  bank_hrs2024.py     questões dos artigos Heart Rhythm 2024 (v3.1)
  bank_imagens.py     questões com imagem (geradas a partir das bibliotecas gráficas)
  build.py            junta tudo em app/src/main/assets/index.html
VERSION               número da versão
CHANGELOG.md          novidades de cada versão
DIRETRIZES.md         diretrizes seguidas e plano de atualização
```
Para gerar a app localmente: `python3 tools/build.py`. O workflow corre-o antes de compilar.

## Adicionar questões
Em `tools/bank_texto.py`:
```python
Q(tema, "Referência", "Pergunta?", "Resposta certa", ["Errada 1", "Errada 2", "Errada 3"], "Explicação.", nivel)
```
A app baralha as opções. **Os bancos novos acrescentam-se sempre no fim da lista em `build.py`**: o id de cada questão é a sua posição e é a chave do progresso guardado. Depois de adicionar, suba o número em `VERSION` e registe a alteração em `CHANGELOG.md`.

Requisito: Android 8.0 ou superior.
