# Terra Brain System（プロトタイプ v0）

[한국어 → README.md](README.md) · [English → README.en.md](README.en.md)

質問を適切な**担当**に振り分け、その担当の**ドキュメントだけを根拠に、出典つき**で回答する RAG（検索拡張生成）システムです。
フレームワークを使わずに**自作**して仕組みを理解し、作ったものごとに**測定**することを目的とした、学習・ポートフォリオ用のプロジェクトです。

![構成図](terra_brain_map_2026-12-04.ja.png)

> **ステータス：プロトタイプ（v0）。** 自作 RAG の仕組みと測定結果を示すバージョンです。
> 次の段階（正式版）では LangChain・LlamaIndex・Haystack などのフレームワークに置き換え、同じドキュメント・質問で自作版と比較する予定です。

## 何をするか

```
質問 → ルーター（どの担当？）→ 検索（その担当の文書チャンク）→ ローカル LLM（チャンクだけを根拠に回答）→ 回答 + 出典
```

| 構成 | 内容 |
|---|---|
| **ルーター** | 質問と担当ごとの代表ベクトル（文書チャンクの埋め込みの平均）のコサイン類似度で担当を選択。キーワード方式と同じ質問で比較した上で採用 |
| **検索** | まず担当内で検索し、担当内 1 位が全体 1 位より 0.05 を超えて弱ければ、全体から再検索（フォールバック）。上位 3 チャンクを使用 |
| **回答生成** | ローカル LLM（Gemma-4-12B-it、4 ビット）。担当ごとの口調 + 共通ルール。資料になければ「資料にないため回答不可」 |
| **ナレッジ** | 担当 10 名（network, security, system, ai, quantum, database, programming, algorithm, cloud, devops）、文書 62 件、チャンク 425 個 |
| **運用ログ** | 質問 1 件ごとに JSONL 1 行 + MySQL `call_logs` 1 行。質問の原文は保存せず、文字数のみ記録 |
| **集計・異常検知** | ログ集計（Python・SQL）、Isolation Forest による異常検知（**デモ用プロトタイプ**） |

## 技術スタック

Python 3.14 · sentence-transformers（**bge-m3** 埋め込み）· NumPy · scikit-learn · PyTorch / Transformers（Gemma-4-12B-it、bitsandbytes 4 ビット）· FastAPI + Uvicorn（LLM サーバー）· MySQL 8 · Docker / Docker Compose · WSL2

実行環境：Windows 11、RTX 5080（16GB）。LLM は 4 ビットで VRAM を約 7GB 使用します。検索・ルーターは CPU で十分です（検索は約 0.1〜0.3 秒）。

## 実行方法

### 0. 準備
- Python 3.14、（LLM サーバー用）WSL2 + NVIDIA GPU、（任意）Docker Desktop
- 秘密情報は `.env` にのみ置きます。`.env.example` をコピーして記入してください。**`.env` はリポジトリに含めません。**
- モデルは初回実行時に Hugging Face からダウンロードされます（bge-m3 は約 2GB）。Gemma などモデルの利用条件（ライセンス）は各自でご確認ください。

### 1. ローカルで実行（PowerShell）
```powershell
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
.venv\Scripts\python embed_chunks.py     # docs/ → チャンクと埋め込みを data/ に生成（リポジトリには埋め込みを含みません）
```
LLM サーバー（WSL 内、`127.0.0.1:8765`）：
```bash
# requirements-llm.txt は WSL 用（CUDA 12.8 向け torch を含む）
python llm_server.py
```
対話の開始：
```powershell
.venv\Scripts\python chat.py
```
DB がなくても動作します（ログはファイルのみに残り、`[DB 기록 실패]` と表示されます）。DB への保存をオフにするには `logger.py` の `DB_ENABLED = False` にします。

### 2. Docker（検索・ルーター・ログはコンテナ、LLM サーバーはコンテナ外の WSL）
```powershell
docker network create terra-net
docker run --name terra-mysql --env-file .env -p 127.0.0.1:3306:3306 -v terra-mysql-data:/var/lib/mysql -d mysql:8
docker network connect terra-net terra-mysql
# 下の「DB の作成」SQL を実行した後
$env:HF_HUB_OFFLINE = "0"; docker compose run --rm app python chat.py   # 初回のみ：モデルのダウンロード
docker compose run --rm app python chat.py                             # 2 回目以降
```
（既定値は `HF_HUB_OFFLINE=1` です。モデル取得後にバックグラウンドスレッドが終了を妨げる問題を避けるためです。）

### DB の作成（MySQL に root で接続して実行）
```sql
CREATE DATABASE terra_brain CHARACTER SET utf8mb4;
USE terra_brain;
CREATE TABLE call_logs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    logged_at DATETIME,
    department VARCHAR(20),
    router_score FLOAT,
    retrieval_sec FLOAT,
    answer_sec FLOAT,
    fallback_used BOOLEAN,
    top1_score FLOAT,
    error BOOLEAN,
    question_len INT,
    source VARCHAR(60)
);
-- アプリ用アカウント：読み取りと追加のみ可能（削除・更新・テーブル変更は不可）
CREATE USER 'terra'@'%' IDENTIFIED BY '<別のパスワード>';
GRANT SELECT, INSERT ON terra_brain.* TO 'terra'@'%';
```

### 評価・運用ツール
```powershell
.venv\Scripts\python run_baseline.py logs\名前.jsonl [質問ファイル]   # 質問セットを実行してログを蓄積（LLM サーバーが必要）
.venv\Scripts\python summarize_logs.py logs\a.jsonl logs\b.jsonl     # ログの比較表
.venv\Scripts\python detect_anomaly.py logs\a.jsonl logs\b.jsonl     # 異常検知（デモ用）
.venv\Scripts\python import_logs_to_mysql.py logs\a.jsonl            # ログファイルを DB に取り込む
```

## 測定結果

> 質問はすべて開発中に自作した**練習用**で、数も少ないです（22〜32 問）。傾向を見るためのもので、統計的な結論ではありません。
> 詳細な表：[EVAL_STAGE4.md](EVAL_STAGE4.md)、[EVAL_STAGE5.md](EVAL_STAGE5.md)（韓国語）

| 項目 | 結果 |
|---|---|
| ルーターの担当正解（文書 22 件・担当 5 名・24 問） | キーワード方式 **7/24（29%）** → 埋め込み方式 **22/24（92%）** |
| 文書を 22 → 57 件、担当を 5 → 10 名に増やした場合 | 担当正解 22/24 → **20/24**（文書が増えると精度が下がることを確認） |
| 検索範囲ポリシー（22 問） | 担当内のみ 20/22、フォールバック（0.05）22/22。基準値は練習用の質問に合わせた値で過学習の恐れがあるため再点検：0.02〜0.08 の範囲で結果が同じで、**平坦な範囲の中**にあると判断 |
| 応答時間（RTX 5080） | 検索の平均 0.1〜0.26 秒、回答生成の平均 6〜10 秒（長い回答ほど遅い） |
| 文書補強の前後（v2 質問 10 問） | 文書がなかった話題は「回答不可」と正直に断る → 文書追加後は根拠を示して回答。複数の内容を問う質問では一部しか答えない制限が残る |

## 既知の制限（正直に）

- **複合質問**：1 つの質問に渡すチャンクが 3 個のため、複数の内容を問う質問は一部しか答えられません。
- **チャンク単位の検索失敗**：文書は見つかっても、正解のある段落ではない段落が上位に来ることがあります（例：ヒントのない TCP の質問）。キーワード検索と意味検索の併用が候補です。
- **文書**：62 件のうち**一部は AI が下書きを書き、私がレビューしたもの**です。担当あたり 4〜9 件と小規模です。
- **評価**：質問が少なく開発用のため、新たに評価用（未見）のセットが必要です。一部の質問は文書の補強に使ったため、もう評価用としては使えません。
- **範囲外の質問**：ルーターは常にどれかの担当を選ぶため、範囲外の質問の除外はモデルの「回答不可」に頼っています。
- **異常検知**：ログ 60 行によるデモ用です。正解ラベルがないため精度は計算していません。
- **セキュリティ**：脅威マップ（[SECURITY.md](SECURITY.md)）は作成しましたが、攻撃質問による検証はまだです。現在はすべてローカル（127.0.0.1）でのみ動かしており、認証・リクエスト制限はありません。
- **テストコード**：1 段階目の検索エンジン用テスト（`test_engine.py`、14 件、全て成功）のみです。ルーターと RAG の流れの自動テストはまだありません。

## ロードマップ

**プロトタイプ（このリポジトリ）**：1 検索エンジン · 2 ベクトル検索 · 3 RAG 回答 · 4 担当ルーティング · 5 運用・監視 ✅ · 6 デプロイ（Docker ✅、AWS は予定）

**正式版 Terra Brain（予定）**
- LangChain / LlamaIndex / Haystack に置き換え、同じ文書・質問で比較（コード量、精度、速度）
- ハイブリッド検索、リランキング、質問分解
- 分野（セクター）層 + 金融分野、FastAPI・Web 画面、AWS デプロイ

詳細：[ROADMAP.md](ROADMAP.md)（韓国語）

## セキュリティ・プライバシーの方針

- モデルサーバーは `127.0.0.1` でのみ公開します。秘密情報は `.env` にのみ置き、イメージやリポジトリには含めません。
- ログには質問の原文を保存しません（文字数のみ）。
- DB アカウントは読み取り・追加の権限のみです（最小権限）。

## AI ツールの利用について

開発中、AI アシスタント（Claude）を説明、ヒント、コードレビュー、一部の配管コードや文書の下書き作成に使用しました。ルーター・検索・回答フローなど中核ロジックは自分で設計し、主要な部分を自分で書きました（一部の実装は AI の支援を受けています）。`docs/` の文書の一部は AI が下書きを書き、私がレビューしました。

## フォルダ構成

| パス | 内容 |
|---|---|
| `terra_brain.py` | 担当選択 → 検索 → 回答の流れとログ記録 |
| `router.py`, `departments.py` | ルーター、担当ごとの役割指示・共通ルール |
| `embed_chunks.py`, `chunker.py`, `loader.py` | 文書の読み込み・分割・埋め込み |
| `rag.py`, `llm_server.py` | LLM 呼び出し、LLM サーバー（FastAPI） |
| `chat.py` | 対話の入口 |
| `logger.py`, `db.py`, `import_logs_to_mysql.py` | 運用ログ、MySQL 接続 |
| `summarize_logs.py`, `detect_anomaly.py`, `run_baseline.py` | 集計、異常検知、評価の実行 |
| `docs/` | ナレッジ（担当別の文書） |
| `eval_questions*.json` | 評価用の質問 |
| `Dockerfile`, `docker-compose.yml` | コンテナ設定 |
| `ROADMAP.md`, `SECURITY.md`, `EVAL_*.md`, `DOCS_PLAN.md` | 計画、脅威マップ、評価記録、文書計画 |
| `test_engine.py`, `test_docs/` | 1 段階目の検索エンジンのテストと、そのテスト用文書 5 件 |
| `searcher.py`, `engine.py` など | 1〜2 段階目で作った検索エンジンの基礎（キーワード検索、ベクトル検索の練習） |

---

© 2026 StellarResident. All rights reserved.
このリポジトリのコード・文書・図は、作成者の許可なく複製・再配布・再掲載できません。（現時点でライセンスは付与していません。）
