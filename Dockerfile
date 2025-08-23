# ベースイメージ（Python 3.9 以上でOK）
FROM python:3.11-slim

# 作業ディレクトリ
WORKDIR /app

# 依存関係をインストール
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# アプリ本体をコピー
COPY . .

# 起動コマンド（docker-compose.yml 側の command が優先される）
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8001"]
