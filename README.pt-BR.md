<p align="center"><img src="assets/andrios-logo.svg" alt="" width="112" height="112"></p>
<h1 align="center">AndriOS</h1>
<p align="center">iOS no Android, dentro de um app comum. <b>Um fork do <a href="https://github.com/tiann/iDroid">iDroid</a>.</b></p>
<p align="center"><a href="README.md">English</a></p>

> **O AndriOS é uma versão modificada do [iDroid](https://github.com/tiann/iDroid), de
> [tiann](https://github.com/tiann) e colaboradores.** O que faz o iOS rodar no Android é trabalho
> deles. O AndriOS não é o projeto oficial nem é endossado por ele. Problemas do AndriOS devem ser
> relatados aqui, não lá.

É um fork independente, focado em desempenho e em corrigir o que a comunidade relata. É
experimental: espere bugs e não guarde nele nada que você não possa perder.

## O que muda em relação ao iDroid

Fork do [iDroid 0.15.1](https://github.com/tiann/iDroid/tree/v0.15.1), feito em dezembro de 2026.

- Quando a GPU recusa até três quadros seguidos, a última imagem continua na tela, em vez de piscar
  preto. Isso esconde os quadros perdidos; a causa ainda está sendo investigada.
- Nome, identificador (`dev.vab.andrios`), ícone, animação e som próprios. Instala ao lado do iDroid
  e usa o próprio iOS.
- O iDroid Assistant (instalar IPA por compartilhamento) ficou de fora por enquanto.

O histórico do git mostra cada mudança, por cima do histórico do iDroid.

## O que precisa

Cerca de 11 GB de download e 50 GB livres, para o iOS. O AndriOS não contém software da Apple: o app
baixa o firmware dos servidores dela. Até agora só foi testado em um Poco F7 (Snapdragon 8s Gen 4,
Android 16). Para o resto, veja o [README do iDroid](https://github.com/tiann/iDroid/blob/v0.15.1/README.md)
e os [problemas conhecidos](KNOWN-ISSUES.md).

## Privacidade e segurança

- As permissões são as mesmas do iDroid. Servem para o iOS usar câmera, microfone, localização,
  Bluetooth e Wi-Fi do celular; o Android pergunta antes das sensíveis.
- Não foram encontrados anúncios, análise de uso nem rastreadores no código do app. O app em si
  acessa a Apple (firmware) e o GitHub (atualizações deste repositório). O que roda dentro do iOS
  tem as próprias conexões.
- Root e Shizuku são opcionais. O bootstrap de jailbreak também, e ele instala programas de terceiros
  (Procursus, Irisin, OwnGoal): não use se não souber o que é.
- O APK é depurável, como o do iDroid: quem tiver acesso por ADB ao seu celular desbloqueado consegue
  ler os dados do app.
- Os logs trazem dados do aparelho e dos apps. Confira antes de publicar.

## Compilar

No Linux, com Android SDK, NDK 30.0.16248370, Go e Java 21:

```sh
ANDROID_HOME=... ANDROID_NDK=... scripts/repack-apk.sh iDroid-v0.15.1.apk
```

O script compila o app e o `ikernel` deste repositório e pega do APK oficial do iDroid, sem mudanças,
as partes de iOS e as bibliotecas de GPU. O código delas é o
[iDroid v0.15.1](https://github.com/tiann/iDroid/tree/v0.15.1). Para compilar tudo, o que exige um
Mac, veja [docs/building.md](docs/building.md).

## Licença e créditos

[GPL-3.0-or-later](LICENSE), como o iDroid. Os direitos autorais do código original continuam com os
seus autores. O nome "iDroid" e a imagem dele pertencem àquele projeto ([TRADEMARKS.md](TRADEMARKS.md))
e só aparecem aqui para dizer de onde este trabalho vem.

A GPU usa [reims-vgpu](https://github.com/steelbrain/reims-vgpu),
[metal2vulkan](https://github.com/steelbrain/metal2vulkan) e [Mesa](https://www.mesa3d.org/). O app
lista a licença de cada componente em Configurações → Sobre.

iOS e iPhone são marcas da Apple Inc.; Android é marca da Google LLC. O AndriOS não é afiliado a
nenhuma delas nem endossado por elas.
