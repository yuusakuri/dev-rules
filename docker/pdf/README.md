# dev-rules-tools-pdf

PDFの図や埋め込み画像を抽出するDockerイメージです。

## インストール

DockerとDocker Composeが必要です。dev-rulesのルートでイメージをビルドします。

```shell
docker compose -f docker/compose.yaml build pdf
```

## 使い方

入力ファイルがあるディレクトリで実行します。次の例は、そのディレクトリの直下に`dev-rules`を配置した場合です。

```shell
./dev-rules/docker/pdf/run.sh pdfimages -list -f 1 -l 1 input.pdf
./dev-rules/docker/pdf/run.sh pdfimages -all -f 1 -l 1 input.pdf image
```

1行目は1ページ目の埋め込み画像を一覧表示し、2行目は`image`で始まるファイル名で画像を抽出します。

## イメージの内容

| 構成要素 | 用途 |
| --- | --- |
| Ubuntu 26.04 LTS（`ubuntu:26.04`） | ベースイメージです。 |
| Poppler（`poppler-utils`） | PDFの情報を取得し、ページの切り出しや画像の抽出を行います。主に`pdfinfo`、`pdftotext`、`pdftocairo`、`pdfimages`を使います。 |
| ImageMagick 7（`imagemagick`） | `magick`で図の範囲を測定し、抽出した画像に透過情報を合成します。 |
| Noto CJK（`fonts-noto-cjk`） | PDF内の日本語を含む文字の描画に使うフォントです。 |

## ドキュメント

ベクター画像の切り出しと透過情報の合成手順は、[PDFからの画像抽出ガイドライン](../../guidelines/documentation/pdf-image-extraction-guidelines.md)を参照してください。
