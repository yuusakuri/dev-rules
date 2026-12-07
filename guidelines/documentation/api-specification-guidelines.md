# API仕様書作成ガイドライン

## 1 はじめに

### 1.1 目的

本書は、API仕様書の作成方法を示し、APIの設計者、実装者、利用者及びテスト担当者の間で拘束力をもつ契約として、APIを記述できるようにすることを目的とする。<!-- EV-001 -->

### 1.2 適用範囲

本書は、プログラム、ソフトウェア部品又は外部システムに機能を提供するAPIの、仕様書の作成方法について規定する。関数呼び出し、共有データ領域、メッセージ及び通信プロトコルのいずれで利用するAPIにも適用する。例えば、ライブラリ、OS、デバイスドライバー、車載ソフトウェアの部品、Webサービス及びメッセージングのAPIを対象とする。<!-- EV-002 -->

注記 APIの方式の選択及びAPIの設計は、本書では扱わない。本書は、設計したAPIを文書に記載する方法を扱う。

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

### 2.1 契約ファイル及び補足文書

API仕様書は、契約ファイル及び補足文書で構成する。契約ファイルは、実装の詳細設計に進む前に確定する。<!-- EV-006 -->

契約ファイルは、ソースコードの実装を読まなくても、人及びプログラムがAPIの機能を理解できるように記述する。文書の生成、コードの生成及びテストでは、同じ契約ファイルを使用する。<!-- EV-007、EV-008、EV-009 -->

補足文書には、契約ファイルでは表せない、データのやりとりに必要な手順、例外が発生した場合の対応、業務上の制約及び設計判断の理由を記載する。契約ファイルにある項目は、補足文書に写さず、契約ファイルの定義を参照する。<!-- EV-010 -->

### 2.2 契約ファイルの形式

契約ファイルは、[表2](#table-2)の形式で記述する。表2にない方式では、その方式で標準とされるインターフェース定義言語又はスキーマの定義を使用する。<!-- EV-011 -->

<a id="table-2"></a>表2−契約ファイルの形式

| 方式 | 形式 |
| --- | --- |
| 関数呼び出し | プログラミング言語の宣言と、Doxygen、Javadocなどのドキュメンテーションコメント<!-- EV-012、EV-013、EV-014 --> |
| HTTP | OpenAPI<!-- EV-007 --> |
| メッセージ駆動 | AsyncAPI<!-- EV-015 --> |
| gRPC | Protocol Buffers<!-- EV-016 --> |
| GraphQL | 型システム定義言語<!-- EV-017、EV-018 --> |

関数呼び出しのAPIでは、宣言及びドキュメンテーションコメントを記載したヘッダーファイルなどのソースコードを契約ファイルとし、補足文書からリンクする。OpenAPIの契約ファイルの名前は、`openapi.yaml`又は`openapi.json`とする。<!-- EV-012、EV-019 -->

### 2.3 他の文書との関係

外部システムとの間でデータをやりとりするAPIの一覧は、[ソフトウェア要求仕様書](../../templates/documentation/software-requirements-specification.md)の[2.1 外部インターフェース](../../templates/documentation/software-requirements-specification.md#21-外部インターフェース)に記載する。API仕様書には、各APIの詳細を[表3](#table-3)のように記載する。<!-- EV-020、EV-021、EV-022 -->

<a id="table-3"></a>表3−外部インターフェースの記載先

| 記載内容 | 記載先 |
| --- | --- |
| インターフェースの一覧 | ソフトウェア要求仕様書の外部インターフェース<!-- EV-020 --> |
| データ項目 | 契約ファイルのスキーマ又は型の定義<!-- EV-021 --> |
| やりとりの手順 | 補足文書<!-- EV-022、EV-010 --> |

[ソフトウェア設計記述書](../../templates/documentation/software-design-description.md)の、種別がインターフェースの設計要素には、ソフトウェア要求仕様書に記載していない外部及び内部のインターフェースを記載する。インターフェースの詳細は、API仕様書を参照する。<!-- EV-023、EV-011 -->

### 2.4 補足文書の構成

補足文書は、[API仕様書のテンプレート](../../templates/documentation/api-specification.md)を用いて、APIごとに作成する。操作が多い場合は、操作の章を機能のまとまりごとの文書に分けてもよい。

補足文書の文書番号及びファイル名は、[リファレンス文書作成ガイドライン](reference-guidelines.md)の[8 文書番号及びファイル名](reference-guidelines.md#8-文書番号及びファイル名)による。

## 3 記載する項目

### 3.1 API全体の記載項目

APIの方式によって該当しない項目は、“−”とする。

API全体に共通する事項は、[表4](#table-4)の項目で記載する。<!-- EV-024 -->

<a id="table-4"></a>表4−API全体の記載項目

| 項目 | 内容 |
| --- | --- |
| 目的 | APIが提供する機能の概要 |
| 相手先 | APIを利用するプログラム、ソフトウェア部品又はシステム<!-- EV-020 --> |
| 方式 | 関数呼び出し、通信プロトコルなどの、呼び出す方式<!-- EV-002、EV-024 --> |
| 契約ファイル | 契約ファイルへのリンク |
| 接続先 | 通信のAPIでは環境ごとの接続先のURLなど、関数呼び出しのAPIではライブラリの名前など<!-- EV-025 --> |
| データ形式 | JSON、バイナリなどのデータの形式及び文字コード<!-- EV-024 --> |
| 認証及び認可 | 呼び出す者を確認する方式、及び操作ごとに必要な権限<!-- EV-026、EV-027 --> |
| 利用制限 | 単位時間当たりの呼び出しの回数、データの大きさなどの上限、及び上限を超えた場合の応答<!-- EV-028 --> |
| 呼び出しの頻度 | 想定する呼び出しの周期又は頻度<!-- EV-029 --> |
| バージョン | APIのバージョン<!-- EV-009、EV-030 --> |

APIの一覧は、[表5](#table-5)の項目で記載する。<!-- EV-020 -->

<a id="table-5"></a>表5−APIの一覧の項目

| 項目 | 内容 |
| --- | --- |
| 識別子 | 操作を一意に識別する名前又は番号 |
| 名前 | 操作の名前<!-- EV-031 --> |
| 概要 | 操作の目的の要約<!-- EV-031 --> |
| 方向 | 利用者からの呼び出し、提供側からのコールバック又は通知、メッセージの送信又は受信の別<!-- EV-032 --> |
| 呼び出し方法 | 関数名、HTTPメソッドとパス、RPCのメソッド名、メッセージのチャネルなど<!-- EV-012 --> |

### 3.2 操作ごとの記載項目

操作ごとに、[表6](#table-6)の項目を記載する。契約ファイルの記法で書ける項目は、契約ファイルに記載する。入力及び出力の各データ項目は、[3.3 データ項目の記載項目](#33-データ項目の記載項目)の属性で記載する。<!-- EV-033、EV-031、EV-012、EV-034、EV-035、EV-036 -->

<a id="table-6"></a>表6−操作ごとの記載項目

| 項目 | 内容 |
| --- | --- |
| 名前 | 操作の名前及び目的の要約<!-- EV-031 --> |
| 構文 | 関数の宣言、HTTPメソッドとパスなどの呼び出しの形式。利用に必要なヘッダーファイルなども記載する。<!-- EV-012 --> |
| 説明 | 操作が提供する機能<!-- EV-034 --> |
| 入力 | 引数、パラメーター又は要求の本文。入力と出力とを兼ねる引数も含める。<!-- EV-033、EV-013、EV-037 --> |
| 出力 | 戻り値、出力引数又は応答の本文。入力と出力とを兼ねる引数も含める。<!-- EV-033、EV-035、EV-014、EV-037 --> |
| エラー | エラーごとのエラーコード、例外又はステータスコード、その発生条件、及び呼び出し側の対処<!-- EV-033、EV-036、EV-038、EV-010 --> |
| 事前条件 | 呼び出す前に成り立っている必要がある条件<!-- EV-039 --> |
| 事後条件 | 呼び出しの後に成り立つ条件。データの変更などの副作用を含む。<!-- EV-040 --> |
| 資源の管理 | メモリ、ハンドルなどの資源を確保する側及び解放する側、並びにその資源を使える期間 |
| 並行性 | スレッドセーフ、再入可能又は非同期シグナル安全であるか、同期か非同期か、処理の完了まで待つかなどの、並行して呼び出す場合の性質。割り込み処理から呼び出せるかどうかも含める。<!-- EV-003、EV-004、EV-005、EV-041 --> |
| タイミング | 呼び出しの周期、呼び出しの順序、応答時間などの、時間に関する制約<!-- EV-029 --> |
| 使用例 | 呼び出しのコード、又は要求及び応答の例<!-- EV-042、EV-043 --> |

### 3.3 データ項目の記載項目

入力及び出力のデータ項目には、[表7](#table-7)の属性を記載する。<!-- EV-044、EV-021 -->

<a id="table-7"></a>表7−データ項目の属性

| 属性 | 内容 |
| --- | --- |
| 項目名 | データ項目を特定するための名称<!-- EV-045 --> |
| 識別子 | 契約ファイル又はソースコードでの、フィールド名、引数名などの名前 |
| 説明 | 項目の意味及び用途<!-- EV-044、EV-045 --> |
| 必須 | 必須か任意か |
| データ型 | 文字列、整数、真偽値、構造体などの型<!-- EV-044、EV-033 --> |
| 多重度 | 繰り返す回数<!-- EV-045 --> |
| 既定値 | 省略した場合に使われる値 |
| 値域 | 許容する値の範囲、列挙する値、桁数、形式及び単位。値がないこと（null）を許す場合は、その旨も記載する。<!-- EV-044、EV-033、EV-024 --> |

## 4 互換性及びバージョン

APIのバージョンは、メジャー、マイナー及びパッチの3つの数で表す。互換性のない変更ではメジャーバージョンを、後方互換性のある機能の追加ではマイナーバージョンを、後方互換性のある不具合の修正ではパッチバージョンを上げる。<!-- EV-030 -->

操作、フィールドなどの追加は、同じメジャーバージョンに含める。ただし、既存の入力に、必須の項目を追加しない。既存の要素の削除及び名前の変更、並びに利用者のコードを壊すおそれのある振る舞い又は意味の変更は、互換性を失う変更として扱い、新しいメジャーバージョンで行う。<!-- EV-046、EV-047、EV-048、EV-049、EV-050 -->

関数呼び出しのAPIでは、構造体へのメンバーの追加、引数の追加などによって、再コンパイルせずに動作していたプログラムが動作しなくなる場合がある。その変更は、互換性を失う変更として扱う。<!-- EV-051、EV-052 -->

非推奨にする操作及び項目には、非推奨であること、移行先及び廃止の予定時期を記載する。<!-- EV-053、EV-054 -->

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
| 2章 | [AsyncAPI 3.1.0](https://www.asyncapi.com/docs/reference/specification/v3.1.0) | メッセージ駆動のAPIを機械で処理できる形式で記述する仕様。 |
| 2章 | [Introduction to gRPC](https://grpc.io/docs/what-is-grpc/introduction/) | gRPC及びProtocol Buffersの仕組みを示す、gRPCの公式文書。 |
| 2章 | [GraphQL Specification](https://spec.graphql.org/September2025/) | GraphQLの型システム及び型システム定義言語を定めた仕様。 |
| 3章 | [RFC 6585: Additional HTTP Status Codes](https://www.rfc-editor.org/rfc/rfc6585.html) | 要求の頻度制限などを示すHTTPステータスコードを追加した仕様。 |
| 4章 | [AIP-185: API Versioning](https://google.aip.dev/185) | APIのバージョンの付け方を定めた、GoogleのAPI設計指針。 |
| 4章 | [AIP-180: Backwards compatibility](https://google.aip.dev/180) | 後方互換性を保つ変更と失う変更とを定めた、GoogleのAPI設計指針。 |
| 4章 | [Policies/Binary Compatibility Issues With C++](https://community.kde.org/Policies/Binary_Compatibility_Issues_With_C%2B%2B) | C++のライブラリのバイナリ互換性を保つ変更と失う変更とを示した、KDEの方針。 |

<!--
根拠表

根拠IDは、本文の文末及び表の行末に記載したIDに対応する。箇条書きの項目は“／”で区切って示す。英語の資料は、英語の原文を引用する。

| 根拠ID | 資料 | 引用 |
| --- | --- | --- |
| EV-001 | [IEEE 1016-2009 - Systems Design](https://standards.ieee.org/ieee/1016/4502/) 5.8.1 | An Interface view description serves as a binding contract among designers, programmers, customers, and testers. |
| EV-002 | [IEEE 1016-2009 - Systems Design](https://standards.ieee.org/ieee/1016/4502/) 5.8.2.1 | Methods of interaction include the mechanisms for invoking or interrupting the entity, for communicating through parameters, common data areas or messages, and for direct access to internal data. |
| EV-003 | [Definitions](https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap03.html) 3.393 | A thread-safe function shall avoid data races with other calls to the same function, and with calls to any other thread-safe functions, by multiple threads. |
| EV-004 | [Specification of Basic Software Modules](https://www.autosar.org/fileadmin/standards/R23-11/CP/AUTOSAR_CP_SWS_BSWGeneral.pdf) 8.3.1 | Reentrant: Pseudo-concurrent execution (i.e. preemption) of this interface is possible on single core systems. |
| EV-005 | [Definitions](https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap03.html) 3.28 | A function that can be called, without restriction, from signal-catching functions. |
| EV-006 | [IEEE 1016-2009 - Systems Design](https://standards.ieee.org/ieee/1016/4502/) 5.8.1 | It provides them with an agreement needed before proceeding with the detailed design of entities. |
| EV-007 | [OpenAPI Specification v3.2.1](https://spec.openapis.org/oas/latest.html) Introduction | The OpenAPI Specification (OAS) defines a standard, programming language-agnostic interface description for HTTP APIs, which allows both humans and computers to discover and understand the capabilities of a service without requiring access to source code, additional documentation, or inspection of network traffic. |
| EV-008 | [OpenAPI Specification v3.2.1](https://spec.openapis.org/oas/latest.html) Introduction | An OpenAPI Description (OAD) can then be used by documentation generation tools to display the API, code generation tools to generate servers and clients in various programming languages, testing tools, and many other use cases. |
| EV-009 | [セマンティック バージョニング 2.0.0](https://semver.org/lang/ja/) 仕様 1 | セマンティック バージョニングを適用するソフトウェアはパブリックAPIを宣言しなければなりません（MUST）。このAPIはコード自体で表現されているかもしれませんし、明確に文書として存在してるかもしれません。 |
| EV-010 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 4.1 | 外部システムとのデータのやりとりに必要な手順と内容を明確にする。／例外が発生した場合の対応を明確にする。 |
| EV-011 | [IEEE 1016-2009 - Systems Design](https://standards.ieee.org/ieee/1016/4502/) 5.8.3 | Interface definition languages (IDL), UML component diagram (OMG [B28]). |
| EV-012 | [Introduction](https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap01.html) Format of Entries | This section summarizes the use of the entry being described. If it is necessary to include a header to use this function, the names of such headers are shown |
| EV-013 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) \param | Starts a parameter description for a function parameter with name <parameter-name>, followed by a description of the parameter. |
| EV-014 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) \return | Starts a return value description for a function. |
| EV-015 | [AsyncAPI 3.1.0](https://www.asyncapi.com/docs/reference/specification/v3.1.0) Introduction | The AsyncAPI Specification is a project used to describe message-driven APIs in a machine-readable format. |
| EV-016 | [Introduction to gRPC](https://grpc.io/docs/what-is-grpc/introduction/) Overview | gRPC can use protocol buffers as both its Interface Definition Language (IDL) and as its underlying message interchange format. |
| EV-017 | [GraphQL Specification](https://spec.graphql.org/September2025/) 3 | The GraphQL Type system describes the capabilities of a GraphQL service and is used to determine if a requested operation is valid, to guarantee the type of response results, and describes the input types of variables to determine if values provided at request time are valid. |
| EV-018 | [GraphQL Specification](https://spec.graphql.org/September2025/) 3 | The type system definition language is used throughout the remainder of this specification document when illustrating example type systems. |
| EV-019 | [OpenAPI Specification v3.2.1](https://spec.openapis.org/oas/latest.html) 4.1 | It is RECOMMENDED that the entry document of an OAD be named openapi.json or openapi.yaml. |
| EV-020 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 1.1 | 当該システムと関連するシステムとの間でデータのやりとりが行われるインタフェースを一覧形式にまとめたもの |
| EV-021 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 3.1 | 外部インタフェースに用いられるデータ項目とそれを構成する詳細の属性情報を一覧表形式で表したもの |
| EV-022 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 4.1 | 外部システムとのデータのやりとりの方式について、その概要を記述したもの |
| EV-023 | [IEEE 1016-2009 - Systems Design](https://standards.ieee.org/ieee/1016/4502/) 5.8 | This description includes the details of external and internal interfaces not provided in the SRS. |
| EV-024 | [IEEE 1016-2009 - Systems Design](https://standards.ieee.org/ieee/1016/4502/) 5.8.2.1 | The rules governing the interaction include the communications protocol, data format, acceptable values, and the meaning of each value. |
| EV-025 | [OpenAPI Specification v3.2.1](https://spec.openapis.org/oas/latest.html) 4.2.1 servers | An array of Server Objects, which provide connectivity information to a target server. |
| EV-026 | [OpenAPI Specification v3.2.1](https://spec.openapis.org/oas/latest.html) 4.2.1 security | A declaration of which security mechanisms can be used across the API. |
| EV-027 | [OpenAPI Specification v3.2.1](https://spec.openapis.org/oas/latest.html) Security Requirement Object | Lists the required security schemes to execute this operation. |
| EV-028 | [RFC 6585: Additional HTTP Status Codes](https://www.rfc-editor.org/rfc/rfc6585.html) 4 | The 429 status code indicates that the user has sent too many requests in a given amount of time ("rate limiting"). |
| EV-029 | [IEEE 1016-2009 - Systems Design](https://standards.ieee.org/ieee/1016/4502/) 5.5.2.1 | This attribute is used to describe the nature of each interaction including such characteristics as timing and conditions for interaction. |
| EV-030 | [セマンティック バージョニング 2.0.0](https://semver.org/lang/ja/) 概要 | APIの変更に互換性のない場合はメジャーバージョンを、 後方互換性があり機能性を追加した場合はマイナーバージョンを、 後方互換性を伴うバグ修正をした場合はパッチバージョンを上げます。 |
| EV-031 | [Introduction](https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap01.html) Format of Entries | This section gives the name or names of the entry and briefly states its purpose. |
| EV-032 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 1.2 | 関連する外部システムとやりとりされる情報の方向（出力［＝送り出し］、入力［＝受け取り］）を示す。 |
| EV-033 | [IEEE 1016-2009 - Systems Design](https://standards.ieee.org/ieee/1016/4502/) 5.8.2.1 | This attribute provides a description of the input ranges, the meaning of inputs and outputs, the type and format of each input or output, and output error codes. |
| EV-034 | [Introduction](https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap01.html) Format of Entries | This section describes the functionality of the function or header. |
| EV-035 | [Introduction](https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap01.html) Format of Entries | This section indicates the possible return values, if any. |
| EV-036 | [Introduction](https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap01.html) Format of Entries | This section gives the symbolic names of the error values returned by a function or stored into a variable accessed through the symbol errno if an error occurs. |
| EV-037 | [Specification of Basic Software Modules](https://www.autosar.org/fileadmin/standards/R23-11/CP/AUTOSAR_CP_SWS_BSWGeneral.pdf) 8.3.1 | Parameters (in):／Parameters (inout):／Parameters (out):／Return value: |
| EV-038 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) \exception | Starts an exception description for an exception object with name <exception-object>. |
| EV-039 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) \pre | Starts a paragraph where the precondition of an entity can be described. |
| EV-040 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) \post | Starts a paragraph where the postcondition of an entity can be described. |
| EV-041 | [Specification of Basic Software Modules](https://www.autosar.org/fileadmin/standards/R23-11/CP/AUTOSAR_CP_SWS_BSWGeneral.pdf) 8.3.1 | Sync/Async: Behavior of this service. One of these values: "Synchronous" or "Asynchronous" or "Depends on configuration" |
| EV-042 | [Introduction](https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap01.html) Format of Entries | This section gives examples of usage, where appropriate. |
| EV-043 | [OpenAPI Specification v3.2.1](https://spec.openapis.org/oas/latest.html) Parameter Object | Example of the parameter’s potential value; see Working With Examples. |
| EV-044 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 3.1 | 構成する項目の型、桁数、説明などを規定する。 |
| EV-045 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 3.2 | データ項目を特定するための名称を記述する。／データが繰り返される場合、その繰り返し回数を記述する。／当該システムでの使い方、意味と記述する。 |
| EV-046 | [AIP-180: Backwards compatibility](https://google.aip.dev/180) Adding components | In general, new components (interfaces, methods, messages, fields, enums, or enum values) may be added to existing APIs in the same major version. |
| EV-047 | [AIP-180: Backwards compatibility](https://google.aip.dev/180) Adding components | New required fields must not be added to existing request messages or resources. |
| EV-048 | [AIP-180: Backwards compatibility](https://google.aip.dev/180) Removing or renaming components | Removing a component is a backwards incompatible change. |
| EV-049 | [AIP-180: Backwards compatibility](https://google.aip.dev/180) Semantic changes | Therefore, APIs must not change visible behavior or semantics in ways that are likely to break reasonable user code, as such changes will be seen as breaking by those users. |
| EV-050 | [AIP-185: API Versioning](https://google.aip.dev/185) Deprecating API functionality | Deprecations and breaking changes are gated by incorporating them in a new API version. |
| EV-051 | [Policies/Binary Compatibility Issues With C++](https://community.kde.org/Policies/Binary_Compatibility_Issues_With_C%2B%2B) Definition | A library is binary compatible, if a program linked dynamically to a former version of the library continues running with newer versions of the library without the need to recompile. |
| EV-052 | [Policies/Binary Compatibility Issues With C++](https://community.kde.org/Policies/Binary_Compatibility_Issues_With_C%2B%2B) Adding new data members to classes without d-pointer | The biggest problem when writing libraries is, that one cannot safely add data members since this would change the size and layout of every class, struct, or array containing objects of the type, including subclasses. |
| EV-053 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) \deprecated | Starts a paragraph indicating that this documentation block belongs to a deprecated entity. Can be used to describe alternatives, expected life span, etc. |
| EV-054 | [OpenAPI Specification v3.2.1](https://spec.openapis.org/oas/latest.html) Operation Object | Declares this operation to be deprecated. Consumers SHOULD refrain from usage of the declared operation. |
-->
