# SpoMusic 0.2.1.6

[Español](README.md) · [English](README.en.md) · [Português (Brasil)](README.pt-BR.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md)

![SpoMusic](art/word.png)

FaelWTF が管理する Windows 向けの独立した無料・オープンソースのデスクトップアプリケーションです。ライセンスは GPL-3.0-only です。

## 機能

- グラファイトと紫を基調としたオーディオライブラリ、曲の選択、メタデータやジャケット画像のプレビュー。
- ローカル音声ファイルの変換とタグ編集（MP3、M4A、Opus、FLAC、WAV）、ファイル管理、タグのバックアップ。
- Spotify の公開メタデータの参照と、利用が許可されたソースのみの使用。HTTPS の検証とデータの一致確認。
- 設定が保存される8つの表示言語：スペイン語、英語、ブラジルポルトガル語、フランス語、ロシア語、日本語、簡体字中国語、繁体字中国語。

ご自身のファイル、パブリックドメインの素材、またはダウンロードと変換の許可を得たコンテンツのみを使用し、各サービスの利用規約を守ってください。メタデータへのアクセスは、録音物、ジャケット画像、歌詞の権利を付与するものではありません。SpoMusic は Spotify や YouTube の公式サービスではありません。

## Windows へのインストール

[公式インストーラー](https://github.com/fael001/SpoMusic/releases/download/v0.2.1.6/SpoMusic-Setup-0.2.1.6.exe) · [SHA-256 チェックサム](https://github.com/fael001/SpoMusic/releases/download/v0.2.1.6/SHA256SUMS.txt) · [アプリのソースコード](https://github.com/fael001/SpoMusic/releases/download/v0.2.1.6/SpoMusic-0.2.1.6-fuentes.zip) · [インストーラーのソースコードとビルド手順](https://github.com/fael001/SpoMusic/releases/download/v0.2.1.6/SpoMusic-Setup-0.2.1.6-fuentes.zip)

Windows x64、インターネット接続（検証済みの依存関係を約145 MBダウンロード）、650 MB以上の空き容量が必要です。Python の事前インストールや管理者権限は不要です。書き込み可能なローカルの親フォルダーを選ぶと、SpoMusic サブフォルダーが作成されます（パス全体は最大80文字）。ショートカットは任意で、アンインストーラーも用意されています。既存ファイルは上書きしません。

**インストーラーにはデジタル署名がありません。** 実行前に SHA-256 を確認し、Windows の保護機能を無効にしないでください。第三者のバイナリは公式サイトからチェックサムを検証して取得し、それぞれのライセンスを保持します。

## アップデート

設定画面から手動で確認するか、起動時の確認を有効・無効にできます。SpoMusic は GitHub の公式安定版を確認し、リリースノートをプレーンテキストで表示します。公式ページはユーザーの操作で開き、更新ファイルを自動的にダウンロードしたり実行したりしません。

更新前にアプリを閉じ、個人ファイルのバックアップを取り、新しいインストーラーを検証してから Windows の「インストールされているアプリ」で旧版を削除してください。追加・変更した個人ファイルと設定は保持されます。残ったフォルダーを削除せず、必要なら別の書き込み可能な親フォルダーを選んでください。

## ソースコードから実行

Windows x64、Python 3.11 以降。プロジェクトフォルダーで PowerShell を開きます。

```powershell
python -m venv .entorno
.\.entorno\Scripts\python.exe -m pip install -r requirements.lock.txt
.\.entorno\Scripts\python.exe consola.py diagnostico
.\.entorno\Scripts\python.exe fael.py
```

バージョン0.2.1.6は Windows 上で62件の自動テストに合格し、8言語の画面、インストール、起動、アンインストールを確認しました。テストは合成音声と模擬通信を使用し、市販の音源は含みません。

## ライセンスとサポート

Copyright (C) 2026 FaelWTF (Rafael Teherán García)。[GPL-3.0-only](LICENSE)、[第三者のライセンス表記](THIRD_PARTY_NOTICES.md)。第三者の商標とライセンスは各権利者に帰属します。GPL-3.0-only で許可される利用に追加の許可は不要です。

[リリースと変更点](https://github.com/fael001/SpoMusic/releases/tag/v0.2.1.6) · [変更履歴](CHANGELOG.md) · [不具合報告](https://github.com/fael001/SpoMusic/issues)。バージョン、OS、再現手順、エラーメッセージを記載し、パスワード、認証情報、非公開のパス、個人情報は公開しないでください。非公開の報告やライセンス外の許可については **bmw16bmx@gmail.com** へご連絡ください。

この翻訳文書は main ブランチで管理されています。v0.2.1.6 のタグとリリースのチェックサムは、公開済みの正確なビルドを保持しています。
