# WordからPDFへの変換ガイドライン

## 1 はじめに

### 1.1 概要

本書は、WordのDOCXをPDFに変換する方法について規定する。

## 2 変換前の確認

DOCXを正本とする。内容又は書式を修正した場合は、DOCXを保存してからPDFを再出力する。

目次又はページ番号の更新が必要な場合は、Wordでフィールドを更新して保存する。変換時には、目次を更新しない。変更履歴及びコメントをPDFに含めない場合は、変更履歴を確定し、コメントを削除して保存する。

## 3 変換方法

### 3.1 環境

変換には、dev-rulesの[`docker/word-to-pdf/Dockerfile`](../../docker/word-to-pdf/Dockerfile)で作成するDockerイメージを用いる。イメージには、LibreOfficeで文書を変換するGotenbergと、変換に用いるフォントとが含まれる。変換結果を再現できるようにするため、Gotenberg及びMonaspaceのバージョンは固定する。

dev-rulesのルートで次のコマンドを実行し、イメージを作成してコンテナーを起動する。

```shell
docker compose -f docker/compose.yaml up --build --detach --wait word-to-pdf
```

コンテナーは、起動したまま繰り返し使用できる。停止する場合は、次のコマンドを実行する。

```shell
docker compose -f docker/compose.yaml down word-to-pdf
```

### 3.2 手順

変換するDOCXがあるディレクトリに`dev-rules`を配置した場合は、同じディレクトリで次のコマンドを実行する。PDFは、DOCXと同じディレクトリに同じ基本名で保存される。同名のPDFがある場合は、上書きされる。

```shell
./dev-rules/docker/word-to-pdf/run.sh "<input.docx>"
```

本文を明朝体にする場合は、`--body-font serif`を指定する。省略時は、ゴシック体の`sans`になる。

```shell
./dev-rules/docker/word-to-pdf/run.sh "<input.docx>" --body-font serif
```

### 3.3 フォント

変換コマンドは、DOCXのコピーのフォントを[表1](#table-1)のフォントに置き換えてから変換する。元のDOCXは変更しない。

<a id="table-1"></a>表1−変換に用いるフォント

| 対象 | 英数字 | 日本語 |
| --- | --- | --- |
| 本文及び表（`sans`） | Noto Sans CJK JP | Noto Sans CJK JP |
| 本文及び表（`serif`） | Noto Serif CJK JP | Noto Serif CJK JP |
| 見出し | Noto Sans CJK JP | Noto Sans CJK JP |
| コード | Monaspace Neon | Noto Sans CJK JP |

DOCXで指定されたフォントがコンテナーにない場合は、別のフォントで代替され、文字の幅及び改行の位置が変化する。同じフォントでも、“ＭＳ 明朝”と“MS Mincho”のように日本語名と英語名とが異なる場合は、導入されていないと判定されることがある。コンテナーにあるフォントに統一すると、これらを防止できる。

見出し及びコードは、スタイル名、アウトラインレベル及び等幅フォントの指定から判定する。文字の内容、大きさ、太字及び配置は変更しない。

Wingdings及びSymbolの記号は、“✓”、“→”などの対応するUnicodeの文字に置き換え、記号用のフォントで表示する。

Webdingsなど、Unicodeの文字に置き換えられない記号がDOCXに残る場合は、変換コマンドがフォント名を表示して終了し、PDFを保存しない。この場合は、DOCXの記号をUnicodeの文字に置き換えてから再試行する。

### 3.4 Wordでの出力

Dockerを利用できない場合、又はDOCXで指定したフォント及びページ構成をPDFで保持する必要がある場合は、WordのPDF出力機能で文書全体を標準の品質で保存する。

## 4 変換後の確認

PDFの全ページを表示し、次の事項を確認する。

- 文字化け、文字の欠落及び文字の重なりがない。

- 改ページ、行の折り返し及び罫線が崩れていない。

- 写真及び図の位置がずれていない。

フォントの埋め込み状態は、dev-rulesの[`docker/pdf/Dockerfile`](../../docker/pdf/Dockerfile)で作成するDockerイメージの`pdffonts`で確認する。

```shell
./dev-rules/docker/pdf/run.sh pdffonts "<output.pdf>"
```

全てのフォントの`emb`の列が`yes`であり、[表1](#table-1)にないフォントが記号などの表示だけに用いられていることを確認する。[表1](#table-1)のフォントにない文字は、別のフォントで表示される。

## 参考文献

| 本書の章 | 参考文献 | 概要 |
| --- | --- | --- |
| 3章 | [Convert office documents to PDF \| Gotenberg](https://gotenberg.dev/docs/libreoffice/convert) | GotenbergでOffice文書をPDFに変換するAPIの仕様。 |
| 3章 | [GitHub - githubnext/monaspace: An innovative superfamily of fonts for code](https://github.com/githubnext/monaspace) | Monaspaceの公式リポジトリ。 |
| 3章 | [RunFonts Class (DocumentFormat.OpenXml.Wordprocessing) \| Microsoft Learn](https://learn.microsoft.com/en-us/dotnet/api/documentformat.openxml.wordprocessing.runfonts) | DOCXで文字のフォントを指定する要素の仕様。 |
