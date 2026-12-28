# エンジニアリングガイドライン

このガイドラインは、エンジニアリングにおける作業の効率と成果物の品質を高めることを目的とし、そのための知識、判断基準及び作業手順を提供します。

[ガイドライン一覧](guidelines/README.md) · [AIエージェント向けの入口](AGENTS.md)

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

## 利用方法

エージェントに参照させる場合は、ネット上のURLまたはローカルの保存先を指定して `AGENTS.md` から読ませる。プロジェクトのGitリポジトリに含める場合は、Git submoduleとして導入する。どちらの場合も、エージェントは `AGENTS.md` を入口として、作業に必要なガイドラインをたどる。

### ネット経由で参照する

URLの内容を取得できるエージェントに、次の指示を渡す。

```text
エンジニアリングに関わる作業に着手するときは、次の文書を読み、該当するガイドラインに従うこと。
https://raw.githubusercontent.com/yuusakuri/dev-rules/main/AGENTS.md
```

### ローカルに置いて参照する

任意の場所で、次のコマンドを実行する。

```bash
git clone https://github.com/yuusakuri/dev-rules.git
```

ローカルのファイルを読めるエージェントに、次の指示を渡す。

```text
エンジニアリングに関わる作業に着手するときは、`dev-rules/AGENTS.md` を読み、該当するガイドラインに従うこと。
```

### Gitリポジトリに組み込む

導入先のリポジトリのルートから、次のコマンドを実行する。

```bash
git submodule add https://github.com/yuusakuri/dev-rules.git dev-rules
```

導入先の `AGENTS.md` に次の内容を記載する。配置先を変える場合は、コマンドと参照先の `dev-rules` を同じパスに置き換える。

```md
## エンジニアリングガイドライン

エンジニアリングに関わる作業に着手するときは、`dev-rules/AGENTS.md` を読み、該当するガイドラインに従うこと。
```

## 図及び文書の変換ツール

DockerとDocker Composeを使う。各用途のイメージは、Gotenbergの公式イメージを使用する`word-to-pdf`を除いてUbuntu 26.04を使用し、用途ごとのディレクトリに`Dockerfile`と実行スクリプトを置く。複数のイメージで同じ層を使う場合、Dockerはその層を1回だけ保存する。MermaidとSVGのイメージは、Ubuntu、Node.js及びブラウザーの層を共有する。

| Composeサービス | 実行スクリプト | 用途 |
| --- | --- | --- |
| [`plantuml`](docker/plantuml/README.md) | `docker/plantuml/run.sh` | PlantUMLの構文を検査し、SVGを生成する。 |
| [`mermaid`](docker/mermaid/README.md) | `docker/mermaid/run.sh` | Mermaidの図をSVG又はPNGに変換する。Markdown内の図の変換にも使う。 |
| [`pdf`](docker/pdf/README.md) | `docker/pdf/run.sh` | PDFから図を抽出する。PopplerとImageMagickのコマンドを実行する。 |
| [`svg`](docker/svg/README.md) | `docker/svg/run.sh` | SVGをPNGに変換する。 |
| [`markdown-to-docx`](docker/markdown-to-docx/README.md) | `docker/markdown-to-docx/run.sh` | Markdownを編集可能なDOCXに変換する。 |
| [`word-to-pdf`](docker/word-to-pdf/README.md) | `docker/word-to-pdf/run.sh` | WordのDOCXをPDFに変換する。起動済みのコンテナーで実行する。 |

長時間かかるコマンドの完了は、[`wait-cli`](tools/wait-cli/README.md)で待つ。プロセス名の検索ではなく、CLIが起動したコマンドの終了を直接待つため、待機処理自身を誤って検出しない。

```shell
python3 tools/wait-cli/wait.py --timeout 900 -- docker/test.sh
```

dev-rulesのルートで、必要なサービスを指定してイメージを作成する。例えば、SVGをPNGに変換する場合は、次のコマンドを実行する。

```shell
docker compose -f docker/compose.yaml build svg
```

入力ファイルがあるディレクトリに移動し、対応するスクリプトを実行する。スクリプトは、実行したディレクトリを読み書きできる状態でコンテナーの`/data`に割り当て、処理が終わるとコンテナーを削除する。`word-to-pdf`だけは、ディレクトリを割り当てず、起動済みのコンテナーを繰り返し使用する。次の例は、入力ファイルがあるディレクトリの直下に`dev-rules`を配置した場合である。

```shell
./dev-rules/docker/svg/run.sh --input-file diagram.svg --output-file diagram.png
```

## テンプレートの利用

文書を書き始めるためのひな形を [`templates/`](templates/README.md) に用意している。

## 更新方法

Git submoduleで組み込んだ場合は、導入先のリポジトリのルートから次のコマンドを使う。バージョンを選ぶ場合はタグを取得して一覧を確認し、`<release-tag>` を採用するタグ名に置き換える。

| コマンド | 内容 |
| --- | --- |
| `git submodule update --init -- dev-rules` | 導入済みのリポジトリをcloneした後、記録されているバージョンを取得する。 |
| `git -C dev-rules fetch --tags` | リモートからタグを取得する。 |
| `git -C dev-rules tag --list` | 利用できるタグを確認する。 |
| `git -C dev-rules checkout '<release-tag>'` | 採用するバージョンに切り替える。 |
| `git add dev-rules` | 採用するバージョンを導入先のコミットに含めるため、ステージする。 |

ローカルにcloneしたリポジトリのルートで、`git pull --ff-only` を実行して現在のブランチを更新できる。

## 貢献方法

貢献の手順は [`CONTRIBUTING.md`](CONTRIBUTING.md) を参照する。
