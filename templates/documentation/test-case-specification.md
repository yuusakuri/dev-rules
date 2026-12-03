<!-- テストケース仕様書のテンプレート。ISO/IEC/IEEE 29119-3のテストケース仕様（Test case specification）及びテストプロシジャー仕様（Test procedure specification）を参考に作成した。[根拠：EV-001、EV-002]用語はISTQB用語集の日本語版による。確定していない記載事項は推測で埋めず、依頼者に確認する。公開する本文からは、このコメントを含む全ての執筆案内及びプレースホルダーを取り除く。 -->

# テストケース仕様書 <テスト対象の名称>

<!-- 作成方法：[テスト文書作成ガイドライン](../../guidelines/documentation/test-documentation-guidelines.md#8-テストケース仕様書) -->
<!-- 本書にはテストケースの仕様だけを記載し、テスト結果、実行日、実行者などの実行の結果はテスト結果記録に記録する。[根拠：EV-003] -->

| 項目 | 内容 |
| --- | --- |
| 文書番号 | <文書番号><!-- EV-004 --> |
| 版 | <版> |
| ステータス | <原案、承認済み、廃止などのステータス><!-- EV-004、EV-005 --> |
| 発行者 | <文書を発行する組織><!-- EV-004 --> |
| 責任者 | <内容の最終決定権をもつ人又は組織><!-- EV-004 --> |

## 1 はじめに

### 1.1 目的

本書は、<テスト対象>のテスト担当者に向けて、カバレッジアイテム、テストケース及びテストプロシジャーを示す。<!-- EV-001、EV-002 -->

### 1.2 適用範囲

本書は、<テストアイテム、対象の版及びテストレベル>に適用する。

### 1.3 上位文書

次に掲げる上位文書は、本書に引用されることによって、その一部又は全部が本書の要求事項を構成している。

<a id="table-1"></a>表1−上位文書

| 文書番号 | 名称 |
| --- | --- |
| <文書番号> | <テストモデル仕様書などの名称及びリンク> |

### 1.4 用語及び定義

本書で用いる主な用語及び定義は、[表2](#table-2)による。

<a id="table-2"></a>表2−用語及び定義

| 用語 | 定義 |
| --- | --- |
| <用語> | <その用語が指す概念>。 |

## 2 カバレッジアイテム

<!-- テストモデルとカバレッジ基準とから、カバレッジアイテムを識別する。[根拠：EV-006] 例えば、同値パーティション、境界値、デシジョンテーブルの実行可能な列、有効な遷移など。[根拠：EV-007、EV-008、EV-009、EV-010] -->

カバレッジアイテムは、[表3](#table-3)による。

<a id="table-3"></a>表3−カバレッジアイテム

| カバレッジアイテムID | テストモデルID | カバレッジアイテム |
| --- | --- | --- |
| <カバレッジアイテムID> | <テストモデルID> | <境界値“1”など><!-- EV-001 --> |

## 3 テストケース

<!-- テストケースIDは、組織又はプロジェクトの規則に従って一意に付ける。[根拠：EV-004、EV-011]期待結果が複数ある場合は、期待結果ごとに分けて記載する。[根拠：EV-012] -->

テストケースは、[表4](#table-4)による。

<a id="table-4"></a>表4−テストケース

| テストケースID | 目的 | 優先度 | 要求ID | カバレッジアイテムID | 事前条件 | 入力及び操作 | 期待結果 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <テストケースID> | <テストケースで何を確認するのか> | <A、B又はC> | <要求ID> | <カバレッジアイテムID> | <テストケースを実行するために必要な準備及び条件> | <テスト対象に与える入力及び操作> | <どのような挙動又は表示であれば合格と判断するか><!-- EV-013、EV-014、EV-015、EV-016、EV-017、EV-018、EV-019 --> |

## 4 テストプロシジャー

<!-- テストケースを実行する順序と、開始前の準備及び終了後の後始末を記載する。[根拠：EV-020]テストケースを単独で実行できる場合は、“各テストケースを単独で実行する。”と記載する。 -->

テストプロシジャーは、[表5](#table-5)による。

<a id="table-5"></a>表5−テストプロシジャー

| 項目 | 内容 |
| --- | --- |
| テストプロシジャーID | <テストプロシジャーID> |
| 目的 | <このテストプロシジャーで確認すること><!-- EV-002 --> |
| 優先度 | <A、B又はC><!-- EV-002 --> |
| 開始の手順 | <テスト環境及びテストデータを準備する手順><!-- EV-002 --> |
| 実行するテストケース | <実行する順のテストケースID><!-- EV-002 --> |
| 他のテストプロシジャーとの関係 | <先に実行が必要なテストプロシジャーなど><!-- EV-002 --> |
| 終了の手順 | <テスト環境及びテストデータを元に戻す手順><!-- EV-002 --> |

## 参考文献

| 本書の章 | 参考文献 | 概要 |
| --- | --- | --- |
| <章番号>章 | <資料の題名及びリンク> | <資料全体の内容を1文で記載>。 |

<!--
根拠表

根拠IDは、本文の文末及び表の行末に記載したIDに対応する。箇条書きの項目は“／”で区切って示す。ISO/IEC/IEEE 29119-3には日本語版がないため、英語の原文を引用する。

| 根拠ID | 資料 | 引用 |
| --- | --- | --- |
| EV-001 | [ISO/IEC/IEEE 29119-3 - Software and systems engineering — Software testing — Part 3: Test documentation](https://www.iso.org/standard/79429.html) 目次 8.3 | 8.3 Test case specification／8.3.2 Test coverage items／8.3.3 Test cases |
| EV-002 | [ISO/IEC/IEEE 29119-3 - Software and systems engineering — Software testing — Part 3: Test documentation](https://www.iso.org/standard/79429.html) 目次 8.4 | 8.4 Test procedure specification／8.4.3 Objective／8.4.4 Priority／8.4.5 Start up／8.4.6 Ordered test cases／8.4.7 Relationship to other procedures／8.4.8 Stop and wrap up |
| EV-003 | [テストケースの書き方を項目別に解説！【作成例・テンプレート付き】 \| Qbook](https://www.qbook.jp/column/1794.html) 1 | なお、テスト文書には上記項目のほかに「結果判定」「実行日」「実行者」といった結果情報も記載することが一般的です。これらは「テストログ」と呼ばれますが、本記事ではテストケースとは別のものとして扱います。 |
| EV-004 | [ISO/IEC/IEEE 29119-3 - Software and systems engineering — Software testing — Part 3: Test documentation](https://www.iso.org/standard/79429.html) 目次 5.2 | 5.2 Common information elements／5.2.1 Unique identifier／5.2.2 Issuing organization／5.2.3 Approval authority／5.2.4 Change history／5.2.5 Status／5.2.6 Introduction／5.2.7 Scope／5.2.8 References／5.2.9 Glossary |
| EV-005 | [技術文書作成ガイドライン](../../guidelines/documentation/technical-document-guidelines.md#72-文書情報) 7.2 | ステータス（例えば、原案、承認済み、廃止） |
| EV-006 | [JSTQB Foundation Levelシラバス Version 2023V4.0.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 1.4.1 | この活動には、多くの場合、テストケースの入力を指定するためのガイドとして機能するカバレッジアイテムの識別が含まれる。 |
| EV-007 | [JSTQB Foundation Levelシラバス Version 2023V4.0.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.1 | EP では、カバレッジアイテムは同値パーティションである。カバレッジ 100％を達成するために、この技法では、テストケースは、識別されたすべてのパーティション（無効パーティションを含む）を、少なくとも 1 回はカバーするように通過しなければならない。 |
| EV-008 | [JSTQB Foundation Levelシラバス Version 2023V4.0.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.2 | 2 値 BVA（Craig 2002、Myers 2011）では、境界値ごとに 2 つのカバレッジアイテムがある。2 つのカバレッジアイテムとは、この境界値と、隣接するパーティションに属するその最も近い隣接値である。 |
| EV-009 | [JSTQB Foundation Levelシラバス Version 2023V4.0.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.3 | デシジョンテーブルテストでは、カバレッジアイテムは、実行可能な条件の組み合わせを含む列である。カバレッジを 100%にするために、この技法では、テストケースはこれらの列をすべて通過する必要がある。 |
| EV-010 | [JSTQB Foundation Levelシラバス Version 2023V4.0.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.4 | 有効遷移カバレッジ（0 スイッチカバレッジとも呼ばれる）では、カバレッジアイテムは単一の有効な遷移である。 |
| EV-011 | [ユースケーステストとシナリオテストの違いとユースケースの記述方法 \| Qbook](https://www.qbook.jp/column/722.html) ユースケースの記述方法 | ユースケースを一意に決められるIDを記載します。組織やプロジェクト等の規則に従い管理できるIDにします。 |
| EV-012 | [テストケースの書き方を項目別に解説！【作成例・テンプレート付き】 \| Qbook](https://www.qbook.jp/column/1794.html) 2 | なお、期待結果が複数ある場合はセルを分割することが理想です。 |
| EV-013 | [テストケースの書き方を項目別に解説！【作成例・テンプレート付き】 \| Qbook](https://www.qbook.jp/column/1794.html) 2 | テスト観点には、「そのテストケースで何を確認するのか」を記載します。テストケースの作成意図や、テスターが実行する際の着眼点を伝えるための項目です。 |
| EV-014 | [JSTQB Foundation Levelシラバス Version 2023V4.0.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 1.4.3 | テスト設計の作業成果物には、（優先順位を付けた）テストケース、テストチャーター、カバレッジアイテム、テストデータ要件とテスト環境要件が含まれる。 |
| EV-015 | [JSTQB Foundation Levelシラバス Version 2023V4.0.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 1.4.4 | テストケースと要件のトレーサビリティにより、要件がテストケースでカバーされていることを検証することができる。 |
| EV-016 | [JSTQB Foundation Levelシラバス Version 2023V4.0.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 1.4.4 | 正確なトレーサビリティはカバレッジの評価を支援する。 |
| EV-017 | [ISTQB Glossary（日本語） “テストケース”](https://glossary.istqb.org/ja_JP/search?term=%E3%83%86%E3%82%B9%E3%83%88%E3%82%B1%E3%83%BC%E3%82%B9&exact_matches_first=true) | 実行事前条件、入力値、アクション（適用可能な場合）、期待結果、および実行事後条件のセットであり、テスト条件に基づいて開発されたもの。 |
| EV-018 | [テストケースの書き方を項目別に解説！【作成例・テンプレート付き】 \| Qbook](https://www.qbook.jp/column/1794.html) 2 | 実行条件には、「そのテストケースを実行するために何が必要か」を記載します。たとえば、使用するテストデータやアカウント、デバイスといった事前準備が必要なものです。 |
| EV-019 | [テストケースの書き方を項目別に解説！【作成例・テンプレート付き】 \| Qbook](https://www.qbook.jp/column/1794.html) 2 | 期待結果には、「どのような挙動や表示であればOK判定となるのか」を記載します。 |
| EV-020 | [ISTQB Glossary（日本語） “テストプロシジャー”](https://glossary.istqb.org/ja_JP/search?term=%E3%83%86%E3%82%B9%E3%83%88%E3%83%97%E3%83%AD%E3%82%B7%E3%82%B8%E3%83%A3%E3%83%BC&exact_matches_first=true) | 複数のテストケースの実行順序。最初の事前条件や実行後の終了活動をセットアップするために必要な関連するアクションも含む。 |
-->

## 変更履歴

| 版 | 日付 | 変更内容 |
| --- | --- | --- |
| <版> | <YYYY-MM-DD> | <該当する章番号及び要点> |
