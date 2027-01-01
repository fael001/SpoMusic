# SpoMusic 0.2.1.6

[Español](README.md) · [English](README.en.md) · [Português (Brasil)](README.pt-BR.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md)

![SpoMusic](art/word.png)

Aplicativo independente, gratuito e de código aberto para Windows, mantido por FaelWTF, sob a licença GPL-3.0-only.

## Recursos

- Biblioteca de áudio com interface grafite e roxa, seleção de faixas e visualização de metadados e capas.
- Conversão e etiquetagem de áudio local (MP3, M4A, Opus, FLAC e WAV), registro de arquivos e backup das etiquetas.
- Consulta de metadados públicos do Spotify e uso exclusivo de fontes permitidas, com validação HTTPS e conferência de correspondências.
- Oito idiomas de interface com preferência salva: espanhol, inglês, português (Brasil), francês, russo, japonês, chinês simplificado e tradicional.

Use apenas arquivos próprios, de domínio público ou que você tenha autorização para baixar e converter. Respeite os termos de cada plataforma. O acesso a metadados não concede direitos sobre gravações, capas ou letras. SpoMusic não é um serviço do Spotify nem do YouTube.

## Instalar no Windows

[Instalador oficial](https://github.com/fael001/SpoMusic/releases/download/v0.2.1.6/SpoMusic-Setup-0.2.1.6.exe) · [Somas SHA-256](https://github.com/fael001/SpoMusic/releases/download/v0.2.1.6/SHA256SUMS.txt) · [Código-fonte do aplicativo](https://github.com/fael001/SpoMusic/releases/download/v0.2.1.6/SpoMusic-0.2.1.6-fuentes.zip) · [Código-fonte e compilação do instalador](https://github.com/fael001/SpoMusic/releases/download/v0.2.1.6/SpoMusic-Setup-0.2.1.6-fuentes.zip)

Windows x64, conexão à internet (aprox. 145 MB de dependências verificadas) e 650 MB livres. Não exige Python pré-instalado nem permissões de administrador. Escolha uma pasta local gravável; será criada uma subpasta SpoMusic (caminho total de até 80 caracteres), com atalhos opcionais e desinstalador. Não sobrescreve arquivos existentes.

**O instalador não possui assinatura digital.** Verifique o SHA-256 antes de executar e não desative as proteções do Windows. Os binários de terceiros são obtidos nos sites oficiais, com somas verificadas e suas próprias licenças.

## Atualizações

Nas Configurações, verifique manualmente ou ative/desative a consulta ao iniciar. O programa consulta a versão estável oficial do GitHub, mostra notas em texto simples e abre a página oficial apenas quando solicitado; não baixa nem executa atualizações automaticamente.

Para atualizar com segurança, feche o aplicativo, faça backup dos seus dados, verifique o novo instalador e desinstale a versão anterior em Aplicativos instalados do Windows. Arquivos novos ou modificados e preferências são preservados. Mantenha pastas residuais intactas e escolha outra pasta pai gravável se necessário.

## Executar a partir do código-fonte

Windows x64 e Python 3.11 ou posterior. No PowerShell, na pasta do projeto:

```powershell
python -m venv .entorno
.\.entorno\Scripts\python.exe -m pip install -r requirements.lock.txt
.\.entorno\Scripts\python.exe consola.py diagnostico
.\.entorno\Scripts\python.exe fael.py
```

A versão 0.2.1.6 passou em 62 testes automatizados no Windows; os oito idiomas, a instalação, a abertura e a desinstalação foram verificados. Testes com áudio sintético e transporte simulado, sem gravações comerciais.

## Licença e suporte

Copyright (C) 2026 FaelWTF (Rafael Teherán García). [GPL-3.0-only](LICENSE); [avisos de terceiros](THIRD_PARTY_NOTICES.md). As marcas e licenças de terceiros pertencem aos respectivos titulares. Usos permitidos pela GPL-3.0-only não exigem autorização adicional.

[Versão e notas](https://github.com/fael001/SpoMusic/releases/tag/v0.2.1.6) · [Histórico de alterações](CHANGELOG.md) · [Relatar um erro](https://github.com/fael001/SpoMusic/issues). Informe versão, sistema, etapas e mensagem de erro; não divulgue senhas, credenciais, caminhos privados ou dados pessoais. Para relatos privados ou permissões fora da licença: **bmw16bmx@gmail.com**.

Esta documentação traduzida é mantida na branch main; a tag v0.2.1.6 e os arquivos de sua versão preservam a compilação publicada e suas somas exatas.
