# ソフトウェアアーキテクチャ設計書及びソフトウェア詳細設計書作成ガイドライン

## 1 はじめに

### 1.1 目的

本書は、ソフトウェアアーキテクチャ設計書及びソフトウェア詳細設計書の作成方法を示し、ソフトウェア要求仕様書で定義された要求の実現方法を、実装及びテストに使える水準で記録することを目的とする。<!-- EV-001 -->

### 1.2 範囲

本書は、ソフトウェアアーキテクチャ設計書及びソフトウェア詳細設計書の作成方法について規定する。

注記 責務の分け方、依存関係などの設計の規則は、[ソフトウェア設計ガイドライン](../software/software-design-guidelines.md)による。本書は、その規則に従って決めた内容を文書に記載する方法を扱う。

## 2 文書の構成

### 2.1 文書の体系

ソフトウェアの設計では、[表1](#table-1)の文書を作成する。

<a id="table-1"></a>表1−ソフトウェアの設計で作成する文書

| 文書 | 記載する内容 | 作成する単位 |
| --- | --- | --- |
| [ソフトウェアアーキテクチャ設計書](../../templates/documentation/software-architecture-design.md) | システム構成、ソフトウェア構成、インターフェース、処理シーケンス、処理フロー、状態遷移、制御方式、データ、例外一覧及び性能見積もり | ソフトウェア<!-- EV-001、EV-002 --> |
| [ソフトウェア詳細設計書](../../templates/documentation/software-detailed-design.md) | コンポーネント構成、詳細処理、状態管理、リソース定義、ハードウェア制御方法、システム初期化処理、共通定義、構成要素間インターフェース及びメモリ使用量 | コンポーネント<!-- EV-003、EV-004 --> |

ソフトウェアアーキテクチャ設計書は、UI仕様書、画面設計書及びAPI仕様書とともに、基本設計の成果物に当たる。ソフトウェア詳細設計書は、詳細設計の成果物に当たる。基本設計は外部設計、詳細設計は内部設計と呼ぶこともある。<!-- EV-005、EV-006、EV-007 -->

### 2.2 用語及び定義

設計書で用いる主な用語及び定義は、[表2](#table-2)による。

<a id="table-2"></a>表2−用語及び定義

| 用語 | 定義 |
| --- | --- |
| コンポーネント | ソフトウェアを構成する機能の単位。構成要素で構成する。<!-- EV-008 --> |
| 構成要素 | コンポーネントを構成するプログラムの最小の単位。<br>例 コンパイルの単位、テストの単位<!-- EV-008 --> |

ユニットテストでは、ソフトウェア詳細設計書の構成要素をテストの対象とする。<!-- EV-009 -->

### 2.3 他の文書との分担

設計書と他の文書とは、次のように分担する。

- [ソフトウェア要求仕様書](../../templates/documentation/software-requirements-specification.md)には、要件を記載する。設計書には要件を繰り返さず、コンポーネントに割り付けた要件の識別子を記載する。<!-- EV-010 -->
- 外部に提供するAPIの詳細は、[API仕様書](../../templates/documentation/api-specification.md)に記載する。ソフトウェアアーキテクチャ設計書のインターフェースには、API仕様書へのリンクを示す。
- ユーザーインターフェースは、[UI仕様書](../../templates/documentation/ui-specification.md)及び[画面設計書](../../templates/documentation/screen-design-document.md)に記載し、設計書には記載しない。<!-- EV-011 -->
- 利害関係者の関心事ごとに、設計をビューに分けて記述する必要がある場合は、[ソフトウェア設計記述書](../../templates/documentation/software-design-description.md)を用いる。<!-- EV-012 -->

### 2.4 識別子

設計書で用いる識別子は、[表3](#table-3)による。識別子は、要件、設計及びテストケースの間で、同じ設計の対象を一意に指すために使う。<!-- EV-013、EV-014 -->

<a id="table-3"></a>表3−識別子

| 対象 | 形式 |
| --- | --- |
| コンポーネント | `CMP-<連番>` |
| インターフェース | `IF-<連番>` |
| 構成要素 | `ELM-<コンポーネント>-<連番>` |

`<コンポーネント>`は、コンポーネントIDから`CMP-`を除いた部分を表す。

### 2.5 文書番号及びファイル名

設計書の文書番号及びファイル名は、[リファレンス文書作成ガイドライン](reference-guidelines.md)の[8 文書番号及びファイル名](reference-guidelines.md#8-文書番号及びファイル名)による。

## 3 ソフトウェアアーキテクチャ設計書

### 3.1 役割

ソフトウェアアーキテクチャ設計書は、ソフトウェア要求仕様書の要件の実現方法を、ソフトウェア構成、インターフェース、処理シーケンス、処理フロー、制御方式及びデータとして記載する。性能見積もりは、設計の妥当性を示し、仕様の変更及び障害への対処に用いるために記載する。<!-- EV-001、EV-015 -->

### 3.2 記載する項目

ソフトウェアアーキテクチャ設計書には、[表4](#table-4)の項目を記載する。記載先には、[ソフトウェアアーキテクチャ設計書のテンプレート](../../templates/documentation/software-architecture-design.md)の章番号及び見出しを示す。

<a id="table-4"></a>表4−ソフトウェアアーキテクチャ設計書に記載する項目

| 項目 | 内容 | 記載先 |
| --- | --- | --- |
| システム構成 | ハードウェアを含めたシステム全体の構成、ソフトウェアの位置付け、並びにOS、言語、ハードウェア、性能及び稼働環境の条件。システム、業務、ハードウェア、ソフトウェア、ネットワークなどの視点から、システム全体を俯瞰できるようにする。 | [2 システム構成](../../templates/documentation/software-architecture-design.md#2-システム構成)<!-- EV-016、EV-017、EV-018 --> |
| 構成図 | サブシステム構成、機能分割などの、コンポーネントの位置及び関係を示す図 | [3.1 構成図](../../templates/documentation/software-architecture-design.md#31-構成図)<!-- EV-019、EV-020 --> |
| コンポーネント一覧 | コンポーネントID、名称、基本機能、動作形態、上位要件及びソフトウェア詳細設計書へのリンク。動作形態には、常駐、非常駐、定期実行などを記載する。 | [3.2 コンポーネント一覧](../../templates/documentation/software-architecture-design.md#32-コンポーネント一覧)<!-- EV-021、EV-022、EV-010 --> |
| インターフェース | コンポーネント間のインターフェースごとの、インターフェースID、名称、提供元、利用元、呼び出し手順、パラメーター及び復帰情報 | [4 インターフェース](../../templates/documentation/software-architecture-design.md#4-インターフェース)<!-- EV-023 --> |
| 処理シーケンス | 信号、コマンド、データなどの検知、制御、変換、処理、通知及び格納を、ケースごとに示す処理シーケンス図 | [5 処理シーケンス](../../templates/documentation/software-architecture-design.md#5-処理シーケンス)<!-- EV-024 --> |
| 処理フロー | データフロー及び制御フローを含む、ソフトウェアの実行の流れを示す図。データ及びその流れと各コンポーネントとの関係が分かるようにする。バッチ処理は、ジョブフローとして記載する。 | [6 処理フロー](../../templates/documentation/software-architecture-design.md#6-処理フロー)<!-- EV-025、EV-026、EV-027 --> |
| 状態遷移 | コンポーネント内部及びコンポーネント間の状態の定義及び状態遷移 | [7 状態遷移](../../templates/documentation/software-architecture-design.md#7-状態遷移)<!-- EV-028 --> |
| 制御方式 | リカバリ方式、性能実現方式、多言語対応、ソフトウェアの更新方式、障害調査データ取得方式などの、ソフトウェア全体に適用する制御方式 | [8 制御方式](../../templates/documentation/software-architecture-design.md#8-制御方式)<!-- EV-029 --> |
| データモデル | データベース、ファイル、テーブルなどの全てのデータと、データ間の関連を示すER図 | [9.1 データモデル](../../templates/documentation/software-architecture-design.md#91-データモデル)<!-- EV-030、EV-031、EV-032 --> |
| データ一覧 | データごとの、種類、マスターデータなどの分類、使用目的及び排他制御 | [9.2 データ一覧](../../templates/documentation/software-architecture-design.md#92-データ一覧)<!-- EV-033、EV-034、EV-035 --> |
| データ項目 | コードを含む全てのデータ項目の意味 | [9.3 データ項目](../../templates/documentation/software-architecture-design.md#93-データ項目)<!-- EV-033 --> |
| CRUD | データとコンポーネントとの組み合わせごとの、生成、参照、更新及び削除の対応 | [9.4 CRUD](../../templates/documentation/software-architecture-design.md#94-crud)<!-- EV-036、EV-034 --> |
| 例外一覧 | 異常及び例外のコード、メッセージ、意味及び対策 | [10 例外一覧](../../templates/documentation/software-architecture-design.md#10-例外一覧)<!-- EV-037 --> |
| 性能見積もり | 必要な性能、対象条件及び処理シーケンス、見積もり、並びに各処理要素の見積もりの根拠 | [11 性能見積もり](../../templates/documentation/software-architecture-design.md#11-性能見積もり)<!-- EV-038、EV-039 --> |

### 3.3 コンポーネントの分け方

コンポーネントは、ソフトウェア詳細設計を担当者に割り振ることができる粒度まで分ける。<!-- EV-040 -->

コンポーネントを分けるときは、保守性、開発効率、テストの効率、信頼性、拡張性及び安全性を考慮する。責務の分け方は、[ソフトウェア設計ガイドライン](../software/software-design-guidelines.md)の[2 責務の分離](../software/software-design-guidelines.md#2-責務の分離)による。<!-- EV-041 -->

### 3.4 性能の見積もり

性能は、最悪条件で見積もる。性能に大きく影響する処理要素は、実測に基づくデータを参考にして見積もる。<!-- EV-042 -->

## 4 ソフトウェア詳細設計書

### 4.1 役割

ソフトウェア詳細設計書は、コンポーネントの構成要素、各構成要素の処理及び構成要素間のインターフェースを、実装できる水準で記載する。<!-- EV-003 -->

### 4.2 記載する項目

ソフトウェア詳細設計書には、[表5](#table-5)の項目を記載する。記載先には、[ソフトウェア詳細設計書のテンプレート](../../templates/documentation/software-detailed-design.md)の章番号及び見出しを示す。

<a id="table-5"></a>表5−ソフトウェア詳細設計書に記載する項目

| 項目 | 内容 | 記載先 |
| --- | --- | --- |
| 構成要素一覧 | 構成要素ID、名称及び機能概要 | [2.1 構成要素一覧](../../templates/documentation/software-detailed-design.md#21-構成要素一覧)<!-- EV-043 --> |
| 構成図 | 構成要素、並びに起動方法、インターフェースの概要などの構成要素間の相互関係を示す図 | [2.2 構成図](../../templates/documentation/software-detailed-design.md#22-構成図)<!-- EV-043 --> |
| 詳細処理 | 構成要素ごとの、引数、戻り値、処理内容及び制約事項 | [3 詳細処理](../../templates/documentation/software-detailed-design.md#3-詳細処理)<!-- EV-044 --> |
| 状態管理 | 状態とイベントとの組み合わせごとの遷移先を示す状態遷移表 | [4 状態管理](../../templates/documentation/software-detailed-design.md#4-状態管理)<!-- EV-045 --> |
| リソース定義 | 共通に使用するリソースの名称、用途、構造、値とその意味、サイズ、並びに取得及び解放の方法 | [5 リソース定義](../../templates/documentation/software-detailed-design.md#5-リソース定義)<!-- EV-046 --> |
| ハードウェア制御方法 | ハードウェアごとの、書き込み及び読み出しの方法、設定値、アドレス又はポート番号、並びに制約事項 | [6 ハードウェア制御方法](../../templates/documentation/software-detailed-design.md#6-ハードウェア制御方法)<!-- EV-047 --> |
| システム初期化処理 | ハードウェア及びソフトウェアを初期化する順序、対象、並びに初期化の方法及び初期値 | [7 システム初期化処理](../../templates/documentation/software-detailed-design.md#7-システム初期化処理)<!-- EV-048 --> |
| 共通定義 | エラー値、コンパイル条件、リソースのサイズなどの、共通に使用する値 | [8 共通定義](../../templates/documentation/software-detailed-design.md#8-共通定義)<!-- EV-049 --> |
| 構成要素間インターフェース | 構成要素間の相互作用を時系列に示すシーケンス図、並びにインターフェースごとの呼び出し方法、結果、データ形式及び制約事項 | [9 構成要素間インターフェース](../../templates/documentation/software-detailed-design.md#9-構成要素間インターフェース)<!-- EV-050、EV-051 --> |
| メモリ使用量 | メモリ種別ごとの、構成要素又はリソースごとの使用量 | [10 メモリ使用量](../../templates/documentation/software-detailed-design.md#10-メモリ使用量)<!-- EV-052 --> |

### 4.3 構成要素の分け方

構成要素は、実装、コンパイル及びユニットテストを実施する最小の単位まで分ける。<!-- EV-053 -->

## 5 確認

設計書を作成したときは、[表6](#table-6)の観点で内容を確認する。

<a id="table-6"></a>表6−設計書を確認する観点

| 文書 | 確認する観点 |
| --- | --- |
| ソフトウェアアーキテクチャ設計書 | コンポーネントの機能、コンポーネントの集合としての振る舞い、及びコンポーネント間のインターフェースが明確で妥当であること。<br>ソフトウェア詳細設計ができる水準まで具体化されていること。<br>ソフトウェア要求仕様書の要件との間でトレーサビリティが取れていること。<!-- EV-054 --> |
| ソフトウェア詳細設計書 | 構成要素の切り分けが正しく、各構成要素の処理内容が明確であること。<br>構成要素間のインターフェースの情報が整合していること。<br>コンポーネントと構成要素との間で一貫性があること。<br>実装に必要な情報が漏れなく記載されていること。<!-- EV-055 --> |

## 参考文献

| 本書の章 | 参考文献 | 概要 |
| --- | --- | --- |
| 1章<br>2章<br>3章<br>4章<br>5章 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) | ソフトウェアアーキテクチャ設計及びソフトウェア詳細設計の作業、並びにそれらの設計書の記載項目の例を示す、IPAのガイド。 |
| 2章 | [JSTQB-SyllabusFoundation_Version2018.J03](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_Version2018.J03.pdf) | JSTQB認定テスト技術者資格のFoundation Levelのシラバス。 |
| 2章<br>3章 | [JIS X 0166:2021 システム及びソフトウェア技術―ライフサイクルプロセス―要求エンジニアリング \| 日本規格協会](https://webdesk.jsa.or.jp/books/W11M0090/index/?bunsyo_id=JIS%20X%200166%3A2021) | 要求エンジニアリングのプロセス及び情報項目を定めた日本産業規格。 |
| 2章 | [IEEE 1016-2009 - Systems Design](https://standards.ieee.org/ieee/1016/4502/) | ソフトウェア設計記述の情報内容及び構成を定めるIEEEの規格。 |
| 2章<br>3章 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) | デジタル庁が政府情報システムの整備及び管理の実務の手順及び留意点を示した実践ガイドブック。基本設計書の構成例を示す。 |
| 2章 | [JIS X 0170:2025 システム及びソフトウェア技術－システムライフサイクルプロセス \| 日本規格協会](https://webdesk.jsa.or.jp/books/W11M0090/index/?bunsyo_id=JIS%20X%200170%3A2025) | システムのライフサイクルプロセスを定めた日本産業規格。 |
| 2章 | [ユースケーステストとシナリオテストの違いとユースケースの記述方法\| Qbook](https://www.qbook.jp/column/722.html) | ユースケースの記載項目を説明する、バルテスの記事。 |
| 3章 | [JIS X 0171:2020 システム及びソフトウェア技術―ライフサイクルにおける情報項目の内容（ドキュメンテーション） \| 日本規格協会](https://webdesk.jsa.or.jp/books/W11M0090/index/?bunsyo_id=JIS%20X%200171%3A2020) | ライフサイクルで作成する情報項目の内容を定めた日本産業規格。 |

<!--
根拠表

根拠IDは、本文の文末及び表の行末に記載したIDに対応する。箇条書きの項目は“／”で区切って示す。

| 根拠ID | 資料 | 引用 |
| --- | --- | --- |
| EV-001 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP2.1 | ソフトウェア要求仕様書で定義された要求の実現方法（ソフトウェア・アーキテクチャ）を検討し、ソフトウェア・アーキテクチャ設計書としてまとめる。 |
| EV-002 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW205） | ソフトウェア・アーキテクチャ設計書には、ソフトウェア・アーキテクチャ設計の作業で検討した、要求事項の実現方法（ソフトウェア構成、制御方式など）を記載します。 |
| EV-003 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW305） | ソフトウェア詳細設計書には、ソフトウェア詳細設計の作業で検討した、プログラムユニットの構成、詳細処理およびプログラムユニット間のインタフェースなどを実装可能なレベルで記載します。 |
| EV-004 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP3.1 | 機能ユニット詳細設計書の作成 |
| EV-005 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第7章 Step.2 2 E | 基本設計工程は、発注者から示される要件内容を理解し、実際のシステムの設計に落とし込む、という発注者―事業者間のインタフェースとなる工程になります。 |
| EV-006 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第7章 Step.2 2 E 表7-5 2-1 | 機能・画面・帳票一覧／分割された機能を一覧として記載。また関連する機能と対応させた画面・帳票を一覧形式で記載 |
| EV-007 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第7章 Step.1 1 C 表7-1 | なお、工程の名称は、事業者によって呼び方が異なります。／（表7-1の標準ガイドラインの定義と各社の工程）基本設計：外部設計、基本設計／詳細設計：内部設計、詳細設計 |
| EV-008 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 1 | 機能ユニットは、組込みソフトウェアを構成する機能の単位です。機能ユニットは、プログラムユニットで構成されます。／プログラムユニットは、機能ユニットを構成するプログラムの最小単位（たとえばコンパイルやテストの単位）です。 |
| EV-009 | [JSTQB-SyllabusFoundation_Version2018.J03](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_Version2018.J03.pdf) 2.2.1 | コンポーネントテストでテストベースとして使用できる作業成果物の例：詳細設計／コード／データモデル／コンポーネント仕様 |
| EV-010 | [JIS X 0166:2021 システム及びソフトウェア技術―ライフサイクルプロセス―要求エンジニアリング \| 日本規格協会](https://webdesk.jsa.or.jp/books/W11M0090/index/?bunsyo_id=JIS%20X%200166%3A2021) 9.5.8 | ソフトウェア要求事項をソフトウェア要素に配分する。／機能とソフトウェア要素との間の相互参照表を用いて，配分を要約することが望ましい。 |
| EV-011 | [IEEE 1016-2009 - Systems Design](https://standards.ieee.org/ieee/1016/4502/) 5.8 | NOTE—User interfaces are addressed separately. |
| EV-012 | [JIS X 0170:2025 システム及びソフトウェア技術－システムライフサイクルプロセス \| 日本規格協会](https://webdesk.jsa.or.jp/books/W11M0090/index/?bunsyo_id=JIS%20X%200170%3A2025) 4.1.7、4.1.8 | 特定の，システムに対する関心事の観点から，システムのアーキテクチャを表現している作業成果物／特定の，システムに対する関心事を枠組みに収めるために，アーキテクチャビューを構築し，解釈し，用いるための規約を確立している作業成果物 |
| EV-013 | [ユースケーステストとシナリオテストの違いとユースケースの記述方法\| Qbook](https://www.qbook.jp/column/722.html) ユースケースの記述方法 | ユースケースを一意に決められるIDを記載します。組織やプロジェクト等の規則に従い管理できるIDにします。 |
| EV-014 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP2 2.2.1 | ③ソフトウェア要求との対応（トレーサビリティ）が取れているか確認する |
| EV-015 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP2 2.1.6 | 設計の妥当性を示す資料（性能見積もり、資源使用量見積もり、制御方式等）、およびどのような観点で設計したか（設計方針）を別資料で残すと、仕様変更、トラブル対処時に有効である。 |
| EV-016 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW205） | ハードウェアを含めたシステム全体の構成とソフトウェアの位置づけ、およびソフトウェアを取り巻く関係/条件を記載する。 |
| EV-017 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第7章 Step.2 2 E 表7-5 1-1 | システム全体図／システム、業務、Ｈ／Ｗ，Ｓ／Ｗ，Ｎ／Ｗ等の各々視点から全体俯瞰する資料 |
| EV-018 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP2 2.1.1 | ・ソフトウェア作成条件（使用OS、言語など）／・ハードウェア条件（割込み方式など）／・性能条件、稼動環境など |
| EV-019 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP2 2.1.2 | 機能ユニットの位置 / 関係が分かる構成図（機能ユニット関連図）を作成する。 |
| EV-020 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第7章 Step.2 2 E 表7-5 1-3 | 機能分割／サブシステム構成、機能分割、処理方式など基本的な設計の考え方を記載 |
| EV-021 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW205） | ソフトウェアを構成する機能ユニットの名称/基本機能/動作形態／（動作形態とは、タスク/非タスク、タスクプライオリティ、システム空間動作/ユーザ空間動作、常駐/非常駐 共通関数、保守用など） |
| EV-022 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第5章 Step.5 1 注記 | バッチ処理とは、データの処理を即時実行（オンライン処理）せず、「10 分ごと」や「毎日午前０時」などのあらかじめ決められたタイミングでまとめて実行する処理のこと。 |
| EV-023 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP2 2.1.4 | ③機能ユニット間インタフェースを設計する／呼び出し手順、パラメータ、復帰情報等を設計する。 |
| EV-024 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW205） | 機能ユニット間の処理シーケンス図等を利用し、信号、コマンド、データ等の検知、制御、変換、処理、通知、格納等を、ケースごとに記載する。 |
| EV-025 | [JIS X 0171:2020 システム及びソフトウェア技術―ライフサイクルにおける情報項目の内容（ドキュメンテーション） \| 日本規格協会](https://webdesk.jsa.or.jp/books/W11M0090/index/?bunsyo_id=JIS%20X%200171%3A2020) 10.76 | ソフトウェア設計記述は，一つ以上のシステム，サブシステム，ソフトウェア品目，又は他のシステム構成部品，及びそれらのインタフェースの特性を示す。／データフロー及び制御フローを含めた実行の概念 |
| EV-026 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第7章 Step.2 2 E 表7-5 1-2 | データの流れと機能構成／データ及びその流れとそれぞれの機能との関係全体を記載 |
| EV-027 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第7章 Step.2 2 E 表7-5 2-2 | 画面・帳票フロー／バッチの場合はジョブフローとして記載 |
| EV-028 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP2 2.1.3 | 各機能ユニット内部および機能ユニット間の状態定義、状態遷移を明確化 |
| EV-029 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW205） | ・リカバリ方式：エラー発生から再立ち上げまでの制御の流れ／・性能実現方式：要求される機器性能を実現する並行処理制御／・他国語対応：複数の外国語に対応するための変化方式／・出荷後のソフトウェアアップデート方式：フィールド出荷後のソフトウェア更新方式／・障害調査データ取得方式：動作トレースなどの格納から取得/解析までの流れなど |
| EV-030 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第7章 Step.2 2 E | データに関する設計・定義事項が一元的に漏れなく記載されるようになっているか |
| EV-031 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第7章 Step.2 2 E 表7-5 3-1 | データモデル／要件定義で作成した概念レベルのモデルを詳細化。全てのデータ（データベース、ファイル、テーブル等）を関連づけて記載 |
| EV-032 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第5章 Step.5 1 D 表5-7 | データモデル／画面や帳票などに含まれる情報を抜き出して、意味のある単位（識別キー）ごとにまとめた情報の集合体である「データ」と、他のデータとの関連を 1 枚に表現した図で、ER（Entity Relationship）図という表記法で記述します。 |
| EV-033 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第7章 Step.2 2 E 表7-5 3-2 | データベース、ファイル、テーブルなどのデータに関する説明（マスターデータ等の分類、標準化レベル等も記載）／全てのデータ項目（コード含む）の意味定義も記載 |
| EV-034 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW205） | 共通データなどシステム全体で共通に扱うデータの使用目的、更新/参照元などを記載する。 |
| EV-035 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP2 2.1.4 | 排他的処理が必要な共通データについては更新 / 参照元を明確化する。 |
| EV-036 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第7章 Step.2 2 E 表7-5 3-3 | CRUD／データと機能の処理別マトリックス。データの生成から更新、参照、消滅までのライフサイクルを記載 |
| EV-037 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW205） | 異常/例外時のコード、メッセージ、意味、対策などを一覧表として記載する。 |
| EV-038 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW205） | 定量的に性能を見積もる。／・必要性能/時間：ｘｘ(ms)／・性能実現方式：対象条件とその処理シーケンス／・各処理時間見積もり：各処理要素の見積もりおよび根拠 |
| EV-039 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP2 2.1.5 | 性能条件、メモリ量条件を検討し、性能、メモリ使用量を見積もる。 |
| EV-040 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP2 2.1.2 | ソフトウェア・アーキテクチャ設計では、各ソフトウェア詳細設計担当者に割り振れるレベルまで機能ユニットを詳細化する。 |
| EV-041 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP2 2.1.2 | 保守性、開発効率、テスト効率性、信頼性、拡張性、安全性を考慮する。 |
| EV-042 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP2 2.1.5 | 正確で、最悪条件での性能を見積もるようにする。／・クリティカルな要素は実測に基づくデータを参考にする |
| EV-043 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW305） | 全プログラムユニットの名称と機能概要を一覧化する。／・プログラムユニット間の相互関係（起動方法、インタフェース概要など） |
| EV-044 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW305） | ・プログラムユニット名／・引数／・戻り値／・処理内容（ハードウェア制御方法、タイミング、エラー処理、利用するOSシステムコールや汎用ライブラリの引数値、高速化が必要な場合はその条件と手法など）／・制約事項（処理時間、割り込みなど） |
| EV-045 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW305） | ソフトウェアの状態と、その状態がイベントを起因として遷移する状態を記載する（状態遷移表）。 |
| EV-046 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW305） | 共通に使用するリソース（メモリ、DBなど）の詳細内容を記載する。／・リソース名／・用途／・構造／・値とその意味／・サイズ／・取得・解放 |
| EV-047 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW305） | ・ハードウェアへの書き込み/読み出し方法／・設定値／・アドレス/ポート番号／・制約事項（順序、禁止事項など） |
| EV-048 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW305） | ハードウェアおよびソフトウェアの初期化方法を記載する。／・初期化する順序 |
| EV-049 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW305） | ・エラー値／・コンパイル条件／・リソースのサイズ（メモリ、DBなど） |
| EV-050 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW305） | プログラムユニット間の相互作用を時系列に表す。 |
| EV-051 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW305） | ・呼び出し方法（値、意味）／・結果（値、意味）／・データフォーマット（構造、値、意味、サイズ）／・制約事項 |
| EV-052 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW305） | メモリ種別ごとに使用量を記載する。使用量が分析できるように、各ユニットやリソースごとに記載することが望ましい。 |
| EV-053 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP3 3.1.1 | プログラムユニットは、実装・コンパイルおよび単体テストを実施する最小レベルまで分割する。 |
| EV-054 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP2 2.2.1 | ・機能ユニットの機能の明確性・妥当性／・機能ユニットの集合として振る舞いの明確性・妥当性／・機能ユニット間のインタフェースの明確性・妥当性／・具体化レベルと詳細設計の実現可能性／③ソフトウェア要求との対応（トレーサビリティ）が取れているか確認する |
| EV-055 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP3 3.2.1 | 個々のユニットの切り分けの正しさ、および各ユニットの処理内容の明確さ／ユニット間のインタフェース情報の整合性／機能ユニットとプログラムユニット間の一貫性／実装に必要な情報は漏れなくソフトウェア詳細設計書に記載されているか |
-->
