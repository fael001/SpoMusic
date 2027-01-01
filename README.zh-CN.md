# SpoMusic 0.2.1.6

[Español](README.md) · [English](README.en.md) · [Português (Brasil)](README.pt-BR.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md)

![SpoMusic](art/word.png)

SpoMusic 是由 FaelWTF 维护的独立、免费、开源 Windows 桌面应用，采用 GPL-3.0-only 许可证。

## 功能

- 石墨灰与紫色的音频资料库界面，可选择曲目并预览元数据和封面。
- 本地音频转换及标签编辑（MP3、M4A、Opus、FLAC、WAV），文件记录和标签备份。
- 查询 Spotify 公开元数据，仅使用获准的来源，并进行 HTTPS 验证和匹配检查。
- 八种界面语言，选择后会保存：西班牙语、英语、巴西葡萄牙语、法语、俄语、日语、简体中文和繁体中文。

请仅使用自有文件、公共领域素材或已获授权下载及转换的内容，并遵守各平台的条款。访问元数据不代表获得录音、封面或歌词的使用权。SpoMusic 不是 Spotify 或 YouTube 的官方服务。

## 在 Windows 上安装

[官方安装程序](https://github.com/fael001/SpoMusic/releases/download/v0.2.1.6/SpoMusic-Setup-0.2.1.6.exe) · [SHA-256 校验值](https://github.com/fael001/SpoMusic/releases/download/v0.2.1.6/SHA256SUMS.txt) · [应用源代码](https://github.com/fael001/SpoMusic/releases/download/v0.2.1.6/SpoMusic-0.2.1.6-fuentes.zip) · [安装程序源代码和构建说明](https://github.com/fael001/SpoMusic/releases/download/v0.2.1.6/SpoMusic-Setup-0.2.1.6-fuentes.zip)

需要 Windows x64、互联网连接（下载约145 MB经过验证的依赖项）和至少650 MB可用空间。无需预先安装 Python，也无需管理员权限。选择可写入的本地父文件夹，安装程序会创建 SpoMusic 子文件夹（完整路径最多80个字符），并提供可选快捷方式及卸载程序。不会覆盖现有文件。

**安装程序未经过数字签名。** 运行前请验证 SHA-256，不要关闭 Windows 安全防护。第三方二进制文件从官方网站下载，校验哈希，并保留各自的许可证。

## 更新

在设置中可手动检查更新，或启用/关闭启动时检查。SpoMusic 查询 GitHub 官方稳定版本，以纯文本显示更新说明，仅在用户要求时打开官方页面；不会自动下载或执行更新文件。

安全升级：先关闭 SpoMusic、备份个人文件、校验新的官方安装程序，然后在 Windows 的“已安装的应用”中卸载旧版本。新增或修改的个人文件和设置会保留。不要删除残留文件夹；如有必要，选择其他可写入的父文件夹。

## 从源代码运行

Windows x64、Python 3.11 或更高版本。在项目目录中打开 PowerShell：

```powershell
python -m venv .entorno
.\.entorno\Scripts\python.exe -m pip install -r requirements.lock.txt
.\.entorno\Scripts\python.exe consola.py diagnostico
.\.entorno\Scripts\python.exe fael.py
```

0.2.1.6 版本在 Windows 上通过了62项自动化测试，并验证了八种语言界面、安装、启动与卸载。测试使用合成音频和模拟传输，不含商业录音。

## 许可证与支持

Copyright (C) 2026 FaelWTF (Rafael Teherán García)。[GPL-3.0-only](LICENSE)；[第三方声明](THIRD_PARTY_NOTICES.md)。第三方商标和许可证归各权利人所有。GPL-3.0-only 许可范围内的使用无需额外授权。

[发布版本和说明](https://github.com/fael001/SpoMusic/releases/tag/v0.2.1.6) · [更新日志](CHANGELOG.md) · [报告问题](https://github.com/fael001/SpoMusic/issues)。请提供版本、系统、复现步骤及错误信息，不要公开密码、凭据、私人路径或个人信息。私密报告或许可证范围外的授权请求请发送至 **bmw16bmx@gmail.com**。

本地化文档在 main 分支维护。v0.2.1.6 标签及发布文件的校验值保留了已发布的准确构建版本。
