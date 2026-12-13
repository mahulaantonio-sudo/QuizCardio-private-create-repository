# Quiz Cardio – aplicação Android

Quiz diário de cardiologia (Harrison, 19.ª ed., cap. 264–304). Versão 2.0: 253 questões em 10 temas, 53 delas com imagem (traçados de ECG, fonocardiogramas, pulso arterial e venoso), e 10 vídeos animados com legendas, um por tema.

- 20 questões por dia, com nota de 0 a 10.
- Dias 1–10: um tema por dia. Depois disso, as questões são aleatórias e as que errou aparecem mais vezes.
- Cada erro é corrigido logo, com a explicação, o capítulo e um botão para o vídeo do tema.
- Ficam guardados o histórico, a média e a percentagem de acerto por tema.
- Há uma notificação diária às 21h00.
- Funciona sem internet e o progresso fica guardado no telemóvel.

## Opção A – Compilar sem instalar nada (GitHub)
1. Crie uma conta gratuita em github.com e um repositório novo (pode ser privado).
2. Escolha "uploading an existing file" e arraste **todo o conteúdo** desta pasta, incluindo a pasta `.github`. Depois clique em "Commit changes".
3. Abra o separador **Actions**. A compilação "Compilar APK" começa sozinha e demora cerca de 3–5 minutos.
4. Quando o ícone ficar verde, abra a execução e descarregue **QuizCardio-apk** em "Artifacts". Vem um .zip com o ficheiro .apk lá dentro.
5. Passe o .apk para o telemóvel, abra-o e autorize "Instalar apps de origem desconhecida".

> Nota: no Windows, a pasta `.github` às vezes fica oculta. Se não for enviada, crie no GitHub o ficheiro
> `.github/workflows/build-apk.yml` (Add file → Create new file) e cole lá o conteúdo do ficheiro com o mesmo nome.

## Opção B – Android Studio
1. Abra o Android Studio e escolha File → Open, selecionando esta pasta. Espere que o Gradle termine a sincronização.
2. Ligue o telemóvel por USB, com a depuração USB ativa, e carregue em ▶ Run.
   Para ter um ficheiro APK: Build → Build App Bundle(s)/APK(s) → Build APK(s).

## Personalizar
- Hora do lembrete: altere `HOUR` e `MINUTE` em `app/src/main/java/pt/mahula/quizcardio/ReminderReceiver.java`.
- Questões: estão em `app/src/main/assets/index.html`, no bloco `<script id="bank">`.

Requisito: Android 8.0 ou superior.
