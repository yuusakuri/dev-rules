# WordからPDFへの変換ガイドライン

## 1 出力前の確認

DOCXを正本とする。内容や書式を修正した場合は、DOCXを保存してからPDFを再出力する。

Wordで用紙、余白、改ページ及びフォントを確認する。目次やページ番号の更新が必要な場合は、フィールドを更新して保存する。変更履歴やコメントを含めない場合は、出力時の設定を確認する。

## 2 PDFの出力

### 2.1 Dockerでの変換

原則として、起動済みのGotenbergでDOCXをPDFに変換する。Gotenbergはコンテナー内のLibreOfficeで文書を処理する。変換環境の再現性を保つため、イメージのバージョンを固定する。

利用者は、変換コマンドにDOCXのパスを渡す。コマンドは、変換用コピーの作成、Gotenbergへの送信及びPDFの保存を行う。次のコマンドは呼び出し方の例である。

```shell
word-to-pdf document.docx
word-to-pdf document.docx --body-font serif
```

### 2.2 フォントの選択

変換コマンドは、本文の書体を`--body-font`で受け付ける。通常は`sans`を使用し、明朝体が必要な場合は`serif`を指定する。ゴシック体を既定にすることで、利用者は書体を指定せずに変換できる。

変換前処理は、本文に`Noto Sans CJK JP`を使用する。`serif`が指定された場合は、`Noto Serif CJK JP`を使用する。見出しには`Noto Sans CJK JP`、コードブロックとインラインコードには`Monaspace Neon`を使用する。

### 2.3 変換用コピーの書式設定

変換前処理は、DOCXのコピーを作成する。文字の内容、サイズ、太字及び配置を保持し、フォントを変更する。

変換前処理は、DOCXのスタイル情報から本文、見出し及びコードのスタイルを特定する。スタイルの継承関係と文字への直接指定も確認し、対象の文字に別のフォントが残ることを防ぐ。

変換前処理は、各スタイルと対象の文字の`w:rFonts`にフォント名を設定する。英数字には`w:ascii`及び`w:hAnsi`、日本語には`w:eastAsia`を使用する。

変換前処理は、同じ箇所の`w:asciiTheme`、`w:hAnsiTheme`及び`w:eastAsiaTheme`を取り除く。テーマの指定が明示したフォント名と競合することを防ぐためである。複合文字の書体を変更する場合は、`w:cs`と`w:cstheme`も同様に処理する。

### 2.4 変換環境

変換用イメージは、Gotenberg標準のNoto CJKを使用する。イメージ構築時に、[Monaspace公式リポジトリ](https://github.com/githubnext/monaspace)のStatic FontsにあるMonaspace Neonを追加する。

イメージ構築処理は、フォントファイルをシステムのフォントディレクトリに配置し、`fc-cache -f`でFontconfigのキャッシュを更新する。LibreOfficeが指定した書体を利用できるようにするためである。

次のDockerfileは、Static FontsのOpenTypeファイルを`fonts/`から追加する例である。

```dockerfile
FROM gotenberg/gotenberg:9.16.0-libreoffice

USER root
COPY fonts/ /usr/local/share/fonts/monaspace/
RUN fc-cache -f
USER gotenberg
```

構築担当者は、Dockerfileのあるディレクトリで変換用イメージを作成する。

```shell
docker build --tag docx-to-pdf:9.16.0 .
```

イメージ構築後は、`fc-list`で`Noto Sans CJK JP`、`Noto Serif CJK JP`及び`Monaspace Neon`の登録を確認する。指定名と描画名が異なると、Gotenbergの厳格チェックが未導入と判定する場合がある。

```shell
docker run --rm --entrypoint fc-list docx-to-pdf:9.16.0 --format '%{family}\n'
```

### 2.5 Gotenbergへの送信

変換コマンドは、書式設定後のDOCXを起動済みのGotenbergの`/forms/libreoffice/convert`に送信する。日本語文書には`locale=ja-JP`を指定し、言語指定のない日付や数値を日本語の設定で処理する。

変換コマンドは、`failOnMissingFonts=true`を指定する。Gotenbergがフォントの不足を検出してHTTP 409を返した場合、コマンドは応答に含まれるフォント名を利用者に表示し、PDFの保存を中止する。

変換コマンドは、成功したPDFをDOCXと同じディレクトリに同じ基本名で保存する。

### 2.6 Wordでの出力

Dockerを利用できない場合、又は変換後のページ構成を調整してもWordの印刷プレビューと一致しない場合は、WordのPDF出力機能で文書全体を標準の品質で保存する。

## 3 出力後の確認

出力担当者は、PDFの全ページを画像として表示し、Wordの印刷プレビューと照合する。ページ数、改ページ、行の折り返し、罫線、写真及び図の位置を確認し、文字化けや文字の重なりがないことを確かめる。

Popplerを利用できる場合は、次のコマンドでページ情報とフォントの埋め込み状態を確認する。

```shell
pdfinfo "document.pdf"
pdffonts "document.pdf"
```

出力担当者は、フォント一覧と`emb`欄を確認する。厳格チェックを通過しても、一部の文字に代替フォントが使われる場合がある。指定した書体と異なる場合は、コンテナーのフォントとDOCXの書式設定を確認して再出力する。
