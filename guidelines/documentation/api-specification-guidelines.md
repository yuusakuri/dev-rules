# API仕様書作成ガイドライン

## 1 はじめに

### 1.1 目的

本書は、API仕様書の作成方法を示し、APIの設計者、実装者、利用者及びテスト担当者の間で拘束力をもつ契約として、APIを記述できるようにすることを目的とする。<!-- EV-001 -->

### 1.2 範囲

本書は、プログラム、ソフトウェア部品又は外部システムに機能を提供するAPIの、仕様書の作成方法について規定する。OS、ライブラリの関数、メッセージング及びWebサービスを含む、あらゆる種類のAPIに適用する。<!-- EV-002 -->

### 1.3 用語及び定義

本書で用いる主な用語及び定義は、[表1](#table-1)による。

<a id="table-1"></a>表1−用語及び定義

| 用語 | 定義 |
| --- | --- |
| 操作 | APIが提供する呼び出しの単位。関数、メソッド、HTTPのエンドポイント、RPC、メッセージなどをいう。 |
| 契約ファイル | APIの宣言及び仕様を、機械で処理できる形式で定義したファイル。 |
| スレッドセーフ | 複数のスレッドから同時に呼び出しても、データ競合が起きない性質。<!-- EV-003 --> |
| 再入可能 | 実行の途中で割り込まれ、同じ操作が再び実行されても、正しく動作する性質。<!-- EV-004 --> |
| 非同期シグナル安全 | シグナルハンドラーから制限なく呼び出せる性質。<!-- EV-005 --> |

## 2 文書の構成

### 2.1 API仕様書及び契約ファイル

APIの仕様は、API仕様書及び契約ファイルに記載する。API仕様書は、[API仕様書のテンプレート](../../templates/documentation/api-specification.md)を用いて作成する。

契約ファイルは、ソースコードの実装を読まなくても、人及びプログラムがAPIの機能を理解できるように記述する。<!-- EV-006、EV-007 -->

API仕様書には、契約ファイルでは表せない、処理説明、業務上の制約及び設計判断の理由を記載する。契約ファイルにある項目は、API仕様書に写さず、契約ファイルの定義を参照する。<!-- EV-008 -->

### 2.2 契約ファイルの形式

代表的な契約ファイル（インターフェース定義言語又はスキーマの定義）を[表2](#table-2)に示す。<!-- EV-009 -->

<a id="table-2"></a>表2−代表的な契約ファイル

| 方式 | 契約ファイル |
| --- | --- |
| 関数呼び出し | プログラミング言語の宣言及びDoxygen、Javadocなどのドキュメンテーションコメントを記載した、ヘッダーファイルなどのソースコード<!-- EV-010、EV-011、EV-012 --> |
| HTTP | OpenAPIの記述。ファイルの名前は、`openapi.yaml`又は`openapi.json`とする。<!-- EV-006、EV-013 --> |
| メッセージ駆動 | AsyncAPIの記述。ファイルの名前は、`asyncapi.yaml`又は`asyncapi.json`とする。<!-- EV-014、EV-015 --> |
| gRPC | Protocol Buffersの定義<!-- EV-016 --> |
| GraphQL | 型システム定義言語による定義<!-- EV-017、EV-018 --> |

### 2.3 他の文書との関係

外部システムとの間のAPIの一覧は、[ソフトウェア要求仕様書](../../templates/documentation/software-requirements-specification.md)の[3.1 外部インターフェース](../../templates/documentation/software-requirements-specification.md#31-外部インターフェース)に記載する。API仕様書には、各APIの詳細を[表3](#table-3)のように記載する。<!-- EV-019、EV-020、EV-021 -->

<a id="table-3"></a>表3−外部インターフェースの記載先

| 記載内容 | 記載先 |
| --- | --- |
| インターフェースの一覧 | ソフトウェア要求仕様書の外部インターフェース<!-- EV-019 --> |
| データ項目 | 契約ファイルのスキーマ又は型の定義<!-- EV-020 --> |
| 処理説明 | API仕様書の処理説明<!-- EV-021、EV-008 --> |

[ソフトウェアアーキテクチャ設計書](../../templates/documentation/software-architecture-design.md)の[4 インターフェース](../../templates/documentation/software-architecture-design.md#4-インターフェース)には、ソフトウェア要求仕様書に記載していない外部及び内部のインターフェースを記載する。インターフェースの詳細は、API仕様書を参照する。<!-- EV-022、EV-009 -->

## 3 記載する項目

### 3.1 API全体の記載項目

APIの方式によって該当しない項目は、“−”とする。

API全体に共通する事項は、[表4](#table-4)の項目で記載する。<!-- EV-023 -->

<a id="table-4"></a>表4−API全体の記載項目

| 項目 | 内容 |
| --- | --- |
| 目的 | APIが提供する機能の概要 |
| 接続先相手 | APIと関連するプログラム、ソフトウェア部品又は外部システムを識別する名称<!-- EV-019、EV-024 --> |
| 接続方式 | APIが具体的にどのような仕組みで実現されるかの方式の説明（関数呼び出し、通信プロトコルなど）<!-- EV-002、EV-023、EV-025 --> |
| 契約ファイル | 契約ファイルへのリンク |
| サーバー | 試験環境、本番環境などの環境ごとの、APIが提供されるサーバーのURL及び説明<!-- EV-026、EV-027 --> |
| データ形式 | JSON、バイナリなどのデータの形式及び文字コード<!-- EV-023 --> |
| 認証方式 | APIキー、OAuthなどの認証方式<!-- EV-028、EV-029 --> |
| 利用制限 | 単位時間当たりの呼び出しの回数、データの大きさなどの上限、及び上限を超えた場合の応答<!-- EV-030 --> |
| バージョン | APIのバージョン<!-- EV-007、EV-031 --> |
| 問い合わせ窓口 | 問い合わせ窓口のメールアドレス、URLなど。問い合わせ時に示す必要があるリクエストIDなどの情報も記載する。<!-- EV-032、EV-033、EV-034 --> |
| 利用規約 | 利用規約、ライセンスなどへのリンク<!-- EV-035、EV-036 --> |
| データ更新頻度 | APIで提供するデータを更新する頻度<!-- EV-037 --> |

APIの一覧は、[表5](#table-5)の項目で記載する。<!-- EV-019 -->

<a id="table-5"></a>表5−APIの一覧の項目

| 項目 | 内容 |
| --- | --- |
| ID | 操作を特定する識別子<!-- EV-038 --> |
| 名称 | 操作を特定する名称<!-- EV-039、EV-038 --> |
| 概要 | 操作の目的の要約<!-- EV-039 --> |
| 出力／入力の識別 | 関連するプログラム又はシステムとやりとりされる情報の方向（出力又は入力）<!-- EV-040 --> |
| 呼び出し方法 | 関数名、HTTPメソッドとパス、RPCのメソッド名、メッセージのチャネルなど<!-- EV-010 --> |

本APIから呼び出し元へ送るWebhookなどの通知も、出力の操作として記載する。通知を受け取った側が返す応答も記載する。<!-- EV-041 -->

### 3.2 処理説明の記載項目

APIを用いたデータのやりとりの方式について、その概要を処理ごとに[表6](#table-6)の項目で記載する。<!-- EV-021、EV-008 -->

<a id="table-6"></a>表6−処理説明の記載項目

| 項目 | 内容 |
| --- | --- |
| 事前条件 | 当該処理の事前処理の概要<!-- EV-042 --> |
| 本処理 | 主処理の概要。データのやりとりに必要な手順及び内容を明確にする。<!-- EV-043、EV-008 --> |
| 終了条件 | 当該処理の終了処理の概要<!-- EV-044 --> |
| 例外条件 | 例外が発生した場合の対応、回復手順などの概要。タイムアウトなどで結果が不明な場合の、照会、取り消しなどの対処も含める。<!-- EV-045、EV-046 --> |

複数の操作を決められた順に呼び出す処理は、APIをどの順序で使うかが分かるように、呼び出し元、本API及び外部システムの間で操作を呼び出す順序をシーケンス図で示す。<!-- EV-047、EV-048 -->

### 3.3 状態遷移の記載項目

操作又は事象によって状態が変わるデータがある場合は、操作又は事象ごとに、[表7](#table-7)の項目を記載する。<!-- EV-049 -->

<a id="table-7"></a>表7−状態遷移の記載項目

| 項目 | 内容 |
| --- | --- |
| 操作又は事象 | 状態を変える操作、又は有効期限の超過などの事象 |
| 実施前の状態 | 操作又は事象の前の状態 |
| 実施後の状態 | 操作又は事象の後の状態 |
| 通知 | 状態が変わったときに呼び出し元へ送る通知 |

### 3.4 操作ごとの記載項目

操作ごとに、[表8](#table-8)の項目を記載する。契約ファイルの記法で書ける項目は、契約ファイルに記載する。入力及び出力の各データ項目は、[3.5 データ項目の記載項目](#35-データ項目の記載項目)の属性で記載する。<!-- EV-050、EV-039、EV-010、EV-051、EV-052、EV-053 -->

<a id="table-8"></a>表8−操作ごとの記載項目

| 項目 | 内容 |
| --- | --- |
| 名称 | 操作の名称及び目的の要約<!-- EV-039 --> |
| 構文 | 関数の宣言、HTTPメソッドとパスなどの呼び出しの形式。利用に必要なヘッダーファイル、ライブラリなども記載する。<!-- EV-010 --> |
| 説明 | 操作が提供する機能<!-- EV-051 --> |
| 入力 | 引数、パラメーター又は要求の本文。入力と出力とを兼ねる引数も含める。<!-- EV-050、EV-011、EV-054 --> |
| 出力 | 戻り値、出力引数又は応答の本文、及びその形式。入力と出力とを兼ねる引数も含める。<!-- EV-050、EV-052、EV-012、EV-054、EV-055 --> |
| エラー | エラーごとのエラーコード、例外又はステータスコード、その発生条件、及び発生した場合の対応<!-- EV-050、EV-053、EV-056、EV-008 --> |
| 事前条件 | 呼び出す前に成り立っている必要がある条件<!-- EV-057 --> |
| 事後条件 | 呼び出しの後に成り立つ条件。データの変更などの副作用を含む。<!-- EV-058 --> |
| 必要な権限 | 操作を呼び出すために必要な権限<!-- EV-059 --> |
| 並行性 | スレッドセーフ、再入可能又は非同期シグナル安全であるか、同期か非同期か、処理の完了まで待つかなどの、並行して呼び出す場合の性質。割り込み処理から呼び出せるかどうかも含める。<!-- EV-003、EV-004、EV-005、EV-060 --> |
| 処理タイミング | データの送り出し又は受け取りが、どのような処理タイミングで実行されるかの説明（周期、頻度、順序、応答時間など）<!-- EV-061、EV-062 --> |
| タイムアウト | 呼び出し側が設定するタイムアウトの推奨値、及びタイムアウトした場合の対処<!-- EV-063 --> |
| データ量 | 処理1回当たりに取り扱うデータ量<!-- EV-064 --> |
| 使用例 | 呼び出しのコード、又は要求及び応答の例<!-- EV-065、EV-066 --> |

### 3.5 データ項目の記載項目

入力及び出力のデータ項目には、[表9](#table-9)の属性を記載する。<!-- EV-067、EV-020 -->

<a id="table-9"></a>表9−データ項目の属性

| 属性 | 内容 |
| --- | --- |
| 項目名 | データ項目を特定するための名称<!-- EV-068 --> |
| 識別子 | 契約ファイル又はソースコードでの、フィールド名、引数名などの名前 |
| 位置 | クエリ、パス、ヘッダー、クッキー、本文などの、項目を置く場所<!-- EV-069、EV-070 --> |
| 階層レベル | データが階層構造をもつ場合の、項目の階層レベル<!-- EV-071 --> |
| 項目説明 | 当該APIでの使い方及び意味<!-- EV-067、EV-068 --> |
| 必須 | 必須、任意又は条件付きで必須（その条件）<!-- EV-072 --> |
| 型 | データ項目のデータ型（文字列、整数、真偽値、構造体など）<!-- EV-067、EV-050、EV-073 --> |
| 桁数 | 項目の桁数又はバイト数、及び可変長データか固定長データかの区別<!-- EV-074 --> |
| 繰り返し数 | データが繰り返される場合の、その繰り返し回数<!-- EV-068 --> |
| 既定値 | 省略した場合に使われる値 |
| 値域 | 許容する値の範囲、列挙する値、形式及び単位。値がないこと（null）を許す場合は、その旨も記載する。<!-- EV-067、EV-050、EV-023 --> |

## 4 互換性及びバージョン

APIのバージョンは、メジャー、マイナー及びパッチの3つの数で表す。互換性のない変更ではメジャーバージョンを、後方互換性のある機能の追加ではマイナーバージョンを、後方互換性のある不具合の修正ではパッチバージョンを上げる。<!-- EV-031 -->

操作、フィールドなどの追加は、同じメジャーバージョンに含める。ただし、既存の入力に、必須の項目を追加しない。既存の要素の削除及び名前の変更、並びに利用者のコードを壊すおそれのある振る舞い又は意味の変更は、互換性を失う変更として扱い、新しいメジャーバージョンで行う。<!-- EV-075、EV-076、EV-077、EV-078、EV-079 -->

関数呼び出しのAPIでは、構造体へのメンバーの追加、引数の追加などによって、再コンパイルせずに動作していたプログラムが動作しなくなる場合がある。その変更は、互換性を失う変更として扱う。<!-- EV-080、EV-081 -->

非推奨にする操作及び項目には、非推奨であること、移行先及び廃止の予定時期を記載する。<!-- EV-082、EV-083 -->

## 参考文献

| 本書の章 | 参考文献 | 概要 |
| --- | --- | --- |
| 1章<br>2章<br>3章 | [IEEE 1016-2009 - Systems Design](https://standards.ieee.org/ieee/1016/4502/) | ソフトウェア設計記述の情報内容及び構成を定めるIEEEの規格。 |
| 2章<br>3章 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) | 外部インタフェース一覧、外部インタフェース項目説明及び外部インタフェース処理説明の定義を示す、IPAのガイド。 |
| 1章<br>3章 | [Definitions](https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap03.html) | スレッドセーフなどの用語を定義する、POSIX.1-2024の章。 |
| 2章<br>3章 | [Introduction](https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap01.html) | 関数の仕様の記載項目を示す、POSIX.1-2024のシステムインターフェースの章。 |
| 1章<br>3章 | [Specification of Basic Software Modules](https://www.autosar.org/fileadmin/standards/R23-11/CP/AUTOSAR_CP_SWS_BSWGeneral.pdf) | 基本ソフトウェアのモジュールのAPIの記載項目を定めた、AUTOSARの仕様。 |
| 2章<br>3章<br>4章 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) | 関数の引数、戻り値、事前条件、事後条件などを記述するDoxygenのコマンドの説明。 |
| 2章<br>3章<br>4章 | [セマンティック バージョニング 2.0.0](https://semver.org/lang/ja/) | APIの変更とバージョン番号の上げ方との対応を定めた仕様。 |
| 2章<br>3章<br>4章 | [OpenAPI Specification v3.2.1](https://spec.openapis.org/oas/latest.html) | HTTP APIのインターフェースを記述する形式を定めた仕様。 |
| 3章 | [API仕様書～告示API、中間API編～](https://www.digital.go.jp/assets/contents/node/information/field_ref_resources/0ac7897f-acd6-47c6-a579-48339d4805e0/8849d4f4/20241218_news_laws-digital-hackathon_api-specification-document_02.pdf) | デジタル庁の法令APIのプロトタイプのAPI仕様書。共通仕様、APIごとのパラメーター及び応答を示す。 |
| 3章 | [API標準設計ガイド・基礎編（付録：サイト利用規約テンプレート）](https://www.ipa.go.jp/digital/data/jod03a000000a82y-att/api_standard_design_guide.pdf) | OpenAPIによるAPI標準設計書の作成方法を示した、IPAのガイド。 |
| 2章 | [AsyncAPI 3.1.0](https://www.asyncapi.com/docs/reference/specification/v3.1.0) | メッセージ駆動のAPIを機械で処理できる形式で記述する仕様。 |
| 2章 | [Introduction to gRPC](https://grpc.io/docs/what-is-grpc/introduction/) | gRPC及びProtocol Buffersの仕組みを示す、gRPCの公式文書。 |
| 2章 | [GraphQL Specification](https://spec.graphql.org/September2025/) | GraphQLの型システム及び型システム定義言語を定めた仕様。 |
| 3章 | [RFC 6585: Additional HTTP Status Codes](https://www.rfc-editor.org/rfc/rfc6585.html) | 要求の頻度制限などを示すHTTPステータスコードを追加した仕様。 |
| 3章 | [DS-464-2 APIテクニカルガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/fe5f0631-c978-42db-8416-6759cfa7e53a/f6ca1b7b/20241001_policies_development_management_outline_04.pdf) | デジタル庁がAPIの開発で技術的に考慮すべき事項及び留意点を示した実践ガイドブック。 |
| 3章 | [PreAuth and Capture - PayPay Open Payment API Documentation](https://www.paypay.ne.jp/opa/doc/jp/v1.0/preauth_capture) | シーケンスフロー図、タイムアウト、ステータスの遷移、Webhookなどを示す、PayPayの決済APIの公式文書。 |
| 4章 | [AIP-185: API Versioning](https://google.aip.dev/185) | APIのバージョンの付け方を定めた、GoogleのAPI設計指針。 |
| 4章 | [AIP-180: Backwards compatibility](https://google.aip.dev/180) | 後方互換性を保つ変更と失う変更とを定めた、GoogleのAPI設計指針。 |
| 4章 | [Policies/Binary Compatibility Issues With C++](https://community.kde.org/Policies/Binary_Compatibility_Issues_With_C%2B%2B) | C++のライブラリのバイナリ互換性を保つ変更と失う変更とを示した、KDEの方針。 |

<!--
根拠表

根拠IDは、本文の文末及び表の行末に記載したIDに対応する。箇条書きの項目は“／”で区切って示す。

| 根拠ID | 資料 | 引用 |
| --- | --- | --- |
| EV-001 | [IEEE 1016-2009 - Systems Design](https://standards.ieee.org/ieee/1016/4502/) 5.8.1 | An Interface view description serves as a binding contract among designers, programmers, customers, and testers. |
| EV-002 | [IEEE 1016-2009 - Systems Design](https://standards.ieee.org/ieee/1016/4502/) 5.8.2.1 | Methods of interaction include the mechanisms for invoking or interrupting the entity, for communicating through parameters, common data areas or messages, and for direct access to internal data. |
| EV-003 | [Definitions](https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap03.html) 3.393 | A thread-safe function shall avoid data races with other calls to the same function, and with calls to any other thread-safe functions, by multiple threads. |
| EV-004 | [Specification of Basic Software Modules](https://www.autosar.org/fileadmin/standards/R23-11/CP/AUTOSAR_CP_SWS_BSWGeneral.pdf) 8.3.1 | Reentrant: Pseudo-concurrent execution (i.e. preemption) of this interface is possible on single core systems. |
| EV-005 | [Definitions](https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap03.html) 3.28 | A function that can be called, without restriction, from signal-catching functions. |
| EV-006 | [OpenAPI Specification v3.2.1](https://spec.openapis.org/oas/latest.html) Introduction | The OpenAPI Specification (OAS) defines a standard, programming language-agnostic interface description for HTTP APIs, which allows both humans and computers to discover and understand the capabilities of a service without requiring access to source code, additional documentation, or inspection of network traffic. |
| EV-007 | [セマンティック バージョニング 2.0.0](https://semver.org/lang/ja/) 仕様 1 | セマンティック バージョニングを適用するソフトウェアはパブリックAPIを宣言しなければなりません（MUST）。このAPIはコード自体で表現されているかもしれませんし、明確に文書として存在してるかもしれません。 |
| EV-008 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 4.1 | 外部システムとのデータのやりとりに必要な手順と内容を明確にする。／例外が発生した場合の対応を明確にする。 |
| EV-009 | [IEEE 1016-2009 - Systems Design](https://standards.ieee.org/ieee/1016/4502/) 5.8.3 | Interface definition languages (IDL), UML component diagram (OMG [B28]). |
| EV-010 | [Introduction](https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap01.html) Format of Entries | This section summarizes the use of the entry being described. If it is necessary to include a header to use this function, the names of such headers are shown |
| EV-011 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) \param | Starts a parameter description for a function parameter with name <parameter-name>, followed by a description of the parameter. |
| EV-012 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) \return | Starts a return value description for a function. |
| EV-013 | [OpenAPI Specification v3.2.1](https://spec.openapis.org/oas/latest.html) 4.1 | It is RECOMMENDED that the entry document of an OAD be named openapi.json or openapi.yaml. |
| EV-014 | [AsyncAPI 3.1.0](https://www.asyncapi.com/docs/reference/specification/v3.1.0) Introduction | The AsyncAPI Specification is a project used to describe message-driven APIs in a machine-readable format. |
| EV-015 | [AsyncAPI 3.1.0](https://www.asyncapi.com/docs/reference/specification/v3.1.0) File Structure | By convention, the AsyncAPI Specification (A2S) file is named asyncapi.json or asyncapi.yaml. |
| EV-016 | [Introduction to gRPC](https://grpc.io/docs/what-is-grpc/introduction/) Overview | gRPC can use protocol buffers as both its Interface Definition Language (IDL) and as its underlying message interchange format. |
| EV-017 | [GraphQL Specification](https://spec.graphql.org/September2025/) 3 | The GraphQL Type system describes the capabilities of a GraphQL service and is used to determine if a requested operation is valid, to guarantee the type of response results, and describes the input types of variables to determine if values provided at request time are valid. |
| EV-018 | [GraphQL Specification](https://spec.graphql.org/September2025/) 3 | The type system definition language is used throughout the remainder of this specification document when illustrating example type systems. |
| EV-019 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 1.1 | 当該システムと関連するシステムとの間でデータのやりとりが行われるインタフェースを一覧形式にまとめたもの |
| EV-020 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 3.1 | 外部インタフェースに用いられるデータ項目とそれを構成する詳細の属性情報を一覧表形式で表したもの |
| EV-021 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 4.1 | 外部システムとのデータのやりとりの方式について、その概要を記述したもの |
| EV-022 | [IEEE 1016-2009 - Systems Design](https://standards.ieee.org/ieee/1016/4502/) 5.8 | This description includes the details of external and internal interfaces not provided in the SRS. |
| EV-023 | [IEEE 1016-2009 - Systems Design](https://standards.ieee.org/ieee/1016/4502/) 5.8.2.1 | The rules governing the interaction include the communications protocol, data format, acceptable values, and the meaning of each value. |
| EV-024 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 1.2 | 当該システムと関連する外部システムを識別する名称 |
| EV-025 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 1.2 | 外部インタフェースが具体的にどのような仕組みで実現されるかの方式の説明 |
| EV-026 | [OpenAPI Specification v3.2.1](https://spec.openapis.org/oas/latest.html) 4.1.1 servers | An array of Server Objects, which provide connectivity information to a target server. |
| EV-027 | [API標準設計ガイド・基礎編（付録：サイト利用規約テンプレート）](https://www.ipa.go.jp/digital/data/jod03a000000a82y-att/api_standard_design_guide.pdf) 2.2 | サーバセクションで、API が提供されるサーバの URL や説明を試験環境/本番環境毎に記述する。 |
| EV-028 | [OpenAPI Specification v3.2.1](https://spec.openapis.org/oas/latest.html) 4.1.1 security | A declaration of which security mechanisms can be used across the API. |
| EV-029 | [API標準設計ガイド・基礎編（付録：サイト利用規約テンプレート）](https://www.ipa.go.jp/digital/data/jod03a000000a82y-att/api_standard_design_guide.pdf) 3.2 | API キーや OAuth 等の認証方式、アクセス制限 |
| EV-030 | [RFC 6585: Additional HTTP Status Codes](https://www.rfc-editor.org/rfc/rfc6585.html) 4 | The 429 status code indicates that the user has sent too many requests in a given amount of time ("rate limiting"). |
| EV-031 | [セマンティック バージョニング 2.0.0](https://semver.org/lang/ja/) 概要 | APIの変更に互換性のない場合はメジャーバージョンを、 後方互換性があり機能性を追加した場合はマイナーバージョンを、 後方互換性を伴うバグ修正をした場合はパッチバージョンを上げます。 |
| EV-032 | [API標準設計ガイド・基礎編（付録：サイト利用規約テンプレート）](https://www.ipa.go.jp/digital/data/jod03a000000a82y-att/api_standard_design_guide.pdf) 2.1 | contact には問い合わせ窓口メール・URL を記述する。 |
| EV-033 | [OpenAPI Specification v3.2.1](https://spec.openapis.org/oas/latest.html) 4.2.1 | The contact information for the exposed API. |
| EV-034 | [PreAuth and Capture - PayPay Open Payment API Documentation](https://www.paypay.ne.jp/opa/doc/jp/v1.0/preauth_capture) API共通リクエストID | PayPayへお問い合わせの際は、このリクエストIDをご提示ください。 |
| EV-035 | [API標準設計ガイド・基礎編（付録：サイト利用規約テンプレート）](https://www.ipa.go.jp/digital/data/jod03a000000a82y-att/api_standard_design_guide.pdf) 2.1 | license には利用規約のリンク等を記述する。 |
| EV-036 | [OpenAPI Specification v3.2.1](https://spec.openapis.org/oas/latest.html) 4.2.1 | A URI for the Terms of Service for the API.／The license information for the exposed API. |
| EV-037 | [API標準設計ガイド・基礎編（付録：サイト利用規約テンプレート）](https://www.ipa.go.jp/digital/data/jod03a000000a82y-att/api_standard_design_guide.pdf) 2.1 | description は API の目的、関連法令、データ更新頻度、使用上の注意等を記述する。 |
| EV-038 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 3.2 | インタフェースを特定する識別子を記述する。／インタフェースを特定する名称を記述する。 |
| EV-039 | [Introduction](https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap01.html) Format of Entries | This section gives the name or names of the entry and briefly states its purpose. |
| EV-040 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 1.2 | 関連する外部システムとやりとりされる情報の方向（出力［＝送り出し］、入力［＝受け取り］）を示す。 |
| EV-041 | [PreAuth and Capture - PayPay Open Payment API Documentation](https://www.paypay.ne.jp/opa/doc/jp/v1.0/preauth_capture) Webhookの設定 | PayPayは、アカウントでイベントが発生したときにアプリケーションに通知するWebhookを送信します。／Webhook処理が正常に終了した場合、`200 OK` のHTTPステータスコードを返してください。 |
| EV-042 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 4.2 | 処理説明（事前条件）／当該処理の事前処理について概要を記述する。 |
| EV-043 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 4.2 | 処理説明（本処理）／主処理について概要を記述する。 |
| EV-044 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 4.2 | 処理説明（終了条件）／当該処理の終了処理について概要を記述する。 |
| EV-045 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 4.2 | 処理説明（例外条件）／例外が発生した場合の対応や、回復手順などの概要を記述する。 |
| EV-046 | [PreAuth and Capture - PayPay Open Payment API Documentation](https://www.paypay.ne.jp/opa/doc/jp/v1.0/preauth_capture) 状態が不明な決済の処理 | 取引の状況を照会するには、照会APIを使用してください。PayPayにおいて元の取引が失敗になっているか存在しない場合は、同じ取引として新しいトランザクションを開始できます。／キャンセルAPIが提供されている場合は、取引をキャンセルすることもできます。 |
| EV-047 | [DS-464-2 APIテクニカルガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/fe5f0631-c978-42db-8416-6759cfa7e53a/f6ca1b7b/20241001_policies_development_management_outline_04.pdf) 2.2 2) | 特に手続API（一連の処理を通じ、手続に関する機能を提供するものをいう。）では、既定のフローに従って順次APIを呼び出すことが多いため、API間の繋がりを示すAPI管理等の仕組みがあることが望ましい。 |
| EV-048 | [PreAuth and Capture - PayPay Open Payment API Documentation](https://www.paypay.ne.jp/opa/doc/jp/v1.0/preauth_capture) 変更履歴 | 増額ReAuthorize処理と減額ReAuthorize処理のシーケンスフロー図を追加しました。 |
| EV-049 | [PreAuth and Capture - PayPay Open Payment API Documentation](https://www.paypay.ne.jp/opa/doc/jp/v1.0/preauth_capture) 基本的なステータスの遷移 | イベント毎の基本的なステータスの遷移と、WEBHOOK通知については下記の通りとなります。／実施処理／実施前／実施後／WEBHOOK通知 |
| EV-050 | [IEEE 1016-2009 - Systems Design](https://standards.ieee.org/ieee/1016/4502/) 5.8.2.1 | This attribute provides a description of the input ranges, the meaning of inputs and outputs, the type and format of each input or output, and output error codes. |
| EV-051 | [Introduction](https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap01.html) Format of Entries | This section describes the functionality of the function or header. |
| EV-052 | [Introduction](https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap01.html) Format of Entries | This section indicates the possible return values, if any. |
| EV-053 | [Introduction](https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap01.html) Format of Entries | This section gives the symbolic names of the error values returned by a function or stored into a variable accessed through the symbol errno if an error occurs. |
| EV-054 | [Specification of Basic Software Modules](https://www.autosar.org/fileadmin/standards/R23-11/CP/AUTOSAR_CP_SWS_BSWGeneral.pdf) 8.3.1 | Parameters (in):／Parameters (inout):／Parameters (out):／Return value: |
| EV-055 | [API仕様書～告示API、中間API編～](https://www.digital.go.jp/assets/contents/node/information/field_ref_resources/0ac7897f-acd6-47c6-a579-48339d4805e0/8849d4f4/20241218_news_laws-digital-hackathon_api-specification-document_02.pdf) 3 c | 下記一覧記載のフィールドで構成するJSON 形式のデータを返却します。 |
| EV-056 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) \exception | Starts an exception description for an exception object with name <exception-object>. |
| EV-057 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) \pre | Starts a paragraph where the precondition of an entity can be described. |
| EV-058 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) \post | Starts a paragraph where the postcondition of an entity can be described. |
| EV-059 | [OpenAPI Specification v3.2.1](https://spec.openapis.org/oas/latest.html) Security Requirement Object | Lists the required security schemes to execute this operation. |
| EV-060 | [Specification of Basic Software Modules](https://www.autosar.org/fileadmin/standards/R23-11/CP/AUTOSAR_CP_SWS_BSWGeneral.pdf) 8.3.1 | Sync/Async: Behavior of this service. One of these values: "Synchronous" or "Asynchronous" or "Depends on configuration" |
| EV-061 | [IEEE 1016-2009 - Systems Design](https://standards.ieee.org/ieee/1016/4502/) 5.5.2.1 | This attribute is used to describe the nature of each interaction including such characteristics as timing and conditions for interaction. |
| EV-062 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 1.2 | 外部インタフェースを使ったデータの送り出し／受け取りがどのような処理タイミングで実行されるかの説明 |
| EV-063 | [PreAuth and Capture - PayPay Open Payment API Documentation](https://www.paypay.ne.jp/opa/doc/jp/v1.0/preauth_capture) Timeout | 推奨タイムアウト値は各APIで指定されています。／タイムアウトが発生した場合、それは状態が不明な決済として扱ってください。 |
| EV-064 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 4.2 | 処理1回当りに取り扱うデータ量を記述する。 |
| EV-065 | [Introduction](https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap01.html) Format of Entries | This section gives examples of usage, where appropriate. |
| EV-066 | [OpenAPI Specification v3.2.1](https://spec.openapis.org/oas/latest.html) Parameter Object | Example of the parameter’s potential value; see Working With Examples. |
| EV-067 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 3.1 | 構成する項目の型、桁数、説明などを規定する。 |
| EV-068 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 3.2 | データ項目を特定するための名称を記述する。／データが繰り返される場合、その繰り返し回数を記述する。／当該システムでの使い方、意味と記述する。 |
| EV-069 | [OpenAPI Specification v3.2.1](https://spec.openapis.org/oas/latest.html) Parameter Object | The location of the parameter. |
| EV-070 | [API標準設計ガイド・基礎編（付録：サイト利用規約テンプレート）](https://www.ipa.go.jp/digital/data/jod03a000000a82y-att/api_standard_design_guide.pdf) 2.4 | クエリパラメータ、パスパラメータ、ヘッダパラメータ、クッキーパラメータ等を定義する。 |
| EV-071 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 3.2 | データが階層構造を持つ場合、その各項目の階層レベルを記述する。 |
| EV-072 | [API仕様書～告示API、中間API編～](https://www.digital.go.jp/assets/contents/node/information/field_ref_resources/0ac7897f-acd6-47c6-a579-48339d4805e0/8849d4f4/20241218_news_laws-digital-hackathon_api-specification-document_02.pdf) 3 b | ※ 告示 ID、告示名称のどちらかを必須指定 |
| EV-073 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 3.2 | データ項目のデータ型（半角英数字、年月日型など）を記述する。 |
| EV-074 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 3.2 | 項目の桁数やバイト数を記述をする。／可変長データか固定長データかの区別を記述する。 |
| EV-075 | [AIP-180: Backwards compatibility](https://google.aip.dev/180) Adding components | In general, new components (interfaces, methods, messages, fields, enums, or enum values) may be added to existing APIs in the same major version. |
| EV-076 | [AIP-180: Backwards compatibility](https://google.aip.dev/180) Adding components | New required fields must not be added to existing request messages or resources. |
| EV-077 | [AIP-180: Backwards compatibility](https://google.aip.dev/180) Removing or renaming components | Removing a component is a backwards incompatible change. |
| EV-078 | [AIP-180: Backwards compatibility](https://google.aip.dev/180) Semantic changes | Therefore, APIs must not change visible behavior or semantics in ways that are likely to break reasonable user code, as such changes will be seen as breaking by those users. |
| EV-079 | [AIP-185: API Versioning](https://google.aip.dev/185) Deprecating API functionality | Deprecations and breaking changes are gated by incorporating them in a new API version. |
| EV-080 | [Policies/Binary Compatibility Issues With C++](https://community.kde.org/Policies/Binary_Compatibility_Issues_With_C%2B%2B) Definition | A library is binary compatible, if a program linked dynamically to a former version of the library continues running with newer versions of the library without the need to recompile. |
| EV-081 | [Policies/Binary Compatibility Issues With C++](https://community.kde.org/Policies/Binary_Compatibility_Issues_With_C%2B%2B) Adding new data members to classes without d-pointer | The biggest problem when writing libraries is, that one cannot safely add data members since this would change the size and layout of every class, struct, or array containing objects of the type, including subclasses. |
| EV-082 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) \deprecated | Starts a paragraph indicating that this documentation block belongs to a deprecated entity. Can be used to describe alternatives, expected life span, etc. |
| EV-083 | [OpenAPI Specification v3.2.1](https://spec.openapis.org/oas/latest.html) Operation Object | Declares this operation to be deprecated. Consumers SHOULD refrain from usage of the declared operation. |
-->
