# Git規則

## 1 はじめに

### 1.1 目的

本書は、Gitを使用した開発における作業の効率化及び変更履歴の可読性の向上を目的とする。

### 1.2 範囲

本書は、Git及びGitHubを使った開発フローとして、ブランチ、コミット、PR（プルリクエスト）及びIssueの扱い方について規定する。

## 2 開発フロー

### 2.1 ブランチ戦略

ブランチの運用には、[GitHub フロー](https://docs.github.com/ja/get-started/using-github/github-flow) を採用する。GitHub フローは、作業ごとにブランチを作成し、PRのレビューを経て`main`へマージする開発の流れである。<!-- EV-001 -->

`main`は、次の規則に従って運用する。<!-- EV-002、EV-003 -->

- 常にデプロイ可能な状態を保つ。<!-- EV-002 -->
- 直接プッシュしてはならず、変更はPRのマージによって反映する。<!-- EV-003 -->

### 2.2 作業の手順

変更は、次の手順で`main`へ反映する。<!-- EV-001 -->

1. 最新の適切なベースブランチから、作業ブランチを作成する。ブランチの名前は、[2.3 ブランチ名](#23-ブランチ名)による。<!-- EV-004、EV-005 -->
2. 作業ブランチで変更をコミットする。メッセージの書き方は、[2.4 コミットメッセージ](#24-コミットメッセージ)による。<!-- EV-006 -->
3. 作業ブランチをリモートリポジトリへプッシュする。<!-- EV-006 -->
4. PRを作成し、レビューを依頼する。<!-- EV-007 -->
5. レビューで変更を求められた場合は、作業ブランチへ変更を追加する。追加の方法は、[2.5 コミットのamend](#25-コミットのamend)及び[2.6 PRの修正](#26-prの修正)による。<!-- EV-008 -->
6. [2.7 マージの条件](#27-マージの条件)を満たしたPRを、マージする。<!-- EV-001 -->

### 2.3 ブランチ名

作業ブランチの名前は、[Conventional Branch](https://conventional-branch.github.io/) に従い、作業の種類の後に、`/`で区切って作業の説明を付ける。例えば、機能の追加には`feature/add-login-page`、不具合修正には`fix/header-bug`、依存関係の更新や文書の変更などのコード以外の作業には`chore/update-dependencies`を使用する。<!-- EV-009 -->

Conventional Branchには、`claude/`、`codex/`などの、ブランチを作成したAIエージェントを示す種類もある。この種類は使用せず、AIエージェントが作成するブランチにも、作業の内容を示す種類を付ける。<!-- EV-010、EV-011 -->

### 2.4 コミットメッセージ

コミットメッセージは、変更の内容と理由を後から確認できるように、[Conventional Commits](https://www.conventionalcommits.org/ja/v1.0.0/) に基づく次の形式で記載する。<!-- EV-012、EV-013 -->

```
<type>(<scope>): <summary>

<body>

Test: <how the change was tested>
```

形式の各部分は、次のとおり記載する。<!-- EV-012、EV-013 -->

- 1行目には、タイトルとして、変更の種類（`<type>`）、対象範囲（`<scope>`）及び概要（`<summary>`）を、合わせて50文字以内で記載する。対象範囲は、省略してもよい。概要は命令形で記載し、末尾にピリオドを付けない。<!-- EV-014、EV-015、EV-016、EV-017 -->
- 2行目は、空白行にする。<!-- EV-018 -->
- 3行目以降には、本文（`<body>`）として、変更によって解決する問題と、その解決方法を記載する。前提条件や背景情報など、他の開発者が同じ機能に取り組む際に重要となる情報も記載する。変更点が複数ある場合は、`-`始まりの箇条書きで列挙してもよい。タイトルだけで変更の内容と理由が分かる場合は、本文を省略してもよい。<!-- EV-013、EV-019 -->
- 本文は、1行が72文字以内となるように、改行を入れて折り返す（ハードラップ）。<!-- EV-020、EV-021、EV-022 -->
- 改行は、単語の区切りに入れる。区切りとみなすのは空白であり、`/`、`-`などの記号は区切りとみなさない。ただし、単語の間に空白を入れない日本語では、日本語の文字と文字の間も区切りとみなす。<!-- EV-023、EV-024、EV-025 -->
- 長いURLのように、途中に区切りがない文字列は、72文字を超える場合でも改行せず、1行のまま記載する。途中で改行すると、URLをリンクとして開けなくなるからである。<!-- EV-024、EV-026、EV-027、EV-028、EV-029 -->
- 末尾には、変更に関する情報をタグとして記載してもよい。タグは、`<名前>: <値>`の形式で1行に一つずつ記載し、本文との間に空白行を入れる。<!-- EV-030 -->
- タグのうち、`Test:`タグは、記載することを推奨する。変更をどのように検証したかを、実行したコマンド又は手動で確認した内容で記載する。検証方法が複数ある場合は、`Test:`タグを複数記載する。<!-- EV-031、EV-032 -->

コミットメッセージを英語で記載する場合は、平易な語彙を使用する。<!-- EV-033 -->

タイトルの例を次に示す。<!-- EV-034 -->

```
feat(order): add place order use case
fix(auth): correct token expiration check
refactor(order): extract validated value types
test(order): add repository integration tests
docs(readme): update setup instructions
chore(deps): upgrade dependency version
```

本文と`Test:`タグを含むコミットメッセージの例を次に示す。<!-- EV-013、EV-031 -->

```
fix(auth): correct token expiration check

Expired tokens were accepted for up to nine hours because the check
compared local time with UTC. Compare both values in UTC.

The token issuer always sends the expiration time in UTC.

Test: pnpm test auth
Test: manual - confirmed that an expired token returns 401
```

### 2.5 コミットのamend

マージ前の作業ブランチへ変更を追加するときは、既存のコミットを修正（amend）するか、新規コミットを作成するかを、変更の内容によって決める。<!-- EV-035、EV-036 -->

既存のコミットのタイトルで説明できる変更は、そのコミットへamendする。既存のコミットと関係のない変更は、新規コミットとして作成する。<!-- EV-035、EV-036、EV-037 -->

### 2.6 PRの修正

レビューの指摘などに応じて既存のPRを修正する場合は、明確な指示がある場合を除き、新たなPRを作成してはならない。同じ作業ブランチへ変更を追加し、既存のPRを更新する。<!-- EV-008、EV-038 -->

変更を追加したときは、PRのタイトルと説明も、変更後の内容に合わせて書き直す。<!-- EV-039 -->

### 2.7 マージの条件

PRは、次の条件をすべて満たしてからマージする。<!-- EV-003、EV-040 -->

- フォーマットチェック、静的解析（lint）、全テスト及び依存関係の脆弱性スキャンを、すべて通過している。<!-- EV-040、EV-041、EV-042 -->
- 最低1名のレビュー承認を得ている。ただし、利用者が対象PRのマージを明示的に指示した場合は、レビュー承認なしでマージしてよい。<!-- EV-043、EV-044 -->

lintの警告は、エラーとして扱う。依存関係の脆弱性スキャンは、検査が完了し、CVSS基本値が4.0以上（Medium以上）の脆弱性が検出されなかった場合に、通過とする。<!-- EV-045、EV-046、EV-047 -->

### 2.8 マージ方式

PRのマージには、コミットの履歴の残し方が異なる複数の方式がある。PRの内容に応じて、[表1](#table-1)から方式を選択する。<!-- EV-048 -->

<a id="table-1"></a>表1−マージ方式

| マージ方式 | 選択する場合 |
| --- | --- |
| Merge commit | 完全な履歴を残す場合、又は個々のコミットが単独で意味を持つ場合<!-- EV-049 --> |
| Squash and merge | PRが一つの論理的な変更を表す場合。特に、細かい修正コミットが多い場合<!-- EV-050 --> |
| Rebase and merge | 線形な履歴を保つ必要があり、コミットが既に整理されている場合<!-- EV-051 --> |

### 2.9 Issueの本文とコメント

Issueでは、最新の状況を本文に、経緯や検証結果をコメントに記載する。<!-- EV-052、EV-053 -->

本文は、状況が変わったときに直接編集する。過去の経緯を整理し、本文だけで最新の状況を体系的に把握できる状態を保つ。<!-- EV-052 -->

コメントは、検証観点などの話題ごとに分けて記載する。追記や更新が必要な場合は、可能な限り同じ観点について最初に投稿したコメントを編集し、新しいコメントを増やさない。<!-- EV-053、EV-054 -->

### 2.10 公開リポジトリに記載する情報

公開リポジトリの内容は、インターネット上の誰でも閲覧できる。そのため、コード、文書、コミット、Issue、PR及びコメントには、個人情報、ユーザー情報、組織の情報又は機密情報を記載しない。事例や検証結果を示す場合は、該当する情報をマスクするなどしてから記載する。<!-- EV-055、EV-056、EV-057、EV-058 -->

## 参考文献

| 本書の章 | 参考文献 | 概要 |
| --- | --- | --- |
| 2章 | [Common Vulnerability Scoring System v3.1: Specification Document](https://www.first.org/cvss/v3.1/specification-document) | 脆弱性の深刻度を表すCVSS基本値の算出方法と、深刻度の区分を定義する。 |
| 2章 | [継続的インテグレーション - GitHubドキュメント](https://docs.github.com/ja/actions/get-started/continuous-integration) | 継続的インテグレーションで実行する検査の種類を示す。 |
| 2章 | [保護されたブランチについて - GitHubドキュメント](https://docs.github.com/ja/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) | ブランチの保護に使用する、レビュー承認、ステータスチェックなどの設定を示す。 |
| 2章 | [依存関係の確認 - GitHubドキュメント](https://docs.github.com/ja/code-security/supply-chain-security/understanding-your-software-supply-chain/about-dependency-review) | 依存関係の脆弱性の検査と、検査に合格しないPRのマージの禁止を示す。 |
| 2章 | [dependency-review-action](https://github.com/actions/dependency-review-action/blob/main/README.md) | 依存関係の脆弱性の検査を失敗とする、深刻度の指定方法を示す。 |
| 2章 | [Continuous Integration - Clippy Documentation](https://doc.rust-lang.org/clippy/continuous_integration/index.html) | lintの警告によってCIを失敗させる方法を示す。 |
| 2章 | [Check Documentation - OpenSSF Scorecard](https://github.com/ossf/scorecard/blob/main/docs/checks.md) | ブランチの保護に求める要件を示す。 |
| 2章 | [GitHub フロー - GitHubドキュメント](https://docs.github.com/ja/get-started/using-github/github-flow) | ブランチの作成からPRのマージまでの開発の流れを示す。 |
| 2章 | [GitHub Flow - Scott Chacon](https://scottchacon.com/2011/08/31/github-flow/) | GitHub社の開発で使用された、GitHub フローの規則と手順を示す。 |
| 2章 | [Conventional Branch — A Git Branch Naming Convention](https://conventional-branch.github.io/) | ブランチ名の規則を定義する。 |
| 2章 | [Conventional Commits](https://www.conventionalcommits.org/ja/v1.0.0/) | コミットメッセージの形式を定義する。 |
| 2章 | [コードの変更を送信する - Android Open Source Project](https://source.android.com/docs/setup/contribute/submit-patches?hl=ja) | コミットメッセージの見出し、空白行及び本文の書き方と、レビューの指摘を受けた変更の修正方法を示す。 |
| 2章 | [rh/hooks.py - platform/tools/repohooks](https://android.googlesource.com/platform/tools/repohooks/+/refs/heads/main/rh/hooks.py) | AOSPのコミットメッセージの検査に使用するスクリプト。`Test:`タグの記載内容と例を示す。 |
| 2章 | [Git - SubmittingPatches Documentation](https://git-scm.com/docs/SubmittingPatches) | Git本体の開発で使用する、コミットメッセージの書き方を示す。 |
| 2章 | [Git - Contributing to a Project](https://git-scm.com/book/en/v2/Distributed-Git-Contributing-to-a-Project) | コミットメッセージの書き方を示す。 |
| 2章 | [Git - Undoing Things](https://git-scm.com/book/en/v2/Git-Basics-Undoing-Things) | コミットのamendの方法と用途を示す。 |
| 2章 | [Write for a global audience - Google developer documentation style guide](https://developers.google.com/style/translation) | 平易な英語の書き方を示す。 |
| 2章 | [Writing good CL descriptions - eng-practices](https://google.github.io/eng-practices/review/developer/cl-descriptions.html) | 変更の説明の書き方と、提出前の見直しを示す。 |
| 2章 | [EditorConfig Properties](https://github.com/editorconfig/editorconfig/wiki/EditorConfig-Properties) | ハードラップする文字数の設定を示す。 |
| 2章 | [options.txt - Vim](https://github.com/vim/vim/blob/master/runtime/doc/options.txt) | 1行の文字数の上限を超える行を、空白の後で改行する動作を示す。 |
| 2章 | [change.txt - Vim](https://github.com/vim/vim/blob/master/runtime/doc/change.txt) | 日本語などの、単語の間に空白を入れない文章を改行する位置を示す。 |
| 2章 | [MD013 - Line length - markdownlint](https://github.com/DavidAnson/markdownlint/blob/main/doc/md013.md) | 1行の文字数の検査で、長いURLなどの空白がない文字列を例外とすることを示す。 |
| 2章 | [scripts/checkpatch.pl - Linux](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/scripts/checkpatch.pl) | Linuxカーネルのパッチの検査に使用するスクリプト。コミットメッセージの1行の文字数と、その制限から除く行を示す。 |
| 2章 | [Rules - commitlint](https://github.com/conventional-changelog/commitlint/blob/master/docs/reference/rules.md) | Conventional Commitsに従うコミットメッセージの検査ツールの規則。本文の1行の文字数の制限から除く行を示す。 |
| 2章 | [プル要求のマージ - GitHubドキュメント](https://docs.github.com/ja/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/about-pull-request-merges) | プルリクエストのマージ方法の違いを示す。 |
| 2章 | [リポジトリについて - GitHubドキュメント](https://docs.github.com/ja/repositories/creating-and-managing-repositories/about-repositories) | 公開リポジトリを閲覧できる利用者の範囲を示す。 |
| 2章 | [Starting an Open Source Project - Open Source Guides](https://opensource.guide/starting-a-project/) | リポジトリを公開する前に確認する項目を示す。 |
| 2章 | [bug_report.md - cli/cli](https://github.com/cli/cli/blob/trunk/.github/ISSUE_TEMPLATE/bug_report.md) | GitHub CLIの不具合報告のテンプレート。記録の掲載方法を示す。 |
| 2章 | [GitLab Communication - The GitLab Handbook](https://handbook.gitlab.com/handbook/communication/) | Issueの説明及びコメントの書き方を示す。 |
| 2章 | [Issues workflow - GitLab Docs](https://docs.gitlab.com/development/contributing/issue_workflow/) | Issueに投稿したコメントの更新方法を示す。 |

<!--
根拠表

根拠IDは、本文の文末及び表の行末に記載したIDに対応する。引用が複数ある場合は“／”で区切って示す。

| 根拠ID | 資料 | 引用 |
| --- | --- | --- |
| EV-001 | [GitHub フロー - GitHubドキュメント](https://docs.github.com/ja/get-started/using-github/github-flow) はじめに、分岐を作成する、pull request をマージする | GitHub フローは、軽量のブランチ ベースのワークフローです。／リポジトリにブランチを作成します。／pull request が承認されたら、pull request をマージします。 これにより、ブランチが自動的にマージされ、変更が既定のブランチに表示されます。 |
| EV-002 | [GitHub Flow - Scott Chacon](https://scottchacon.com/2011/08/31/github-flow/) #1 - anything in the master branch is deployable | The master branch is stable and it is always, always safe to deploy from it or create new branches off of it. |
| EV-003 | [保護されたブランチについて - GitHubドキュメント](https://docs.github.com/ja/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) マージ前に pull request レビュー必須 | 必須レビューを有効にした場合、コラボレータは、書き込み権限を持つ必要な人数のレビュー担当者により承認されたプルリクエストからしか、保護されたブランチに変更をプッシュできなくなります。 |
| EV-004 | [Git - SubmittingPatches Documentation](https://git-scm.com/docs/SubmittingPatches) Choose a starting point. | the starting point for new work should be the latest HEAD commit of maint or master |
| EV-005 | [GitHub フロー - GitHubドキュメント](https://docs.github.com/ja/get-started/using-github/github-flow) 分岐を作成する | ブランチを作成することで、既定のブランチに影響を与えずに作業するスペースを作成します。 |
| EV-006 | [GitHub フロー - GitHubドキュメント](https://docs.github.com/ja/get-started/using-github/github-flow) 変更を加える | 変更をブランチにコミットしてプッシュします。 |
| EV-007 | [GitHub フロー - GitHubドキュメント](https://docs.github.com/ja/get-started/using-github/github-flow) pull request を作成する | 変更に関するフィードバックをコラボレーターに依頼する pull request を作成します。 |
| EV-008 | [GitHub フロー - GitHubドキュメント](https://docs.github.com/ja/get-started/using-github/github-flow) レビューコメントに対処する | レビューに応じて、引き続き変更をコミットしプッシュすることができます。 pull request は自動的に更新されます。 |
| EV-009 | [Conventional Branch — A Git Branch Naming Convention](https://conventional-branch.github.io/) Branch Naming Prefixes | A branch name, other than a trunk branch, MUST be structured as follows, using one of the types below:／feature/ (or feat/): For new features (e.g., feature/add-login-page, feat/add-login-page)／bugfix/ (or fix/): For bug fixes (e.g., bugfix/fix-header-bug, fix/header-bug)／chore/: For non-code tasks like dependency, docs updates (e.g., chore/update-dependencies) |
| EV-010 | [Conventional Branch — A Git Branch Naming Convention](https://conventional-branch.github.io/) Branch Naming Prefixes | AI Agent Source Prefixes — identify branches generated by AI coding agents:／claude/／codex/ |
| EV-011 | [Conventional Branch — A Git Branch Naming Convention](https://conventional-branch.github.io/) FAQ | pick the type from the work (`feature/`, `bugfix/`, `chore/`...), never your agent name. |
| EV-012 | [Conventional Commits](https://www.conventionalcommits.org/ja/v1.0.0/) 概要 | <型>[任意 スコープ]: <タイトル>／[任意 本文]／[任意 フッター] |
| EV-013 | [コードの変更を送信する - Android Open Source Project](https://source.android.com/docs/setup/contribute/submit-patches?hl=ja) コミットメッセージの3行目 | 変更によって解決する問題とその方法について説明します。本文は省略可能ですが、後で他のユーザーが変更を参照する必要がある場合に役立ちます。他のコントリビューターが同じ機能に取り組む際、重要になると思われる前提条件や背景情報について簡単なメモを必ず残してください。 |
| EV-014 | [コードの変更を送信する - Android Open Source Project](https://source.android.com/docs/setup/contribute/submit-patches?hl=ja) コミットメッセージの1行目 | 1 行目: 見出し。変更の概要を 1 行で入力します（最大 50 文字）。 |
| EV-015 | [Conventional Commits](https://www.conventionalcommits.org/ja/v1.0.0/) 仕様 | コミットは feat や fix などの型から始まり (MUST)、その後ろにはスコープ (OPTIONAL) と ! (OPTIONAL) が続き、その後ろにコロンとスペース (REQUIRED) が続く。 |
| EV-016 | [Git - SubmittingPatches Documentation](https://git-scm.com/docs/SubmittingPatches) Describe your changes well. | The first line of the commit message should be a short description (50 characters is the soft limit, see DISCUSSION in git-commit[1]), and should skip the full stop.／Describe your changes in imperative mood |
| EV-017 | [Git - Contributing to a Project](https://git-scm.com/book/en/v2/Distributed-Git-Contributing-to-a-Project) Commit Guidelines | As a general rule, your messages should start with a single line that’s no more than about 50 characters and that describes the changeset concisely, followed by a blank line, followed by a more detailed explanation. |
| EV-018 | [コードの変更を送信する - Android Open Source Project](https://source.android.com/docs/setup/contribute/submit-patches?hl=ja) コミットメッセージの2行目 | 行 2: 空白行。見出しの行の後に空白行を入れます。 |
| EV-019 | [Git - Contributing to a Project](https://git-scm.com/book/en/v2/Distributed-Git-Contributing-to-a-Project) Commit Guidelines | - Bullet points are okay, too／- Typically a hyphen or asterisk is used for the bullet |
| EV-020 | [コードの変更を送信する - Android Open Source Project](https://source.android.com/docs/setup/contribute/submit-patches?hl=ja) コミットメッセージの3行目 | 最大 72 文字でハードラップします。 |
| EV-021 | [Git - Contributing to a Project](https://git-scm.com/book/en/v2/Distributed-Git-Contributing-to-a-Project) Commit Guidelines | Wrap it to about 72 characters or so. |
| EV-022 | [EditorConfig Properties](https://github.com/editorconfig/editorconfig/wiki/EditorConfig-Properties) max_line_length | Forces hard line wrapping after the amount of characters specified. |
| EV-023 | [options.txt - Vim](https://github.com/vim/vim/blob/master/runtime/doc/options.txt) 'textwidth' | A longer line will be broken after white space to get this width. |
| EV-024 | [MD013 - Line length - markdownlint](https://github.com/DavidAnson/markdownlint/blob/main/doc/md013.md) | This rule has an exception when there is no whitespace beyond the configured line length. This allows you to include items such as long URLs without being forced to break them in the middle.／there is often no way to split such lines without breaking the URL.／This line is okay because there are-no-spaces-beyond-that-length |
| EV-025 | [change.txt - Vim](https://github.com/vim/vim/blob/master/runtime/doc/change.txt) fo-table | Also break at a multibyte character above 255. This is useful for Asian text where every character is a word on its own. |
| EV-026 | [Dist build.prop files in soong - platform/build/soong](https://android.googlesource.com/platform/build/soong/+/e24abbf548b0f3e19d9833ee4995df9b3e6b8ffd) コミットメッセージ | Equivalent to this make code:／https://cs.android.com/android/platform/superproject/main/+/main:build/make/core/main.mk;l=1605;drc=c0d44d45d83e1bcfec51f61c93ebfde8dbfc64d0 |
| EV-027 | [libprocessgroup: memcg default version 1 -> 2 - platform/system/core](https://android.googlesource.com/platform/system/core/+/5fa48a84b53aa60d76ba85dd449d470128b48742) コミットメッセージ | [1] https://source.android.com/docs/core/perf/cgroups#per-api-level-task-profiles |
| EV-028 | [scripts/checkpatch.pl - Linux](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/scripts/checkpatch.pl) COMMIT_LOG_LONG_LINE | # Check for line lengths > 75 in commit log, warn once／$line =~ /^\s*(?:Fixes:\|https?:\|$link_tags_search\|$signature_tags)/i \|\|／# A Fixes:, link or signature tag line |
| EV-029 | [Rules - commitlint](https://github.com/conventional-changelog/commitlint/blob/master/docs/reference/rules.md) body-max-line-length | `body` lines have `value` or less characters, contain a URL, or are a trailer with an email address |
| EV-030 | [Conventional Commits](https://www.conventionalcommits.org/ja/v1.0.0/) 仕様 | ひとつ以上のフッターを、本文の下の 1 行の空行に続けて書くことができる (MAY)。／それぞれのフッターは、ひとつの単語トークン、それに続く :<space> か <space># によるセパレータ、そして文字列の値から構成されなければならない (MUST) |
| EV-031 | [rh/hooks.py - platform/tools/repohooks](https://android.googlesource.com/platform/tools/repohooks/+/refs/heads/main/rh/hooks.py) TEST_MSG | The Test: stanza is free-form and should describe how you tested your change.／Test: make test-art／Test: manual - took a photo |
| EV-032 | [Delete SDM and SDC files on a successful dexopt. - platform/art](https://android.googlesource.com/platform/art/+/9126e6fb2137d43bf6363e82b38bbd3edf428f2c) コミットメッセージ | Test: atest ArtServiceTests／Test: atest art_standalone_artd_tests |
| EV-033 | [Write for a global audience - Google developer documentation style guide](https://developers.google.com/style/translation) Use simpler words and shorter sentences | Use a simple word. |
| EV-034 | [Conventional Commits](https://www.conventionalcommits.org/ja/v1.0.0/) 概要 | fix: や feat: 以外の 型 も許されています。たとえば @commitlint/config-conventional (これは Angular の規約 が基になっています) は build:, chore:, ci:,docs:, style:, refactor:, perf:, test:, などを推奨しています。 |
| EV-035 | [Git - Undoing Things](https://git-scm.com/book/en/v2/Git-Basics-Undoing-Things) | The obvious value to amending commits is to make minor improvements to your last commit, without cluttering your repository history with commit messages of the form, “Oops, forgot to add a file” or “Darn, fixing a typo in last commit”. |
| EV-036 | [Git - SubmittingPatches Documentation](https://git-scm.com/docs/SubmittingPatches) Make separate commits for logically separate changes. | Make separate commits for logically separate changes. |
| EV-037 | [コードの変更を送信する - Android Open Source Project](https://source.android.com/docs/setup/contribute/submit-patches?hl=ja) フィードバックを解決し、上書きする変更をアップロードする | 審査担当者から、アップデートの変更が求められた場合は、Git 内の commit を修正します。／git commit --amend |
| EV-038 | [コードの変更を送信する - Android Open Source Project](https://source.android.com/docs/setup/contribute/submit-patches?hl=ja) フィードバックを解決し、上書きする変更をアップロードする | 修正すると、同じ変更に関する新しいパッチセットが生成されます。 |
| EV-039 | [Writing good CL descriptions - eng-practices](https://google.github.io/eng-practices/review/developer/cl-descriptions.html) Review the description before submitting the CL | CLs can undergo significant change during review. It can be worthwhile to review a CL description before submitting the CL, to ensure that the description still reflects what the CL does. |
| EV-040 | [保護されたブランチについて - GitHubドキュメント](https://docs.github.com/ja/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) マージ前にステータスチェック必須 | 必須ステータスチェックを有効にした後、すべての必須ステータスチェックが合格しない限り、コラボレータは保護されたブランチに変更をマージできません。 |
| EV-041 | [継続的インテグレーション - GitHubドキュメント](https://docs.github.com/ja/actions/get-started/continuous-integration) | テストには、コードの文法チェッカー (スタイルフォーマットをチェックする)、セキュリティチェック、コードカバレッジ、機能テスト、その他のカスタムチェックを含めることができます。 |
| EV-042 | [依存関係の確認 - GitHubドキュメント](https://docs.github.com/ja/code-security/supply-chain-security/understanding-your-software-supply-chain/about-dependency-review) 依存関係レビュー アクション について | リポジトリの所有者が依存関係レビューのチェックに合格することを要求している場合、チェックが失敗すると pull request のマージがブロックされます。 |
| EV-043 | [Check Documentation - OpenSSF Scorecard](https://github.com/ossf/scorecard/blob/main/docs/checks.md) Branch-Protection | Require at least 1 reviewer for approval before merging |
| EV-044 | [保護されたブランチについて - GitHubドキュメント](https://docs.github.com/ja/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) 上記の設定をバイパスすることを許可しない | 既定では、ブランチ保護ルールの制限は、リポジトリの管理者アクセス許可を持つユーザーまたはリポジトリでの [ブランチ保護をバイパスする] アクセス許可を持つカスタム役割には適用されません。 |
| EV-045 | [Continuous Integration - Clippy Documentation](https://doc.rust-lang.org/clippy/continuous_integration/index.html) | It is recommended to run Clippy on CI with -Dwarnings, so that Clippy lints prevent CI from passing. |
| EV-046 | [dependency-review-action](https://github.com/actions/dependency-review-action/blob/main/README.md) fail-on-severity | The action will fail on any pull requests that introduce vulnerabilities of the specified severity level or higher.／fail-on-severity: moderate |
| EV-047 | [Common Vulnerability Scoring System v3.1: Specification Document](https://www.first.org/cvss/v3.1/specification-document) 5. Qualitative Severity Rating Scale | As an example, a CVSS Base Score of 4.0 has an associated severity rating of Medium. |
| EV-048 | [プル要求のマージ - GitHubドキュメント](https://docs.github.com/ja/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/about-pull-request-merges) | プル要求は、さまざまな方法でマージできます。 最適な戦略は、チームがリポジトリ履歴を表示する方法と、pull request ブランチから保持する詳細の量によって異なります。 |
| EV-049 | [プル要求のマージ - GitHubドキュメント](https://docs.github.com/ja/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/about-pull-request-merges) コミットをマージする | この戦略は、チームの値が完全な履歴である場合、またはプル要求内の個々のコミットが単独で意味を持つ場合に選択します。 |
| EV-050 | [プル要求のマージ - GitHubドキュメント](https://docs.github.com/ja/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/about-pull-request-merges) コミットをスカッシュしてマージする | プル要求が 1 つの論理的な変更を表す場合、特にブランチに多数の小さな修正コミットが含まれている場合は、この方法を選択します。 |
| EV-051 | [プル要求のマージ - GitHubドキュメント](https://docs.github.com/ja/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/about-pull-request-merges) コミットをリベースしてマージする | チームが線形履歴を必要とし、pull request コミットが既に明確に編成されている場合は、この戦略を選択します。 |
| EV-052 | [GitLab Communication - The GitLab Handbook](https://handbook.gitlab.com/handbook/communication/) Issues | Regularly update the issue description with the latest information and its current status, especially when important decisions were made during the discussion. The issue description should be the single source of truth. |
| EV-053 | [GitLab Communication - The GitLab Handbook](https://handbook.gitlab.com/handbook/communication/) Start with a Merge Request | If your comment or answer contains separate topics, write separate comments for each, so others can address topics independently using the Reply to comment button. |
| EV-054 | [Issues workflow - GitLab Docs](https://docs.gitlab.com/development/contributing/issue_workflow/) Regression issues | the intended workflow is to post one note with a reference to an issue describing the regression, and then to update that note with a reference to the merge request that fixes it as it becomes available. |
| EV-055 | [リポジトリについて - GitHubドキュメント](https://docs.github.com/ja/repositories/creating-and-managing-repositories/about-repositories) リポジトリの可視性について | パブリック リポジトリには、インターネット上のすべてのユーザーがアクセスできます。 |
| EV-056 | [Starting an Open Source Project - Open Source Guides](https://opensource.guide/starting-a-project/) Your pre-launch checklist | There are no sensitive materials in the revision history, issues, or pull requests (for example, passwords or other non-public information) |
| EV-057 | [GitLab Communication - The GitLab Handbook](https://handbook.gitlab.com/handbook/communication/) Issues | Write issues so that they exclude private information. |
| EV-058 | [bug_report.md - cli/cli](https://github.com/cli/cli/blob/trunk/.github/ISSUE_TEMPLATE/bug_report.md) Logs | Paste the activity from your command line. Redact if needed. |
-->
