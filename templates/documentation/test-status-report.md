<!-- テスト進捗レポートのテンプレート。ISO/IEC/IEEE 29119-3のテストステータスレポート（Test status report）並びにテストデータ準備状況報告及びテスト環境準備状況報告、並びにJSTQB Foundation Levelシラバスのテスト進捗レポートの内容を参考に作成した。[根拠：EV-001、EV-002、EV-003]用語はISTQB用語集の日本語版による。公開する本文からは、このコメントを含む全ての執筆案内及びプレースホルダーを取り除く。 -->

# テスト進捗レポート <テスト対象の名称> <報告期間>

<!-- 作成方法：[テスト文書作成ガイドライン](../../guidelines/documentation/test-documentation-guidelines.md#94-進捗の報告) -->

| 項目 | 内容 |
| --- | --- |
| 文書番号 | <文書番号><!-- EV-004 --> |
| 版 | <版> |
| ステータス | <原案、承認済み、廃止などのステータス><!-- EV-004、EV-005 --> |
| 発行者 | <文書を発行する組織><!-- EV-004 --> |
| 責任者 | <報告に責任をもつ人> |
| 報告期間 | <YYYY-MM-DD>〜<YYYY-MM-DD><!-- EV-001、EV-003 --> |
| テスト計画書 | <対応するテスト計画書の名称及びリンク> |

## 1 テストの状況

<!-- 計画どおり、遅延、中断などの全体の状況を1文から数文で記載する。[根拠：EV-001] -->

<テストの全体の状況>

## 2 計画に対する進捗

計画に対する進捗は、[表1](#table-1)による。

<a id="table-1"></a>表1−計画に対する進捗

| テスト活動 | 予定 | 実績 | 計画からのずれ | ずれの理由及び対策 | 計画全体への影響 |
| --- | --- | --- | --- | --- | --- |
| <テスト設計、テスト実行など> | <予定> | <実績> | <ずれ> | <理由及び対策> | <影響><!-- EV-001、EV-003、EV-006 --> |

## 3 進捗を阻害している要因

進捗を阻害している要因は、[表2](#table-2)による。

<a id="table-2"></a>表2−進捗を阻害している要因

| 要因 | 影響 | 実施した対策又は実施する対策 |
| --- | --- | --- |
| <テスト環境が使用できないなど> | <影響> | <対策><!-- EV-001、EV-003 --> |

## 4 メトリクス

<!-- テスト計画書の収集するメトリクスで定めた項目を記載する。[根拠：EV-003] -->

メトリクスは、[表3](#table-3)による。

<a id="table-3"></a>表3−メトリクス

| メトリクス | 予定値 | 測定値 | 備考 |
| --- | --- | --- | --- |
| <テストケースの実行率、合格率、未解決の欠陥の件数など> | <予定値> | <測定値> | <備考><!-- EV-007 --> |

## 5 テストデータ及びテスト環境の準備状況

テストデータ及びテスト環境の準備状況は、[表4](#table-4)による。

<a id="table-4"></a>表4−テストデータ及びテスト環境の準備状況

| テストデータ又はテスト環境のアイテム | 準備状況 | 備考 |
| --- | --- | --- |
| <テスト計画書のテストデータ要件又はテスト環境要件の項目> | <準備済み、準備中又は未着手> | <備考><!-- EV-002、EV-007 --> |

## 6 新しいリスク及び変化したリスク

新しいリスク及び変化したリスクは、[表5](#table-5)による。

<a id="table-5"></a>表5−新しいリスク及び変化したリスク

| リスク | 新規又は変化 | 影響 | 対応方針 |
| --- | --- | --- | --- |
| <リスク> | <新規又は変化> | <影響> | <対応方針><!-- EV-001、EV-003 --> |

## 7 次の報告期間に予定しているテスト

<次の報告期間に予定しているテスト活動><!-- EV-001、EV-003 -->

<!--
根拠表

根拠IDは、本文の文末及び表の行末に記載したIDに対応する。箇条書きの項目は“／”で区切って示す。ISO/IEC/IEEE 29119-3には日本語版がないため、英語の原文を引用する。

| 根拠ID | 資料 | 引用 |
| --- | --- | --- |
| EV-001 | [ISO/IEC/IEEE 29119-3 - Software and systems engineering — Software testing — Part 3: Test documentation](https://www.iso.org/standard/79429.html) 目次 7.3 | 7.3 Test status report／7.3.2 Test status／7.3.3 Reporting period／7.3.4 Progress against test plan／7.3.5 Factors blocking progress／7.3.6 Test measures／7.3.7 New and changed risks／7.3.8 Planned testing |
| EV-002 | [ISO/IEC/IEEE 29119-3 - Software and systems engineering — Software testing — Part 3: Test documentation](https://www.iso.org/standard/79429.html) 目次 8.7、8.8 | Test data readiness report／8.8 Test environment readiness report |
| EV-003 | [JSTQB Foundation Levelシラバス Version 2023V4.0.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 5.3.2 | テスト進捗レポートは通常、定期的に（毎日、毎週など）作成し、以下の内容を含む：テスト期間／テストの進捗状況（例：テストスケジュールの前倒し、遅れ）、顕著な逸脱を含む／テストに支障をきたすもの、およびその回避策／テストメトリクス（例については 5.3.1 項参照）／テスト期間中に新たに発生したリスクと変更されたリスク／次の期間で計画しているテスト |
| EV-004 | [ISO/IEC/IEEE 29119-3 - Software and systems engineering — Software testing — Part 3: Test documentation](https://www.iso.org/standard/79429.html) 目次 5.2 | 5.2 Common information elements／5.2.1 Unique identifier／5.2.2 Issuing organization／5.2.3 Approval authority／5.2.4 Change history／5.2.5 Status／5.2.6 Introduction／5.2.7 Scope／5.2.8 References／5.2.9 Glossary |
| EV-005 | [技術文書作成ガイドライン](../../guidelines/documentation/technical-document-guidelines.md#72-文書情報) 7.2 | ステータス（例えば、原案、承認済み、廃止） |
| EV-006 | [JSTQB Foundation Levelシラバス Version 2023V4.0.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 5.3.2 | テスト進捗レポートは、テストの継続的なコントロールを支援し、テスト計画書からの逸脱や状況の変化により、テストスケジュール、リソース、またはテスト計画の修正が必要な場合に、十分な情報を提供しなければならない。 |
| EV-007 | [JSTQB Foundation Levelシラバス Version 2023V4.0.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 5.3.1 | テスト進捗メトリクス（例：テストケースの実装進捗、テスト環境の準備進捗、テストケースの実行/未実行、合格/不合格の数、テスト実行時間など）／欠陥メトリクス（例：発見、修正された欠陥の数と優先度、欠陥密度、欠陥検出率）／カバレッジメトリクス（例：要件カバレッジ、コードカバレッジ） |
-->

## 変更履歴

| 版 | 日付 | 変更内容 |
| --- | --- | --- |
| <版> | <YYYY-MM-DD> | <該当する章番号及び要点> |
