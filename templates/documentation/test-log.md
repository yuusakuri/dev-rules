<!-- テスト結果記録のテンプレート。ISO/IEC/IEEE 29119-3の実際の結果及びテスト結果（Actual results and test result）並びにテスト実行ログ（Test execution log）を参考に作成した。[根拠：EV-001、EV-002] 用語はISTQB用語集の日本語版による。公開する本文からは、このコメントを含む全ての執筆案内及びプレースホルダーを取り除く。 -->

# テスト結果記録 <テスト対象の名称>

<!-- 作成方法：[テスト文書作成ガイドライン](../../guidelines/documentation/test-documentation-guidelines.md#9-テスト結果記録) -->
<!-- テスト実行の詳細を時系列で記録する。[根拠：EV-003] 同じテストケースを再実行した場合も、上書きせずに行を追加する。 -->

| 項目 | 内容 |
| --- | --- |
| 記録番号 | <一意な記録識別名><!-- EV-002、EV-004 --> |
| 記録日 | <YYYY-MM-DD><!-- EV-004 --> |
| 範囲 | <記録する対象のテストレベル、テストアイテム及び版><!-- EV-004 --> |
| 発行者 | <記録を管理する組織><!-- EV-004 --> |
| 責任者 | <記録に責任をもつ人> |
| テスト計画書 | <対応するテスト計画書の名称及びリンク> |
| テストケース仕様書 | <対応するテストケース仕様書の名称及びリンク> |

## 1 実際の結果及びテスト結果

実際の結果及びテスト結果は、[表1](#table-1)による。

<a id="table-1"></a>表1−実際の結果及びテスト結果

| テストケースID | テスト結果 | 実際の結果 | 実行日 | 実行者 | テスト対象のバージョン | テスト環境 | 欠陥ID | 根拠資料 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <テストケースID> | <テスト計画書の判定基準によるテスト結果> | <観察した振る舞い> | <YYYY-MM-DD> | <氏名> | <バージョン> | <テスト環境の名称及び設定> | <不合格の場合の欠陥ID> | <テスト結果を示すスクリーンショット、録画などへのリンク><!-- EV-005、EV-006、EV-007、EV-008、EV-009、EV-010、EV-011 --> |

## 2 テスト実行ログ

<!-- テスト環境の停止など、テストの実行に影響した事象を記録する。[根拠：EV-002] -->

テスト実行ログは、[表2](#table-2)による。

<a id="table-2"></a>表2−テスト実行ログ

| 日時 | 事象 | 影響 |
| --- | --- | --- |
| <YYYY-MM-DD hh:mm> | <事象及び関連するテストケースID> | <テストの実行への影響><!-- EV-002 --> |

<!--
根拠表

根拠IDは、本文の文末及び表の行末に記載したIDに対応する。箇条書きの項目は“／”で区切って示す。ISO/IEC/IEEE 29119-3には日本語版がないため、英語の原文を引用する。

| 根拠ID | 資料 | 引用 |
| --- | --- | --- |
| EV-001 | [ISO/IEC/IEEE 29119-3:2021 - Software and systems engineering — Software testing — Part 3: Test documentation](https://www.iso.org/standard/79429.html) 目次 8.9 | 8.9 Actual results and test result／8.9.2 Actual results／8.9.3 Test result |
| EV-002 | [ISO/IEC/IEEE 29119-3:2021 - Software and systems engineering — Software testing — Part 3: Test documentation](https://www.iso.org/standard/79429.html) 目次 8.10 | 8.10 Test execution log／8.10.2 Unique identifier／8.10.3 Date/time／8.10.4 Description／8.10.5 Impact |
| EV-003 | [ISTQB Glossary](https://glossary.istqb.org/ja_JP/search?term=%E3%83%86%E3%82%B9%E3%83%88%E7%B5%90%E6%9E%9C%E8%A8%98%E9%8C%B2&exact_matches_first=true) “テスト結果記録” | テスト実行の詳細を時系列的に記録したもの。 |
| EV-004 | [JIS X 0171:2020 システム及びソフトウェア技術―ライフサイクルにおける情報項目の内容（ドキュメンテーション） \| 日本規格協会](https://webdesk.jsa.or.jp/books/W11M0090/index/?bunsyo_id=JIS%20X%200171%3A2020) 9.1 | 記録は，次の要素を含まなければならない。／記録の日付，記録された日付，及び状況／範囲／対象又はカテゴリ／発行組織／参照／本体／一意な記録識別名 |
| EV-005 | [ISO/IEC/IEEE 29119-3:2021 - Software and systems engineering — Software testing — Part 3: Test documentation](https://www.iso.org/standard/79429.html) 3.22 | test result: indication of whether or not a specific test case has passed or failed |
| EV-006 | [ISTQB Glossary](https://glossary.istqb.org/ja_JP/search?term=%E5%AE%9F%E9%9A%9B%E3%81%AE%E7%B5%90%E6%9E%9C&exact_matches_first=true) “実際の結果” | コンポーネントやシステムをテストしたときに、生じた／観察された振る舞い。 |
| EV-007 | [テストケースの書き方を項目別に解説！【作成例・テンプレート付き】\| Qbook](https://www.qbook.jp/column/1794.html) 1 | なお、テスト文書には上記項目のほかに「結果判定」「実行日」「実行者」といった結果情報も記載することが一般的です。これらは「テストログ」と呼ばれますが、本記事ではテストケースとは別のものとして扱います。 |
| EV-008 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 5.4 | テストアイテム（テスト対象の個々の部分）を含むすべての構成アイテムを一意に識別して、バージョンコントロール行い、変更の追跡を行い、他の構成アイテムと関連付けをして、テストプロセス全体を通してトレーサビリティを維持できる。 |
| EV-009 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 5.5 | テスト対象およびテスト環境の特定 |
| EV-010 | [テストケースの書き方を項目別に解説！【作成例・テンプレート付き】\| Qbook](https://www.qbook.jp/column/1794.html) 2 | テストで使ったアカウント情報や申し送り事項、不具合票の番号など、テスト実行結果を後から確認する際に必要な情報を記載しましょう。 |
| EV-011 | [テストケースの書き方を項目別に解説！【作成例・テンプレート付き】\| Qbook](https://www.qbook.jp/column/1794.html) 3-4 | 具体的には、各テストケースに関連する仕様書や設計書、エビデンスなどのパスやリンクを添えると良いでしょう。 |
-->
