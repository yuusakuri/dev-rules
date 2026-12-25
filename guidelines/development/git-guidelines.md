# Git規則

## 1 はじめに

### 1.1 目的

本書は、Gitを使用した開発における作業の効率化及び変更履歴の可読性の向上を目的とする。

### 1.2 範囲

本書は、Gitを使った開発フローについて規定する。

## 2 開発フロー

### 2.1 マージ前の検証

PR マージ前にフォーマットチェック、静的解析 / lint、全テスト実行、依存関係の脆弱性スキャンをすべて通過することを必須とする。lint の警告はエラー扱いにする。

依存関係の脆弱性スキャンは、検査が完了し、CVSS基本値が4.0以上（Medium以上）の脆弱性が検出されなかった場合に通過とする。

### 2.2 ブランチ戦略：GitHub Flow

本プロジェクトは [GitHub フロー](https://docs.github.com/ja/get-started/using-github/github-flow) を採用する。`main` は常にデプロイ可能な状態を保つ。直接プッシュは禁止。PRは、利用者がmergeを明示的に指示していない場合、最低1名のレビュー承認を得てからmergeする。利用者が対象PRのmergeを明示的に指示した場合は、レビュー承認なしでmergeしてよい。

作業ブランチは、最新の`main`から作成する。例えば、注文処理には`feature/order-placement`、不具合修正には`fix/order-validation-bug`、構成の整理には`refactor/use-case-extraction`を使用する。

### 2.3 作業の手順

1. 開発は最新の適切なベースブランチを基点とした作業ブランチで行う。
2. 作業ブランチで変更をコミットする。
3. 作業ブランチをリモートリポジトリへpushする。
4. Pull Requestを作成する。

既存のプルリクエストを修正する場合は、明確な指示がある場合を除き、新たなプルリクエストを作成してはならない。

### 2.4 ブランチ名：Conventional Branch

ブランチ名は [Conventional Branch](https://conventional-branch.github.io/) に従う。ただし、AI Agent Source Prefixes は使用しない。

### 2.5 コミットメッセージ：Conventional Commits

コミットメッセージは、次の形式で記載する。

```
<type>(<scope>): <summary>

<body>

Test: <how the change was tested>
```

- 1行目には、タイトルとして、変更の概要を50文字以内で記載する。[Conventional Commits](https://www.conventionalcommits.org/ja/v1.0.0/) の形式に従い、概要は命令形で記載して、末尾にピリオドを付けない。
- 2行目は、空白行にする。
- 3行目以降には、本文として、変更によって解決する問題と、その解決方法を記載する。前提条件や背景情報など、他の開発者が同じ機能に取り組む際に重要となる情報も記載する。1行は72文字以内とし、URLなどの途中で改行できないものを除いて、超える前に改行する。変更点が複数ある場合は、`-`始まりの箇条書きで列挙してもよい。タイトルだけで変更の内容と理由が分かる場合は、本文を省略してもよい。
- 末尾には、`Test:`タグを記載することを推奨する。直前に空白行を入れ、変更をどのように検証したかを、実行したコマンド又は手動で確認した内容で記載する。検証方法が複数ある場合は、タグを複数記載する。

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
| Merge commit | 完全な履歴を残す。個々のコミットがそれ単体で意味を持つ。 |
| Squash and merge | PRが一つの論理的な変更を表す。細かい修正コミットが多い。 |
| Rebase and merge | 線形な履歴を保つ。コミットが既に整理されている。 |

### 2.9 公開リポジトリに記載する情報

公開リポジトリのコード、文書、コミット、Issue、PR及びコメントには、個人情報、ユーザー情報、組織の情報又は機密情報を記載しない。事例や検証結果を示す場合は、該当する情報をマスクするなどしてから記載する。

### 2.10 Issueの本文とコメント

Issueの最新の状況は、本文を直接編集して管理する。過去の経緯を整理し、本文だけで最新の状況を体系的に把握できる状態を保つ。

コメントには、経緯や検証結果を検証観点などで整理して記載する。追記や更新が必要な場合は、可能な限り同じ観点について最初に投稿したコメントを編集し、新しいコメントを増やさない。

## 参考文献

| 本書の章 | 参考文献 | 概要 |
| --- | --- | --- |
| 2章 | [GitHub フロー - GitHubドキュメント](https://docs.github.com/ja/get-started/using-github/github-flow) | ブランチの作成からPRのマージまでの開発の流れを示す。 |
| 2章 | [Conventional Branch — A Git Branch Naming Convention](https://conventional-branch.github.io/) | ブランチ名の規則を定義する。 |
| 2章 | [Conventional Commits](https://www.conventionalcommits.org/ja/v1.0.0/) | コミットメッセージの形式を定義する。 |
| 2章 | [コードの変更を送信する - Android Open Source Project](https://source.android.com/docs/setup/contribute/submit-patches?hl=ja) | コミットメッセージの見出し、空白行及び本文の書き方を示す。 |
| 2章 | [rh/hooks.py - platform/tools/repohooks](https://android.googlesource.com/platform/tools/repohooks/+/refs/heads/main/rh/hooks.py) | AOSPのコミットメッセージの検査に使用するスクリプト。`Test:`タグの記載内容と例を示す。 |
| 2章 | [Git - SubmittingPatches Documentation](https://git-scm.com/docs/SubmittingPatches) | Git本体の開発で使用する、コミットメッセージの書き方を示す。 |
| 2章 | [プル要求のマージ - GitHubドキュメント](https://docs.github.com/ja/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/about-pull-request-merges) | プルリクエストのマージ方法の違いを示す。 |
