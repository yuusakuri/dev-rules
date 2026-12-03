<!-- 欠陥レポートのテンプレート。ISO/IEC/IEEE 29119-3のインシデントレポート（Incident report）及びJSTQB Foundation Levelシラバスの欠陥レポートの内容を参考に作成した。[根拠：EV-001、EV-002]用語はISTQB用語集の日本語版による。欠陥マネジメントツールを使用する場合は、本書をテンプレートとして登録する。[根拠：EV-003]公開する本文からは、このコメントを含む全ての執筆案内及びプレースホルダーを取り除く。 -->

# 欠陥レポート <欠陥ID> <タイトル>

<!-- 作成方法：[テスト文書作成ガイドライン](../../guidelines/documentation/test-documentation-guidelines.md#10-欠陥レポート) -->

| 項目 | 内容 |
| --- | --- |
| 欠陥ID | <欠陥ID><!-- EV-004 --> |
| タイトル | <不正の概要を簡潔にまとめた、内容がひと目で分かるタイトル><!-- EV-005、EV-006 --> |
| 状態 | <オープン、延期、重複、修正待ち、確認テスト待ち、再オープン、クローズ又は却下><!-- EV-007 --> |
| 起票者 | <氏名及び役割><!-- EV-008 --> |
| 発行者 | <起票者の組織><!-- EV-008 --> |
| 起票日 | <不正を観測した日付><!-- EV-008 --> |
| 重要度 | <テスト計画書の欠陥の重要度><!-- EV-009 --> |
| 優先度 | <修正する優先度><!-- EV-010 --> |

## 1 コンテキスト

コンテキストは、[表1](#table-1)による。

<a id="table-1"></a>表1−コンテキスト

| 項目 | 内容 |
| --- | --- |
| テスト対象 | <テストアイテム及びそのバージョン><!-- EV-011 --> |
| テスト環境 | <テスト環境の名称及び設定><!-- EV-011 --> |
| テストケースID | <実行していたテストケースID又はセッションID><!-- EV-012 --> |
| テスト活動 | <テスト実行、レビューなど><!-- EV-012 --> |
| その他 | <使用していたテスト技法、チェックリスト、テストデータなど><!-- EV-012 --> |

## 2 事象

### 2.1 再現手順

<!-- 不具合を再現できる操作手順を順序立てて記載する。[根拠：EV-013] -->

1. <手順>
2. <手順>
3. <手順>

### 2.2 期待結果

<期待結果及びその根拠となるテストベース><!-- EV-014 -->

### 2.3 実際の結果

<再現手順を実行したときに観察した振る舞い><!-- EV-014、EV-015 -->

### 2.4 再現率

<試行回数>回中<発生回数>回発生<!-- EV-016 -->

<!-- 再現しない条件が分かっている場合は、記載する。 -->

### 2.5 根拠資料

<テスト結果記録、スクリーンショット、録画など、事象を示す資料へのリンク><!-- EV-017 -->

## 3 影響

### 3.1 回避方法

<問題を一時的に回避する方法が分かっている場合に記載する。分かっていない場合は“なし”と記載する><!-- EV-018 -->

### 3.2 リスクへの影響

<この欠陥によって新しく生じたリスク、又は変化したリスク。ない場合は“なし”と記載する><!-- EV-001 -->

## 4 対応履歴

<!-- 不正を記録してから欠陥レポートをクローズするまでの状態の変化を、時系列で記録する。[根拠：EV-019] 却下又は重複と判断した場合も、本書は削除しない。[根拠：EV-020] -->

対応履歴は、[表2](#table-2)による。

<a id="table-2"></a>表2−対応履歴

| 日付 | 状態 | 担当者 | 内容 |
| --- | --- | --- | --- |
| <YYYY-MM-DD> | <状態> | <氏名> | <対応の内容及び確認したバージョン> |

## 参考文献

<!-- テストケースへの言及など、関連する資料への参照を記載する。[根拠：EV-021] -->

- <関連する資料へのリンク>

<!--
根拠表

根拠IDは、本文の文末及び表の行末に記載したIDに対応する。箇条書きの項目は“／”で区切って示す。ISO/IEC/IEEE 29119-3には日本語版がないため、英語の原文を引用する。

| 根拠ID | 資料 | 引用 |
| --- | --- | --- |
| EV-001 | [ISO/IEC/IEEE 29119-3:2021 - Software and systems engineering — Software testing — Part 3: Test documentation](https://www.iso.org/standard/79429.html) 目次 8.11 | 8.11 Test incident report／8.11.2 Timing information／8.11.3 Originator／8.11.4 Context／8.11.5 Description of the incident／8.11.6 Originator’s assessment of severity／8.11.7 Originator’s assessment of priority／8.11.8 Risk／8.11.9 Status of the incident |
| EV-002 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 5.5 | 欠陥レポートのドキュメントテンプレートと欠陥レポートの例は、ISO/IEC/IEEE 29119-3 標準で確認できる。この標準では、欠陥レポートはインシデントレポートと呼ぶ。 |
| EV-003 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 5.5 | 欠陥マネジメントツールを使用する場合、このデータの一部は自動的に含まれることがある（例えば、識別子、日付、起票者、初期状態など）。 |
| EV-004 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 5.5 | 一意な識別子 |
| EV-005 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 5.5 | 報告される不正の概要を簡潔にまとめたタイトル |
| EV-006 | [不具合報告書とは？目的や記載項目、作成のポイントを解説\| Qbook](https://www.qbook.jp/column/2296.html) 記載項目 | 不具合内容がひと目で分かる簡潔なタイトルをつけましょう。 |
| EV-007 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 5.5 | 欠陥の状態（例：オープン、延期、重複、修正待ち、確認テスト待ち、再オープン、クローズ、却下） |
| EV-008 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 5.5 | 不正を観測した日付、発行組織、起票者（役割を含む） |
| EV-009 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 5.5 | ステークホルダーの利益や要件に対する欠陥の重要度（影響の度合い） |
| EV-010 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 5.5 | 修正する優先度 |
| EV-011 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 5.5 | テスト対象およびテスト環境の特定 |
| EV-012 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 5.5 | 欠陥のコンテキスト（例えば、実行中のテストケース、実行中のテスト活動、SDLC フェーズ、および使用中のテスト技法、チェックリスト、テストデータなどのその他の関連情報） |
| EV-013 | [不具合報告書とは？目的や記載項目、作成のポイントを解説\| Qbook](https://www.qbook.jp/column/2296.html) 記載項目 | 不具合を再現できる操作手順を順序立てて記載しましょう。 |
| EV-014 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 5.5 | 期待結果と実際の結果 |
| EV-015 | [不具合報告書とは？目的や記載項目、作成のポイントを解説\| Qbook](https://www.qbook.jp/column/2296.html) 作成のポイント | たとえば、「正しく動作しない」といった抽象的な表現では、読み手が状況を正しく理解できません。 |
| EV-016 | [ソフトウェア開発におけるインシデントレポートとは？書き方や作成時の注意点\| Qbook](https://www.qbook.jp/column/1668.html) 書き方 | 「10回中3回発生」のように、パーセンテージよりも回数で表したほうが、試行回数も把握できるためおすすめです。 |
| EV-017 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 5.5 | 不正を検出したステップ、および/または関連するテスト結果記録、データベースダンプ、スクリーンショット、録画を含む、再現および解決を可能にする故障の説明 |
| EV-018 | [不具合報告書とは？目的や記載項目、作成のポイントを解説\| Qbook](https://www.qbook.jp/column/2296.html) 記載項目 | 判明した原因を根本的に解消する恒久対策と、問題を一時的に回避する暫定対策もあわせて記載しましょう。 |
| EV-019 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 5.5 | ワークフローは通常、報告された不正を記録し、解析し、分類し、修正または現状維持などの適切な対応を決定し、最後に欠陥レポートをクローズする活動で構成している。 |
| EV-020 | [不具合報告書とは？目的や記載項目、作成のポイントを解説\| Qbook](https://www.qbook.jp/column/2296.html) 目的 | 不具合情報を記録として残しておくことで、後からの確認や改善活動に活用しやすくなるのです。 |
| EV-021 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 5.5 | 参考文献（テストケースへの言及など） |
-->
