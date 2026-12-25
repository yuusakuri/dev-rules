# dev-rules-tools-word-to-pdf

WordのDOCXをPDFに変換するDockerイメージです。

## インストール

DockerとDocker Composeが必要です。dev-rulesのルートでイメージをビルドし、コンテナーを起動します。

```shell
docker compose -f docker/compose.yaml up --build --detach --wait word-to-pdf
```

## 使い方

次の例は、入力ファイルがあるディレクトリの直下に`dev-rules`を配置した場合です。PDFは、DOCXと同じディレクトリに保存します。

```shell
./dev-rules/docker/word-to-pdf/run.sh document.docx
```

本文を明朝体にする場合は、`--body-font serif`を指定します。

## イメージの内容

| 構成要素 | 用途 |
| --- | --- |
| Gotenberg 9.16.0（`gotenberg/gotenberg:9.16.0-libreoffice`） | ベースイメージです。LibreOfficeでDOCXをPDFに変換します。Noto CJKを含みます。 |
| [`word-to-pdf`](../../tools/word-to-pdf/convert.py) | DOCXのコピーのフォントを置き換え、Gotenbergに送信します。 |
| Python 3、`python3-lxml` | `word-to-pdf`の実行環境です。 |
| Monaspace Neon 1.400 | コードに使うフォントです。 |

## ドキュメント

使用するフォントと変換後の確認は、[WordからPDFへの変換ガイドライン](../../guidelines/documentation/word-to-pdf-guidelines.md)を参照してください。
