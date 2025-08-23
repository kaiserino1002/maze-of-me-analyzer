Maze Of Me Analyze
概要：

ノードの内容を解析する Python + FastAPI のマイクロサービス。
テキストから思考の要素を抽出し、フロントに返す分析サーバー。

技術スタック：

Python 3.9+

FastAPI

Uvicorn

OpenAI API（分析処理に利用予定）

Docker

セットアップ：
git clone git@github.com:kaiserino1002/maze-of-me-analyze.git
cd maze-of-me-analyze
pip install -r requirements.txt
uvicorn main:app --reload --port 8001

今後：

OpenAI API を使ったノード分析を本格実装

Docker ComposeでAPI・Frontと統合

これを Notion に貼ると「3つのプロジェクト概要ページ」になります。
外部公開の進め方としては：

Front → Vercel（もう公開済み）

API → Render/Railway にデプロイ

Analyze → Heroku（無料枠終了済み）か Railway（Pythonサポートあり）で公開