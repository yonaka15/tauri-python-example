# Tauri + Python + Selenium Example

Tauri、Python、Seleniumを統合したデスクトップアプリケーションのサンプルです。

## 機能

- ✅ TauriでネイティブmacOS/Windows/Linuxアプリを作成
- ✅ Pythonバックエンド統合（PyO3使用）
- ✅ Selenium WebDriverでブラウザ自動化
- ✅ webdriver-managerで自動ドライバー管理

## セットアップ

### 必要なツール

- Node.js 18+
- Rust
- Python 3.9+
- uv (Python package manager)
- Chrome ブラウザ

### インストール

```bash
# 依存関係のインストール
npm install

# Python環境のセットアップ
cd src-tauri
uv venv .venv
uv add selenium webdriver-manager
cd ..
```

## 開発

```bash
# 開発サーバー起動
npm run tauri dev
```

## ビルド

```bash
# リリースビルド
npm run tauri build

# デバッグビルド
npm run tauri build -- --debug
```

## プロジェクト構造

```
tauri-python-example/
├── dist/               # フロントエンドビルド
│   └── index.html
├── src-tauri/
│   ├── src/           # Rustコード
│   ├── src-python/    # Pythonコード
│   │   └── main.py
│   ├── .venv/         # Python仮想環境
│   └── Cargo.toml
└── package.json
```

## ライセンス

MIT
