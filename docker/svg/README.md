# dev-rules-tools-svg

SVGをPNGに変換するDockerイメージです。既定では、縦横比を保ち、長辺が3840ピクセル以上のPNGを白い背景で出力します。

## インストール

DockerとDocker Composeが必要です。dev-rulesのルートでイメージをビルドします。

```shell
docker compose -f docker/compose.yaml build svg
```

## 使い方

入力ファイルがあるディレクトリで実行します。次の例は、そのディレクトリの直下に`dev-rules`を配置した場合です。

```shell
./dev-rules/docker/svg/run.sh --input-file diagram.svg --output-file diagram.png
```

## イメージの内容

| 構成要素 | 用途 |
| --- | --- |
| Ubuntu 26.04 LTS（`ubuntu:26.04`） | ベースイメージです。 |
| [`svg-to-png`](../../tools/svg-to-png/convert.mjs) | SVGを目的の解像度で描画し、PNGに書き出します。 |
| Node.js 22.24.0 | `svg-to-png`の実行環境です。 |
| Puppeteer 25.13.0 | `svg-to-png`からブラウザーを操作します。 |
| Chrome for Testing 159.0.8154.59 | SVGを指定した解像度で描画します。 |
| Noto CJK、Liberation（`fonts-noto-cjk`、`fonts-liberation`） | 日本語などの文字の描画に使うフォントです。 |
| `ca-certificates`、`curl`、`unzip` | ビルド時に配布ファイルを取得し、ブラウザーを展開します。 |

ブラウザーが使うシステムライブラリは、[インストールスクリプト](../chromium/install.sh)で指定しています。JavaScriptの依存関係は、ビルド時にpnpm 10.28.2でインストールします。

## ドキュメント

長辺の指定方法と出力画像の確認項目は、[SVGからPNGへの変換ガイドライン](../../guidelines/documentation/svg-to-png-guidelines.md)を参照してください。
