# dev-rules

エンジニアリングにおける作業の効率と成果物の品質を高めるための、知識、判断基準及び作業手順をまとめたガイドラインです。

## インストール

参照方法は、次の三つから選びます。

### URLで参照する

インストールは不要です。URLの内容を取得できるエージェントで使えます。

### ローカルに置く

任意の場所で、次のコマンドを実行します。

```shell
git clone https://github.com/yuusakuri/dev-rules.git
```

更新する場合は、cloneしたリポジトリのルートで、`git pull --ff-only`を実行します。

### Gitリポジトリに組み込む

導入先のリポジトリのルートで、次のコマンドを実行します。

```shell
git submodule add https://github.com/yuusakuri/dev-rules.git dev-rules
```

導入後の操作には、次のコマンドを使います。`<release-tag>`は、採用するタグ名に置き換えます。

| コマンド | 内容 |
| --- | --- |
| `git submodule update --init -- dev-rules` | 導入済みのリポジトリをcloneした後、記録されているバージョンを取得します。 |
| `git -C dev-rules fetch --tags` | リモートからタグを取得します。 |
| `git -C dev-rules tag --list` | 利用できるタグを確認します。 |
| `git -C dev-rules checkout '<release-tag>'` | 採用するバージョンに切り替えます。 |
| `git add dev-rules` | 採用するバージョンを導入先のコミットに含めるため、ステージします。 |

## 使い方

エージェントに`AGENTS.md`を読ませます。エージェントは、`AGENTS.md`から作業に必要なガイドラインをたどります。

URLで参照する場合は、次の指示を渡します。

```text
エンジニアリングに関わる作業に着手するときは、次の文書を読み、該当するガイドラインに従うこと。
https://raw.githubusercontent.com/yuusakuri/dev-rules/main/AGENTS.md
```

ローカルに置いた場合は、次の指示を渡します。`dev-rules`は、配置先のパスに合わせます。

```text
エンジニアリングに関わる作業に着手するときは、`dev-rules/AGENTS.md`を読み、該当するガイドラインに従うこと。
```

Gitリポジトリに組み込んだ場合は、導入先の`AGENTS.md`に次の内容を記載します。`dev-rules`は、配置先のパスに合わせます。

```md
## エンジニアリングガイドライン

エンジニアリングに関わる作業に着手するときは、`dev-rules/AGENTS.md`を読み、該当するガイドラインに従うこと。
```

## 構成

```text
.
├── AGENTS.md                 # AIエージェント向けの入口
├── README.md                 # 人向けの概要と導入方法
├── CONTRIBUTING.md           # このリポジトリへの貢献方法
├── .agents/skills/           # AIエージェントが使うスキル
├── guidelines/
│   ├── README.md             # ガイドライン一覧と適用手順
│   ├── software/             # ソフトウェアとアプリケーションの設計ガイドライン
│   ├── development/          # リポジトリ、Git、バージョン管理、ソフトウェア使用のガイドライン
│   ├── implementation/       # 技術固有の実装ガイドライン
│   ├── ui/                   # UIデザインガイドライン
│   ├── ai/                   # AIエージェントの運用のガイドライン
│   ├── project-management/   # プロジェクト管理のガイドライン
│   └── documentation/        # 文書作成のガイドライン
├── templates/
│   ├── README.md             # テンプレート一覧
│   ├── documentation/        # ドキュメントのテンプレート
│   └── agent-harness/        # エージェントハーネスのテンプレート
├── tools/                    # 文書と図の変換、スキルの取り込みなどのツール
└── docker/                   # 変換ツールを実行するDockerイメージとその検証スクリプト
```

## ツール

図及び文書の変換ツールは、DockerとDocker Composeで実行します。イメージのビルドと実行の方法は、各ツールのREADMEを参照してください。

| ツール | 用途 |
| --- | --- |
| [`plantuml`](docker/plantuml/README.md) | PlantUMLの構文を検査し、SVGを生成します。 |
| [`mermaid`](docker/mermaid/README.md) | Mermaidの図をSVG又はPNGに変換します。Markdown内の図も変換できます。 |
| [`pdf`](docker/pdf/README.md) | PDFから図と埋め込み画像を抽出します。 |
| [`svg`](docker/svg/README.md) | SVGをPNGに変換します。 |
| [`markdown-to-docx`](docker/markdown-to-docx/README.md) | Markdownを編集可能なDOCXに変換します。 |
| [`word-to-pdf`](docker/word-to-pdf/README.md) | WordのDOCXをPDFに変換します。 |

次のツールは、Pythonで実行します。

| ツール | 用途 |
| --- | --- |
| [`wait-cli`](tools/wait-cli/README.md) | 長時間かかるコマンドの終了を待ちます。 |
| [`skill-catalog`](tools/skill-catalog/README.md) | 外部のスキルを取り込み、更新します。 |

## ドキュメント

- [ガイドライン一覧](guidelines/README.md)
- [テンプレート一覧](templates/README.md)
- [AIエージェント向けの入口](AGENTS.md)

## 貢献方法

貢献の手順は、[`CONTRIBUTING.md`](CONTRIBUTING.md)を参照してください。
