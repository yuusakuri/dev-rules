# dev-rules-tools-mermaid

Mermaidの図をSVGまたはPNGに変換するDockerイメージです。Markdown内のMermaidコードブロックも変換できます。

## インストール

DockerとDocker Composeが必要です。dev-rulesのルートでイメージをビルドします。

```shell
docker compose -f docker/compose.yaml build mermaid
```

## 使い方

入力ファイルがあるディレクトリに`mermaid-config.json`を置き、`{"htmlLabels": false}`を記述します。次の例は、そのディレクトリの直下に`dev-rules`を配置した場合です。

```shell
./dev-rules/docker/mermaid/run.sh -c mermaid-config.json -i diagram.mmd -o diagram.svg
```

## イメージの内容

| 構成要素 | 用途 |
| --- | --- |
| Ubuntu 26.04 LTS（`ubuntu:26.04`） | ベースイメージです。 |
| Mermaid CLI 12.0.0（`@mermaid-js/mermaid-cli`） | Mermaidの定義ファイルやMarkdown内の図を画像に変換します。 |
| Node.js 22.24.0 | Mermaid CLIの実行環境です。 |
| Puppeteer 25.13.0 | Mermaid CLIからブラウザーを操作します。 |
| Chrome for Testing 159.0.8154.59 | Mermaidの図を描画します。 |
| Noto CJK、Liberation（`fonts-noto-cjk`、`fonts-liberation`） | 日本語などの文字の描画に使うフォントです。 |
| `ca-certificates`、`curl`、`unzip` | ビルド時に配布ファイルを取得し、ブラウザーを展開します。 |

ブラウザーが使うシステムライブラリは、[インストールスクリプト](../chromium/install.sh)で指定しています。JavaScriptの依存関係は、ビルド時にpnpm 10.28.2でインストールします。

## ドキュメント

PNGへの変換とMarkdown内の図の変換手順は、[Mermaid図の画像変換ガイドライン](../../guidelines/documentation/mermaid-image-guidelines.md)を参照してください。
