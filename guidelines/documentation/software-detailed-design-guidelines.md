# ソフトウェア詳細設計書作成ガイドライン

## 1 はじめに

### 1.1 目的

本書は、ソフトウェア詳細設計書の作成方法を示し、コンポーネントの実現方法を、実装及びテストに使える水準で記録することを目的とする。<!-- EV-001 -->

### 1.2 範囲

本書は、ソフトウェア詳細設計書の作成方法について規定する。

注記 責務の分け方、依存関係などの設計の規則は、[ソフトウェア設計ガイドライン](../software/software-design-guidelines.md)による。本書は、その規則に従って決めた内容を文書に記載する方法を扱う。

## 2 文書の構成

### 2.1 文書の位置付け

ソフトウェア詳細設計書は、コンポーネントごとに作成する。<!-- EV-001、EV-002 -->

ソフトウェア詳細設計書は、詳細設計の成果物に当たる。詳細設計は、内部設計と呼ぶこともある。<!-- EV-003 -->

### 2.2 用語及び定義

本書で用いる主な用語及び定義は、[表1](#table-1)による。

<a id="table-1"></a>表1−用語及び定義

| 用語 | 定義 |
| --- | --- |
| コンポーネント | ソフトウェアを構成する機能の単位。構成要素で構成する。<!-- EV-004 --> |
| 構成要素 | コンポーネントを構成するプログラムの最小の単位。<br>例 テストの単位<!-- EV-004 --> |

ユニットテストでは、ソフトウェア詳細設計書の構成要素をテストの対象とする。<!-- EV-005 -->

### 2.3 他の文書との分担

ソフトウェア詳細設計書と他の文書とは、次のように分担する。

- コンポーネントの構成、コンポーネント間のAPI、論理データモデル及びデータ項目は、基本設計の設計書に記載する。ソフトウェア詳細設計書では、それらを識別子又は名称で参照する。
- 外部に提供するAPIの詳細は、[API仕様書](../../templates/documentation/api-specification.md)に記載する。構成要素が他の構成要素又は他のコンポーネントに提供するAPIのうち、API仕様書に記載しないものは、ソフトウェア詳細設計書の内部APIに記載する。

### 2.4 識別子

ソフトウェア詳細設計書で用いる識別子は、[表2](#table-2)による。識別子は、要件、設計及びテストケースの間で、同じ設計の対象を一意に指すために使う。<!-- EV-006、EV-007 -->

<a id="table-2"></a>表2−識別子

| 対象 | 形式 |
| --- | --- |
| 構成要素 | `ELM-<コンポーネント>-<連番>` |

`<コンポーネント>`は、構成要素が属するコンポーネントを表す。

### 2.5 文書番号及びファイル名

ソフトウェア詳細設計書の文書番号及びファイル名は、[リファレンス文書作成ガイドライン](reference-guidelines.md)の[8 文書番号及びファイル名](reference-guidelines.md#8-文書番号及びファイル名)による。

## 3 記載する項目

### 3.1 役割

ソフトウェア詳細設計書は、コンポーネントの構成要素、処理及び内部APIを、実装できる水準で記載する。<!-- EV-001 -->

### 3.2 記載する項目

ソフトウェア詳細設計書には、[表3](#table-3)の項目を記載する。記載先には、[ソフトウェア詳細設計書のテンプレート](../../templates/documentation/software-detailed-design.md)の章番号及び見出しを示す。該当しない章、節及び項は削除し、以降の番号を繰り上げる。

<a id="table-3"></a>表3−ソフトウェア詳細設計書に記載する項目

| 項目 | 内容 | 記載先 |
| --- | --- | --- |
| 構成要素一覧 | 構成要素ID、名称及び機能概要 | [2.1 構成要素一覧](../../templates/documentation/software-detailed-design.md#21-構成要素一覧)<!-- EV-008 --> |
| 構成図 | 構成要素、並びに起動方法、インターフェースの概要などの構成要素間の相互関係をUMLで示す図 | [2.2 構成図](../../templates/documentation/software-detailed-design.md#22-構成図)<!-- EV-008 --> |
| 詳細処理 | 処理ごとの、概要、前提条件、処理フロー、異常時処理、制約事項及びUMLのシーケンス図。処理フローには、起動契機、手順を実行する構成要素、入力のチェック及び編集の方法、データベース、ファイル、画面などとの入出力、並びに呼び出す内部APIを含める。 | [3 詳細処理](../../templates/documentation/software-detailed-design.md#3-詳細処理)<!-- EV-009、EV-010、EV-011、EV-012、EV-013 --> |
| 初期化処理 | 詳細処理と同じ項目で記載する、ソフトウェア又はコンポーネントの起動時又は生成時の初期化。処理フローには、初期化する順序、対象、並びに初期化の方法及び初期値を記載する。 | [3.1 初期化処理](../../templates/documentation/software-detailed-design.md#31-初期化処理)<!-- EV-014 --> |
| 状態管理 | 状態とイベントとの組み合わせごとの遷移先を示す状態遷移表又はUMLの状態マシン図 | [4 状態管理](../../templates/documentation/software-detailed-design.md#4-状態管理)<!-- EV-015 --> |
| データ永続化 | データベース、ファイル、端末内のストレージなどに永続化するデータの、使用するデータストアの機能及び制約を考慮した物理的な設計。データストアの種類ごとに節を設け、使わない種類の節は削除する。 | [5 データ永続化](../../templates/documentation/software-detailed-design.md#5-データ永続化)<!-- EV-016、EV-017 --> |
| テーブル | リレーショナルデータベースのテーブルごとの、列、データ項目、データ型及び制約。非正規化するテーブルはその理由を、パーティショニングするテーブルはパーティションキー及び分割の方法を記載する。 | [5.1 テーブル](../../templates/documentation/software-detailed-design.md#51-テーブル)<!-- EV-018、EV-019、EV-020 --> |
| ドキュメント | ドキュメントデータベースのコレクションごとの、フィールドのパス、データ項目、データ型、必須及び制約、並びに関連するデータを埋め込むか参照するか | [5.2 ドキュメント](../../templates/documentation/software-detailed-design.md#52-ドキュメント)<!-- EV-021、EV-022 --> |
| キーと値 | キーと値で格納するストアごとの、キー又はキーの形式、データ項目、値のデータ型及び有効期限 | [5.3 キーと値](../../templates/documentation/software-detailed-design.md#53-キーと値)<!-- EV-023、EV-024 --> |
| ファイル | ファイルごとの、格納場所、形式及び文字コード、並びに項目、データ項目、データ型及び制約 | [5.4 ファイル](../../templates/documentation/software-detailed-design.md#54-ファイル)<!-- EV-025 --> |
| インデックス | インデックスごとの、テーブル又はコレクション、列又はフィールド、及びアクセス経路 | [5.5 インデックス](../../templates/documentation/software-detailed-design.md#55-インデックス)<!-- EV-026 --> |
| データ操作 | 構成要素ごとの、テーブル、コレクションなどに対するSQL、クエリなどのデータ操作及びトランザクションの範囲 | [5.6 データ操作](../../templates/documentation/software-detailed-design.md#56-データ操作)<!-- EV-027 --> |
| 共通定義 | エラー値、ビルドの条件、リソースのサイズなどの、プログラムの中で複数の構成要素が共通に使用する値 | [6 共通定義](../../templates/documentation/software-detailed-design.md#6-共通定義)<!-- EV-028 --> |
| 内部API（関数） | 構成要素が関数として提供するAPIごとの、概要、前提条件、関数の宣言、入力、出力、エラー及び制約事項 | [7 内部API（関数）](../../templates/documentation/software-detailed-design.md#7-内部api関数)<!-- EV-029、EV-030、EV-031、EV-032、EV-033 --> |
| 内部API（REST） | 構成要素がHTTPで提供するAPIごとの、概要、前提条件、パス、リクエスト、レスポンス、エラー及び制約事項 | [8 内部API（REST）](../../templates/documentation/software-detailed-design.md#8-内部apirest)<!-- EV-029、EV-034、EV-035 --> |
| 内部API（gRPC） | 構成要素がgRPCで提供するメソッドごとの、概要、前提条件、メソッド、リクエスト、レスポンス、エラー及び制約事項 | [9 内部API（gRPC）](../../templates/documentation/software-detailed-design.md#9-内部apigrpc)<!-- EV-029、EV-036、EV-037 --> |
| 内部API（メッセージ） | 構成要素がメッセージで通知するAPIごとの、概要、前提条件、宛先、メッセージ、エラー及び制約事項 | [10 内部API（メッセージ）](../../templates/documentation/software-detailed-design.md#10-内部apiメッセージ)<!-- EV-029、EV-038、EV-039、EV-040 --> |

### 3.3 詳細処理及び内部APIの項の構成

詳細処理の各節には、初期化処理を含めて、同じ項を同じ順序で設ける。内部APIは呼び出し方式ごとに章を分け、各章の節には、概要、前提条件、呼び出し方法、入力、出力、エラー及び制約事項に当たる項を、この順に設ける。呼び出し方法、入力及び出力に当たる項の名称は、呼び出し方式に合わせる。メッセージのように出力がない呼び出し方式では、出力に当たる項を設けない。該当しない項は削除し、使わない呼び出し方式の章は削除する。パラメーターの表は、[API仕様書作成ガイドライン](api-specification-guidelines.md)の[3.7 パラメーターの記載項目](api-specification-guidelines.md#37-パラメーターの記載項目)と同じ列及び記法とする。

内部APIのエラーの対処には、呼び出し元が再試行してよいかどうかを含める。再試行してよいのは、再試行しても副作用が増えない場合とする。<!-- EV-041 -->

### 3.4 構成要素の分け方

構成要素は、実装及びユニットテストを実施する最小の単位まで分ける。<!-- EV-042 -->

## 4 確認

ソフトウェア詳細設計書を作成したときは、[表4](#table-4)の観点で内容を確認する。

<a id="table-4"></a>表4−ソフトウェア詳細設計書を確認する観点

| 確認する観点 |
| --- |
| 構成要素の切り分けが正しく、各構成要素の処理内容が明確であること。<br>構成要素間のインターフェースの情報が整合していること。<br>コンポーネントと構成要素との間で一貫性があること。<br>実装に必要な情報が漏れなく記載されていること。<!-- EV-043 --> |

## 参考文献

| 本書の章 | 参考文献 | 概要 |
| --- | --- | --- |
| 3章 | [PostgreSQL: Documentation: 5.13. Table Partitioning](https://www.postgresql.org/docs/current/ddl-partitioning.html) | テーブルのパーティショニングを説明するPostgreSQLの文書。 |
| 3章 | [MongoDBでのデータモデリング - データベース マニュアル - MongoDB Docs](https://www.mongodb.com/ja-jp/docs/manual/data-modeling/) | ドキュメントデータベースで、関連するデータを埋め込むか参照するかを説明するMongoDBの文書。 |
| 3章 | [JSONスキーマ検証の指定 - データベース マニュアル - MongoDBドキュメント](https://www.mongodb.com/ja-jp/docs/manual/core/schema-validation/specify-json-schema/) | コレクションのフィールドの型及び必須を指定する方法を説明するMongoDBの文書。 |
| 3章 | [EXPIRE \| Redis](https://redis.io/docs/latest/commands/expire/) | キーに有効期限を設定するRedisのコマンドの説明。 |
| 3章 | [DataStore \| Android Developers](https://developer.android.com/topic/libraries/architecture/datastore) | 端末内にキーと値を保存するAndroidのライブラリの説明。 |
| 1章<br>2章<br>3章<br>4章 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) | ソフトウェアアーキテクチャ設計及びソフトウェア詳細設計の作業、並びにそれらの設計書の記載項目の例を示す、IPAのガイド。 |
| 2章 | [JSTQB-SyllabusFoundation_Version2018.J03](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_Version2018.J03.pdf) | JSTQB認定テスト技術者資格のFoundation Levelのシラバス。 |
| 2章<br>3章 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) | デジタル庁が政府情報システムの整備及び管理の実務の手順及び留意点を示した実践ガイドブック。設計工程の名称及びデータモデルの種類を示す。 |
| 2章 | [ユースケーステストとシナリオテストの違いとユースケースの記述方法\| Qbook](https://www.qbook.jp/column/722.html) | ユースケースの記載項目を説明する、バルテスの記事。 |
| 3章 | [データベーススペシャリスト試験（レベル4）シラバス](https://www.ipa.go.jp/shiken/syllabus/nq6ept00000014bm-att/syllabus_db_ver4_1.pdf) | IPAの情報処理技術者試験のうち、データベーススペシャリスト試験で問う知識及び技能を示したシラバス。 |
| 3章 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) | 外部インタフェース一覧、外部インタフェース項目説明及び外部インタフェース処理説明の定義を示す、IPAのガイド。 |
| 3章 | [Introduction](https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap01.html) | 関数の仕様の記載項目を示す、POSIX.1-2024のシステムインターフェースの章。 |
| 3章 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) | 関数の引数、戻り値、事前条件、事後条件などを記述するDoxygenのコマンドの説明。 |
| 3章 | [man-pages(7) - Linux manual page](https://man7.org/linux/man-pages/man7/man-pages.7.html) | Linuxのマニュアルページの節の構成を定めた規約。 |
| 3章 | [Making retries safe with idempotent APIs](https://aws.amazon.com/jp/builders-library/making-retries-safe-with-idempotent-APIs/) | 再試行しても副作用が増えないAPIの設計を説明する、Amazon Builders' Libraryの記事。 |
| 3章 | [Invoke - AWS Lambda](https://docs.aws.amazon.com/ja_jp/lambda/latest/api/API_Invoke.html) | リクエストの構文、パラメーター、レスポンス、エラーなどを示す、AWS LambdaのAPIリファレンスのページ。 |
| 3章 | [Microsoft Graph のエラー応答とリソースの種類 - Microsoft Graph \| Microsoft Learn](https://learn.microsoft.com/ja-jp/graph/errors) | 返す可能性のあるHTTPステータスコードの一覧を示す、Microsoft Graphのエラーの説明。 |
| 3章 | [Core concepts, architecture and lifecycle \| gRPC](https://grpc.io/docs/what-is-grpc/core-concepts/) | gRPCのサービス定義、RPCの種類、デッドライン及びメタデータを説明する、gRPCの公式文書。 |
| 3章 | [Status Codes \| gRPC](https://grpc.io/docs/guides/status-codes/) | RPCが返すステータスコードの一覧を示す、gRPCの公式文書。 |
| 3章 | [3.0.0 \| AsyncAPI Initiative for event-driven APIs](https://www.asyncapi.com/docs/reference/specification/v3.0.0) | メッセージで通信するAPIのチャネル、メッセージ及び操作の記述方法を定めた、AsyncAPI仕様。 |
| 3章 | [Amazon SQS でのデッドレターキューの使用 - Amazon Simple Queue Service](https://docs.aws.amazon.com/ja_jp/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html) | 処理できなかったメッセージを移すデッドレターキューを説明する、Amazon SQSの開発者ガイドのページ。 |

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
| EV-009 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW305） | ・プログラムユニット名／・引数／・戻り値／・処理内容（タイミング、エラー処理、利用するOSシステムコールや汎用ライブラリの引数値、高速化が必要な場合はその条件と手法など）／・制約事項（処理時間など） |
| EV-010 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第7章 Step.2 2 E 表7-5 2-3 | 各機能別処理内容／機能毎の処理概要、入出力（データベース、ファイル、画面、帳票など）関連図、チェック／編集要領など定型標準フォームに記載 |
| EV-011 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) \pre | Starts a paragraph where the precondition of an entity can be described. |
| EV-012 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 4.2 | 処理説明（例外条件）／例外が発生した場合の対応や、回復手順などの概要を記述する。 |
| EV-013 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW305） | プログラムユニット間の相互作用を時系列に表す。 |
| EV-014 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW305） | ハードウェアおよびソフトウェアの初期化方法を記載する。／・初期化する順序 |
| EV-015 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW305） | ソフトウェアの状態と、その状態がイベントを起因として遷移する状態を記載する（状態遷移表）。 |
| EV-016 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第5章 Step.5 1 D 表5-7 | データモデルには「概念データモデル」「論理データモデル」「物理データモデル」の 3 種が存在します |
| EV-017 | [データベーススペシャリスト試験（レベル4）シラバス](https://www.ipa.go.jp/shiken/syllabus/nq6ept00000014bm-att/syllabus_db_ver4_1.pdf) 4-2 | (4) ターゲットRDBMSの機能や制約を考慮の上，物理データベース設計を行う。また，必要ディスク容量の計算や，ロック制御方式の設定を行う。 |
| EV-018 | [データベーススペシャリスト試験（レベル4）シラバス](https://www.ipa.go.jp/shiken/syllabus/nq6ept00000014bm-att/syllabus_db_ver4_1.pdf) 4-2、4-3 | ・ 列の設計／・ データタイプの選定に関する知識／・ インテグリティ制約を実装する能力 |
| EV-019 | [データベーススペシャリスト試験（レベル4）シラバス](https://www.ipa.go.jp/shiken/syllabus/nq6ept00000014bm-att/syllabus_db_ver4_1.pdf) 4-2 | ・ テーブルの区分化設計／・ テーブルの非正規化，アクセス経路の選定，インデックスの選定／(6) 代替データベース，複数ディスクへの分散，データの格納順序，障害対策などを考慮して，データベースの物理的な配置を決定する。 |
| EV-020 | [PostgreSQL: Documentation: 5.13. Table Partitioning](https://www.postgresql.org/docs/current/ddl-partitioning.html) | Partitioning refers to splitting what is logically one large table into smaller physical pieces. |
| EV-021 | [MongoDBでのデータモデリング - データベース マニュアル - MongoDB Docs](https://www.mongodb.com/ja-jp/docs/manual/data-modeling/) | MongoDBでは、データを埋め込みまたは参照することで関係をモデル化できます。 |
| EV-022 | [JSONスキーマ検証の指定 - データベース マニュアル - MongoDBドキュメント](https://www.mongodb.com/ja-jp/docs/manual/core/schema-validation/specify-json-schema/) | JSON schema を使用して、人間が判読できる形式でフィールドの検証ルールを指定します。 |
| EV-023 | [EXPIRE \| Redis](https://redis.io/docs/latest/commands/expire/) | Set a timeout on `key`. After the timeout has expired, the key will automatically be deleted. |
| EV-024 | [DataStore \| Android Developers](https://developer.android.com/topic/libraries/architecture/datastore) | The Preferences DataStore implementation uses the DataStore and Preferences classes to persist key-value pairs to disk. |
| EV-025 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第5章 | やり取りするデータだけでなく、物理的なインタフェース、プロトコル、フロー図、文字コード、データフォーマット、取り扱う値の範囲、通信の速度等について、可能な限り詳細に記載する。 |
| EV-026 | [データベーススペシャリスト試験（レベル4）シラバス](https://www.ipa.go.jp/shiken/syllabus/nq6ept00000014bm-att/syllabus_db_ver4_1.pdf) 4-2、4-3 | ・ テーブルの非正規化，アクセス経路の選定，インデックスの選定／データベース定義→テーブル定義→インデックス定義→ビュー定義→アクセス権限定義 |
| EV-027 | [データベーススペシャリスト試験（レベル4）シラバス](https://www.ipa.go.jp/shiken/syllabus/nq6ept00000014bm-att/syllabus_db_ver4_1.pdf) 4-2 | (1) トランザクションの特性を分析し，データの利用要件を詳細に定義する。／・ データ操作を設計する能力（SQLを設計し，ユーティリティを活用する能力，データ分析に統計処理を適用する能力） |
| EV-028 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW305） | ・エラー値／・コンパイル条件／・リソースのサイズ（メモリ、DBなど） |
| EV-029 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW305） | ・呼び出し方法（値、意味）／・結果（値、意味）／・データフォーマット（構造、値、意味、サイズ）／・制約事項 |
| EV-030 | [Introduction](https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap01.html) Format of Entries | This section describes the functionality of the function or header. |
| EV-031 | [Introduction](https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap01.html) Format of Entries | This section summarizes the use of the entry being described. If it is necessary to include a header to use this function, the names of such headers are shown |
| EV-032 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) \param | The \param command has an optional attribute, <dir>, specifying the direction of the parameter. Possible values are "[in]", "[out]", and "[in,out]"; |
| EV-033 | [man-pages(7) - Linux manual page](https://man7.org/linux/man-pages/man7/man-pages.7.html) Sections within a manual page | NAME／LIBRARY／SYNOPSIS／CONFIGURATION／DESCRIPTION／OPTIONS／PARAMETERS／EXIT STATUS／RETURN VALUE／ERRORS |
| EV-034 | [Invoke - AWS Lambda](https://docs.aws.amazon.com/ja_jp/lambda/latest/api/API_Invoke.html) | リクエストの構文／URI リクエストパラメータ／リクエストボディ／レスポンスの構文／レスポンス要素／エラー |
| EV-035 | [Microsoft Graph のエラー応答とリソースの種類 - Microsoft Graph \| Microsoft Learn](https://learn.microsoft.com/ja-jp/graph/errors) HTTP 状態コード | 次の表は、返される可能性のある HTTP ステータス コードの一覧とその説明を示します。 |
| EV-036 | [Core concepts, architecture and lifecycle \| gRPC](https://grpc.io/docs/what-is-grpc/core-concepts/) Service definition | gRPC lets you define four kinds of service method:／Unary RPCs where the client sends a single request to the server and gets a single response back／Server streaming RPCs where the client sends a request to the server and gets a stream to read a sequence of messages／Client streaming RPCs where the client writes a sequence of messages and sends them to the server／Bidirectional streaming RPCs where both sides send a sequence of messages using a read-write stream. |
| EV-037 | [Status Codes \| gRPC](https://grpc.io/docs/guides/status-codes/) Overview | All RPCs will result in a `status` being returned to the client. |
| EV-038 | [3.0.0 \| AsyncAPI Initiative for event-driven APIs](https://www.asyncapi.com/docs/reference/specification/v3.0.0) Channel Object | The address is typically the "topic name", "routing key", "event type", or "path". |
| EV-039 | [3.0.0 \| AsyncAPI Initiative for event-driven APIs](https://www.asyncapi.com/docs/reference/specification/v3.0.0) Message | A message MAY contain a payload and MAY also contain headers. |
| EV-040 | [Amazon SQS でのデッドレターキューの使用 - Amazon Simple Queue Service](https://docs.aws.amazon.com/ja_jp/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html) | Amazon SQS は、デッドレターキュー (DLQ) をサポートしています。これは、正常に処理されなかったメッセージをソースキューから送信する先のターゲットキューとなります。／`maxReceiveCount` は、メッセージがデッドレターキューに移動するまでに、コンシューマがソースキューからメッセージを受信できる回数です。 |
| EV-041 | [Making retries safe with idempotent APIs](https://aws.amazon.com/jp/builders-library/making-retries-safe-with-idempotent-APIs/) Reducing client complexity with idempotent API design | An idempotent operation is one where a request can be retransmitted or retried with no additional side effects |
| EV-042 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP3 3.1.1 | プログラムユニットは、実装・コンパイルおよび単体テストを実施する最小レベルまで分割する。 |
| EV-043 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP3 3.2.1 | 個々のユニットの切り分けの正しさ、および各ユニットの処理内容の明確さ／ユニット間のインタフェース情報の整合性／機能ユニットとプログラムユニット間の一貫性／実装に必要な情報は漏れなくソフトウェア詳細設計書に記載されているか |
-->
