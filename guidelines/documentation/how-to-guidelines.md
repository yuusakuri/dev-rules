# 手順書作成ガイドライン

## 1 はじめに

### 1.1 目的

本書は、手順書の判読性の向上を目的とする。

### 1.2 範囲

本書は、手順書の作成方法について規定する。

注記 本書に定めのない事項は、[技術文書作成ガイドライン](technical-document-guidelines.md)を参照。

### 1.3 用語及び定義

本書で用いる主な用語及び定義は、[表1](#table-1)による。

<a id="table-1"></a>表1−用語及び定義

| 用語 | 定義 |
| --- | --- |
| 手順書（How-to guide） | 読者が特定の目的を達成するための手順を、作業の順序に従って示した文書。 |

## 2 文体

手順書は、原則として敬体（です・ます体）で書く。

## 3 手順の指示

手順の指示は、“…します。”の形で表す。常体で書く場合は、“…する。”の形で表す。

“…してください。”は、指示に用いない。

勧誘の意味もある“…ましょう”は、指示に用いない。

## 4 手順の構成

### 4.1 標題及び前提条件

標題は、“データベースを復元する”のように、読者が達成する目的で表す。<!-- EV-001 -->

手順の前に、必要な権限、ツール及び事前に済ませておく作業を記載する。<!-- EV-002、EV-003 -->

### 4.2 手順

手順は、番号付きの箇条書きとし、一つの項目には一つの操作を記載する。<!-- EV-004 -->

手順の中で条件によって操作が変わる場合は、“設定ファイルがない場合は、作成します。”のように、条件を先に記載する。<!-- EV-005 -->

コマンドは、そのまま実行できる形で記載する。読者が置き換える値は、`<プロジェクト名>`のように示し、置き換える内容を説明する。<!-- EV-006、EV-007 -->

方法が複数ある場合は、最も短く簡単な方法を一つ記載する。<!-- EV-008 -->

操作の背景及び仕組みは記載せず、必要な場合は解説文書へのリンクを記載する。<!-- EV-009 -->

### 4.3 結果の確認

操作の結果が画面又は出力に表れる場合は、期待される結果を手順の後に記載する。<!-- EV-010 -->

手順の最後に、目的を達成したことを確認する方法を記載する。<!-- EV-011 -->

失敗しやすい手順には、表示されるエラーと、その原因及び対処を記載する。<!-- EV-012 -->

## 5 オペレーティングシステムごとの手順

OS（オペレーティングシステム）によって手順が異なる場合は、OSごとに見出しを分ける。

見出しには、対象のOSの名称を記載する。

その見出しの下には、該当するOSの手順だけを記載する。

## 6 確認

手順書を作成した後に、次の事項を確認する。

- 記載した順に全ての手順を実行し、期待される結果を得ている。<!-- EV-013 -->
- 目的を達成したことを確認する方法が記載されている。<!-- EV-011 -->

## 参考文献

| 本書の章 | 参考文献 | 概要 |
| --- | --- | --- |
| 1章<br>4章 | [How-to guides - Diátaxis](https://diataxis.fr/how-to-guides/) | 技術文書の4分類のうち、特定の目的を達成する手順を示す手順書の性質及び書き方を示した文書。 |
| 2章<br>3章 | [在留支援のためのやさしい日本語ガイドライン](https://www.moj.go.jp/isa/content/930006072.pdf) | 外国人に情報を伝えるやさしい日本語の作り方を示した、出入国在留管理庁及び文化庁のガイドライン。 |
| 4章 | [Procedures - Google developer documentation style guide](https://developers.google.com/style/procedures) | 手順の番号の付け方、一つの手順に記載する内容とその順序、及び方法が複数ある場合の選び方を示した文書。 |
| 4章 | [Sentence structure - Google developer documentation style guide](https://developers.google.com/style/clause-order) | 指示の前に、条件又は目的を記載することを示した文書。 |
| 4章 | [Format placeholders - Google developer documentation style guide](https://developers.google.com/style/placeholders) | 読者が置き換える値の示し方及び説明の方法を示した文書。 |
| 4章 | [Contents of a GitHub Docs article - GitHub Docs](https://docs.github.com/en/contributing/style-guide-and-content-model/contents-of-a-github-docs-article) | 前提条件を記載する目的及び位置を示した文書。 |
| 4章 | [Quickstart content type - GitHub Docs](https://docs.github.com/en/contributing/style-guide-and-content-model/quickstart-content-type) | コマンドを、そのまま実行できる形で記載することを示した文書。 |
| 4章 | [Task topic type - GitLab Docs](https://docs.gitlab.com/development/documentation/topic_types/task/) | 前提条件として記載する権限、ツール及び作業の例を示した文書。 |
| 4章 | [Troubleshooting topic type - GitLab Docs](https://docs.gitlab.com/development/documentation/topic_types/troubleshooting/) | エラーメッセージ、原因及び対処の記載方法を示した文書。 |
| 4章<br>6章 | [Modular documentation reference guide](https://redhat-documentation.github.io/modular-docs/) | 手順の結果を確認する方法の記載を示した文書。 |
| 6章 | [Creating sample code - Google Technical Writing](https://developers.google.com/tech-writing/two/sample-code) | サンプルコードの要件と、試験の必要性を示した文書。 |

<!--
根拠表

根拠IDは、本文の文末及び表の行末に記載したIDに対応する。箇条書きの項目は“／”で区切って示す。

| 根拠ID | 資料 | 引用 |
| --- | --- | --- |
| EV-001 | [How-to guides - Diátaxis](https://diataxis.fr/how-to-guides/) Pay attention to naming | Choose titles that say exactly what a how-to guide shows. |
| EV-002 | [Contents of a GitHub Docs article - GitHub Docs](https://docs.github.com/en/contributing/style-guide-and-content-model/contents-of-a-github-docs-article) Prerequisites | Prerequisites are information that people need to know before proceeding with a procedure, so that they can prepare everything they need before starting the task. |
| EV-003 | [Task topic type - GitLab Docs](https://docs.gitlab.com/development/documentation/topic_types/task/) Writing prerequisite statements | The Maintainer or Owner role for the project.／Docker installed locally.／Configure dependency scanning on your target projects. |
| EV-004 | [Procedures - Google developer documentation style guide](https://developers.google.com/style/procedures) | Procedures should be written as numbered steps with clear and concise language, focusing on the action to be performed.／In general, use one step for each action. |
| EV-005 | [Sentence structure - Google developer documentation style guide](https://developers.google.com/style/clause-order) | If you want to tell the reader to do something, try to mention the circumstance, conditions, or goal before you provide the instruction. |
| EV-006 | [Quickstart content type - GitHub Docs](https://docs.github.com/en/contributing/style-guide-and-content-model/quickstart-content-type) Procedural sections | Make it copyable and runnable as written whenever possible, and clearly identify any values that readers must replace. |
| EV-007 | [Format placeholders - Google developer documentation style guide](https://developers.google.com/style/placeholders) Explain placeholders | When you use a placeholder in text or code, explain the placeholder the first time you use it. |
| EV-008 | [Procedures - Google developer documentation style guide](https://developers.google.com/style/procedures) Multiple procedures for the same task | If all methods are accessible, pick the shortest and simplest approach if possible.／When there's more than one way to do something, give only the best way. |
| EV-009 | [How-to guides - Diátaxis](https://diataxis.fr/how-to-guides/) Key principles | no digression, explanation, teaching／They get in the way of the action; if they’re important, link to them. |
| EV-010 | [Procedures - Google developer documentation style guide](https://developers.google.com/style/procedures) Order of multiple components in a step | In a separate paragraph, explain the result of an action, or any output, if necessary. |
| EV-011 | [Modular documentation reference guide](https://redhat-documentation.github.io/modular-docs/) Verification | It provides the user with one or more steps to verify that the procedure provided the intended outcome |
| EV-012 | [Troubleshooting topic type - GitLab Docs](https://docs.gitlab.com/development/documentation/topic_types/troubleshooting/) | You might get an error that states <error message>.  This issue occurs when...  The workaround is... |
| EV-013 | [Creating sample code - Google Technical Writing](https://developers.google.com/tech-writing/two/sample-code) Correct | Always test your sample code. |
-->
