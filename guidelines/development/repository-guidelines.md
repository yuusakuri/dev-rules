# リポジトリガイドライン

## 1 はじめに

### 1.1 目的

本書は、リポジトリを作成する際の構成判断の効率化を目的とする。

### 1.2 適用範囲

本書は、使用する言語、フレームワーク、パッケージマネージャーによらず、リポジトリに共通するファイル、ディレクトリの役割について規定する。

## 2 構成

構成は、[表1](#table-1)による。

<a id="table-1"></a>表1−構成

| パス | 要否 | 説明 |
| --- | --- | --- |
| `README.md` | 必須 | プロジェクトの目的と利用開始方法を案内する。内容と構成は[READMEガイドライン](../documentation/readme-guidelines.md)に従う。 |
| `LICENSE` | 推奨 | 新規プロジェクトでは、別のライセンスが明示的に指定されていない限り、Apache License 2.0（SPDXライセンス識別子: `Apache-2.0`）を採用する。採用したライセンスの原文をそのまま収録し、利用許諾条件を明記する。 |
| `CONTRIBUTING.md` | 推奨 | 開発環境の構築、ブランチ運用、テスト実行、コーディング規約、PRの出し方など、貢献に必要な手順を記載する。 |
| `CODE_OF_CONDUCT.md` | 任意 | コミュニティ内での行動規範と、違反時の連絡先、対応手順を定める。Contributor Covenantなど既存の規範を採用してよい。 |
| `SECURITY.md` | 任意 | 脆弱性を公開Issueではなく非公開で報告する方法と、対応対象バージョンを明記する。 |
| `CHANGELOG.md` | 任意 | バージョンごとの変更点を時系列で記録する。[Keep a Changelog](https://keepachangelog.com/)の形式に従う。 |
| `MAINTAINERS` | 任意 | 各領域の責任者を、担当範囲とともに一覧化する。バージョン管理システムやホスティングサービスに依存せず読める形式にする。 |
| `SUPPORT.md` | 任意 | 質問や利用相談の受付先（Issue、Discussions、メーリングリストなど）を明記する。 |
| `GOVERNANCE.md` | 任意 | 意思決定の方法、メンテナーへの昇格基準など、プロジェクトの運営体制を定める。 |
| `AUTHORS` | 任意 | 主要な貢献者の一覧。バージョン管理の履歴と内容が重複するため必須にはしない。 |
| `NOTICE` | 任意 | Apache License 2.0など、同梱を求めるライセンスの依存関係を含む場合に、その著作権表示をまとめる。 |
| `.gitignore` | 推奨 | ビルド生成物、ローカル設定など、バージョン管理から除外するパスを指定する。 |
| `.gitattributes` | 推奨 | 改行コードの統一、バイナリファイルの扱い、言語統計など、Gitの属性を指定する。 |
| `.editorconfig` | 任意 | インデント幅や文字コードなど、エディター間で共通化できる基本的な書式設定を統一する。 |
| `docker/` | 任意 | Dockerfileとコンテナー関連の定義を配置する。 |
| `tools/` | 任意 | 開発、検証を補助する自作のツールやユーティリティを配置する。単発のスクリプトではなく、独立したプログラムとして保守するものに使う。 |
| `tools/tidy/` | 任意 | プロジェクトの構成、方針及びドキュメントを検査するtidyを、独立したプログラムとして作る場合に配置する。tidyは、テストを実行するコマンドに`tidy`を指定し、`test tidy`の形で実行する。例えば、Rustのコンパイラーでは`./x test tidy`で実行する。<!-- EV-001、EV-002、EV-003 --> |
| `tests/tidy/` | 任意 | tidyを、テストフレームワークのテストとして作る場合に配置する。`cargo test`などのテストを実行するコマンドで、他のテストとともに実行する。<!-- EV-004、EV-005 --> |
| `scripts/` | 任意 | タスクランナーへ集約するほどではない、個別の開発支援スクリプトを配置する。 |
| `justfile` | 任意 | `just`コマンドで実行する、開発、検証処理をサブコマンド単位で定義するタスクランナー。引数を指定しない場合は、利用可能なサブコマンドと使用方法を表示する。`dev.sh`と役割が重なるため、どちらか一方だけを使う。 |
| `dev.sh` | 任意 | シェルスクリプトで実装する、開発、検証処理をサブコマンド単位で実行するタスクランナー。引数を指定しない場合は、利用可能なサブコマンドと使用方法を表示する。`justfile`と役割が重なるため、どちらか一方だけを使う。 |
| `.claude/settings.json` | 任意 | Claude Codeがプロジェクト全体へ適用する権限、フック、環境変数を定義する。ひな形は[oss-repo-template](https://github.com/yuusakuri/oss-repo-template)にある。 |
| `.github/ISSUE_TEMPLATE/` | 推奨 | Issue作成時のひな形（バグ報告、機能要望など）を提供し、必要な情報の記入漏れを防ぐ。 |
| `.github/PULL_REQUEST_TEMPLATE.md` | 推奨 | PR作成時のひな形を提供し、変更内容とテスト方法の記載を促す。 |
| `.github/CODEOWNERS` | 推奨 | ファイル、ディレクトリごとの責任者を定義し、該当箇所を変更するPRへ自動的にレビューを依頼する。 |
| `.github/FUNDING.yml` | 任意 | スポンサーシップの受付先を示す。 |
| `docs/how-to/` | 任意 | 特定の目的を達成するための手順。前提知識がある利用者が、目的の操作だけを素早く終えられるようにする。 |
| `docs/reference/` | 任意 | API、設定項目、CLIオプションなど、正確さと網羅性を優先した事実の一覧。 |
| `docs/explanation/` | 任意 | 設計の背景、仕様の理由、代替案との比較など、深い理解のための説明。 |
| `docs/specifications/` | 任意 | API、UI、通信プロトコル、ネットワーク、アクセス制御、ハードウェアインターフェース、要求など、実装が従うべき正式な契約を記述する文書。 |
| `LICENSES/` | 任意 | 依存関係やディレクトリごとにライセンスが異なる場合に、[REUSE](https://reuse.software/)仕様に従って各ライセンスの全文を格納する。各ソースファイルへSPDXライセンス識別子のヘッダーを付与する運用とセットで使用する。 |

## 参考文献

| 参考文献 |
| --- |
| [Creating a default community health file - GitHub Docs](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file) |
| [About issue and pull request templates - GitHub Docs](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/about-issue-and-pull-request-templates) |
| [Keep a Changelog](https://keepachangelog.com/) |
| [Settings files and precedence - Claude Code Docs](https://code.claude.com/docs/en/settings) |
| [Diátaxis](https://diataxis.fr/) |
| [REUSE Software](https://reuse.software/) |
| [rust/src/tools/tidy at main · rust-lang/rust · GitHub](https://github.com/rust-lang/rust/tree/main/src/tools/tidy) |
| [rust/src/tools/tidy/Readme.md at main · rust-lang/rust · GitHub](https://github.com/rust-lang/rust/blob/main/src/tools/tidy/Readme.md) |
| [rust-analyzer/lib/smol_str/tests/tidy.rs at master · rust-lang/rust-analyzer · GitHub](https://github.com/rust-lang/rust-analyzer/blob/master/lib/smol_str/tests/tidy.rs) |
| [rust-analyzer/docs/book/src/contributing/architecture.md at master · rust-lang/rust-analyzer · GitHub](https://github.com/rust-lang/rust-analyzer/blob/master/docs/book/src/contributing/architecture.md) |
| [OpenSSF Best Practices Badge](https://www.bestpractices.dev/) |
| [Applying the Apache License, Version 2.0](https://www.apache.org/legal/apply-license.html) |
| [List of maintainers - The Linux Kernel documentation](https://docs.kernel.org/process/maintainers.html) |

<!--
根拠表

根拠IDは、本文の文末及び表の行末に記載したIDに対応する。箇条書きの項目は“／”で区切って示す。英語の資料は、英語の原文を引用する。

| 根拠ID | 資料 | 引用 |
| --- | --- | --- |
| EV-001 | [rust/src/tools/tidy/Readme.md at main · rust-lang/rust · GitHub](https://github.com/rust-lang/rust/blob/main/src/tools/tidy/Readme.md) Tidy | Tidy is the Rust project's custom internal linter and a crucial part of our testing and continuous integration (CI) infrastructure. |
| EV-002 | [rust/src/tools/tidy at main · rust-lang/rust · GitHub](https://github.com/rust-lang/rust/tree/main/src/tools/tidy) | `src/tools/tidy` |
| EV-003 | [rust/src/tools/tidy/Readme.md at main · rust-lang/rust · GitHub](https://github.com/rust-lang/rust/blob/main/src/tools/tidy/Readme.md) Tidy Checks | `./x test tidy` |
| EV-004 | [rust-analyzer/lib/smol_str/tests/tidy.rs at master · rust-lang/rust-analyzer · GitHub](https://github.com/rust-lang/rust-analyzer/blob/master/lib/smol_str/tests/tidy.rs) | `lib/smol_str/tests/tidy.rs` |
| EV-005 | [rust-analyzer/docs/book/src/contributing/architecture.md at master · rust-lang/rust-analyzer · GitHub](https://github.com/rust-lang/rust-analyzer/blob/master/docs/book/src/contributing/architecture.md) Testing | There's no additional checks in CI, formatting and tidy tests are run with `cargo test`. |
-->
