# SpoMusic 0.2.1.6

[Español](README.md) · [English](README.en.md) · [Português (Brasil)](README.pt-BR.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md)

![SpoMusic](art/word.png)

SpoMusic 是由 FaelWTF 維護的獨立、免費、開放原始碼 Windows 桌面應用程式，採用 GPL-3.0-only 授權條款。

## 功能

- 石墨灰與紫色的音訊媒體庫介面，可選取曲目並預覽中繼資料與封面。
- 本機音訊轉換及標籤編輯（MP3、M4A、Opus、FLAC、WAV），檔案紀錄及標籤備份。
- 查詢 Spotify 公開中繼資料，僅使用獲授權的來源，並進行 HTTPS 驗證及符合性檢查。
- 八種介面語言，會儲存使用者選擇：西班牙文、英文、巴西葡萄牙文、法文、俄文、日文、簡體中文及繁體中文。

請僅使用自己的檔案、公有領域素材或已獲授權下載及轉換的內容，並遵守各平台條款。存取中繼資料並不代表取得錄音、封面或歌詞的權利。SpoMusic 並非 Spotify 或 YouTube 的官方服務。

## 在 Windows 上安裝

[官方安裝程式](https://github.com/fael001/SpoMusic/releases/download/v0.2.1.6/SpoMusic-Setup-0.2.1.6.exe) · [SHA-256 檢查碼](https://github.com/fael001/SpoMusic/releases/download/v0.2.1.6/SHA256SUMS.txt) · [應用程式原始碼](https://github.com/fael001/SpoMusic/releases/download/v0.2.1.6/SpoMusic-0.2.1.6-fuentes.zip) · [安裝程式原始碼與建置說明](https://github.com/fael001/SpoMusic/releases/download/v0.2.1.6/SpoMusic-Setup-0.2.1.6-fuentes.zip)

需要 Windows x64、網路連線（下載約145 MB經驗證的相依元件）及至少650 MB可用空間。不須預先安裝 Python，也不須系統管理員權限。選擇可寫入的本機上層資料夾，安裝程式會建立 SpoMusic 子資料夾（完整路徑最多80個字元），提供選用捷徑及解除安裝程式。不會覆寫現有檔案。

**安裝程式尚未經數位簽章。** 執行前請核對 SHA-256，請勿停用 Windows 安全防護功能。第三方二進位檔案從官方網站下載並驗證雜湊值，保留各自授權條款。

## 更新

在設定中可手動檢查更新，或啟用／停用啟動時檢查。SpoMusic 查詢 GitHub 官方穩定版本，以純文字顯示版本說明，只在使用者要求時開啟官方頁面，不會自動下載或執行更新。

安全升級：關閉 SpoMusic、備份個人檔案、驗證新的官方安裝程式，再從 Windows「已安裝的應用程式」解除安裝舊版本。新增或修改的個人檔案及偏好設定會保留。請勿刪除殘留資料夾；如有需要，選擇其他可寫入的上層資料夾。

## 從原始碼執行

Windows x64、Python 3.11 或更新版本。在專案目錄開啟 PowerShell：

```powershell
python -m venv .entorno
.\.entorno\Scripts\python.exe -m pip install -r requirements.lock.txt
.\.entorno\Scripts\python.exe consola.py diagnostico
.\.entorno\Scripts\python.exe fael.py
```

0.2.1.6 版本在 Windows 上通過62項自動化測試，並驗證八種語言介面、安裝、啟動及解除安裝。測試使用合成音訊與模擬傳輸，不含商業錄音。

## 授權與支援

Copyright (C) 2026 FaelWTF (Rafael Teherán García)。[GPL-3.0-only](LICENSE)；[第三方聲明](THIRD_PARTY_NOTICES.md)。第三方商標與授權條款歸各權利人所有。GPL-3.0-only 允許的使用無須額外許可。

[版本與說明](https://github.com/fael001/SpoMusic/releases/tag/v0.2.1.6) · [變更記錄](CHANGELOG.md) · [回報問題](https://github.com/fael001/SpoMusic/issues)。請提供版本、作業系統、重現步驟及錯誤訊息，請勿公開密碼、憑證、私人路徑或個人資訊。如需私密回報或授權條款範圍外的許可，請聯絡 **bmw16bmx@gmail.com**。

本地化文件於 main 分支維護。v0.2.1.6 標籤與發行檔案的檢查碼保留已發行的精確建置版本。
