# Git規則

## 1 はじめに

### 1.1 目的

本書は、Gitを使用した開発における作業の効率化及び変更履歴の可読性の向上を目的とする。

### 1.2 範囲

本書は、Git及びGitHubを使った開発フローとして、ブランチ、コミット、PR（プルリクエスト）及びIssueの扱い方について規定する。

プロジェクトに固有の規則がある場合は、本書よりもその規則を優先する。

## 2 開発フロー

### 2.1 ブランチ戦略

ブランチの運用には、[GitHub フロー](https://docs.github.com/ja/get-started/using-github/github-flow) を採用する。GitHub フローは、作業ごとにブランチを作成し、PRのレビューを経て`main`へマージする開発の流れである。<!-- EV-001 -->

`main`は、次の規則に従って運用する。<!-- EV-002、EV-003 -->

- 常にデプロイ可能な状態を保つ。<!-- EV-002 -->
- 直接プッシュしてはならず、変更はPRのマージによって反映する。<!-- EV-003 -->

### 2.2 作業の手順

変更は、次の手順で`main`へ反映する。<!-- EV-001 -->

1. 最新の適切なベースブランチから、作業ブランチを作成する。ブランチの名前は、[2.3 ブランチ名](#23-ブランチ名)による。<!-- EV-004、EV-005 -->
2. 作業ブランチで変更をコミットする。メッセージの書き方は、[2.4 コミットメッセージ](#24-コミットメッセージ)、コミットの分け方は、[2.5 コミットの整理](#25-コミットの整理)による。<!-- EV-006 -->
3. 作業ブランチをリモートリポジトリへプッシュする。<!-- EV-006 -->
4. PRを作成し、レビューを依頼する。タイトルと説明の書き方は、[2.6 PRのタイトルと説明](#26-prのタイトルと説明)による。<!-- EV-007 -->
5. レビューで変更を求められた場合は、作業ブランチへ変更を追加する。追加の方法は、[2.5 コミットの整理](#25-コミットの整理)及び[2.7 PRの修正](#27-prの修正)による。<!-- EV-008 -->
6. [2.8 マージの条件](#28-マージの条件)を満たしたPRを、マージする。マージ後の片付けは、[2.10 作業の完了と片付け](#210-作業の完了と片付け)による。<!-- EV-001 -->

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
- 本文は、1行が72文字以内となるように、空白又は日本語の文字の間で改行する（ハードラップ）。長いURLのように途中に空白がない文字列は、72文字を超えても改行しない。<!-- EV-020、EV-021、EV-022、EV-023、EV-024、EV-025、EV-026、EV-027、EV-028、EV-029 -->
- 末尾には、変更に関する情報をタグとして記載してもよい。タグは、`<名前>: <値>`の形式で1行に一つずつ記載し、本文との間に空白行を入れる。<!-- EV-030 -->
- `Test:`タグは、記載することを推奨する。変更をどのように検証したかを、実行したコマンド又は手動で確認した内容で記載する。検証方法が複数ある場合は、`Test:`タグを複数記載する。<!-- EV-031、EV-032 -->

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

### 2.5 コミットの整理

作業ブランチのコミットは、PRを作成する前に、レビュー担当者と将来の開発者が変更を一つずつ理解できるように整理する。<!-- EV-035、EV-036 -->

- 一つのコミットには、一つの論理的な変更だけを含める。例えば、機能の変更、不具合修正、性能改善及びリファクタリングは、それぞれ別のコミットに分ける。<!-- EV-035、EV-037、EV-098 -->
- どのコミットの時点でも、ビルドが成功し、ソフトウェアが正しく動作するようにする。`git bisect`を使用して、不具合の原因となったコミットを探せるようにするためである。<!-- EV-038 -->
- 誤字の修正など、作業の途中で行った修正は、独立したコミットとして残さず、修正の対象となるコミットにまとめる。<!-- EV-036、EV-039 -->

PRの作成後に変更を追加する場合も、既存のコミットのタイトルで説明できる変更は、そのコミットを修正（amend）して含める。既存のコミットと関係のない変更は、新規コミットとして作成する。<!-- EV-037、EV-039、EV-040 -->

### 2.6 PRのタイトルと説明

PRのタイトルは、[2.4 コミットメッセージ](#24-コミットメッセージ)の1行目と同じ形式で記載し、他の情報を読まなくても変更の範囲が分かるようにする。PRに含まれるコミットが一つの場合は、そのコミットのタイトルを使用する。<!-- EV-041、EV-042 -->

説明には、少なくとも次の見出しを設け、それぞれの事項を記載する。<!-- EV-031、EV-043、EV-044、EV-045 -->

- “変更の概要”の見出しには、何をどのように変更したかを、技術的な内容を含めて記載する。<!-- EV-045、EV-046 -->
- “変更の理由”の見出しには、変更によって解決する問題と、その背景を記載する。<!-- EV-044、EV-046 -->
- “テスト”の見出しには、変更を確認した方法と、その結果を記載する。確認した方法は、実行したコマンド又は手動で確認した内容で示す。<!-- EV-031、EV-047、EV-048 -->

次の見出しは、該当する場合に設ける。<!-- EV-046、EV-049 -->

- “変更による影響”の見出しには、利用者又は他の開発者への影響と、移行などの必要な対応を記載する。<!-- EV-046、EV-050、EV-051、EV-052 -->
- “未解決の課題”の見出しには、残っている課題又は制約を記載する。<!-- EV-049、EV-053 -->

[表1](#table-1)の場合は、対応する事項も、関連する見出しに記載する。<!-- EV-044、EV-054 -->

<a id="table-1"></a>表1−場合ごとの記載事項

| 場合 | 記載する事項 |
| --- | --- |
| 関連するIssueがある | Issueへのリンク。マージによって完了するIssueは、`Closes #10`のように、Issueを閉じるキーワードを付ける。<!-- EV-055、EV-056 --> |
| 関連資料がある | 資料へのリンクと、その要点<!-- EV-057 --> |
| 前提となる変更又は後続の変更がある | その変更の内容又はPRへのリンク<!-- EV-058、EV-059 --> |
| 複数の方法を検討した | 採用しなかった方法と、その理由<!-- EV-060 --> |
| 画面を変更した | 変更前後の画像<!-- EV-061 --> |
| 特に確認してほしい箇所がある | 該当する箇所と、確認してほしい内容<!-- EV-054 --> |

変更の概要及び理由は、PRの説明だけでなく、各コミットのメッセージにも記載する。PRの説明は、コミットの履歴に残らないからである。<!-- EV-043 -->

### 2.7 PRの修正

レビューの指摘などに応じて既存のPRを修正する場合は、明確な指示がある場合を除き、新たなPRを作成してはならない。同じ作業ブランチへ変更を追加し、既存のPRを更新する。<!-- EV-008、EV-062 -->

プッシュ済みのコミットを修正（amend）した場合は、次のコマンドで作業ブランチへ強制プッシュする。`<branch>`は、作業ブランチの名前に置き換える。<!-- EV-089、EV-091 -->

```shell
git push --force-with-lease --force-if-includes origin <branch>
```

二つのオプションは、必ず併用する。`--force-with-lease`だけでは、`git fetch`で取得したまま取り込んでいない他の開発者のコミットを、上書きするおそれがあるためである。`--force`は、リモートのコミットを確認せずに上書きするため、使用しない。<!-- EV-090、EV-091、EV-092 -->

プッシュが拒否された場合は、リモートの作業ブランチに追加されたコミットを確認し、ローカルの作業ブランチに取り込んでから、同じコマンドを再度実行する。<!-- EV-091 -->

変更を追加したときは、PRのタイトルと説明も、変更後の内容に合わせて書き直す。<!-- EV-063 -->

レビューの指摘によって変更した内容は、レビュー担当者が確認できるように、PRのコメントに記載する。コミットメッセージには記載しない。<!-- EV-064 -->

### 2.8 マージの条件

PRは、次の条件を全て満たしてからマージする。<!-- EV-003、EV-065 -->

- フォーマットチェック及び全テストを通過している。<!-- EV-065、EV-066 -->
- 静的解析（lint）で、エラー及び警告が検出されていない。<!-- EV-066、EV-067 -->
- 依存関係の脆弱性スキャンが完了し、CVSS基本値が4.0以上（Medium以上）の脆弱性が検出されていない。<!-- EV-068、EV-069、EV-070 -->
- 最低1名のレビュー承認を得ている。ただし、利用者が対象PRのマージを明示的に指示した場合は、レビュー承認なしでマージしてよい。<!-- EV-071、EV-072 -->

### 2.9 マージ方式

PRは、含まれる変更に応じて、次のどちらかの方式でマージする。<!-- EV-073、EV-074 -->

- PR全体が一つの論理的な変更である場合は、Squash and mergeを使用する。マージコミットを作らずに、PRの変更を一つのコミットにまとめるためである。GitHubが自動で入力したコミットメッセージは、[2.4 コミットメッセージ](#24-コミットメッセージ)の形式に書き直す。<!-- EV-073、EV-075、EV-076、EV-077、EV-078 -->
- それぞれが単独で意味をもつ複数のコミットに分けた場合は、Merge commitを使用する。[2.5 コミットの整理](#25-コミットの整理)に従って整理したコミットを、そのまま`main`の履歴に残すためである。マージコミットのメッセージには、取り込む変更の概要を記載する。<!-- EV-074、EV-079、EV-080 -->

Rebase and mergeは、使用しない。コミットが作り直され、実施済みのテストの多くが無効になるおそれがあるからである。<!-- EV-081 -->

### 2.10 作業の完了と片付け

作業ブランチでの変更は、次の手順で完了する。

1. PRに含める最後のコミットで全テストを実行し、成功したことを確認する。<!-- EV-065、EV-093 -->
2. リポジトリに含める変更であれば、PRを作成する。<!-- EV-003 -->
3. PRをマージしたら、作業用に作成したworktreeと、ローカル及びリモートの作業ブランチを削除する。Squash and mergeの後に`git branch -d`が拒否された場合は、`git branch -D`で削除する。<!-- EV-094、EV-096、EV-097 -->

コミットしていないファイル又はマージしていないコミットが残っている場合は、削除する前に利用者に確認する。<!-- EV-095 -->

### 2.11 Issueの本文とコメント

Issueでは、最新の状況を本文に、経緯や検証結果をコメントに記載する。<!-- EV-082、EV-083 -->

本文は、状況が変わったときに直接編集する。過去の経緯を整理し、本文だけで最新の状況を体系的に把握できる状態を保つ。<!-- EV-082 -->

コメントは、検証観点などの話題ごとに分けて記載する。追記や更新が必要な場合は、可能な限り同じ観点について最初に投稿したコメントを編集し、新しいコメントを増やさない。<!-- EV-083、EV-084 -->

### 2.12 公開リポジトリに記載する情報

公開リポジトリの内容は、インターネット上の誰でも閲覧できる。そのため、コード、文書、コミット、Issue、PR及びコメントには、個人情報、ユーザー情報、組織の情報又は機密情報を記載しない。事例や検証結果を示す場合は、該当する情報をマスクするなどしてから記載する。<!-- EV-085、EV-086、EV-087、EV-088 -->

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
| 2章 | [Git - git-push Documentation](https://git-scm.com/docs/git-push) | 強制プッシュのオプションの動作と注意点を示す。 |
| 2章 | [Git - git-branch Documentation](https://git-scm.com/docs/git-branch) | ブランチを削除するオプションの動作を示す。 |
| 2章 | [finishing-a-development-branch - obra/superpowers](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/finishing-a-development-branch/SKILL.md) | 実装を終えた作業ブランチの確認、統合及び片付けの手順を示す。 |
| 2章 | [Small CLs - eng-practices](https://google.github.io/eng-practices/review/developer/small-cls.html) | レビューを受ける変更の分け方を示す。 |
| 2章 | [Write for a global audience - Google developer documentation style guide](https://developers.google.com/style/translation) | 平易な英語の書き方を示す。 |
| 2章 | [Writing good CL descriptions - eng-practices](https://google.github.io/eng-practices/review/developer/cl-descriptions.html) | 変更の説明の書き方と、提出前の見直しを示す。 |
| 2章 | [自分の変更を他のユーザーが確認できるようにする - GitHubドキュメント](https://docs.github.com/ja/pull-requests/collaborating-with-pull-requests/getting-started/helping-others-review-your-changes) | レビューを受けるPRの説明の書き方を示す。 |
| 2章 | [プルリクエストを課題にリンクする - GitHubドキュメント](https://docs.github.com/ja/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue) | PRとIssueを関連付けるキーワードを示す。 |
| 2章 | [Contributing To Vite - vitejs/vite](https://github.com/vitejs/vite/blob/main/CONTRIBUTING.md) | スカッシュマージの際に、コミットメッセージを規約に合わせて編集することを示す。 |
| 2章 | [Submitting patches - The Linux Kernel documentation](https://docs.kernel.org/process/submitting-patches.html) | Linuxカーネルのパッチの分け方と、説明に記載する事項を示す。 |
| 2章 | [Posting patches - The Linux Kernel documentation](https://docs.kernel.org/process/5.Posting.html) | Linuxカーネルのパッチの分け方と、説明の書き方を示す。 |
| 2章 | [Rebasing and merging - The Linux Kernel documentation](https://docs.kernel.org/maintainer/rebasing-and-merging.html) | Linuxカーネルにおけるマージの規則を示す。 |
| 2章 | [Basic Gerrit Walkthrough — For GitHub Users](https://gerrit-review.googlesource.com/Documentation/intro-gerrit-walkthrough-github.html) | AOSPがコードの審査に使用するGerritについて、GitHubとの違いを示す。 |
| 2章 | [Default.md - gitlab-org/gitlab](https://gitlab.com/gitlab-org/gitlab/-/blob/master/.gitlab/merge_request_templates/Default.md) | GitLabのマージリクエストのテンプレート。変更の内容と理由、及び画面の変更前後の画像の記載を求める。 |
| 2章 | [プロジェクトマネージャ試験（レベル4）シラバス](https://www.ipa.go.jp/shiken/syllabus/nq6ept00000014gb-att/syllabus_pm_ver7_1.pdf) | 変更要求に含める事項を示す。 |
| 2章 | [ITプロジェクトの「見える化」総集編](https://www.ipa.go.jp/files/000005136.pdf) | プロジェクトの状況を確認するシートの項目を示す。 |
| 2章 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) | テスト結果の記録と、テスト完了レポートに含める事項を示す。 |
| 2章 | [Git - pretty-formats Documentation](https://git-scm.com/docs/pretty-formats) | Gitがコミットメッセージを表示する形式と、折り返しの指定方法を示す。 |
| 2章 | [utf8.c - Git](https://github.com/git/git/blob/master/utf8.c) | Gitがコミットメッセージなどを折り返す位置を決める処理。 |
| 2章 | [UAX #14: Unicode Line Breaking Algorithm](https://www.unicode.org/reports/tr14/) | 日本語などの文字ごとに、改行できる位置を定義する。 |
| 2章 | [scripts/checkpatch.pl - Linux](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/scripts/checkpatch.pl) | Linuxカーネルのパッチの検査に使用するスクリプト。コミットメッセージの1行の文字数と、その制限から除く行を示す。 |
| 2章 | [max-line-length.ts - commitlint](https://github.com/conventional-changelog/commitlint/blob/master/%40commitlint/ensure/src/max-line-length.ts) | commitlintが、URLを含む行を1行の文字数の制限から除く処理。 |
| 2章 | [Rules - commitlint](https://github.com/conventional-changelog/commitlint/blob/master/docs/reference/rules.md) | Conventional Commitsに従うコミットメッセージの検査ツールの規則。本文の1行の文字数の制限から除く行を示す。 |
| 2章 | [プル要求のマージ - GitHubドキュメント](https://docs.github.com/ja/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/about-pull-request-merges) | プルリクエストのマージ方法の違いを示す。 |
| 2章 | [プルリクエストにコミットの圧縮を設定する - GitHubドキュメント](https://docs.github.com/ja/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/configuring-commit-squashing-for-pull-requests) | スカッシュマージのコミットメッセージに、既定で使用される内容を示す。 |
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
| EV-022 | [Git - pretty-formats Documentation](https://git-scm.com/docs/pretty-formats) %w | switch line wrapping, like the -w option of git-shortlog[1]. |
| EV-023 | [utf8.c - Git](https://github.com/git/git/blob/master/utf8.c) strbuf_add_wrapped_text | if (!c \|\| isspace(c)) {／if (w <= width \|\| !space) { |
| EV-024 | [UAX #14: Unicode Line Breaking Algorithm](https://www.unicode.org/reports/tr14/) ID: Ideographic | lines can ordinarily break before and after and between pairs of ideographic characters. |
| EV-025 | [max-line-length.ts - commitlint](https://github.com/conventional-changelog/commitlint/blob/master/%40commitlint/ensure/src/max-line-length.ts) | // Allow an exception for long lines which contain URLs／const URL_REGEX = /\bhttps?:\/\/\S+/; |
| EV-026 | [Dist build.prop files in soong - platform/build/soong](https://android.googlesource.com/platform/build/soong/+/e24abbf548b0f3e19d9833ee4995df9b3e6b8ffd) コミットメッセージ | Equivalent to this make code:／https://cs.android.com/android/platform/superproject/main/+/main:build/make/core/main.mk;l=1605;drc=c0d44d45d83e1bcfec51f61c93ebfde8dbfc64d0 |
| EV-027 | [libprocessgroup: memcg default version 1 -> 2 - platform/system/core](https://android.googlesource.com/platform/system/core/+/5fa48a84b53aa60d76ba85dd449d470128b48742) コミットメッセージ | [1] https://source.android.com/docs/core/perf/cgroups#per-api-level-task-profiles |
| EV-028 | [scripts/checkpatch.pl - Linux](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/scripts/checkpatch.pl) COMMIT_LOG_LONG_LINE | # Check for line lengths > 75 in commit log, warn once／$line =~ /^\s*(?:Fixes:\|https?:\|$link_tags_search\|$signature_tags)/i \|\|／# A Fixes:, link or signature tag line |
| EV-029 | [Rules - commitlint](https://github.com/conventional-changelog/commitlint/blob/master/docs/reference/rules.md) body-max-line-length | `body` lines have `value` or less characters, contain a URL, or are a trailer with an email address |
| EV-030 | [Conventional Commits](https://www.conventionalcommits.org/ja/v1.0.0/) 仕様 | ひとつ以上のフッターを、本文の下の 1 行の空行に続けて書くことができる (MAY)。／それぞれのフッターは、ひとつの単語トークン、それに続く :<space> か <space># によるセパレータ、そして文字列の値から構成されなければならない (MUST) |
| EV-031 | [rh/hooks.py - platform/tools/repohooks](https://android.googlesource.com/platform/tools/repohooks/+/refs/heads/main/rh/hooks.py) TEST_MSG | The Test: stanza is free-form and should describe how you tested your change.／Test: make test-art／Test: manual - took a photo |
| EV-032 | [Delete SDM and SDC files on a successful dexopt. - platform/art](https://android.googlesource.com/platform/art/+/9126e6fb2137d43bf6363e82b38bbd3edf428f2c) コミットメッセージ | Test: atest ArtServiceTests／Test: atest art_standalone_artd_tests |
| EV-033 | [Write for a global audience - Google developer documentation style guide](https://developers.google.com/style/translation) Use simpler words and shorter sentences | Use a simple word. |
| EV-034 | [Conventional Commits](https://www.conventionalcommits.org/ja/v1.0.0/) 概要 | fix: や feat: 以外の 型 も許されています。たとえば @commitlint/config-conventional (これは Angular の規約 が基になっています) は build:, chore:, ci:,docs:, style:, refactor:, perf:, test:, などを推奨しています。 |
| EV-035 | [Submitting patches - The Linux Kernel documentation](https://docs.kernel.org/process/submitting-patches.html) Separate your changes | Separate each logical change into a separate patch.／if your changes include both bug fixes and performance enhancements for a single driver, separate those changes into two or more patches. |
| EV-036 | [Posting patches - The Linux Kernel documentation](https://docs.kernel.org/process/5.Posting.html) Patch preparation | The developers are interested in discrete, self-contained changes, not the path you took to get to those changes. |
| EV-037 | [Git - SubmittingPatches Documentation](https://git-scm.com/docs/SubmittingPatches) Make separate commits for logically separate changes. | Make separate commits for logically separate changes. |
| EV-038 | [Submitting patches - The Linux Kernel documentation](https://docs.kernel.org/process/submitting-patches.html) Separate your changes | ensure that the kernel builds and runs properly after each patch in the series. Developers using git bisect to track down a problem can end up splitting your patch series at any point |
| EV-039 | [Git - Undoing Things](https://git-scm.com/book/en/v2/Git-Basics-Undoing-Things) | The obvious value to amending commits is to make minor improvements to your last commit, without cluttering your repository history with commit messages of the form, “Oops, forgot to add a file” or “Darn, fixing a typo in last commit”. |
| EV-040 | [コードの変更を送信する - Android Open Source Project](https://source.android.com/docs/setup/contribute/submit-patches?hl=ja) フィードバックを解決し、上書きする変更をアップロードする | 審査担当者から、アップデートの変更が求められた場合は、Git 内の commit を修正します。／git commit --amend |
| EV-041 | [Posting patches - The Linux Kernel documentation](https://docs.kernel.org/process/5.Posting.html) Patch formatting and changelogs | A one-line description of what the patch does. This message should be enough for a reader who sees it with no other context to figure out the scope of the patch |
| EV-042 | [Basic Gerrit Walkthrough — For GitHub Users](https://gerrit-review.googlesource.com/Documentation/intro-gerrit-walkthrough-github.html) Asking for Code Review | The description of the Gerrit code review that was just created is equal to the commit message of that one commit the change is based on. |
| EV-043 | [Posting patches - The Linux Kernel documentation](https://docs.kernel.org/process/5.Posting.html) Sending the patch | If you have a significant series of patches, it is customary to send an introductory description as part zero.／information in the introduction does not make it into the kernel changelogs. So please ensure that the patches, themselves, have complete changelog information. |
| EV-044 | [Submitting patches - The Linux Kernel documentation](https://docs.kernel.org/process/submitting-patches.html) Describe your changes | Describe your problem.／there must be an underlying problem that motivated you to do this work. |
| EV-045 | [Submitting patches - The Linux Kernel documentation](https://docs.kernel.org/process/submitting-patches.html) Describe your changes | Once the problem is established, describe what you are actually doing about it in technical detail. |
| EV-046 | [プロジェクトマネージャ試験（レベル4）シラバス](https://www.ipa.go.jp/shiken/syllabus/nq6ept00000014gb-att/syllabus_pm_ver7_1.pdf) 4-2 変更の管理 | 変更要求には，変更の概要，変更要求の理由，変更が与え得る影響や変更を実施しない場合の影響の査定などを含む。 |
| EV-047 | [ITプロジェクトの「見える化」総集編](https://www.ipa.go.jp/files/000005136.pdf) 3.2.3 | 「個別のヒアリング要領」「評価基準」「エビデンス・確認方法」 |
| EV-048 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 1.4.1 | 実際のテスト結果は、期待結果と比較する。テスト結果を記録する。 |
| EV-049 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 5.3.2 | 未解決のリスク、修正されなかった欠陥 |
| EV-050 | [Submitting patches - The Linux Kernel documentation](https://docs.kernel.org/process/submitting-patches.html) Describe your changes | Describe user-visible impact. |
| EV-051 | [rh/hooks.py - platform/tools/repohooks](https://android.googlesource.com/platform/tools/repohooks/+/refs/heads/main/rh/hooks.py) RELNOTE_MISSPELL_MSG | The Relnote: stanza is free-form and should describe what developers need to know about your change. |
| EV-052 | [Posting patches - The Linux Kernel documentation](https://docs.kernel.org/process/5.Posting.html) Patch formatting and changelogs | If internal APIs are changed, detail those changes and how other developers should respond. |
| EV-053 | [Writing good CL descriptions - eng-practices](https://google.github.io/eng-practices/review/developer/cl-descriptions.html) Body is Informative | If there are any shortcomings to the approach, they should be mentioned. |
| EV-054 | [自分の変更を他のユーザーが確認できるようにする - GitHubドキュメント](https://docs.github.com/ja/pull-requests/collaborating-with-pull-requests/getting-started/helping-others-review-your-changes) コンテキストとガイダンスを提供する | 明確なタイトルと説明は、レビュー担当者が問題、アプローチ、結果を理解するのに役立ちます。 適切なコンテキストでは、多くの場合、変更が必要な理由、変更された内容、レビュー担当者が特別な注意を払う必要がある場所が説明されます。 |
| EV-055 | [Submitting patches - The Linux Kernel documentation](https://docs.kernel.org/process/submitting-patches.html) Describe your changes | In case your patch fixes a bug, use the ‘Closes:’ tag with a URL referencing the report |
| EV-056 | [プルリクエストを課題にリンクする - GitHubドキュメント](https://docs.github.com/ja/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue) | pull request の説明またはコミットメッセージでサポートされているキーワードを使用して、pull request を issue にリンクできます。／Closes #10 |
| EV-057 | [Submitting patches - The Linux Kernel documentation](https://docs.kernel.org/process/submitting-patches.html) Describe your changes | If related discussions or any other background information behind the change can be found on the web, add ‘Link:’ tags pointing to it.／summarize the relevant points of the discussion that led to the patch as submitted. |
| EV-058 | [Submitting patches - The Linux Kernel documentation](https://docs.kernel.org/process/submitting-patches.html) Separate your changes | Simply note “this patch depends on patch X” in your patch description. |
| EV-059 | [Posting patches - The Linux Kernel documentation](https://docs.kernel.org/process/5.Posting.html) Patch formatting and changelogs | If the change is meant to support other changes coming in later patch, say so. |
| EV-060 | [Git - SubmittingPatches Documentation](https://git-scm.com/docs/SubmittingPatches) Describe your changes well. | The body should provide a meaningful commit message, which:／alternate solutions considered but discarded, if any. |
| EV-061 | [Default.md - gitlab-org/gitlab](https://gitlab.com/gitlab-org/gitlab/-/blob/master/.gitlab/merge_request_templates/Default.md) | ## What does this MR do and why?／Screenshots are required for UI changes, and strongly recommended for all other merge requests. |
| EV-062 | [コードの変更を送信する - Android Open Source Project](https://source.android.com/docs/setup/contribute/submit-patches?hl=ja) フィードバックを解決し、上書きする変更をアップロードする | 修正すると、同じ変更に関する新しいパッチセットが生成されます。 |
| EV-063 | [Writing good CL descriptions - eng-practices](https://google.github.io/eng-practices/review/developer/cl-descriptions.html) Review the description before submitting the CL | CLs can undergo significant change during review. It can be worthwhile to review a CL description before submitting the CL, to ensure that the description still reflects what the CL does. |
| EV-064 | [Submitting patches - The Linux Kernel documentation](https://docs.kernel.org/process/submitting-patches.html) Commentary | patch changelogs which describe what has changed between the v1 and v2 version of the patch.／The version information is not part of the changelog which gets committed to the git tree. It is additional information for the reviewers. |
| EV-065 | [保護されたブランチについて - GitHubドキュメント](https://docs.github.com/ja/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) マージ前にステータスチェック必須 | 必須ステータスチェックを有効にした後、すべての必須ステータスチェックが合格しない限り、コラボレータは保護されたブランチに変更をマージできません。 |
| EV-066 | [継続的インテグレーション - GitHubドキュメント](https://docs.github.com/ja/actions/get-started/continuous-integration) | テストには、コードの文法チェッカー (スタイルフォーマットをチェックする)、セキュリティチェック、コードカバレッジ、機能テスト、その他のカスタムチェックを含めることができます。 |
| EV-067 | [Continuous Integration - Clippy Documentation](https://doc.rust-lang.org/clippy/continuous_integration/index.html) | It is recommended to run Clippy on CI with -Dwarnings, so that Clippy lints prevent CI from passing. |
| EV-068 | [依存関係の確認 - GitHubドキュメント](https://docs.github.com/ja/code-security/supply-chain-security/understanding-your-software-supply-chain/about-dependency-review) 依存関係レビュー アクション について | リポジトリの所有者が依存関係レビューのチェックに合格することを要求している場合、チェックが失敗すると pull request のマージがブロックされます。 |
| EV-069 | [dependency-review-action](https://github.com/actions/dependency-review-action/blob/main/README.md) fail-on-severity | The action will fail on any pull requests that introduce vulnerabilities of the specified severity level or higher.／fail-on-severity: moderate |
| EV-070 | [Common Vulnerability Scoring System v3.1: Specification Document](https://www.first.org/cvss/v3.1/specification-document) 5. Qualitative Severity Rating Scale | As an example, a CVSS Base Score of 4.0 has an associated severity rating of Medium. |
| EV-071 | [Check Documentation - OpenSSF Scorecard](https://github.com/ossf/scorecard/blob/main/docs/checks.md) Branch-Protection | Require at least 1 reviewer for approval before merging |
| EV-072 | [保護されたブランチについて - GitHubドキュメント](https://docs.github.com/ja/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) 上記の設定をバイパスすることを許可しない | 既定では、ブランチ保護ルールの制限は、リポジトリの管理者アクセス許可を持つユーザーまたはリポジトリでの [ブランチ保護をバイパスする] アクセス許可を持つカスタム役割には適用されません。 |
| EV-073 | [プル要求のマージ - GitHubドキュメント](https://docs.github.com/ja/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/about-pull-request-merges) コミットをスカッシュしてマージする | プル要求が 1 つの論理的な変更を表す場合、特にブランチに多数の小さな修正コミットが含まれている場合は、この方法を選択します。／スカッシュされたコミットを含む pull request は、早送りオプションを使用してマージされます。 |
| EV-074 | [プル要求のマージ - GitHubドキュメント](https://docs.github.com/ja/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/about-pull-request-merges) コミットをマージする | この戦略は、チームの値が完全な履歴である場合、またはプル要求内の個々のコミットが単独で意味を持つ場合に選択します。 |
| EV-075 | [プルリクエストにコミットの圧縮を設定する - GitHubドキュメント](https://docs.github.com/ja/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/configuring-commit-squashing-for-pull-requests) | 既定のメッセージには、pull request に含まれるコミットが 1 つのみの場合はコミットのタイトルとメッセージ、pull request に含まれるコミットが 2 つ以上の場合は pull request のタイトルとコミットの一覧が使われます。 |
| EV-076 | [プル要求のマージ - GitHubドキュメント](https://docs.github.com/ja/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/about-pull-request-merges) squash マージのマージメッセージ | スカッシュしてマージすると、 GitHub は編集できる既定のコミット メッセージを生成します。 |
| EV-077 | [Conventional Commits](https://www.conventionalcommits.org/ja/v1.0.0/) FAQ | Git で squash ベースのワークフローを使用する場合は、主要メンテナがマージ時にコミットメッセージをクリーンアップすることができる |
| EV-078 | [Contributing To Vite - vitejs/vite](https://github.com/vitejs/vite/blob/main/CONTRIBUTING.md) Pull Request Review Workflow | Use 'Squash and Merge'／Edit commit message to follow convention |
| EV-079 | [Rebasing and merging - The Linux Kernel documentation](https://docs.kernel.org/maintainer/rebasing-and-merging.html) Merging from lower-level trees | Acting on such a pull request will almost certainly generate a merge commit; that is as it should be. |
| EV-080 | [Rebasing and merging - The Linux Kernel documentation](https://docs.kernel.org/maintainer/rebasing-and-merging.html) Merging from lower-level trees | The changelog for the merge should, for any kind of merge, say why the merge is being done. For a lower-level tree, “why” is usually a summary of the changes that will come with that pull. |
| EV-081 | [Rebasing and merging - The Linux Kernel documentation](https://docs.kernel.org/maintainer/rebasing-and-merging.html) Rebasing、Merging | reparenting a patch series (or making significant history modifications) changes the environment in which it was developed and, likely, invalidates much of the testing that was done.／any rebasing of branches to avoid merges will, most likely, lead to trouble. |
| EV-082 | [GitLab Communication - The GitLab Handbook](https://handbook.gitlab.com/handbook/communication/) Issues | Regularly update the issue description with the latest information and its current status, especially when important decisions were made during the discussion. The issue description should be the single source of truth. |
| EV-083 | [GitLab Communication - The GitLab Handbook](https://handbook.gitlab.com/handbook/communication/) Start with a Merge Request | If your comment or answer contains separate topics, write separate comments for each, so others can address topics independently using the Reply to comment button. |
| EV-084 | [Issues workflow - GitLab Docs](https://docs.gitlab.com/development/contributing/issue_workflow/) Regression issues | the intended workflow is to post one note with a reference to an issue describing the regression, and then to update that note with a reference to the merge request that fixes it as it becomes available. |
| EV-085 | [リポジトリについて - GitHubドキュメント](https://docs.github.com/ja/repositories/creating-and-managing-repositories/about-repositories) リポジトリの可視性について | パブリック リポジトリには、インターネット上のすべてのユーザーがアクセスできます。 |
| EV-086 | [Starting an Open Source Project - Open Source Guides](https://opensource.guide/starting-a-project/) Your pre-launch checklist | There are no sensitive materials in the revision history, issues, or pull requests (for example, passwords or other non-public information) |
| EV-087 | [GitLab Communication - The GitLab Handbook](https://handbook.gitlab.com/handbook/communication/) Issues | Write issues so that they exclude private information. |
| EV-088 | [bug_report.md - cli/cli](https://github.com/cli/cli/blob/trunk/.github/ISSUE_TEMPLATE/bug_report.md) Logs | Paste the activity from your command line. Redact if needed. |
| EV-089 | [Git - git-push Documentation](https://git-scm.com/docs/git-push) --force-with-lease | You will have to bypass the "must fast-forward" rule in order to replace the history you originally published with the rebased history. |
| EV-090 | [Git - git-push Documentation](https://git-scm.com/docs/git-push) --force-with-lease | supplying this option without an expected value, i.e. as --force-with-lease or --force-with-lease=<refname> interacts very badly with anything that implicitly runs git fetch on the remote to be pushed to in the background |
| EV-091 | [Git - git-push Documentation](https://git-scm.com/docs/git-push) --force-if-includes | The check ensures that any updates from the remote have been incorporated locally by rejecting the forced update if that is not the case. |
| EV-092 | [Git - git-push Documentation](https://git-scm.com/docs/git-push) --force | This flag disables that check, the other safety checks in PUSH RULES below, and the checks in --force-with-lease. It can cause the remote repository to lose commits; use it with care. |
| EV-093 | [finishing-a-development-branch - obra/superpowers](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/finishing-a-development-branch/SKILL.md) Common Rationalizations | Run the suite on the tree you are about to integrate. A green run only proves the tree it ran on. |
| EV-094 | [GitHub フロー - GitHubドキュメント](https://docs.github.com/ja/get-started/using-github/github-flow) ブランチを削除する | pull request をマージした後、ブランチを削除します。 これは、ブランチでの作業が完了したことを示し、ユーザーや他のユーザーが誤って古いブランチを使用するのを防ぎます。 |
| EV-095 | [finishing-a-development-branch - obra/superpowers](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/finishing-a-development-branch/SKILL.md) Never-committed files are not yours to delete | A file in a worktree that was never committed (anything `git status --porcelain` lists) exists nowhere else: not on any branch, not in git history, not recoverable. |
| EV-096 | [Git - git-branch Documentation](https://git-scm.com/docs/git-branch) --delete | The branch must be fully merged in its upstream branch, or in HEAD if no upstream was set with --track or --set-upstream-to. |
| EV-097 | [Git - git-branch Documentation](https://git-scm.com/docs/git-branch) --force | In combination with -d (or --delete), allow deleting the branch irrespective of its merged status, or whether it even points to a valid commit. |
| EV-098 | [Small CLs - eng-practices](https://google.github.io/eng-practices/review/developer/small-cls.html) Separate Out Refactorings | It’s usually best to do refactorings in a separate CL from feature changes or bug fixes.／Small cleanups such as fixing a local variable name can be included inside of a feature change or bug fix CL, though. |
-->
