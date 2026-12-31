# チュートリアル作成ガイドライン

## 1 はじめに

### 1.1 目的

本書は、初めて学ぶ読者が、最後まで成功できるチュートリアルを作成することを目的とする。<!-- EV-001 -->

### 1.2 範囲

本書は、チュートリアルの作成方法について規定する。

注記 本書に定めのない事項は、[技術文書作成ガイドライン](technical-document-guidelines.md)を参照。

### 1.3 用語及び定義

本書で用いる主な用語及び定義は、[表1](#table-1)による。

<a id="table-1"></a>表1−用語及び定義

| 用語 | 定義 |
| --- | --- |
| チュートリアル（Tutorial） | 読者が実際に作業しながら、技術又は製品の使い方を学ぶ文書。<!-- EV-002 --> |

## 2 文体

チュートリアルは、原則として敬体（です・ます体）で書く。<!-- EV-003 -->

## 3 構成

### 3.1 導入

最初に、チュートリアルで作成する物と、完成した状態を示す。<!-- EV-004、EV-005 -->

必要な知識及びツールを記載する。<!-- EV-005 -->

### 3.2 手順

- 一つの具体的な題材を、最初から完成まで順に作成する。<!-- EV-006 -->
- 全ての手順で、読者が確認できる結果を得られるようにする。<!-- EV-007 -->
- コマンドを実行した後に表示される出力の例を記載する。<!-- EV-008 -->
- 失敗する可能性がある箇所には、失敗した場合の表示と対処を記載する。<!-- EV-009、EV-010 -->
- 結果のうち、読者に注目してほしい箇所を示す。<!-- EV-011 -->
- 他の方法及び省略可能な設定は、記載しない。<!-- EV-012 -->

### 3.3 終わり

読者が完成させた物を示す。<!-- EV-013 -->

作成した資源が読者の環境に残る場合は、削除する方法を記載する。<!-- EV-014 -->

次に読む文書へのリンクを記載する。<!-- EV-015 -->

## 4 確認

チュートリアルを作成した後に、次の事項を確認する。

- 記載した順に全ての手順を実行し、完成した状態になる。<!-- EV-016 -->
- 記載した出力の例が、実際の出力と一致する。<!-- EV-017 -->
- 途中で、記載していない知識又は判断を読者に求めていない。<!-- EV-018 -->

## 参考文献

| 本書の章 | 参考文献 | 概要 |
| --- | --- | --- |
| 1章<br>3章<br>4章 | [Tutorials - Diátaxis](https://diataxis.fr/tutorials/) | 技術文書の4分類のうち、作業を通じた学習を目的とするチュートリアルの性質及び書き方を示した文書。 |
| 2章 | [公用文作成の考え方（建議）](https://www.bunka.go.jp/seisaku/bunkashingikai/kokugo/hokoku/pdf/93731901_01.pdf) | 公用文での常体と敬体の使い分けを示した文書。 |
| 3章 | [Tutorial content type - GitHub Docs](https://docs.github.com/en/contributing/style-guide-and-content-model/tutorial-content-type) | チュートリアルの導入、手順、トラブルの対処及び終わりに記載する内容を示した文書。 |
| 3章 | [Page content types - Kubernetes](https://kubernetes.io/docs/contribute/style/page-content-types/) | チュートリアルを構成する節と、作成した資源の削除の手順を示した文書。 |

<!--
根拠表

根拠IDは、本文の文末及び表の行末に記載したIDに対応する。箇条書きの項目は“／”で区切って示す。

| 根拠ID | 資料 | 引用 |
| --- | --- | --- |
| EV-001 | [Tutorials - Diátaxis](https://diataxis.fr/tutorials/) Obligations of the teacher | successful - the pupil needs to be able to complete it |
| EV-002 | [Tutorials - Diátaxis](https://diataxis.fr/tutorials/) | A tutorial is a practical activity, in which the student learns by doing something meaningful, towards some achievable goal. |
| EV-003 | [公用文作成の考え方（建議）](https://www.bunka.go.jp/seisaku/bunkashingikai/kokugo/hokoku/pdf/93731901_01.pdf) | 特定の相手を対象とした文書では敬体（です・ます体）を用いることを目安とする。 |
| EV-004 | [Tutorials - Diátaxis](https://diataxis.fr/tutorials/) Show the learner where they’ll be going | It’s important to allow the learner to form an idea of what they will achieve right from the start. |
| EV-005 | [Tutorial content type - GitHub Docs](https://docs.github.com/en/contributing/style-guide-and-content-model/tutorial-content-type) Introduction | Clearly states prerequisites and prior knowledge needed.／States what someone will accomplish or build.／Includes an example of a successful project. |
| EV-006 | [Tutorials - Diátaxis](https://diataxis.fr/tutorials/) … and focus on the concrete | Focus on this problem, this action, this result, in such a way that you lead the learner from step to concrete step. |
| EV-007 | [Tutorials - Diátaxis](https://diataxis.fr/tutorials/) Deliver visible results early and often | Every step the learner follows should produce a comprehensible result, however small. |
| EV-008 | [Tutorials - Diátaxis](https://diataxis.fr/tutorials/) Maintain a narrative of the expected | Show the user actual example output, or even the exact expected output. |
| EV-009 | [Tutorials - Diátaxis](https://diataxis.fr/tutorials/) Maintain a narrative of the expected | If you know in advance what the likely signs of going wrong are, consider flagging them |
| EV-010 | [Tutorial content type - GitHub Docs](https://docs.github.com/en/contributing/style-guide-and-content-model/tutorial-content-type) Troubleshooting | Acknowledge what may go wrong in the task and list a few common problems readers might run into with solutions. |
| EV-011 | [Tutorials - Diátaxis](https://diataxis.fr/tutorials/) Point out what the learner should notice | Your job as teacher is to close the loops of learning by pointing things out, in passing, as the lesson moves along. |
| EV-012 | [Tutorials - Diátaxis](https://diataxis.fr/tutorials/) Ignore options and alternatives | Your guidance needs to remain focused on what’s required to reach the conclusion, and everything else can be left for another time. |
| EV-013 | [Tutorial content type - GitHub Docs](https://docs.github.com/en/contributing/style-guide-and-content-model/tutorial-content-type) Conclusion | Review what was accomplished or built. |
| EV-014 | [Page content types - Kubernetes](https://kubernetes.io/docs/contribute/style/page-content-types/) Tutorial | For cleanup, use numbered lists to describe the steps to clean up the state of the cluster after finishing the task. |
| EV-015 | [Tutorial content type - GitHub Docs](https://docs.github.com/en/contributing/style-guide-and-content-model/tutorial-content-type) Next steps | Include 2-3 actionable next steps that someone can take after completing the tutorial. |
| EV-016 | [Tutorials - Diátaxis](https://diataxis.fr/tutorials/) Aspire to perfect reliability | Your tutorial ought to be so well constructed that things can’t go wrong, that your tutorial works for every user, every time.／through extensive testing and observation |
| EV-017 | [Tutorials - Diátaxis](https://diataxis.fr/tutorials/) Aspire to perfect reliability | At every stage, when you ask your student to do something, they must see the result you promise. |
| EV-018 | [Tutorials - Diátaxis](https://diataxis.fr/tutorials/) | usefully complete - the pupil must have an encounter with all of the actions, concepts and tools they need to become familiar with／No room for ambiguity or doubt. |
-->
