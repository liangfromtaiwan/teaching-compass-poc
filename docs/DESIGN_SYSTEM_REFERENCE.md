# Design System Reference

本專案 UI 對齊公司設計系統，開發時請以以下兩份檔案為依據：

- **變數與色板**：`/Users/liang/Desktop/files/company-design-system/assets/all-variables.css`
- **Platform 視覺規範**：`/Users/liang/Desktop/files/company-design-system/assets/Visual Language/Platform Style Reference.md`

---

## Platform Style Reference（摘要）

### Layout 結構
- 左側邊欄導覽（Sidebar）
- 頂部 Header Bar
- 頁面標題區
- 篩選/搜尋列
- **主要內容**：以 Data Table 為主
- 列操作放在 kebab（三點）選單內

### 視覺調性
- 沉穩、結構清晰
- 低視覺噪音、少用陰影
- 細邊框、淺灰畫布背景、白色表面容器

### CTA 規則
- **一個主要操作**放在右上（例如「+ 新規グループを作成」）
- 次要操作保持低調
- **破壞性操作**（刪除等）放在選單內，並需確認對話框

### 表格行為
- 列高適中
- 輕微 hover 狀態
- 狀態以**柔和色 badge** 呈現（如「有効」綠色）
- 操作按鈕右對齊

---

## all-variables.css 關鍵對照

### 品牌色（EQU）
| 用途           | 變數 / 色碼        |
|----------------|---------------------|
| 主色、按鈕、選中 | `--colors-equ-blue-9` #033256 |
| 深色變體       | `--colors-equ-blue-10` ~ `-12` |
| 淺色背景/邊框  | `--colors-equ-blue-1` ~ `-6`   |
| 錯誤/刪除      | `--colors-equ-red-9` 等        |

### 中性色（Neutral → Slate）
- 背景/邊框：`--colors-neutral-neutral-1` ~ `-4`（對應 `--colors-slate-1` ~ `-4`）
- 內文：`--colors-neutral-neutral-11` ~ `-12`（對應 `--colors-slate-11` ~ `-12`）
- 側欄淺底：可搭配 `--colors-sand-1` ~ `-3` 或 slate-2

### 語意色（Status）
- Success（有効）：`--colors-green-9` / `-10` / `-11`
- Error / 刪除：`--colors-red-9` 或 `--colors-equ-red-9`
- Warning：`--colors-orange-9`

### 圓角與間距
- **Radius**：`--radius-1` ~ `--radius-6`（對應 medium：3px ~ 16px）
- **Spacing**：`--spacing-1`(4px) ~ `--spacing-9`(64px)，對應 `--100%-1` ~ `--100%-9`

### 字體
- 內文：`--typography-font-family-text: Noto Sans JP`
- 字重：`--typography-font-weight-regular` / `medium` / `bold`

### 選單翻譯鍵（i18n）
- 側欄項目以 `--menu-side-menu-*` 定義（如 `--menu-side-menu-組織`、`--menu-side-menu-グループ`）
- 頂部如 `--menu-top-menu-検索する`、`--menu-top-menu-ログアウト`

---

## 本專案實作

- **Streamlit 自訂樣式**：`ui/styles.py` 已引用上述變數並對齊 Light mode。
- 新增頁面或元件時，請維持：
  - 一個主要 CTA 在右側
  - 表格用柔和狀態色、右側 kebab 操作
  - 刪除等破壞性動作需確認對話框
