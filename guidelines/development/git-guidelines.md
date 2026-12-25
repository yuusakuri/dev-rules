# Git規則

## 1 はじめに

### 1.1 目的

本書は、Gitを使用した開発における作業の効率化及び変更履歴の可読性の向上を目的とする。

### 1.2 範囲

本書は、Gitを使った開発フローについて規定する。

## 2 開発フロー

### 2.1 マージ前の検証

PR マージ前にフォーマットチェック、静的解析 / lint、全テスト実行、依存関係の脆弱性スキャンをすべて通過することを必須とする。lint の警告はエラー扱いにする。

依存関係の脆弱性スキャンは、検査が完了し、CVSS基本値が4.0以上（Medium以上）の脆弱性が検出されなかった場合に通過とする。<!-- EV-001 -->

### 2.2 ブランチ戦略：GitHub Flow

本プロジェクトは [GitHub フロー](https://docs.github.com/ja/get-started/using-github/github-flow) を採用する。`main` は常にデプロイ可能な状態を保つ。直接プッシュは禁止。PRは、利用者がmergeを明示的に指示していない場合、最低1名のレビュー承認を得てからmergeする。利用者が対象PRのmergeを明示的に指示した場合は、レビュー承認なしでmergeしてよい。<!-- EV-002 -->

作業ブランチは、最新の`main`から作成する。例えば、注文処理には`feature/order-placement`、不具合修正には`fix/order-validation-bug`、構成の整理には`refactor/use-case-extraction`を使用する。

### 2.3 作業の手順

1. 開発は最新の適切なベースブランチを基点とした作業ブランチで行う。<!-- EV-003 -->
2. 作業ブランチで変更をコミットする。<!-- EV-004 -->
3. 作業ブランチをリモートリポジトリへpushする。<!-- EV-004 -->
4. Pull Requestを作成する。<!-- EV-005 -->

既存のプルリクエストを修正する場合は、明確な指示がある場合を除き、新たなプルリクエストを作成してはならない。<!-- EV-006 -->

### 2.4 ブランチ名：Conventional Branch

ブランチ名は [Conventional Branch](https://conventional-branch.github.io/) に従う。ただし、AI Agent Source Prefixes は使用しない。<!-- EV-007 -->

### 2.5 コミットメッセージ：Conventional Commits

コミットメッセージは、次の形式で記載する。

```
<type>(<scope>): <summary>

<body>

Test: <how the change was tested>
```

- 1行目には、タイトルとして、変更の概要を50文字以内で記載する。[Conventional Commits](https://www.conventionalcommits.org/ja/v1.0.0/) の形式に従い、概要は命令形で記載して、末尾にピリオドを付けない。<!-- EV-008、EV-009、EV-010 -->
- 2行目は、空白行にする。<!-- EV-011 -->
- 3行目以降には、本文として、変更によって解決する問題と、その解決方法を記載する。前提条件や背景情報など、他の開発者が同じ機能に取り組む際に重要となる情報も記載する。変更点が複数ある場合は、`-`始まりの箇条書きで列挙してもよい。タイトルだけで変更の内容と理由が分かる場合は、本文を省略してもよい。<!-- EV-012 -->
- 本文は、1行を72文字以内とする。URLなどの途中で改行できないものを除いて、超える前に改行する。<!-- EV-013、EV-014、EV-015、EV-016、EV-017 -->
- 末尾には、`Test:`タグを記載することを推奨する。直前に空白行を入れ、変更をどのように検証したかを、実行したコマンド又は手動で確認した内容で記載する。検証方法が複数ある場合は、タグを複数記載する。<!-- EV-018、EV-019 -->

英語は平易な語彙で書く。

タイトルの例を次に示す。

```
feat(order): add place order use case
fix(auth): correct token expiration check
refactor(order): extract validated value types
test(order): add repository integration tests
docs(readme): update setup instructions
chore(deps): upgrade dependency version
```

本文と`Test:`タグを含むコミットメッセージの例を次に示す。

```
fix(auth): correct token expiration check

Expired tokens were accepted for up to nine hours because the check
compared local time with UTC. Compare both values in UTC.

The token issuer always sends the expiration time in UTC.

Test: pnpm test auth
Test: manual - confirmed that an expired token returns 401
```

### 2.6 PRのタイトルと説明

PRへ変更を追加したときは、タイトルと説明も変更後の内容へ書き直す。

### 2.7 コミットのamend

未マージの既存コミットのタイトルで説明できる変更は、そのコミットへamendする。関係のない変更は、新規コミットとして作成する。

### 2.8 マージ方式

マージ方式は、[表1](#table-1)による。

<a id="table-1"></a>表1−マージ方式

| マージ方式 | 用途 |
| --- | --- |
| Merge commit | 完全な履歴を残す。個々のコミットがそれ単体で意味を持つ。<!-- EV-020 --> |
| Squash and merge | PRが一つの論理的な変更を表す。細かい修正コミットが多い。<!-- EV-021 --> |
| Rebase and merge | 線形な履歴を保つ。コミットが既に整理されている。<!-- EV-022 --> |

### 2.9 公開リポジトリに記載する情報

公開リポジトリのコード、文書、コミット、Issue、PR及びコメントには、個人情報、ユーザー情報、組織の情報又は機密情報を記載しない。事例や検証結果を示す場合は、該当する情報をマスクするなどしてから記載する。

### 2.10 Issueの本文とコメント

Issueの最新の状況は、本文を直接編集して管理する。過去の経緯を整理し、本文だけで最新の状況を体系的に把握できる状態を保つ。

コメントには、経緯や検証結果を検証観点などで整理して記載する。追記や更新が必要な場合は、可能な限り同じ観点について最初に投稿したコメントを編集し、新しいコメントを増やさない。

## 参考文献

| 本書の章 | 参考文献 | 概要 |
| --- | --- | --- |
| 2章 | [Common Vulnerability Scoring System v3.1: Specification Document](https://www.first.org/cvss/v3.1/specification-document) | 脆弱性の深刻度を表すCVSS基本値の算出方法と、深刻度の区分を定義する。 |
| 2章 | [GitHub フロー - GitHubドキュメント](https://docs.github.com/ja/get-started/using-github/github-flow) | ブランチの作成からPRのマージまでの開発の流れを示す。 |
| 2章 | [Conventional Branch — A Git Branch Naming Convention](https://conventional-branch.github.io/) | ブランチ名の規則を定義する。 |
| 2章 | [Conventional Commits](https://www.conventionalcommits.org/ja/v1.0.0/) | コミットメッセージの形式を定義する。 |
| 2章 | [コードの変更を送信する - Android Open Source Project](https://source.android.com/docs/setup/contribute/submit-patches?hl=ja) | コミットメッセージの見出し、空白行及び本文の書き方を示す。 |
| 2章 | [rh/hooks.py - platform/tools/repohooks](https://android.googlesource.com/platform/tools/repohooks/+/refs/heads/main/rh/hooks.py) | AOSPのコミットメッセージの検査に使用するスクリプト。`Test:`タグの記載内容と例を示す。 |
| 2章 | [Git - SubmittingPatches Documentation](https://git-scm.com/docs/SubmittingPatches) | Git本体の開発で使用する、コミットメッセージの書き方を示す。 |
| 2章 | [scripts/checkpatch.pl - Linux](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/scripts/checkpatch.pl) | Linuxカーネルのパッチの検査に使用するスクリプト。コミットメッセージの1行の文字数と、その制限から除く行を示す。 |
| 2章 | [Rules - commitlint](https://github.com/conventional-changelog/commitlint/blob/master/docs/reference/rules.md) | Conventional Commitsに従うコミットメッセージの検査ツールの規則。本文の1行の文字数の制限から除く行を示す。 |
| 2章 | [プル要求のマージ - GitHubドキュメント](https://docs.github.com/ja/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/about-pull-request-merges) | プルリクエストのマージ方法の違いを示す。 |

<!--
根拠表

根拠IDは、本文の文末及び表の行末に記載したIDに対応する。引用が複数ある場合は“／”で区切って示す。

| 根拠ID | 資料 | 引用 |
| --- | --- | --- |
| EV-001 | [Common Vulnerability Scoring System v3.1: Specification Document](https://www.first.org/cvss/v3.1/specification-document) 5. Qualitative Severity Rating Scale | As an example, a CVSS Base Score of 4.0 has an associated severity rating of Medium. |
| EV-002 | [GitHub フロー - GitHubドキュメント](https://docs.github.com/ja/get-started/using-github/github-flow) pull request をマージする | pull request が承認されたら、pull request をマージします。 |
| EV-003 | [GitHub フロー - GitHubドキュメント](https://docs.github.com/ja/get-started/using-github/github-flow) 分岐を作成する | ブランチを作成することで、既定のブランチに影響を与えずに作業するスペースを作成します。 |
| EV-004 | [GitHub フロー - GitHubドキュメント](https://docs.github.com/ja/get-started/using-github/github-flow) 変更を加える | 変更をブランチにコミットしてプッシュします。 |
| EV-005 | [GitHub フロー - GitHubドキュメント](https://docs.github.com/ja/get-started/using-github/github-flow) pull request を作成する | 変更に関するフィードバックをコラボレーターに依頼する pull request を作成します。 |
| EV-006 | [GitHub フロー - GitHubドキュメント](https://docs.github.com/ja/get-started/using-github/github-flow) レビューコメントに対処する | レビューに応じて、引き続き変更をコミットしプッシュすることができます。 pull request は自動的に更新されます。 |
| EV-007 | [Conventional Branch — A Git Branch Naming Convention](https://conventional-branch.github.io/) Branch Naming Prefixes | A branch name, other than a trunk branch, MUST be structured as follows, using one of the types below:／AI Agent Source Prefixes — identify branches generated by AI coding agents: |
| EV-008 | [コードの変更を送信する - Android Open Source Project](https://source.android.com/docs/setup/contribute/submit-patches?hl=ja) コミットメッセージの1行目 | 1 行目: 見出し。変更の概要を 1 行で入力します（最大 50 文字）。 |
| EV-009 | [Conventional Commits](https://www.conventionalcommits.org/ja/v1.0.0/) 仕様 | コミットは feat や fix などの型から始まり (MUST)、その後ろにはスコープ (OPTIONAL) と ! (OPTIONAL) が続き、その後ろにコロンとスペース (REQUIRED) が続く。 |
| EV-010 | [Git - SubmittingPatches Documentation](https://git-scm.com/docs/SubmittingPatches) Describe your changes well. | The first line of the commit message should be a short description (50 characters is the soft limit, see DISCUSSION in git-commit[1]), and should skip the full stop.／Describe your changes in imperative mood |
| EV-011 | [コードの変更を送信する - Android Open Source Project](https://source.android.com/docs/setup/contribute/submit-patches?hl=ja) コミットメッセージの2行目 | 行 2: 空白行。見出しの行の後に空白行を入れます。 |
| EV-012 | [コードの変更を送信する - Android Open Source Project](https://source.android.com/docs/setup/contribute/submit-patches?hl=ja) コミットメッセージの3行目 | 変更によって解決する問題とその方法について説明します。本文は省略可能ですが、後で他のユーザーが変更を参照する必要がある場合に役立ちます。他のコントリビューターが同じ機能に取り組む際、重要になると思われる前提条件や背景情報について簡単なメモを必ず残してください。 |
| EV-013 | [コードの変更を送信する - Android Open Source Project](https://source.android.com/docs/setup/contribute/submit-patches?hl=ja) コミットメッセージの3行目 | 最大 72 文字でハードラップします。 |
| EV-014 | [Dist build.prop files in soong - platform/build/soong](https://android.googlesource.com/platform/build/soong/+/e24abbf548b0f3e19d9833ee4995df9b3e6b8ffd) コミットメッセージ | Equivalent to this make code:／https://cs.android.com/android/platform/superproject/main/+/main:build/make/core/main.mk;l=1605;drc=c0d44d45d83e1bcfec51f61c93ebfde8dbfc64d0 |
| EV-015 | [libprocessgroup: memcg default version 1 -> 2 - platform/system/core](https://android.googlesource.com/platform/system/core/+/5fa48a84b53aa60d76ba85dd449d470128b48742) コミットメッセージ | [1] https://source.android.com/docs/core/perf/cgroups#per-api-level-task-profiles |
| EV-016 | [scripts/checkpatch.pl - Linux](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/scripts/checkpatch.pl) COMMIT_LOG_LONG_LINE | # Check for line lengths > 75 in commit log, warn once／$line =~ /^\s*(?:Fixes:\|https?:\|$link_tags_search\|$signature_tags)/i \|\|／# A Fixes:, link or signature tag line |
| EV-017 | [Rules - commitlint](https://github.com/conventional-changelog/commitlint/blob/master/docs/reference/rules.md) body-max-line-length | `body` lines have `value` or less characters, contain a URL, or are a trailer with an email address |
| EV-018 | [rh/hooks.py - platform/tools/repohooks](https://android.googlesource.com/platform/tools/repohooks/+/refs/heads/main/rh/hooks.py) TEST_MSG | The Test: stanza is free-form and should describe how you tested your change.／Test: make test-art／Test: manual - took a photo |
| EV-019 | [Conventional Commits](https://www.conventionalcommits.org/ja/v1.0.0/) 仕様 | ひとつ以上のフッターを、本文の下の 1 行の空行に続けて書くことができる (MAY)。 |
| EV-020 | [プル要求のマージ - GitHubドキュメント](https://docs.github.com/ja/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/about-pull-request-merges) コミットをマージする | この戦略は、チームの値が完全な履歴である場合、またはプル要求内の個々のコミットが単独で意味を持つ場合に選択します。 |
| EV-021 | [プル要求のマージ - GitHubドキュメント](https://docs.github.com/ja/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/about-pull-request-merges) コミットをスカッシュしてマージする | プル要求が 1 つの論理的な変更を表す場合、特にブランチに多数の小さな修正コミットが含まれている場合は、この方法を選択します。 |
| EV-022 | [プル要求のマージ - GitHubドキュメント](https://docs.github.com/ja/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/about-pull-request-merges) コミットをリベースしてマージする | チームが線形履歴を必要とし、pull request コミットが既に明確に編成されている場合は、この戦略を選択します。 |
-->
