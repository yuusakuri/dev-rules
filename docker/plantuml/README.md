# dev-rules-tools-plantuml

PlantUMLの構文を検査し、図をSVGに変換するDockerイメージです。

## インストール

DockerとDocker Composeが必要です。dev-rulesのルートでイメージをビルドします。

```shell
docker compose -f docker/compose.yaml build plantuml
```

## 使い方

入力ファイルがあるディレクトリで実行します。次の例は、そのディレクトリの直下に`dev-rules`を配置した場合です。

```shell
./dev-rules/docker/plantuml/run.sh --check-before-run --charset UTF-8 --svg diagram.puml
```

構文検査に通ると、入力ファイルと同じディレクトリに`diagram.svg`を出力します。

## イメージの内容

| 構成要素 | 用途 |
| --- | --- |
| Ubuntu 26.04 LTS（`ubuntu:26.04`） | ベースイメージです。 |
| PlantUML 1.2026.10（公式GPL v2版） | 図の構文を検査し、SVGを生成します。 |
| Amazon Corretto 21（`java-21-amazon-corretto-jdk`） | PlantUMLのJava実行環境です。 |
| Graphviz（`graphviz`） | PlantUMLが図の要素を配置するために使います。 |
| Noto CJK（`fonts-noto-cjk`） | 日本語を含む文字の描画に使うフォントです。 |
| `ca-certificates` | Amazon Correttoの配布先にHTTPSで接続する際に、サーバー証明書を検証します。 |

## ドキュメント

構文検査のオプションとPNGへの変換手順は、[PlantUML図の画像変換ガイドライン](../../guidelines/documentation/plantuml-image-guidelines.md)を参照してください。
