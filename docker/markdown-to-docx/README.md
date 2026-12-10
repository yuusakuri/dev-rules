# dev-rules-tools-markdown-to-docx

Markdownを編集可能なDOCXに変換するDockerイメージです。

## インストール

DockerとDocker Composeが必要です。dev-rulesのルートでイメージをビルドします。

```shell
docker compose -f docker/compose.yaml build markdown-to-docx
```

## 使い方

入力ファイルがあるディレクトリで実行します。次の例は、そのディレクトリの直下に`dev-rules`を配置した場合です。

```shell
./dev-rules/docker/markdown-to-docx/run.sh --input-file document.md --output-file document.docx --style docx
```

Wordの白紙文書の本文書式を継承する場合は、`--template word`を加えます。別の参照文書は`--reference-doc reference.docx`で指定します。Pandocの標準参照文書は`--template pandoc`で選びます。これらのオプションは`--style docx`で使用します。指定しない場合は、組込みの書式で変換します。

参照文書の作成者、最終編集者などの個人情報は、参照文書の読込み時と成果物の生成時に除去します。元の参照文書は書き換えません。

## イメージの内容

| 構成要素 | 用途 |
| --- | --- |
| Ubuntu 26.04 LTS（`ubuntu:26.04`） | ベースイメージです。 |
| [`markdown-to-docx`](../../tools/markdown-to-docx/convert.mjs) | Markdownの見出し、表、画像などをDOCXに変換します。 |
| Node.js 22.24.0 | `markdown-to-docx`の実行環境です。 |
| Pandoc、Python 3、Chrome for Testing、Puppeteer | 参照文書を使ったDOCX生成、個人情報の除去、SVGの書式の解決及びPNG代替画像の生成に使用します。 |
| `docx` 9.6.1 | DOCXファイルを生成します。 |
| `marked` 17.0.5 | Markdownを解析します。 |
| `html-entities` 2.6.0 | `&amp;`などの文字参照を文字に戻します。 |
| `sharp` 0.35.5 | 埋め込む画像の寸法を取得し、PNGに変換します。 |
| `yaml` 2.8.3 | Markdownの先頭にあるYAMLのメタデータを読み取ります。 |
| `jszip` 3.10.2 | テストで生成したDOCXの内容を検査します。 |
| `ca-certificates`、`curl` | ビルド時にNode.jsとpnpmの配布ファイルをHTTPSで取得します。 |

JavaScriptの依存関係は、ビルド時にpnpm 10.28.2でインストールします。

## ドキュメント

変換オプションとDOCXの書式は、[MarkdownからDOCXへの変換](../../guidelines/documentation/md-to-docx-guidelines.md)を参照してください。
