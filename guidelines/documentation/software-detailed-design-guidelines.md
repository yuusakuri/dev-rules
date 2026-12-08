# ソフトウェア詳細設計書作成ガイドライン

## 1 はじめに

### 1.1 目的

本書は、ソフトウェア詳細設計書の作成方法を示し、ソフトウェアアーキテクチャ設計書で定めたコンポーネントの実現方法を、実装及びテストに使える水準で記録することを目的とする。<!-- EV-001 -->

### 1.2 範囲

本書は、ソフトウェア詳細設計書の作成方法について規定する。ソフトウェアアーキテクチャ設計書の作成方法は、[ソフトウェアアーキテクチャ設計書作成ガイドライン](software-architecture-design-guidelines.md)による。

注記 責務の分け方、依存関係などの設計の規則は、[ソフトウェア設計ガイドライン](../software/software-design-guidelines.md)による。本書は、その規則に従って決めた内容を文書に記載する方法を扱う。

## 2 文書の構成

### 2.1 文書の位置付け

ソフトウェア詳細設計書は、ソフトウェアアーキテクチャ設計書で定めたコンポーネントごとに作成する。<!-- EV-001、EV-002 -->

ソフトウェア詳細設計書は、詳細設計の成果物に当たる。詳細設計は、内部設計と呼ぶこともある。<!-- EV-003 -->

ソフトウェアの設計で作成する文書の体系は、[ソフトウェアアーキテクチャ設計書作成ガイドライン](software-architecture-design-guidelines.md)の[2.1 文書の体系](software-architecture-design-guidelines.md#21-文書の体系)による。

### 2.2 用語及び定義

本書で用いる主な用語及び定義は、[表1](#table-1)による。

<a id="table-1"></a>表1−用語及び定義

| 用語 | 定義 |
| --- | --- |
| コンポーネント | ソフトウェアを構成する機能の単位。構成要素で構成する。<!-- EV-004 --> |
| 構成要素 | コンポーネントを構成するプログラムの最小の単位。<br>例 コンパイルの単位、テストの単位<!-- EV-004 --> |

ユニットテストでは、ソフトウェア詳細設計書の構成要素をテストの対象とする。<!-- EV-005 -->

### 2.3 他の文書との分担

ソフトウェア詳細設計書と他の文書とは、次のように分担する。

- コンポーネントの構成、コンポーネント間のインターフェース、データモデル及びデータ項目は、[ソフトウェアアーキテクチャ設計書](../../templates/documentation/software-architecture-design.md)に記載する。ソフトウェア詳細設計書では、それらを識別子又は名称で参照する。
- 外部に提供するAPIの詳細は、[API仕様書](../../templates/documentation/api-specification.md)に記載する。

### 2.4 識別子

ソフトウェア詳細設計書で用いる識別子は、[表2](#table-2)による。識別子は、要件、設計及びテストケースの間で、同じ設計の対象を一意に指すために使う。<!-- EV-006、EV-007 -->

<a id="table-2"></a>表2−識別子

| 対象 | 形式 |
| --- | --- |
| 構成要素 | `ELM-<コンポーネント>-<連番>` |

`<コンポーネント>`は、コンポーネントIDから`CMP-`を除いた部分を表す。コンポーネントIDの形式は、[ソフトウェアアーキテクチャ設計書作成ガイドライン](software-architecture-design-guidelines.md)の[2.4 識別子](software-architecture-design-guidelines.md#24-識別子)による。

### 2.5 文書番号及びファイル名

ソフトウェア詳細設計書の文書番号及びファイル名は、[リファレンス文書作成ガイドライン](reference-guidelines.md)の[8 文書番号及びファイル名](reference-guidelines.md#8-文書番号及びファイル名)による。

## 3 記載する項目

### 3.1 役割

ソフトウェア詳細設計書は、コンポーネントの構成要素、各構成要素の処理及び構成要素間のインターフェースを、実装できる水準で記載する。<!-- EV-001 -->

### 3.2 記載する項目

ソフトウェア詳細設計書には、[表3](#table-3)の項目を記載する。記載先には、[ソフトウェア詳細設計書のテンプレート](../../templates/documentation/software-detailed-design.md)の章番号及び見出しを示す。

<a id="table-3"></a>表3−ソフトウェア詳細設計書に記載する項目

| 項目 | 内容 | 記載先 |
| --- | --- | --- |
| 構成要素一覧 | 構成要素ID、名称及び機能概要 | [2.1 構成要素一覧](../../templates/documentation/software-detailed-design.md#21-構成要素一覧)<!-- EV-008 --> |
| 構成図 | 構成要素、並びに起動方法、インターフェースの概要などの構成要素間の相互関係を示す図 | [2.2 構成図](../../templates/documentation/software-detailed-design.md#22-構成図)<!-- EV-008 --> |
| 詳細処理 | 構成要素ごとの、引数、戻り値、処理内容及び制約事項 | [3 詳細処理](../../templates/documentation/software-detailed-design.md#3-詳細処理)<!-- EV-009 --> |
| 状態管理 | 状態とイベントとの組み合わせごとの遷移先を示す状態遷移表 | [4 状態管理](../../templates/documentation/software-detailed-design.md#4-状態管理)<!-- EV-010 --> |
| リソース定義 | 共通に使用するリソースの名称、用途、構造、値とその意味、サイズ、並びに取得及び解放の方法 | [5 リソース定義](../../templates/documentation/software-detailed-design.md#5-リソース定義)<!-- EV-011 --> |
| 物理データモデル | データベースを扱うコンポーネントの、RDBMSの機能及び制約を考慮した物理データベースの設計 | [6 物理データモデル](../../templates/documentation/software-detailed-design.md#6-物理データモデル)<!-- EV-012、EV-013 --> |
| テーブル定義 | テーブルごとの、列、データ項目、データ型及びインテグリティ制約 | [6.1 テーブル定義](../../templates/documentation/software-detailed-design.md#61-テーブル定義)<!-- EV-014 --> |
| インデックス | インデックスごとの、テーブル、列及びアクセス経路 | [6.2 インデックス](../../templates/documentation/software-detailed-design.md#62-インデックス)<!-- EV-015 --> |
| 区分化及び配置 | テーブルの区分化、非正規化、必要ディスク容量及びデータベースの物理的な配置 | [6.3 区分化及び配置](../../templates/documentation/software-detailed-design.md#63-区分化及び配置)<!-- EV-016、EV-013 --> |
| データ操作 | 構成要素ごとの、テーブルに対するSQLなどのデータ操作及びトランザクションの範囲 | [6.4 データ操作](../../templates/documentation/software-detailed-design.md#64-データ操作)<!-- EV-017 --> |
| ハードウェア制御方法 | ハードウェアごとの、書き込み及び読み出しの方法、設定値、アドレス又はポート番号、並びに制約事項 | [7 ハードウェア制御方法](../../templates/documentation/software-detailed-design.md#7-ハードウェア制御方法)<!-- EV-018 --> |
| システム初期化処理 | ハードウェア及びソフトウェアを初期化する順序、対象、並びに初期化の方法及び初期値 | [8 システム初期化処理](../../templates/documentation/software-detailed-design.md#8-システム初期化処理)<!-- EV-019 --> |
| 共通定義 | エラー値、コンパイル条件、リソースのサイズなどの、共通に使用する値 | [9 共通定義](../../templates/documentation/software-detailed-design.md#9-共通定義)<!-- EV-020 --> |
| 構成要素間インターフェース | 処理ごとに構成要素間の相互作用を時系列に示す処理シーケンス図、並びにインターフェースごとの呼び出し方法、結果、データ形式及び制約事項 | [10 構成要素間インターフェース](../../templates/documentation/software-detailed-design.md#10-構成要素間インターフェース)<!-- EV-021、EV-022 --> |
| メモリ使用量 | メモリ種別ごとの、構成要素又はリソースごとの使用量 | [11 メモリ使用量](../../templates/documentation/software-detailed-design.md#11-メモリ使用量)<!-- EV-023 --> |

### 3.3 構成要素の分け方

構成要素は、実装、コンパイル及びユニットテストを実施する最小の単位まで分ける。<!-- EV-024 -->

## 4 確認

ソフトウェア詳細設計書を作成したときは、[表4](#table-4)の観点で内容を確認する。

<a id="table-4"></a>表4−ソフトウェア詳細設計書を確認する観点

| 確認する観点 |
| --- |
| 構成要素の切り分けが正しく、各構成要素の処理内容が明確であること。<br>構成要素間のインターフェースの情報が整合していること。<br>コンポーネントと構成要素との間で一貫性があること。<br>実装に必要な情報が漏れなく記載されていること。<!-- EV-025 --> |

## 参考文献

| 本書の章 | 参考文献 | 概要 |
| --- | --- | --- |
| 1章<br>2章<br>3章<br>4章 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) | ソフトウェアアーキテクチャ設計及びソフトウェア詳細設計の作業、並びにそれらの設計書の記載項目の例を示す、IPAのガイド。 |
| 2章 | [JSTQB-SyllabusFoundation_Version2018.J03](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_Version2018.J03.pdf) | JSTQB認定テスト技術者資格のFoundation Levelのシラバス。 |
| 2章<br>3章 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) | デジタル庁が政府情報システムの整備及び管理の実務の手順及び留意点を示した実践ガイドブック。設計工程の名称及びデータモデルの種類を示す。 |
| 2章 | [ユースケーステストとシナリオテストの違いとユースケースの記述方法\| Qbook](https://www.qbook.jp/column/722.html) | ユースケースの記載項目を説明する、バルテスの記事。 |
| 3章 | [データベーススペシャリスト試験（レベル4）シラバス](https://www.ipa.go.jp/shiken/syllabus/nq6ept00000014bm-att/syllabus_db_ver4_1.pdf) | IPAの情報処理技術者試験のうち、データベーススペシャリスト試験で問う知識及び技能を示したシラバス。 |

<!--
根拠表

根拠IDは、本文の文末及び表の行末に記載したIDに対応する。箇条書きの項目は“／”で区切って示す。

| EV-001 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW305） | ソフトウェア詳細設計書には、ソフトウェア詳細設計の作業で検討した、プログラムユニットの構成、詳細処理およびプログラムユニット間のインタフェースなどを実装可能なレベルで記載します。 |
| EV-002 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP3.1 | 機能ユニット詳細設計書の作成 |
| EV-003 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第7章 Step.1 1 C 表7-1 | なお、工程の名称は、事業者によって呼び方が異なります。／（表7-1の標準ガイドラインの定義と各社の工程）基本設計：外部設計、基本設計／詳細設計：内部設計、詳細設計 |
| EV-004 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 1 | 機能ユニットは、組込みソフトウェアを構成する機能の単位です。機能ユニットは、プログラムユニットで構成されます。／プログラムユニットは、機能ユニットを構成するプログラムの最小単位（たとえばコンパイルやテストの単位）です。 |
| EV-005 | [JSTQB-SyllabusFoundation_Version2018.J03](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_Version2018.J03.pdf) 2.2.1 | コンポーネントテストでテストベースとして使用できる作業成果物の例：詳細設計／コード／データモデル／コンポーネント仕様 |
| EV-006 | [ユースケーステストとシナリオテストの違いとユースケースの記述方法\| Qbook](https://www.qbook.jp/column/722.html) ユースケースの記述方法 | ユースケースを一意に決められるIDを記載します。組織やプロジェクト等の規則に従い管理できるIDにします。 |
| EV-007 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP2 2.2.1 | ③ソフトウェア要求との対応（トレーサビリティ）が取れているか確認する |
| EV-008 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW305） | 全プログラムユニットの名称と機能概要を一覧化する。／・プログラムユニット間の相互関係（起動方法、インタフェース概要など） |
| EV-009 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW305） | ・プログラムユニット名／・引数／・戻り値／・処理内容（ハードウェア制御方法、タイミング、エラー処理、利用するOSシステムコールや汎用ライブラリの引数値、高速化が必要な場合はその条件と手法など）／・制約事項（処理時間、割り込みなど） |
| EV-010 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW305） | ソフトウェアの状態と、その状態がイベントを起因として遷移する状態を記載する（状態遷移表）。 |
| EV-011 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW305） | 共通に使用するリソース（メモリ、DBなど）の詳細内容を記載する。／・リソース名／・用途／・構造／・値とその意味／・サイズ／・取得・解放 |
| EV-012 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第5章 Step.5 1 D 表5-7 | データモデルには「概念データモデル」「論理データモデル」「物理データモデル」の 3 種が存在します |
| EV-013 | [データベーススペシャリスト試験（レベル4）シラバス](https://www.ipa.go.jp/shiken/syllabus/nq6ept00000014bm-att/syllabus_db_ver4_1.pdf) 4-2 | (4) ターゲットRDBMSの機能や制約を考慮の上，物理データベース設計を行う。また，必要ディスク容量の計算や，ロック制御方式の設定を行う。 |
| EV-014 | [データベーススペシャリスト試験（レベル4）シラバス](https://www.ipa.go.jp/shiken/syllabus/nq6ept00000014bm-att/syllabus_db_ver4_1.pdf) 4-2、4-3 | ・ 列の設計／・ データタイプの選定に関する知識／・ インテグリティ制約を実装する能力 |
| EV-015 | [データベーススペシャリスト試験（レベル4）シラバス](https://www.ipa.go.jp/shiken/syllabus/nq6ept00000014bm-att/syllabus_db_ver4_1.pdf) 4-2、4-3 | ・ テーブルの非正規化，アクセス経路の選定，インデックスの選定／データベース定義→テーブル定義→インデックス定義→ビュー定義→アクセス権限定義 |
| EV-016 | [データベーススペシャリスト試験（レベル4）シラバス](https://www.ipa.go.jp/shiken/syllabus/nq6ept00000014bm-att/syllabus_db_ver4_1.pdf) 4-2 | ・ テーブルの区分化設計／・ テーブルの非正規化，アクセス経路の選定，インデックスの選定／(6) 代替データベース，複数ディスクへの分散，データの格納順序，障害対策などを考慮して，データベースの物理的な配置を決定する。 |
| EV-017 | [データベーススペシャリスト試験（レベル4）シラバス](https://www.ipa.go.jp/shiken/syllabus/nq6ept00000014bm-att/syllabus_db_ver4_1.pdf) 4-2 | (1) トランザクションの特性を分析し，データの利用要件を詳細に定義する。／・ データ操作を設計する能力（SQLを設計し，ユーティリティを活用する能力，データ分析に統計処理を適用する能力） |
| EV-018 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW305） | ・ハードウェアへの書き込み/読み出し方法／・設定値／・アドレス/ポート番号／・制約事項（順序、禁止事項など） |
| EV-019 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW305） | ハードウェアおよびソフトウェアの初期化方法を記載する。／・初期化する順序 |
| EV-020 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW305） | ・エラー値／・コンパイル条件／・リソースのサイズ（メモリ、DBなど） |
| EV-021 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW305） | プログラムユニット間の相互作用を時系列に表す。 |
| EV-022 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW305） | ・呼び出し方法（値、意味）／・結果（値、意味）／・データフォーマット（構造、値、意味、サイズ）／・制約事項 |
| EV-023 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW305） | メモリ種別ごとに使用量を記載する。使用量が分析できるように、各ユニットやリソースごとに記載することが望ましい。 |
| EV-024 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP3 3.1.1 | プログラムユニットは、実装・コンパイルおよび単体テストを実施する最小レベルまで分割する。 |
| EV-025 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP3 3.2.1 | 個々のユニットの切り分けの正しさ、および各ユニットの処理内容の明確さ／ユニット間のインタフェース情報の整合性／機能ユニットとプログラムユニット間の一貫性／実装に必要な情報は漏れなくソフトウェア詳細設計書に記載されているか |
-->
