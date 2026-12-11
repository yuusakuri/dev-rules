# MarkdownからDOCXへの変換

## 1 はじめに

### 1.1 目的

本書は、MarkdownからDOCXへの変換における作業の効率化及び品質の安定化を目的とする。

### 1.2 範囲

本書は、Markdownを編集可能なDOCXに変換する場合に適用する。Googleドキュメントへの変換も扱う。

## 2 変換方針

Markdownファイルを正本として扱う。内容を変更する場合は、その都度Markdownを修正し、DOCXを再生成する。

アンカー及びコメントだけの行は、空段落として出力しない。アンカーIDは内部リンクの参照先の検査に用い、DOCXの本文には表示しない。

リスト又は引用の中の表など、変換できない要素がある場合は、その内容を省略せずに変換を中止する。

表及びコードブロックと後続の本文の間隔は、段落の書式で設定する。表の直後には間隔のための空段落を挿入せず、空の表セル内の段落及び連続した別々の表を区別する最小の段落は保持する。

表の外枠と、行及び列の間の罫線は、いずれのテンプレートでも0.5 ptの実線で出力する。

## 3 変換方法

### 3.1 環境

変換には、dev-rulesの[`docker/markdown-to-docx/Dockerfile`](../../docker/markdown-to-docx/Dockerfile)で作成するDockerイメージを用いる。dev-rulesのルートで次のコマンドを実行し、イメージを作成する。

```shell
docker compose -f docker/compose.yaml build markdown-to-docx
```

### 3.2 手順

変換するMarkdownファイルがあるディレクトリに`dev-rules`を配置した場合は、同じディレクトリで次のコマンドを実行し、DOCXを生成する。

```shell
./dev-rules/docker/markdown-to-docx/run.sh --input-file "<input.md>" --output-file "<output.docx>"
```

コンテナーは、実行したディレクトリを`/data`として読み書きする。ファイルは、現在のディレクトリからの相対パスで指定する。`markdown-to-docx`のパラメーターを[表1](#table-1)に示す。

<a id="table-1"></a>表1−変換コマンドのパラメーター

| パラメーター | 指定値と説明 |
| --- | --- |
| `--input-file` | `<input.md>`：変換対象のMarkdownファイル。 |
| `--output-file` | `<output.docx>`：出力するDOCXファイル。 |
| `--template` | `word`：同梱のWord白紙文書の書式を使う。<br>`pandoc-word`：Word向けの書式を保存した参照DOCXを使う。<br>`pandoc-google-doc`：Googleドキュメント向けの書式を保存した参照DOCXを使う。<br>省略時は組込みのDOCX書式を使う。 |
| `--without-toc` | 値なし：目次を挿入しない。指定しない場合は目次を挿入する。 |

Wordの白紙文書を参照する場合は、次のように指定する。

```shell
./dev-rules/docker/markdown-to-docx/run.sh --input-file "<input.md>" --output-file "<output.docx>" --template word
```

本文、表及びリストはMarkdownから生成し、参照文書の本文は取り込まない。参照文書の作成者、最終編集者、編集日時、会社名及び編集識別子は除去し、生成した文書にも作成者及び編集日時を残さない。マクロ、コメント又は外部参照を含む参照文書は受け付けない。

`--template word`では、参照文書の本文書式、テーマ、用紙及び余白を使う。参照文書にない段落スタイルは本文スタイルを継承し、見出しにはアウトラインの段階と太字を設定する。独自の文字色や表の塗りつぶしを設定しない。白紙文書には全ての見出しやリストの書式が保存されているとは限らないため、Wordで手作業した文書と書式が完全に一致することは保証しない。

`--template pandoc-word`では、[表3](#table-3)のフォントと文字サイズを保存した[`pandoc-word-reference.docx`](../../tools/markdown-to-docx/pandoc-word-reference.docx)をPandocに渡す。`word`及び`pandoc-word`では、先頭の`#`をタイトルとし、残りの見出しを一段繰り上げる。例えば`##`は見出し1になる。章の見出しからTOCフィールドを生成し、更新前にも移動できる目次項目を保持する。本文の文書内リンクは通常の文字として出力する。

`--template pandoc-google-doc`では、[`pandoc-google-doc-reference.docx`](../../tools/markdown-to-docx/pandoc-google-doc-reference.docx)のスタイルを使う。参照DOCXに、本文、見出し、目次、リンク、コード及び表のスタイルを保存する。`--template`を省略した場合と同じ方法で、Markdownから段落、表、図を組み立てる。

先頭の`#`見出しをタイトルにし、冒頭のYAMLフロントマターに`subtitle: ...`があればサブタイトルにする。それ以外の見出しは、Markdownの`#`の数と同じ段階の見出しスタイルへ変換する。例えば、`##`は見出し2、`###`は見出し3になる。

最初の`##`見出しの前に、目次専用のスタイルを設定した“目次”の見出しと、TOCフィールドとを挿入する。このフィールドは、章に用いる見出し2から目次を生成する。フィールドを更新する前の表示用に、見出し2を目次の項目として出力する。Markdownに“目次”の`##`見出しがある場合は、目次が重複するため変換を中止する。

文書を開いたときのフィールドの自動更新は指定しない。目次は生成済みの項目を表示し、本文を編集した場合はWordの目次の更新操作で反映する。図は文書内に埋め込み、外部ファイルから内容を読み込むフィールドや画像へのリンクを設けない。参考文献などのWebページへのリンクは、そのまま保持する。

変換処理又は参照文書を変更した場合は、MicrosoftのOpen XML SDKの`OpenXmlValidator`で生成したDOCXを検証する。XMLを解析できることに加え、要素の順序、属性の値、識別子の重複及びパッケージ内の参照を確認する。Wordのオンライン版で開けることは、利用するOneDrive又はSharePoint上でも確認し、SDKの検証だけで確認済みとして扱わない。

Googleドキュメントが必要な場合は、生成したDOCXをGoogleドライブにアップロードし、Googleドキュメント形式に変換する。

### 3.3 図の形式及び解像度

図を画像に変換又は取得する方法は、[表2](#table-2)のガイドラインによる。

<a id="table-2"></a>表2−図の画像化に用いるガイドライン

| 図 | ガイドライン |
| --- | --- |
| Mermaid | [Mermaid図の画像変換ガイドライン](mermaid-image-guidelines.md) |
| PlantUML | [PlantUML図の画像変換ガイドライン](plantuml-image-guidelines.md) |
| SVG | [SVGからPNGへの変換ガイドライン](svg-to-png-guidelines.md) |
| PDFに含まれる図 | [PDFからの画像抽出ガイドライン](pdf-image-extraction-guidelines.md) |
| Webページに含まれる図 | [Webページからの画像取得ガイドライン](web-image-guidelines.md) |

最終成果物がDOCXの場合は、PlantUMLなどで作成したUML図をSVGとして出力し、文書に埋め込む。SVGを使うと、図を拡大しても線や文字の輪郭を保てる。

Geminiなどの対話型AIでも、図をSVGとして作成できる。

変換ツールに渡すMarkdownでは、SVGから変換したPNGを参照する。`--template word`又は`--template pandoc-word`では、PNGと同じ場所に同名のSVGがあれば、SVGを文書に埋め込む。SVGの縦横比を保持し、描画に必要なCSSはChromiumで解決して各要素へ保持する。SVGに対応しない表示環境に備えて元のPNGも埋め込み、元のPNGがない場合はSVGからPNGへの変換ガイドラインに従って生成する。`--template`を指定しないDOCXでは、Wordで該当する図をSVGに差し替える。Googleドキュメントに取り込む場合は、PNGを埋め込んだDOCXを用いる。

図をドキュメントの幅に収める場合は、表示サイズを調整する。画像の解像度を下げてはならない。

PNG又はJPEGなどのラスター画像は、元の解像度を保持する。低解像度の画像を拡大するだけで高精細な図として扱わない。

図を追加または変更する場合は、提供元の図と上下左右の端にある図形を照合し、線及び文字が途中で切れていないことを確認する。

## 4 書式

### 4.1 最終的な成果物がDOCXの場合

`--template`を省略した場合及び`--template pandoc-word`で使用するフォントと文字サイズを[表3](#table-3)に示す。表3のMarkdown欄は、`--template`を省略した場合の見出しとコードの対応を示す。

<a id="table-3"></a>表3−DOCX向けの書式

| 要素 | Markdown | スタイル | フォント | 文字サイズ |
| --- | --- | --- | --- | ---: |
| タイトル | 先頭の`#` | Title | Aptos Display | 28 pt |
| サブタイトル | フロントマターの`subtitle` | Subtitle | Aptos Display | 14 pt |
| 見出し1 | タイトル以外の`#` | Heading 1 | Aptos Display | 16 pt |
| 見出し2 | `##` | Heading 2 | Aptos Display | 14 pt |
| 見出し3 | `###` | Heading 3 | Aptos Display | 12 pt |
| 見出し4 | `####` | Heading 4 | Aptos Display | 12 pt |
| 見出し5 | `#####` | Heading 5 | Aptos Display | 11 pt |
| 見出し6 | `######` | Heading 6 | Aptos Display | 11 pt |
| 通常のテキスト | 段落 | Normal | Aptos | 12 pt |
| インラインコード | 行内のコード | Normal内の文字書式 | Consolas | 11 pt |
| コードブロック | コードフェンス | Normal | Consolas | 11 pt |

### 4.2 最終的な成果物がGoogleドキュメントの場合

`--template pandoc-google-doc`の参照DOCXには、[表4](#table-4)の書式を保存する。生成したDOCXをGoogleドキュメント形式へ変換する。

<a id="table-4"></a>表4−Googleドキュメント向けの書式

| 要素 | Markdown | スタイル | フォント | 文字サイズ |
| --- | --- | --- | --- | ---: |
| タイトル | 先頭の`#` | タイトル | Arial | 26 pt |
| サブタイトル | フロントマターの`subtitle` | サブタイトル | Arial | 15 pt |
| 見出し1 | タイトル以外の`#` | 見出し1 | Arial | 20 pt |
| 見出し2 | `##` | 見出し2 | Arial | 16 pt |
| 見出し3 | `###` | 見出し3 | Arial | 14 pt |
| 見出し4 | `####` | 見出し4 | Arial | 12 pt |
| 見出し5 | `#####` | 見出し5 | Arial | 11 pt |
| 見出し6 | `######` | 見出し6 | Arial | 11 pt |
| 通常のテキスト | 段落 | 標準テキスト | Arial | 11 pt |
| インラインコード | 行内のコード | Inline Code | Roboto Mono | 11 pt |
| コードブロック | コードフェンス | Source Code | Roboto Mono | 11 pt |

[表3](#table-3)及び[表4](#table-4)のフォント欄は欧文に適用し、日本語にはYu Gothicを指定する。

## 参考文献

| 本書の章 | 参考文献 | 概要 |
| --- | --- | --- |
| 3章 | [Google ドライブにファイルやフォルダをアップロードする - パソコン - Google ドライブ ヘルプ](https://support.google.com/drive/answer/2424368?hl=ja) | DOCXのアップロードとGoogleドキュメント形式への変換を説明する文書。 |
| 3章 | [UpdateFieldsOnOpen Class - Microsoft Learn](https://learn.microsoft.com/en-us/dotnet/api/documentformat.openxml.wordprocessing.updatefieldsonopen) | 文書を開いたときにフィールドを自動更新する設定を説明する文書。 |
| 3章 | [How to: Validate a word processing document - Microsoft Learn](https://learn.microsoft.com/en-us/office/open-xml/word/how-to-validate-a-word-processing-document) | Open XML SDKによるDOCXの検証方法を説明する文書。 |
