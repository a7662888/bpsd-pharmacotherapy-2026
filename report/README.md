# REXULTI® 用於阿茲海默症失智相關激動症狀（AAD）實證深度報告

- 成品：`REXULTI_AAD_Evidence_Report_2026.pdf`（A4，18 頁）
- 原始檔：`src/`（cover.html、body.src.html、style.css、charts.py、render.js）

## 重新產製
1. 先在 `src/` 放好思源字型 CSS `fonts.css`（例如用 `npm pack @fontsource/noto-sans-tc @fontsource/noto-serif-tc` 取得；字型檔太大，沒有放進版本庫）。
2. `python3 charts.py body.src.html body.html`
3. `node render.js "$PWD"` 會產生 cover.pdf 與 body.pdf，再用 pypdf 合併。

文獻檢索截至 2026-12-03，引用的書目資料都已比對 PubMed。內容僅供醫療專業人員學術與繼續教育參考。
