# READMEガイドライン

## 1 はじめに

### 1.1 目的

本書は、READMEの判読性の向上を目的とする。

### 1.2 範囲

本書は、リポジトリの `README.md` に記載する内容と見出しの構成について規定する。

[リポジトリガイドライン](../development/repository-guidelines.md)を前提とする。

## 2 記載の方針

READMEを読んだ人が、そのプロジェクトが何をするものか、なぜ役に立つのか、どう使い始めるのか、どこで助けを得られるのかを短時間で理解できるようにまとめる。<!-- EV-001 -->

説明は簡潔にし、ほかの文書と重複した説明は残さない。<!-- EV-002 -->

プロジェクトに関係のない見出しは省く。<!-- EV-003 -->

## 3 見出しの構成

見出しは次の順序で並べ、名前は表に示したとおりに記載する。<!-- EV-004 -->

日本語で書くREADMEでは日本語の名前を使う。<!-- EV-005 -->

順序と役割は、どちらの言語でも変えない。<!-- EV-004 -->

見出しの構成は、[表1](#table-1)による。

<a id="table-1"></a>表1−見出しの構成

| 英語見出し | 日本語見出し | 記載 | 内容 |
| --- | --- | --- | --- |
| `# <プロジェクト名>` | `# <プロジェクト名>` | 必須 | 文書の先頭に、プロジェクト名だけをH1見出しとして記載する。<!-- EV-006 --> |
| バナー画像 | - | 任意 | 見出しを付けず、プロジェクト名の直後に画像を置く。<!-- EV-007 --> |
| バッジ | - | 任意 | 見出しを付けず、ビルドやバージョンなどの状態を示すバッジを並べる。<!-- EV-008、EV-009、EV-010 --> |
| 短い説明 | - | 必須 | 見出しを付けず、そのプロジェクトが何をするものかを1段落で説明する。<!-- EV-011、EV-012 --> |
| 詳しい説明 | - | 任意 | 見出しを付けず、短い説明を補う内容を続ける。<!-- EV-013 --> |
| `## Security` | `## セキュリティ` | 任意 | 利用時に注意すべき安全上の事項を記載する。<!-- EV-014 --> |
| `## Background` | `## 背景` | 任意 | プロジェクトが生まれた経緯や、読む前に必要な前提知識を記載する。<!-- EV-015 --> |
| `## Install` | `## インストール` | 必須 | 入手、インストール、設定、実行に必要な手順を記載する。手動で導入する依存関係や、特定の環境で必要な設定がある場合は、併せて説明する。<!-- EV-016、EV-017 --> |
| `## Usage` | `## 使い方` | 必須 | 使い方をサンプルコードやコピーして実行できるコマンドで示すか、その説明へリンクする。CLIの使用例には代表的なコマンドを、インポートして使う場合の使用例には読み込みと呼び出しを含める。自動でインポートされる場合は、読み込みを省略できる。コード例には、プロジェクトのコードと同じlintを適用する。画面や動作は、スクリーンショット、GIF、デモ動画でも示せる。<!-- EV-018、EV-019、EV-020、EV-021、EV-022、EV-023、EV-024 --> |
| 独自の見出し | - | 任意 | `## Usage` と `## Documentation` の間に、プロジェクト固有の内容を独自の名前の見出しで追加する。<!-- EV-025 --> |
| `## Documentation` | `## ドキュメント` | 推奨 | READMEに収まらない詳細な説明の場所を案内する。APIリファレンス、設定項目、チュートリアルなど、利用者が次に読む文書へリンクする。<!-- EV-026、EV-027 --> |
| `## Maintainers` | `## メンテナー` | 任意 | 保守担当者を記載する。<!-- EV-028 --> |
| `## Contributing` | `## 貢献方法` | 推奨 | 貢献の方法を記載する。<!-- EV-029 --> |
| `## License` | `## ライセンス` | 推奨 | 最後の見出しとして、採用しているライセンスを記載する。<!-- EV-030 --> |

READMEを新しく作るときは、[oss-repo-template](https://github.com/yuusakuri/oss-repo-template)の `README.md` をひな形として使う。

## 4 専用文書との分担

詳細な説明や利用ガイドは、別の場所で管理しているものも含め、READMEからリンクして案内する。<!-- EV-031 -->

貢献の手順は `CONTRIBUTING.md`、ライセンス本文は `LICENSE` で管理し、READMEには短い案内文とリンクだけを記載する。<!-- EV-032、EV-033、EV-034 -->

## 5 リンク

同じリポジトリのファイルへは、READMEがあるディレクトリを基準とした相対リンクを使用する。<!-- EV-035 -->

リポジトリの外にある文書へは、その文書のURLを指定する。<!-- EV-036 -->

リンク切れがないことを確認する。<!-- EV-037 -->

## 参考文献

| 本書の章 | 参考文献 | 概要 |
| --- | --- | --- |
| 2章<br>5章 | [リポジトリの README ファイルについて - GitHub Docs](https://docs.github.com/ja/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes) | READMEに記載する情報を説明する。 |
| 3章<br>4章<br>5章 | [Standard Readme — Specification](https://github.com/RichardLitt/standard-readme/blob/main/spec.md) | READMEの見出しの規定を示す。 |
| 3章 | [READMEs - Google Style Guides](https://google.github.io/styleguide/docguide/READMEs.html) | READMEの構成例を示す。 |
| 2章<br>4章 | [Documentation Best Practices - Google Style Guides](https://google.github.io/styleguide/docguide/best_practices.html) | READMEの簡潔な書き方を説明する。 |
| 4章 | [リポジトリコントリビューターのためのガイドラインを定める - GitHub Docs](https://docs.github.com/ja/communities/setting-up-your-project-for-healthy-contributions/setting-guidelines-for-repository-contributors) | 貢献の手順を専用ファイルで管理する方法を説明する。 |
| 4章 | [リポジトリのライセンス - GitHub Docs](https://docs.github.com/ja/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository) | ライセンスファイルの配置を示す。 |
| 3章 | [Best-README-Template](https://github.com/othneildrew/Best-README-Template/blob/main/README.md) | READMEの書き方を示す。 |
| 3章 | [Awesome README](https://github.com/matiassingers/awesome-readme) | スクリーンショットやGIFを使ったREADMEの実例を紹介する。 |
| 2章<br>3章 | [Zalando's README Template](https://github.com/zalando/zalando-howto-open-source/blob/master/READMEtemplate.md) | READMEのテンプレート（アーカイブ済み）。 |
| 3章 | [ワークフロー状態バッジの追加 - GitHub Docs](https://docs.github.com/ja/actions/how-tos/monitor-workflows/add-a-status-badge) | ワークフローの状態を示すバッジを、READMEに表示する方法を説明する。 |
| 3章 | [Shields.io](https://github.com/badges/shields/blob/master/README.md) | バージョンなどを示すバッジの例を紹介する。 |
| 3章 | [about_Modules - PowerShell](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_modules?view=powershell-7.5) | PowerShellのモジュールが自動でインポートされる仕組みを説明する。 |
| 5章 | [基本的な書き込みと書式設定の構文 - GitHub Docs](https://docs.github.com/ja/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax) | Markdownでのリンクの書き方を説明する。 |

<!--
根拠表

根拠IDは、本文の文末及び表の行末に記載したIDに対応する。引用が複数ある場合は“／”で区切って示す。

| 根拠ID | 資料 | 引用 |
| --- | --- | --- |
| EV-001 | [リポジトリの README ファイルについて - GitHub Docs](https://docs.github.com/ja/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes) READMEについて | このプロジェクトが行うこと／このプロジェクトが有益な理由／このプロジェクトの使い始め方／このプロジェクトに関するヘルプをどこで得るか |
| EV-002 | [Documentation Best Practices - Google Style Guides](https://google.github.io/styleguide/docguide/best_practices.html) Minimum Viable Documentation | Write short and useful documents. Cut out everything unnecessary, including out-of-date, incorrect, or redundant information. |
| EV-003 | [Zalando's README Template](https://github.com/zalando/zalando-howto-open-source/blob/master/READMEtemplate.md) | Not every section/subsection will be relevant to your project; pick and choose what is. |
| EV-004 | [Standard Readme — Specification](https://github.com/RichardLitt/standard-readme/blob/main/spec.md) Specification | Sections must appear in order given below. Optional sections may be omitted.／Sections must have the titles listed below, unless otherwise specified. |
| EV-005 | [Standard Readme — Specification](https://github.com/RichardLitt/standard-readme/blob/main/spec.md) Specification | If the README is in another language, the titles must be translated into that language. |
| EV-006 | [Standard Readme — Specification](https://github.com/RichardLitt/standard-readme/blob/main/spec.md) Title | Required.／Title must match repository, folder and package manager names |
| EV-007 | [Standard Readme — Specification](https://github.com/RichardLitt/standard-readme/blob/main/spec.md) Banner | Optional.／Must not have its own title.／Must appear directly after the title. |
| EV-008 | [Standard Readme — Specification](https://github.com/RichardLitt/standard-readme/blob/main/spec.md) Badges | Optional.／Must not have its own title. |
| EV-009 | [ワークフロー状態バッジの追加 - GitHub Docs](https://docs.github.com/ja/actions/how-tos/monitor-workflows/add-a-status-badge) | ステータスバッジは、ワークフローが現在失敗しているかパスしているかを示します。 |
| EV-010 | [Shields.io](https://github.com/badges/shields/blob/master/README.md) Examples | stable release version |
| EV-011 | [Standard Readme — Specification](https://github.com/RichardLitt/standard-readme/blob/main/spec.md) Short Description | Required.／Must not have its own title. |
| EV-012 | [Zalando's README Template](https://github.com/zalando/zalando-howto-open-source/blob/master/READMEtemplate.md) Project Name/Intro | Describe very briefly but clearly what the project does. |
| EV-013 | [Standard Readme — Specification](https://github.com/RichardLitt/standard-readme/blob/main/spec.md) Long Description | Optional.／Must not have its own title.／This should describe your module in broad terms |
| EV-014 | [Standard Readme — Specification](https://github.com/RichardLitt/standard-readme/blob/main/spec.md) Security | Optional.／May go here if it is important to highlight security concerns. |
| EV-015 | [Standard Readme — Specification](https://github.com/RichardLitt/standard-readme/blob/main/spec.md) Background | Optional.／Cover motivation.／Cover abstract dependencies. |
| EV-016 | [Standard Readme — Specification](https://github.com/RichardLitt/standard-readme/blob/main/spec.md) Install | Required by default／Code block illustrating how to install.／Required if there are unusual dependencies or dependencies that must be manually installed.／Include any system-specific information needed for installation. |
| EV-017 | [Zalando's README Template](https://github.com/zalando/zalando-howto-open-source/blob/master/READMEtemplate.md) Getting Started/Requirements/Prerequisites/Dependencies | Getting it／Installing It／Configuring It／Running it |
| EV-018 | [READMEs - Google Style Guides](https://google.github.io/styleguide/docguide/READMEs.html) What to put in your README | should include or point to the following information:／How to use the package or library. Examples include sample code, copyable `bazel` commands, etc. |
| EV-019 | [Standard Readme — Specification](https://github.com/RichardLitt/standard-readme/blob/main/spec.md) Usage | Required by default／If CLI compatible, code block indicating common usage.／If importable, code block indicating both import functionality and usage. |
| EV-020 | [about_Modules - PowerShell](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_modules?view=powershell-7.5) Module autoloading | Module autoloading allows you to use commands in a module without any setup or profile configuration. |
| EV-021 | [Standard Readme — Specification](https://github.com/RichardLitt/standard-readme/blob/main/spec.md) Specification | If there are code examples, they should be linted in the same way as the code is linted in the rest of the project. |
| EV-022 | [Best-README-Template](https://github.com/othneildrew/Best-README-Template/blob/main/README.md) Usage | Additional screenshots, code examples and demos work well in this space. |
| EV-023 | [Awesome README](https://github.com/matiassingers/awesome-readme) | images, screenshots, GIFs, text formatting, etc. |
| EV-024 | [Zalando's README Template](https://github.com/zalando/zalando-howto-open-source/blob/master/READMEtemplate.md) Project Name/Intro | If possible, include screenshots and demo videos. |
| EV-025 | [Standard Readme — Specification](https://github.com/RichardLitt/standard-readme/blob/main/spec.md) Extra Sections | Optional.／each of which must have their own titles.／placed after [Usage](#usage) and before [API](#api). |
| EV-026 | [READMEs - Google Style Guides](https://google.github.io/styleguide/docguide/READMEs.html) What to put in your README | At a minimum, your `README.md` file should contain a link to your user- and/or team-facing documentation. |
| EV-027 | [Standard Readme — Specification](https://github.com/RichardLitt/standard-readme/blob/main/spec.md) API | point to an external `API.md` file. |
| EV-028 | [Standard Readme — Specification](https://github.com/RichardLitt/standard-readme/blob/main/spec.md) Maintainer(s) | Optional.／Must be called `Maintainer` or `Maintainers`.／List maintainer(s) for a repository |
| EV-029 | [Standard Readme — Specification](https://github.com/RichardLitt/standard-readme/blob/main/spec.md) Contributing | State whether PRs are accepted.／List any requirements for contributing |
| EV-030 | [Standard Readme — Specification](https://github.com/RichardLitt/standard-readme/blob/main/spec.md) License | State license full name or identifier／Must be last section. |
| EV-031 | [Documentation Best Practices - Google Style Guides](https://google.github.io/styleguide/docguide/best_practices.html) Documentation is the Story of Your Code | A good README.md orients the new user to the directory and points to more detailed explanation and user guides／If you do maintain documentation in other locations, you should clearly point to those locations from your project directory |
| EV-032 | [リポジトリコントリビューターのためのガイドラインを定める - GitHub Docs](https://docs.github.com/ja/communities/setting-up-your-project-for-healthy-contributions/setting-guidelines-for-repository-contributors) コントリビューションガイドラインについて | コントリビューション ガイドラインを含むファイルをプロジェクト リポジトリのルート、docs、または .github フォルダーに追加できます。 |
| EV-033 | [リポジトリのライセンス - GitHub Docs](https://docs.github.com/ja/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository) ライセンスを見つけてもらう | LICENSE ファイルはシンプルにして |
| EV-034 | [Standard Readme — Specification](https://github.com/RichardLitt/standard-readme/blob/main/spec.md) Contributing、License | Link to a CONTRIBUTING file／Link to longer License file in local repository. |
| EV-035 | [リポジトリの README ファイルについて - GitHub Docs](https://docs.github.com/ja/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes) markdown ファイル内の相対リンクと画像パス | リンクのパスは、現在のファイルに対する相対パスになります。／リポジトリ内の他のファイルを参照するには、相対リンクを使うことをおすすめします。 |
| EV-036 | [基本的な書き込みと書式設定の構文 - GitHub Docs](https://docs.github.com/ja/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax) リンク | リンク テキストを角かっこ [ ]で折り返し、url をかっこで囲んで |
| EV-037 | [Standard Readme — Specification](https://github.com/RichardLitt/standard-readme/blob/main/spec.md) Specification | Must not contain broken links. |
-->
