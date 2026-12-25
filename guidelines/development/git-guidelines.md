# Git規則

## 1 はじめに

### 1.1 目的

本書は、Gitを使用した開発における作業の効率化及び変更履歴の可読性の向上を目的とする。

### 1.2 範囲

本書は、Gitを使った開発フローについて規定する。

## 2 開発フロー

### 2.1 マージ前の検証

PR マージ前にフォーマットチェック、静的解析 / lint、全テスト実行、依存関係の脆弱性スキャンをすべて通過することを必須とする。lint の警告はエラー扱いにする。<!-- EV-001、EV-002、EV-003、EV-004 -->

依存関係の脆弱性スキャンは、検査が完了し、CVSS基本値が4.0以上（Medium以上）の脆弱性が検出されなかった場合に通過とする。<!-- EV-005、EV-006 -->

### 2.2 ブランチ戦略

ブランチの運用には、[GitHub フロー](https://docs.github.com/ja/get-started/using-github/github-flow) を採用する。GitHub フローは、作業ごとにブランチを作成し、PRのレビューを経て`main`へmergeする開発の流れである。<!-- EV-007 -->

ブランチは、次の規則に従って運用する。<!-- EV-007 -->

- `main`は、常にデプロイ可能な状態を保つ。<!-- EV-008 -->
- `main`へ直接pushしてはならず、変更はPRのmergeによって反映する。<!-- EV-009 -->
- PRは、最低1名のレビュー承認を得てからmergeする。ただし、利用者が対象PRのmergeを明示的に指示した場合は、レビュー承認なしでmergeしてよい。<!-- EV-010、EV-011 -->
- 作業ブランチは、最新の`main`から作成する。<!-- EV-012 -->

### 2.3 作業の手順

1. 開発は最新の適切なベースブランチを基点とした作業ブランチで行う。<!-- EV-013 -->
2. 作業ブランチで変更をコミットする。<!-- EV-014 -->
3. 作業ブランチをリモートリポジトリへpushする。<!-- EV-014 -->
4. Pull Requestを作成する。<!-- EV-015 -->

既存のプルリクエストを修正する場合は、明確な指示がある場合を除き、新たなプルリクエストを作成してはならない。<!-- EV-016、EV-017 -->

### 2.4 ブランチ名：Conventional Branch

ブランチ名は [Conventional Branch](https://conventional-branch.github.io/) に従う。例えば、機能の追加には`feature/add-login-page`、不具合修正には`fix/header-bug`、依存関係の更新や文書の変更などのコード以外の作業には`chore/update-dependencies`を使用する。ただし、AI Agent Source Prefixes は使用しない。<!-- EV-018、EV-019 -->

### 2.5 コミットメッセージ：Conventional Commits

コミットメッセージは、次の形式で記載する。<!-- EV-020 -->

```
<type>(<scope>): <summary>

<body>

Test: <how the change was tested>
```

- 1行目には、タイトルとして、変更の概要を50文字以内で記載する。[Conventional Commits](https://www.conventionalcommits.org/ja/v1.0.0/) の形式に従い、概要は命令形で記載して、末尾にピリオドを付けない。<!-- EV-021、EV-022、EV-023、EV-024 -->
- 2行目は、空白行にする。<!-- EV-025 -->
- 3行目以降には、本文として、変更によって解決する問題と、その解決方法を記載する。前提条件や背景情報など、他の開発者が同じ機能に取り組む際に重要となる情報も記載する。変更点が複数ある場合は、`-`始まりの箇条書きで列挙してもよい。タイトルだけで変更の内容と理由が分かる場合は、本文を省略してもよい。<!-- EV-026、EV-027 -->
- 本文は、1行を72文字以内とする。URLなどの途中で改行できないものを除いて、超える前に改行する。<!-- EV-028、EV-029、EV-030、EV-031、EV-032、EV-033 -->
- 末尾には、`Test:`タグを記載することを推奨する。直前に空白行を入れ、変更をどのように検証したかを、実行したコマンド又は手動で確認した内容で記載する。検証方法が複数ある場合は、タグを複数記載する。<!-- EV-034、EV-035、EV-036 -->

英語は平易な語彙で書く。<!-- EV-037 -->

タイトルの例を次に示す。<!-- EV-038 -->

```
feat(order): add place order use case
fix(auth): correct token expiration check
refactor(order): extract validated value types
test(order): add repository integration tests
docs(readme): update setup instructions
chore(deps): upgrade dependency version
```

本文と`Test:`タグを含むコミットメッセージの例を次に示す。<!-- EV-026、EV-034 -->

```
fix(auth): correct token expiration check

Expired tokens were accepted for up to nine hours because the check
compared local time with UTC. Compare both values in UTC.

The token issuer always sends the expiration time in UTC.

Test: pnpm test auth
Test: manual - confirmed that an expired token returns 401
```

### 2.6 PRのタイトルと説明

PRへ変更を追加したときは、タイトルと説明も変更後の内容へ書き直す。<!-- EV-039 -->

### 2.7 コミットのamend

未マージの既存コミットのタイトルで説明できる変更は、そのコミットへamendする。関係のない変更は、新規コミットとして作成する。<!-- EV-040、EV-041、EV-042 -->

### 2.8 マージ方式

マージ方式は、[表1](#table-1)による。<!-- EV-043 -->

<a id="table-1"></a>表1−マージ方式

| マージ方式 | 用途 |
| --- | --- |
| Merge commit | 完全な履歴を残す。個々のコミットがそれ単体で意味を持つ。<!-- EV-044 --> |
| Squash and merge | PRが一つの論理的な変更を表す。細かい修正コミットが多い。<!-- EV-045 --> |
| Rebase and merge | 線形な履歴を保つ。コミットが既に整理されている。<!-- EV-046 --> |

### 2.9 公開リポジトリに記載する情報

公開リポジトリのコード、文書、コミット、Issue、PR及びコメントには、個人情報、ユーザー情報、組織の情報又は機密情報を記載しない。事例や検証結果を示す場合は、該当する情報をマスクするなどしてから記載する。<!-- EV-047、EV-048、EV-049 -->

### 2.10 Issueの本文とコメント

Issueの最新の状況は、本文を直接編集して管理する。過去の経緯を整理し、本文だけで最新の状況を体系的に把握できる状態を保つ。<!-- EV-050 -->

コメントには、経緯や検証結果を検証観点などで整理して記載する。追記や更新が必要な場合は、可能な限り同じ観点について最初に投稿したコメントを編集し、新しいコメントを増やさない。<!-- EV-051、EV-052 -->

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
| 2章 | [scripts/checkpatch.pl - Linux](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/scripts/checkpatch.pl) | Linuxカーネルのパッチの検査に使用するスクリプト。コミットメッセージの1行の文字数と、その制限から除く行を示す。 |
| 2章 | [Rules - commitlint](https://github.com/conventional-changelog/commitlint/blob/master/docs/reference/rules.md) | Conventional Commitsに従うコミットメッセージの検査ツールの規則。本文の1行の文字数の制限から除く行を示す。 |
| 2章 | [プル要求のマージ - GitHubドキュメント](https://docs.github.com/ja/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/about-pull-request-merges) | プルリクエストのマージ方法の違いを示す。 |
| 2章 | [Starting an Open Source Project - Open Source Guides](https://opensource.guide/starting-a-project/) | リポジトリを公開する前に確認する項目を示す。 |
| 2章 | [bug_report.md - cli/cli](https://github.com/cli/cli/blob/trunk/.github/ISSUE_TEMPLATE/bug_report.md) | GitHub CLIの不具合報告のテンプレート。記録の掲載方法を示す。 |
| 2章 | [GitLab Communication - The GitLab Handbook](https://handbook.gitlab.com/handbook/communication/) | Issueの説明及びコメントの書き方を示す。 |
| 2章 | [Issues workflow - GitLab Docs](https://docs.gitlab.com/development/contributing/issue_workflow/) | Issueに投稿したコメントの更新方法を示す。 |

<!--
根拠表

根拠IDは、本文の文末及び表の行末に記載したIDに対応する。引用が複数ある場合は“／”で区切って示す。

| 根拠ID | 資料 | 引用 |
| --- | --- | --- |
| EV-001 | [継続的インテグレーション - GitHubドキュメント](https://docs.github.com/ja/actions/get-started/continuous-integration) | テストには、コードの文法チェッカー (スタイルフォーマットをチェックする)、セキュリティチェック、コードカバレッジ、機能テスト、その他のカスタムチェックを含めることができます。 |
| EV-002 | [保護されたブランチについて - GitHubドキュメント](https://docs.github.com/ja/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) マージ前にステータスチェック必須 | 必須ステータスチェックを有効にした後、すべての必須ステータスチェックが合格しない限り、コラボレータは保護されたブランチに変更をマージできません。 |
| EV-003 | [依存関係の確認 - GitHubドキュメント](https://docs.github.com/ja/code-security/supply-chain-security/understanding-your-software-supply-chain/about-dependency-review) 依存関係レビュー アクション について | リポジトリの所有者が依存関係レビューのチェックに合格することを要求している場合、チェックが失敗すると pull request のマージがブロックされます。 |
| EV-004 | [Continuous Integration - Clippy Documentation](https://doc.rust-lang.org/clippy/continuous_integration/index.html) | It is recommended to run Clippy on CI with -Dwarnings, so that Clippy lints prevent CI from passing. |
| EV-005 | [dependency-review-action](https://github.com/actions/dependency-review-action/blob/main/README.md) fail-on-severity | The action will fail on any pull requests that introduce vulnerabilities of the specified severity level or higher.／fail-on-severity: moderate |
| EV-006 | [Common Vulnerability Scoring System v3.1: Specification Document](https://www.first.org/cvss/v3.1/specification-document) 5. Qualitative Severity Rating Scale | As an example, a CVSS Base Score of 4.0 has an associated severity rating of Medium. |
| EV-007 | [GitHub フロー - GitHubドキュメント](https://docs.github.com/ja/get-started/using-github/github-flow) はじめに、分岐を作成する、pull request をマージする | GitHub フローは、軽量のブランチ ベースのワークフローです。／リポジトリにブランチを作成します。／pull request が承認されたら、pull request をマージします。 これにより、ブランチが自動的にマージされ、変更が既定のブランチに表示されます。 |
| EV-008 | [GitHub Flow - Scott Chacon](https://scottchacon.com/2011/08/31/github-flow/) #1 - anything in the master branch is deployable | The master branch is stable and it is always, always safe to deploy from it or create new branches off of it. |
| EV-009 | [保護されたブランチについて - GitHubドキュメント](https://docs.github.com/ja/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) マージ前に pull request レビュー必須 | 必須レビューを有効にした場合、コラボレータは、書き込み権限を持つ必要な人数のレビュー担当者により承認されたプルリクエストからしか、保護されたブランチに変更をプッシュできなくなります。 |
| EV-010 | [Check Documentation - OpenSSF Scorecard](https://github.com/ossf/scorecard/blob/main/docs/checks.md) Branch-Protection | Require at least 1 reviewer for approval before merging |
| EV-011 | [保護されたブランチについて - GitHubドキュメント](https://docs.github.com/ja/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) 上記の設定をバイパスすることを許可しない | 既定では、ブランチ保護ルールの制限は、リポジトリの管理者アクセス許可を持つユーザーまたはリポジトリでの [ブランチ保護をバイパスする] アクセス許可を持つカスタム役割には適用されません。 |
| EV-012 | [Git - SubmittingPatches Documentation](https://git-scm.com/docs/SubmittingPatches) Choose a starting point. | the starting point for new work should be the latest HEAD commit of maint or master |
| EV-013 | [GitHub フロー - GitHubドキュメント](https://docs.github.com/ja/get-started/using-github/github-flow) 分岐を作成する | ブランチを作成することで、既定のブランチに影響を与えずに作業するスペースを作成します。 |
| EV-014 | [GitHub フロー - GitHubドキュメント](https://docs.github.com/ja/get-started/using-github/github-flow) 変更を加える | 変更をブランチにコミットしてプッシュします。 |
| EV-015 | [GitHub フロー - GitHubドキュメント](https://docs.github.com/ja/get-started/using-github/github-flow) pull request を作成する | 変更に関するフィードバックをコラボレーターに依頼する pull request を作成します。 |
| EV-016 | [GitHub フロー - GitHubドキュメント](https://docs.github.com/ja/get-started/using-github/github-flow) レビューコメントに対処する | レビューに応じて、引き続き変更をコミットしプッシュすることができます。 pull request は自動的に更新されます。 |
| EV-017 | [コードの変更を送信する - Android Open Source Project](https://source.android.com/docs/setup/contribute/submit-patches?hl=ja) フィードバックを解決し、上書きする変更をアップロードする | 修正すると、同じ変更に関する新しいパッチセットが生成されます。 |
| EV-018 | [Conventional Branch — A Git Branch Naming Convention](https://conventional-branch.github.io/) Branch Naming Prefixes | A branch name, other than a trunk branch, MUST be structured as follows, using one of the types below:／feature/ (or feat/): For new features (e.g., feature/add-login-page, feat/add-login-page)／bugfix/ (or fix/): For bug fixes (e.g., bugfix/fix-header-bug, fix/header-bug)／chore/: For non-code tasks like dependency, docs updates (e.g., chore/update-dependencies) |
| EV-019 | [Conventional Branch — A Git Branch Naming Convention](https://conventional-branch.github.io/) FAQ | pick the type from the work (`feature/`, `bugfix/`, `chore/`...), never your agent name. |
| EV-020 | [Conventional Commits](https://www.conventionalcommits.org/ja/v1.0.0/) 概要 | <型>[任意 スコープ]: <タイトル>／[任意 本文]／[任意 フッター] |
| EV-021 | [コードの変更を送信する - Android Open Source Project](https://source.android.com/docs/setup/contribute/submit-patches?hl=ja) コミットメッセージの1行目 | 1 行目: 見出し。変更の概要を 1 行で入力します（最大 50 文字）。 |
| EV-022 | [Conventional Commits](https://www.conventionalcommits.org/ja/v1.0.0/) 仕様 | コミットは feat や fix などの型から始まり (MUST)、その後ろにはスコープ (OPTIONAL) と ! (OPTIONAL) が続き、その後ろにコロンとスペース (REQUIRED) が続く。 |
| EV-023 | [Git - SubmittingPatches Documentation](https://git-scm.com/docs/SubmittingPatches) Describe your changes well. | The first line of the commit message should be a short description (50 characters is the soft limit, see DISCUSSION in git-commit[1]), and should skip the full stop.／Describe your changes in imperative mood |
| EV-024 | [Git - Contributing to a Project](https://git-scm.com/book/en/v2/Distributed-Git-Contributing-to-a-Project) Commit Guidelines | As a general rule, your messages should start with a single line that’s no more than about 50 characters and that describes the changeset concisely, followed by a blank line, followed by a more detailed explanation. |
| EV-025 | [コードの変更を送信する - Android Open Source Project](https://source.android.com/docs/setup/contribute/submit-patches?hl=ja) コミットメッセージの2行目 | 行 2: 空白行。見出しの行の後に空白行を入れます。 |
| EV-026 | [コードの変更を送信する - Android Open Source Project](https://source.android.com/docs/setup/contribute/submit-patches?hl=ja) コミットメッセージの3行目 | 変更によって解決する問題とその方法について説明します。本文は省略可能ですが、後で他のユーザーが変更を参照する必要がある場合に役立ちます。他のコントリビューターが同じ機能に取り組む際、重要になると思われる前提条件や背景情報について簡単なメモを必ず残してください。 |
| EV-027 | [Git - Contributing to a Project](https://git-scm.com/book/en/v2/Distributed-Git-Contributing-to-a-Project) Commit Guidelines | - Bullet points are okay, too／- Typically a hyphen or asterisk is used for the bullet |
| EV-028 | [コードの変更を送信する - Android Open Source Project](https://source.android.com/docs/setup/contribute/submit-patches?hl=ja) コミットメッセージの3行目 | 最大 72 文字でハードラップします。 |
| EV-029 | [Dist build.prop files in soong - platform/build/soong](https://android.googlesource.com/platform/build/soong/+/e24abbf548b0f3e19d9833ee4995df9b3e6b8ffd) コミットメッセージ | Equivalent to this make code:／https://cs.android.com/android/platform/superproject/main/+/main:build/make/core/main.mk;l=1605;drc=c0d44d45d83e1bcfec51f61c93ebfde8dbfc64d0 |
| EV-030 | [libprocessgroup: memcg default version 1 -> 2 - platform/system/core](https://android.googlesource.com/platform/system/core/+/5fa48a84b53aa60d76ba85dd449d470128b48742) コミットメッセージ | [1] https://source.android.com/docs/core/perf/cgroups#per-api-level-task-profiles |
| EV-031 | [scripts/checkpatch.pl - Linux](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/scripts/checkpatch.pl) COMMIT_LOG_LONG_LINE | # Check for line lengths > 75 in commit log, warn once／$line =~ /^\s*(?:Fixes:\|https?:\|$link_tags_search\|$signature_tags)/i \|\|／# A Fixes:, link or signature tag line |
| EV-032 | [Rules - commitlint](https://github.com/conventional-changelog/commitlint/blob/master/docs/reference/rules.md) body-max-line-length | `body` lines have `value` or less characters, contain a URL, or are a trailer with an email address |
| EV-033 | [Git - Contributing to a Project](https://git-scm.com/book/en/v2/Distributed-Git-Contributing-to-a-Project) Commit Guidelines | Wrap it to about 72 characters or so. |
| EV-034 | [rh/hooks.py - platform/tools/repohooks](https://android.googlesource.com/platform/tools/repohooks/+/refs/heads/main/rh/hooks.py) TEST_MSG | The Test: stanza is free-form and should describe how you tested your change.／Test: make test-art／Test: manual - took a photo |
| EV-035 | [Conventional Commits](https://www.conventionalcommits.org/ja/v1.0.0/) 仕様 | ひとつ以上のフッターを、本文の下の 1 行の空行に続けて書くことができる (MAY)。 |
| EV-036 | [Delete SDM and SDC files on a successful dexopt. - platform/art](https://android.googlesource.com/platform/art/+/9126e6fb2137d43bf6363e82b38bbd3edf428f2c) コミットメッセージ | Test: atest ArtServiceTests／Test: atest art_standalone_artd_tests |
| EV-037 | [Write for a global audience - Google developer documentation style guide](https://developers.google.com/style/translation) Use simpler words and shorter sentences | Use a simple word. |
| EV-038 | [Conventional Commits](https://www.conventionalcommits.org/ja/v1.0.0/) 概要 | fix: や feat: 以外の 型 も許されています。たとえば @commitlint/config-conventional (これは Angular の規約 が基になっています) は build:, chore:, ci:,docs:, style:, refactor:, perf:, test:, などを推奨しています。 |
| EV-039 | [Writing good CL descriptions - eng-practices](https://google.github.io/eng-practices/review/developer/cl-descriptions.html) Review the description before submitting the CL | CLs can undergo significant change during review. It can be worthwhile to review a CL description before submitting the CL, to ensure that the description still reflects what the CL does. |
| EV-040 | [Git - Undoing Things](https://git-scm.com/book/en/v2/Git-Basics-Undoing-Things) | The obvious value to amending commits is to make minor improvements to your last commit, without cluttering your repository history with commit messages of the form, “Oops, forgot to add a file” or “Darn, fixing a typo in last commit”. |
| EV-041 | [コードの変更を送信する - Android Open Source Project](https://source.android.com/docs/setup/contribute/submit-patches?hl=ja) フィードバックを解決し、上書きする変更をアップロードする | 審査担当者から、アップデートの変更が求められた場合は、Git 内の commit を修正します。／git commit --amend |
| EV-042 | [Git - SubmittingPatches Documentation](https://git-scm.com/docs/SubmittingPatches) Make separate commits for logically separate changes. | Make separate commits for logically separate changes. |
| EV-043 | [プル要求のマージ - GitHubドキュメント](https://docs.github.com/ja/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/about-pull-request-merges) | プル要求は、さまざまな方法でマージできます。 最適な戦略は、チームがリポジトリ履歴を表示する方法と、pull request ブランチから保持する詳細の量によって異なります。 |
| EV-044 | [プル要求のマージ - GitHubドキュメント](https://docs.github.com/ja/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/about-pull-request-merges) コミットをマージする | この戦略は、チームの値が完全な履歴である場合、またはプル要求内の個々のコミットが単独で意味を持つ場合に選択します。 |
| EV-045 | [プル要求のマージ - GitHubドキュメント](https://docs.github.com/ja/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/about-pull-request-merges) コミットをスカッシュしてマージする | プル要求が 1 つの論理的な変更を表す場合、特にブランチに多数の小さな修正コミットが含まれている場合は、この方法を選択します。 |
| EV-046 | [プル要求のマージ - GitHubドキュメント](https://docs.github.com/ja/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/about-pull-request-merges) コミットをリベースしてマージする | チームが線形履歴を必要とし、pull request コミットが既に明確に編成されている場合は、この戦略を選択します。 |
| EV-047 | [Starting an Open Source Project - Open Source Guides](https://opensource.guide/starting-a-project/) Your pre-launch checklist | There are no sensitive materials in the revision history, issues, or pull requests (for example, passwords or other non-public information) |
| EV-048 | [GitLab Communication - The GitLab Handbook](https://handbook.gitlab.com/handbook/communication/) Issues | Write issues so that they exclude private information. |
| EV-049 | [bug_report.md - cli/cli](https://github.com/cli/cli/blob/trunk/.github/ISSUE_TEMPLATE/bug_report.md) Logs | Paste the activity from your command line. Redact if needed. |
| EV-050 | [GitLab Communication - The GitLab Handbook](https://handbook.gitlab.com/handbook/communication/) Issues | Regularly update the issue description with the latest information and its current status, especially when important decisions were made during the discussion. The issue description should be the single source of truth. |
| EV-051 | [GitLab Communication - The GitLab Handbook](https://handbook.gitlab.com/handbook/communication/) Start with a Merge Request | If your comment or answer contains separate topics, write separate comments for each, so others can address topics independently using the Reply to comment button. |
| EV-052 | [Issues workflow - GitLab Docs](https://docs.gitlab.com/development/contributing/issue_workflow/) Regression issues | the intended workflow is to post one note with a reference to an issue describing the regression, and then to update that note with a reference to the merge request that fixes it as it becomes available. |
-->
