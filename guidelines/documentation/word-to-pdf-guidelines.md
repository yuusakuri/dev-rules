# WordからPDFへの変換ガイドライン

## 1 はじめに

### 1.1 概要

本書は、WordのDOCXをPDFに変換する方法について規定する。

## 2 変換の仕組み

### 2.1 構成

変換コマンドは、起動中のコンテナーにDOCXを渡し、変換されたPDFを受け取る。コンテナーは、DOCXのコピーのフォントを置き換え、GotenbergがLibreOfficeを用いてPDFに変換する。元のDOCXは変更しない。

コンテナーのイメージは、[`docker/word-to-pdf/Dockerfile`](../../docker/word-to-pdf/Dockerfile)で作成する。

### 2.2 フォント

DOCXで指定されたフォントがコンテナーにない場合は、別のフォントで代替され、文字の幅及び改行の位置が変化する。同じフォントでも、“ＭＳ 明朝”と“MS Mincho”のように日本語名と英語名とが異なる場合は、導入されていないと判定されることがある。これらを防止するため、[表1](#table-1)のフォントに統一する。

<a id="table-1"></a>表1−変換に用いるフォント

| 対象 | 英数字 | 日本語 |
| --- | --- | --- |
| 本文及び表（`sans`） | Noto Sans CJK JP | Noto Sans CJK JP |
| 本文及び表（`serif`） | Noto Serif CJK JP | Noto Serif CJK JP |
| 見出し | Noto Sans CJK JP | Noto Sans CJK JP |
| コード | Monaspace Neon | Noto Sans CJK JP |

見出し及びコードは、スタイル名、アウトラインレベル及び等幅フォントの指定から判定する。文字の大きさ、太字及び配置は変更しない。フォントによって行の高さが異なるため、ページ数はWordでの表示と異なることがある。

### 2.3 記号

“→”、“✓”などのUnicodeの記号は、そのまま表示する。[表1](#table-1)のフォントにない記号は、別のフォントで表示する。

Wingdings及びSymbolの記号は、フォントに固有の番号で保存されているため、対応するUnicodeの文字に置き換える。Webdingsなど、置き換えられない記号がある場合は、変換を中止する。

### 2.4 目次

Wordで更新した目次は、そのまま出力する。更新が必要であると記録されている目次、及び`markdown-to-docx`で作成した直後のDOCXのようにページ番号がない目次は、変換時に更新する。

## 3 変換手順

### 3.1 DOCXの準備

DOCXを正本とする。内容又は書式を修正した場合は、DOCXを保存してからPDFを再出力する。

Wordで本文を編集した場合は、目次及びページ番号を更新して保存する。変更履歴及びコメントをPDFに含めない場合は、変更履歴を確定し、コメントを削除して保存する。

### 3.2 コンテナーの起動

dev-rulesのルートで次のコマンドを実行する。起動したコンテナーは、繰り返し使用できる。

```shell
docker compose -f docker/compose.yaml up --build --detach --wait word-to-pdf
```

### 3.3 変換

`dev-rules`を配置したディレクトリで次のコマンドを実行する。PDFは、DOCXと同じディレクトリに同じ基本名で保存される。同名のPDFがある場合は、上書きされる。

```shell
./dev-rules/docker/word-to-pdf/run.sh "<input.docx>"
```

本文を明朝体にする場合は、`--body-font serif`を指定する。省略時は、ゴシック体の`sans`になる。

```shell
./dev-rules/docker/word-to-pdf/run.sh "<input.docx>" --body-font serif
```

フォント名が表示されて変換が中止された場合は、そのフォントの記号をWordでUnicodeの記号に置き換えてから再試行する。

### 3.4 PDFの確認

PDFの全ページを表示し、次の事項を確認する。

- 文字化け、文字の欠落及び文字の重なりがない。

- 改ページ、行の折り返し及び罫線が崩れていない。

- 写真及び図の位置がずれていない。

- 目次のページ番号が、本文のページと一致している。

フォントの埋め込み状態は、次のコマンドで確認する。全てのフォントの`emb`の列が`yes`であることを確認する。

```shell
./dev-rules/docker/pdf/run.sh pdffonts "<output.pdf>"
```

### 3.5 コンテナーの停止

変換を終えた場合は、dev-rulesのルートで次のコマンドを実行する。

```shell
docker compose -f docker/compose.yaml down word-to-pdf
```

## 4 Wordでの出力

Dockerを利用できない場合、又はDOCXで指定したフォント及びページ構成をPDFで保持する必要がある場合は、WordのPDF出力機能で文書全体を標準の品質で保存する。

## 参考文献

| 本書の章 | 参考文献 | 概要 |
| --- | --- | --- |
| 2章 | [Convert office documents to PDF \| Gotenberg](https://gotenberg.dev/docs/libreoffice/convert) | GotenbergでOffice文書をPDFに変換するAPIの仕様。 |
| 2章 | [GitHub - githubnext/monaspace: An innovative superfamily of fonts for code](https://github.com/githubnext/monaspace) | Monaspaceの公式リポジトリ。 |
| 2章 | [RunFonts Class (DocumentFormat.OpenXml.Wordprocessing) \| Microsoft Learn](https://learn.microsoft.com/en-us/dotnet/api/documentformat.openxml.wordprocessing.runfonts) | DOCXで文字のフォントを指定する要素の仕様。 |
