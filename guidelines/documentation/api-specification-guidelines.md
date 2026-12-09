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
| API | プログラム、ソフトウェア部品又は外部システムに機能を提供する呼び出しの単位。関数、メソッド、HTTPのエンドポイント、RPC、メッセージなどをいう。 |
| 契約ファイル | APIの宣言及び仕様を、機械で処理できる形式で定義したファイル。 |
| スレッドセーフ | 複数のスレッドから同時に呼び出しても、データ競合が起きない性質。<!-- EV-003 --> |
| 非同期シグナル安全 | シグナルハンドラーから制限なく呼び出せる性質。<!-- EV-004 --> |

## 2 文書の構成

### 2.1 API仕様書及び契約ファイル

APIの仕様は、API仕様書及び契約ファイルに記載する。API仕様書は、[API仕様書のテンプレート](../../templates/documentation/api-specification.md)を用いて作成する。該当しない章、節及び項は削除し、以降の番号を繰り上げる。

契約ファイルは、ソースコードの実装を読まなくても、人及びプログラムがAPIの機能を理解できるように記述する。<!-- EV-005、EV-006 -->

API仕様書には、契約ファイルでは表せない、処理説明、業務上の制約及び設計判断の理由を記載する。契約ファイルにある項目は、API仕様書に写さず、契約ファイルの定義を参照する。<!-- EV-007 -->

### 2.2 契約ファイルの形式

代表的な契約ファイル（インターフェース定義言語又はスキーマの定義）を[表2](#table-2)に示す。<!-- EV-008 -->

<a id="table-2"></a>表2−代表的な契約ファイル

| 方式 | 契約ファイル |
| --- | --- |
| 関数呼び出し | プログラミング言語の宣言及びDoxygen、Javadocなどのドキュメンテーションコメントを記載した、ヘッダーファイルなどのソースコード<!-- EV-009、EV-010、EV-011 --> |
| HTTP | OpenAPIの記述。ファイルの名前は、`openapi.yaml`又は`openapi.json`とする。<!-- EV-005、EV-012 --> |
| メッセージ駆動 | AsyncAPIの記述。ファイルの名前は、`asyncapi.yaml`又は`asyncapi.json`とする。<!-- EV-013、EV-014 --> |
| gRPC | Protocol Buffersの定義<!-- EV-015 --> |
| GraphQL | 型システム定義言語による定義<!-- EV-016、EV-017 --> |

### 2.3 他の文書との関係

外部システムとの間のAPIの一覧は、要件を記載する仕様書の外部インターフェースに記載する。API仕様書には、各APIの詳細を[表3](#table-3)のように記載する。<!-- EV-018、EV-019、EV-020 -->

<a id="table-3"></a>表3−外部インターフェースの記載先

| 記載内容 | 記載先 |
| --- | --- |
| インターフェースの一覧 | 要件を記載する仕様書の外部インターフェース<!-- EV-018 --> |
| データ項目 | 契約ファイルのスキーマ又は型の定義<!-- EV-019 --> |
| 処理説明 | API仕様書の処理説明<!-- EV-020、EV-007 --> |

## 3 記載する項目

### 3.1 API共通定義の記載項目

全てのAPIに共通する事項は、[表4](#table-4)の節に分けて記載する。表にするのは、接続先及び共通パラメーターのように行が繰り返される事項に限り、その他の事項は文又は箇条書きで記載する。該当しない節は削除する。<!-- EV-021、EV-022 -->

<a id="table-4"></a>表4−API共通定義の節

| 節 | 内容 |
| --- | --- |
| 概要 | APIが提供する機能の概要、APIのバージョン及び契約ファイルへのリンク。特定のプログラム、ソフトウェア部品又は外部システムと連携するAPIの場合は、それらを識別する名称を接続先相手として記載する。<!-- EV-006、EV-023、EV-018、EV-024 --> |
| 接続方式及びデータ形式 | 関数呼び出し、通信プロトコルなどの、APIを実現する方式、並びにJSON、バイナリなどのデータの形式及び文字コード。ネットワークを介して呼び出すAPIでは、試験環境、本番環境などの環境ごとの接続先及びその説明を表で記載する。<!-- EV-002、EV-021、EV-025、EV-026、EV-027、EV-028 --> |
| 認証 | APIキー、OAuthなどの認証及び認可の方式<!-- EV-029、EV-030 --> |
| 共通パラメーター | 全てのAPIに共通するヘッダー、引数などのパラメーター。各APIのリクエストと同じ形式で記載する。<!-- EV-022 --> |
| 利用制限 | 単位時間当たりの呼び出しの回数、データの大きさなどの上限、及び上限を超えた場合の応答<!-- EV-031 --> |

### 3.2 API一覧の記載項目

APIの一覧は、APIの方式ごとに節を設け、[表5](#table-5)の列で記載する。使わない方式の節は削除する。パラメーターは一覧に記載せず、各APIの節に記載する。<!-- EV-018、EV-032 -->

<a id="table-5"></a>表5−API一覧の列

| 方式 | 列 |
| --- | --- |
| 関数 | 関数、概要<!-- EV-032、EV-009 --> |
| REST | API名、HTTPメソッド及びパス、概要<!-- EV-033、EV-032、EV-009 --> |
| gRPC | メソッド、概要 |
| メッセージ | メッセージ、宛先、概要 |

最初の列は、APIを特定する名前とし、各APIの節へのリンクとする。概要には、APIの目的の要約を記載する。<!-- EV-033 -->

本APIから呼び出し元へ送るWebhookなどの通知も、メッセージのAPIとして記載する。通知を受け取った側が返すレスポンスも記載する。<!-- EV-034 -->

### 3.3 処理説明の記載項目

APIを用いたデータのやりとりの方式は、処理ごとに節を設け、[表6](#table-6)の項で記載する。<!-- EV-020、EV-007 -->

<a id="table-6"></a>表6−処理説明の項

| 項 | 内容 |
| --- | --- |
| 概要 | 処理の目的及び概要<!-- EV-020 --> |
| 前提条件 | 処理を始める前に成り立っている必要がある条件、及び事前に行う処理<!-- EV-035 --> |
| 処理フロー | データのやりとりに必要な手順及び内容を、実行する順に記載したもの。終了処理も含める。<!-- EV-036、EV-037、EV-007 --> |
| 異常時処理 | 例外が発生した場合の対応及び回復手順。タイムアウトなどで結果が不明な場合の、照会、取り消しなどの対処も含める。<!-- EV-038、EV-039 --> |
| 制約事項 | 処理時間などの制約事項 |
| シーケンス図 | 呼び出し元、本API及び外部システムの間でAPIを呼び出す順序を示すUMLのシーケンス図。複数のAPIを決められた順に呼び出す処理で、APIをどの順序で使うかが分かるようにする。<!-- EV-040、EV-041 --> |

### 3.4 状態遷移の記載項目

APIの呼び出し又は事象によって状態が変わるデータがある場合は、APIの呼び出し又は事象ごとに、[表7](#table-7)の項目を記載する。<!-- EV-042 -->

<a id="table-7"></a>表7−状態遷移の記載項目

| 項目 | 内容 |
| --- | --- |
| API又は事象 | 状態を変えるAPI、又は有効期限の超過などの事象 |
| 実施前の状態 | APIの呼び出し又は事象の前の状態 |
| 実施後の状態 | APIの呼び出し又は事象の後の状態 |
| 通知 | 状態が変わったときに呼び出し元へ送る通知 |

### 3.5 エラー一覧の記載項目

全てのAPIで使うエラーは、エラー一覧として[表8](#table-8)の項目で記載する。<!-- EV-043、EV-044 -->

<a id="table-8"></a>表8−エラー一覧の記載項目

| 項目 | 内容 |
| --- | --- |
| 識別子 | エラーコード、例外の名前、HTTPのProblem Detailsのtypeなどの、エラーを特定する名前<!-- EV-045 --> |
| ステータスコード | HTTPのAPIではHTTPステータスコード、gRPCのAPIではgRPCのステータスコード。ステータスコードがない方式では、この項目を設けない。<!-- EV-044 --> |
| 意味 | エラーの意味<!-- EV-044 --> |
| 対処 | エラーが発生した場合に呼び出し側が行うこと<!-- EV-007 --> |

### 3.6 APIごとの記載項目

APIは、方式ごとに章を設け、APIごとに節を設けて、[表9](#table-9)の項をこの順に設ける。使わない方式の章は削除する。契約ファイルの記法で書ける事項は、契約ファイルに記載する。<!-- EV-046、EV-047、EV-048、EV-049、EV-050 -->

<a id="table-9"></a>表9−方式ごとの項

| 関数 | REST | gRPC | メッセージ |
| --- | --- | --- | --- |
| 概要 | 概要 | 概要 | 概要 |
| 前提条件 | 前提条件 | 前提条件 | 前提条件 |
| 関数 | パス | メソッド | 宛先 |
| 入力 | リクエスト | リクエスト | メッセージ |
| 出力 | レスポンス | レスポンス | − |
| エラー | エラー | エラー | エラー |
| 制約事項 | 制約事項 | 制約事項 | 制約事項 |
| 例 | 例 | 例 | 例 |

各項には、[表10](#table-10)の内容を記載する。

<a id="table-10"></a>表10−項の内容

| 項 | 内容 |
| --- | --- |
| 概要 | APIが提供する機能、及び呼び出しの後に成り立つ条件（事後条件）。データの変更などの副作用も含める。<!-- EV-051、EV-052 --> |
| 前提条件 | APIを呼び出すために必要な権限、OAuthのスコープなどの、呼び出す前に成り立っている必要がある条件（事前条件）<!-- EV-053、EV-054、EV-055、EV-056 --> |
| 関数、パス、メソッド及び宛先 | 関数の宣言、及び利用に必要なヘッダーファイル、ライブラリなど。RESTではHTTPメソッド及びパス、gRPCではサービス名を含むメソッド名及びRPCの種類、メッセージではトピック、キュー、WebhookのURLなどの宛先<!-- EV-009、EV-048、EV-049、EV-057、EV-058 --> |
| 入力、リクエスト及びメッセージ | 引数、パラメーター、リクエストの本文又はメッセージ。入力と出力とを兼ねる引数も含める。入力がない場合は、その旨を記載する。<!-- EV-050、EV-010、EV-059、EV-060 --> |
| 出力及びレスポンス | 戻り値、出力引数又はレスポンスの本文、及びその形式。入力と出力とを兼ねる引数も含める。HTTPのAPIでは、成功した場合に返すHTTPステータスコードも記載する。<!-- EV-050、EV-061、EV-011、EV-059、EV-062、EV-063、EV-064 --> |
| エラー | このAPIで発生するエラーの、エラー一覧の識別子及び発生条件。メッセージでは、受け取った側が処理できなかった場合の再送の回数及び間隔<!-- EV-050、EV-045、EV-065、EV-066、EV-067 --> |
| 制約事項 | スレッドセーフ又は非同期シグナル安全であるか、同期か非同期か、呼び出し側が設定するタイムアウトの推奨値及びタイムアウトした場合の対処、べき等であるかどうかなどの制約事項<!-- EV-003、EV-004、EV-068、EV-069、EV-070、EV-071 --> |
| 例 | 呼び出しのコード、又はリクエスト及びレスポンスの例<!-- EV-072、EV-073 --> |

### 3.7 パラメーターの記載項目

パラメーターは、方式及び置く場所ごとに表を分け、最初の列を[表11](#table-11)とし、続けて[表12](#table-12)の列を設ける。出力の表には、既定値の列を設けない。関数の出力の表には、必須の列も設けない。<!-- EV-074、EV-019 -->

<a id="table-11"></a>表11−パラメーターの表の最初の列

| 方式 | 表 | 最初の列 |
| --- | --- | --- |
| 関数 | 入力 | 引数 |
| 関数 | 出力 | 戻り値又は引数 |
| REST | パラメーター | パラメーター、及びパス、クエリ、ヘッダー又はクッキーを示す位置<!-- EV-075、EV-076 --> |
| REST | リクエスト及びレスポンスの本文 | パス |
| REST | レスポンスのヘッダー | ヘッダー |
| gRPC | リクエスト及びレスポンス | フィールド、及びフィールド番号<!-- EV-077 --> |
| メッセージ | ヘッダー | ヘッダー |
| メッセージ | 本文 | パス |

<a id="table-12"></a>表12−パラメーターの表に続けて設ける列

| 列 | 内容 |
| --- | --- |
| 項目名 | データ項目を特定するための名称<!-- EV-078 --> |
| 項目説明 | 当該APIでの使い方及び意味<!-- EV-074、EV-078 --> |
| 必須 | 必須、任意又は条件付きで必須（その条件）<!-- EV-079 --> |
| 型 | データ項目のデータ型（文字列、整数、真偽値、構造体など）<!-- EV-074、EV-050、EV-080 --> |
| 既定値 | 省略した場合に使われる値 |
| 値域 | 許容する値の範囲、桁数又はバイト数、繰り返す場合の要素数、列挙する値、形式及び単位。値がないこと（null）を許す場合は、その旨も記載する。<!-- EV-074、EV-050、EV-021、EV-081、EV-078 --> |

JSONの項目は、次のように記載する。<!-- EV-082、EV-083、EV-084 -->

- “パス”の列には、JSONでの項目の位置を、“parent”、“parent.child”のような親の項目からたどる形で記載する。この“パス”は、HTTPのパスとは異なる。gRPCの入れ子のメッセージ型のフィールドも、同じ形で記載する。
- 型は、String、Number、Integer、Boolean、Object、Array又はArray<要素の型>のいずれかとする。Array<要素の型>は、要素の型が決まっている配列を表す。

## 4 互換性及びバージョン

APIのバージョンは、メジャー、マイナー及びパッチの3つの数で表す。互換性のない変更ではメジャーバージョンを、後方互換性のある機能の追加ではマイナーバージョンを、後方互換性のある不具合の修正ではパッチバージョンを上げる。<!-- EV-023 -->

API、フィールドなどの追加は、同じメジャーバージョンに含める。ただし、既存の入力に、必須の項目を追加しない。既存の要素の削除及び名前の変更、並びに利用者のコードを壊すおそれのある振る舞い又は意味の変更は、互換性を失う変更として扱い、新しいメジャーバージョンで行う。<!-- EV-085、EV-086、EV-087、EV-088、EV-089 -->

関数呼び出しのAPIでは、構造体へのメンバーの追加、引数の追加などによって、再コンパイルせずに動作していたプログラムが動作しなくなる場合がある。その変更は、互換性を失う変更として扱う。<!-- EV-090、EV-091 -->

非推奨にするAPI及びパラメーターは、APIの概要又はパラメーターの項目説明に、非推奨であること、移行先及び廃止の予定時期を記載する。<!-- EV-092、EV-093 -->

## 参考文献

| 本書の章 | 参考文献 | 概要 |
| --- | --- | --- |
| 3章 | [Core concepts, architecture and lifecycle \| gRPC](https://grpc.io/docs/what-is-grpc/core-concepts/) | gRPCのサービス定義、RPCの種類、デッドライン及びメタデータの説明。 |
| 3章 | [Language Guide (proto 3) \| Protocol Buffers Documentation](https://protobuf.dev/programming-guides/proto3/) | Protocol Buffersのメッセージ型、フィールド番号などの説明。 |
| 3章 | [3.0.0 \| AsyncAPI Initiative for event-driven APIs](https://www.asyncapi.com/docs/reference/specification/v3.0.0) | メッセージ駆動のAPIの宛先及びメッセージを記述する仕様。 |
| 3章 | [Amazon SQS でのデッドレターキューの使用 - Amazon Simple Queue Service](https://docs.aws.amazon.com/ja_jp/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html) | 処理できなかったメッセージの再試行及びデッドレターキューの説明。 |
| 3章 | [JSON Schema Validation: A Vocabulary for Structural Validation of JSON](https://json-schema.org/draft/2020-12/json-schema-validation) | JSONの値の型及び検証の規則を定めたJSON Schemaの仕様。 |
| 3章 | [Web API 設計のベスト プラクティス - Azure Architecture Center \| Microsoft Learn](https://learn.microsoft.com/ja-jp/azure/architecture/best-practices/api-design) | HTTPのAPIの設計の実践を示す、Microsoftのアーキテクチャガイド。 |
| 3章 | [AIP-161: Field masks](https://google.aip.dev/161) | フィールドを“.”で区切ったパスで指定する方法を定めた、GoogleのAPI設計指針。 |
| 3章 | [RFC 8259: The JavaScript Object Notation (JSON) Data Interchange Format](https://www.rfc-editor.org/rfc/rfc8259) | JSONの構文及び型を定めたIETFの標準。 |
| 1章<br>2章<br>3章 | [IEEE 1016-2009 - Systems Design](https://standards.ieee.org/ieee/1016/4502/) | ソフトウェア設計記述の情報内容及び構成を定めるIEEEの規格。 |
| 2章<br>3章 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) | 外部インタフェース一覧、外部インタフェース項目説明及び外部インタフェース処理説明の定義を示す、IPAのガイド。 |
| 1章<br>3章 | [Definitions](https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap03.html) | スレッドセーフなどの用語を定義する、POSIX.1-2024の章。 |
| 2章<br>3章 | [Introduction](https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap01.html) | 関数の仕様の記載項目を示す、POSIX.1-2024のシステムインターフェースの章。 |
| 2章<br>3章<br>4章 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) | 関数の引数、戻り値、事前条件、事後条件などを記述するDoxygenのコマンドの説明。 |
| 2章<br>3章<br>4章 | [セマンティック バージョニング 2.0.0](https://semver.org/lang/ja/) | APIの変更とバージョン番号の上げ方との対応を定めた仕様。 |
| 2章<br>3章<br>4章 | [OpenAPI Specification v3.2.1](https://spec.openapis.org/oas/latest.html) | HTTP APIのインターフェースを記述する形式を定めた仕様。 |
| 3章 | [Invoke - AWS Lambda](https://docs.aws.amazon.com/ja_jp/lambda/latest/api/API_Invoke.html) | リクエストの構文、パラメーター、レスポンス、エラーなどを示す、AWS LambdaのAPIリファレンスのページ。 |
| 3章 | [共通パラメータ - AWS Lambda](https://docs.aws.amazon.com/ja_jp/lambda/latest/api/CommonParameters.html) | 全てのアクションに共通するパラメーターを示す、AWS LambdaのAPIリファレンスのページ。 |
| 3章 | [共通エラー - AWS Lambda](https://docs.aws.amazon.com/ja_jp/lambda/latest/api/CommonErrors.html) | 全てのアクションに共通するエラーを示す、AWS LambdaのAPIリファレンスのページ。 |
| 3章 | [Cloud Resource Manager API \| Google Cloud Documentation](https://docs.cloud.google.com/resource-manager/reference/rest) | サービスエンドポイント及びメソッドの一覧を示す、Google CloudのAPIリファレンスの概要のページ。 |
| 3章 | [Method: projects.get \| Resource Manager \| Google Cloud Documentation](https://docs.cloud.google.com/resource-manager/reference/rest/v3/projects/get) | HTTPリクエスト、パラメーター、レスポンス及び認可のスコープを示す、Google CloudのAPIリファレンスのページ。 |
| 3章 | [ユーザーを取得する - Microsoft Graph v1.0 \| Microsoft Learn](https://learn.microsoft.com/ja-jp/graph/api/user-get?view=graph-rest-1.0) | アクセス許可、HTTP要求、要求本文、応答及び例を示す、Microsoft GraphのAPIリファレンスのページ。 |
| 3章 | [Microsoft Graph のエラー応答とリソースの種類 - Microsoft Graph \| Microsoft Learn](https://learn.microsoft.com/ja-jp/graph/errors) | 返す可能性のあるHTTPステータスコードの一覧を示す、Microsoft Graphのエラーの説明。 |
| 3章 | [JavaScript API Reference \| Supabase Docs](https://supabase.com/docs/reference/javascript/auth-signup) | 関数の呼び出しの形式、パラメーター及び戻り値の型を示す、SupabaseのJavaScriptクライアントのリファレンス。 |
| 3章 | [man-pages(7) - Linux manual page](https://man7.org/linux/man-pages/man7/man-pages.7.html) | Linuxのマニュアルページの節の構成を定めた規約。 |
| 3章 | [attributes(7) - Linux manual page](https://man7.org/linux/man-pages/man7/attributes.7.html) | 関数を呼び出す場合のスレッド安全性などの属性を示す、Linuxのマニュアルページ。 |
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
| EV-004 | [Definitions](https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap03.html) 3.28 | A function that can be called, without restriction, from signal-catching functions. |
| EV-005 | [OpenAPI Specification v3.2.1](https://spec.openapis.org/oas/latest.html) Introduction | The OpenAPI Specification (OAS) defines a standard, programming language-agnostic interface description for HTTP APIs, which allows both humans and computers to discover and understand the capabilities of a service without requiring access to source code, additional documentation, or inspection of network traffic. |
| EV-006 | [セマンティック バージョニング 2.0.0](https://semver.org/lang/ja/) 仕様 1 | セマンティック バージョニングを適用するソフトウェアはパブリックAPIを宣言しなければなりません（MUST）。このAPIはコード自体で表現されているかもしれませんし、明確に文書として存在してるかもしれません。 |
| EV-007 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 4.1 | 外部システムとのデータのやりとりに必要な手順と内容を明確にする。／例外が発生した場合の対応を明確にする。 |
| EV-008 | [IEEE 1016-2009 - Systems Design](https://standards.ieee.org/ieee/1016/4502/) 5.8.3 | Interface definition languages (IDL), UML component diagram (OMG [B28]). |
| EV-009 | [Introduction](https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap01.html) Format of Entries | This section summarizes the use of the entry being described. If it is necessary to include a header to use this function, the names of such headers are shown |
| EV-010 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) \param | Starts a parameter description for a function parameter with name <parameter-name>, followed by a description of the parameter. |
| EV-011 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) \return | Starts a return value description for a function. |
| EV-012 | [OpenAPI Specification v3.2.1](https://spec.openapis.org/oas/latest.html) 4.1 | It is RECOMMENDED that the entry document of an OAD be named openapi.json or openapi.yaml. |
| EV-013 | [AsyncAPI 3.1.0](https://www.asyncapi.com/docs/reference/specification/v3.1.0) Introduction | The AsyncAPI Specification is a project used to describe message-driven APIs in a machine-readable format. |
| EV-014 | [AsyncAPI 3.1.0](https://www.asyncapi.com/docs/reference/specification/v3.1.0) File Structure | By convention, the AsyncAPI Specification (A2S) file is named asyncapi.json or asyncapi.yaml. |
| EV-015 | [Introduction to gRPC](https://grpc.io/docs/what-is-grpc/introduction/) Overview | gRPC can use protocol buffers as both its Interface Definition Language (IDL) and as its underlying message interchange format. |
| EV-016 | [GraphQL Specification](https://spec.graphql.org/September2025/) 3 | The GraphQL Type system describes the capabilities of a GraphQL service and is used to determine if a requested operation is valid, to guarantee the type of response results, and describes the input types of variables to determine if values provided at request time are valid. |
| EV-017 | [GraphQL Specification](https://spec.graphql.org/September2025/) 3 | The type system definition language is used throughout the remainder of this specification document when illustrating example type systems. |
| EV-018 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 1.1 | 当該システムと関連するシステムとの間でデータのやりとりが行われるインタフェースを一覧形式にまとめたもの |
| EV-019 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 3.1 | 外部インタフェースに用いられるデータ項目とそれを構成する詳細の属性情報を一覧表形式で表したもの |
| EV-020 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 4.1 | 外部システムとのデータのやりとりの方式について、その概要を記述したもの |
| EV-021 | [IEEE 1016-2009 - Systems Design](https://standards.ieee.org/ieee/1016/4502/) 5.8.2.1 | The rules governing the interaction include the communications protocol, data format, acceptable values, and the meaning of each value. |
| EV-022 | [共通パラメータ - AWS Lambda](https://docs.aws.amazon.com/ja_jp/lambda/latest/api/CommonParameters.html) | 次のリストには、すべてのアクションが署名バージョン 4 リクエストにクエリ文字列で署名するために使用するパラメータを示します。アクション固有のパラメータは、アクションのトピックに示されています。 |
| EV-023 | [セマンティック バージョニング 2.0.0](https://semver.org/lang/ja/) 概要 | APIの変更に互換性のない場合はメジャーバージョンを、 後方互換性があり機能性を追加した場合はマイナーバージョンを、 後方互換性を伴うバグ修正をした場合はパッチバージョンを上げます。 |
| EV-024 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 1.2 | 当該システムと関連する外部システムを識別する名称 |
| EV-025 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 1.2 | 外部インタフェースが具体的にどのような仕組みで実現されるかの方式の説明 |
| EV-026 | [OpenAPI Specification v3.2.1](https://spec.openapis.org/oas/latest.html) 4.1.1 servers | An array of Server Objects, which provide connectivity information to a target server. |
| EV-027 | [API標準設計ガイド・基礎編（付録：サイト利用規約テンプレート）](https://www.ipa.go.jp/digital/data/jod03a000000a82y-att/api_standard_design_guide.pdf) 2.2 | サーバセクションで、API が提供されるサーバの URL や説明を試験環境/本番環境毎に記述する。 |
| EV-028 | [Cloud Resource Manager API \| Google Cloud Documentation](https://docs.cloud.google.com/resource-manager/reference/rest) Service endpoint | A service endpoint is a base URL that specifies the network address of an API service. One service might have multiple service endpoints. |
| EV-029 | [OpenAPI Specification v3.2.1](https://spec.openapis.org/oas/latest.html) 4.1.1 security | A declaration of which security mechanisms can be used across the API. |
| EV-030 | [API標準設計ガイド・基礎編（付録：サイト利用規約テンプレート）](https://www.ipa.go.jp/digital/data/jod03a000000a82y-att/api_standard_design_guide.pdf) 3.2 | API キーや OAuth 等の認証方式、アクセス制限 |
| EV-031 | [RFC 6585: Additional HTTP Status Codes](https://www.rfc-editor.org/rfc/rfc6585.html) 4 | The 429 status code indicates that the user has sent too many requests in a given amount of time ("rate limiting"). |
| EV-032 | [Cloud Resource Manager API \| Google Cloud Documentation](https://docs.cloud.google.com/resource-manager/reference/rest) Service endpoint | This service has the following service endpoint and all URIs below are relative to this service endpoint: |
| EV-033 | [Introduction](https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap01.html) Format of Entries | This section gives the name or names of the entry and briefly states its purpose. |
| EV-034 | [PreAuth and Capture - PayPay Open Payment API Documentation](https://www.paypay.ne.jp/opa/doc/jp/v1.0/preauth_capture) Webhookの設定 | PayPayは、アカウントでイベントが発生したときにアプリケーションに通知するWebhookを送信します。／Webhook処理が正常に終了した場合、`200 OK` のHTTPステータスコードを返してください。 |
| EV-035 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 4.2 | 処理説明（事前条件）／当該処理の事前処理について概要を記述する。 |
| EV-036 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 4.2 | 処理説明（本処理）／主処理について概要を記述する。 |
| EV-037 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 4.2 | 処理説明（終了条件）／当該処理の終了処理について概要を記述する。 |
| EV-038 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 4.2 | 処理説明（例外条件）／例外が発生した場合の対応や、回復手順などの概要を記述する。 |
| EV-039 | [PreAuth and Capture - PayPay Open Payment API Documentation](https://www.paypay.ne.jp/opa/doc/jp/v1.0/preauth_capture) 状態が不明な決済の処理 | 取引の状況を照会するには、照会APIを使用してください。PayPayにおいて元の取引が失敗になっているか存在しない場合は、同じ取引として新しいトランザクションを開始できます。／キャンセルAPIが提供されている場合は、取引をキャンセルすることもできます。 |
| EV-040 | [DS-464-2 APIテクニカルガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/fe5f0631-c978-42db-8416-6759cfa7e53a/f6ca1b7b/20241001_policies_development_management_outline_04.pdf) 2.2 2) | 特に手続API（一連の処理を通じ、手続に関する機能を提供するものをいう。）では、既定のフローに従って順次APIを呼び出すことが多いため、API間の繋がりを示すAPI管理等の仕組みがあることが望ましい。 |
| EV-041 | [PreAuth and Capture - PayPay Open Payment API Documentation](https://www.paypay.ne.jp/opa/doc/jp/v1.0/preauth_capture) 変更履歴 | 増額ReAuthorize処理と減額ReAuthorize処理のシーケンスフロー図を追加しました。 |
| EV-042 | [PreAuth and Capture - PayPay Open Payment API Documentation](https://www.paypay.ne.jp/opa/doc/jp/v1.0/preauth_capture) 基本的なステータスの遷移 | イベント毎の基本的なステータスの遷移と、WEBHOOK通知については下記の通りとなります。／実施処理／実施前／実施後／WEBHOOK通知 |
| EV-043 | [共通エラー - AWS Lambda](https://docs.aws.amazon.com/ja_jp/lambda/latest/api/CommonErrors.html) | このセクションでは、AWS のすべてのサービスの API アクションに共通のエラーを一覧表示しています。このサービスの API アクションに固有のエラーについては、その API アクションのトピックを参照してください。 |
| EV-044 | [Microsoft Graph のエラー応答とリソースの種類 - Microsoft Graph \| Microsoft Learn](https://learn.microsoft.com/ja-jp/graph/errors) HTTP 状態コード | 次の表は、返される可能性のある HTTP ステータス コードの一覧とその説明を示します。 |
| EV-045 | [Introduction](https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap01.html) Format of Entries | This section gives the symbolic names of the error values returned by a function or stored into a variable accessed through the symbol errno if an error occurs. |
| EV-046 | [Invoke - AWS Lambda](https://docs.aws.amazon.com/ja_jp/lambda/latest/api/API_Invoke.html) | リクエストの構文／URI リクエストパラメータ／リクエストボディ／レスポンスの構文／レスポンス要素／エラー |
| EV-047 | [ユーザーを取得する - Microsoft Graph v1.0 \| Microsoft Learn](https://learn.microsoft.com/ja-jp/graph/api/user-get?view=graph-rest-1.0) | アクセス許可／HTTP 要求／オプションのクエリ パラメーター／要求ヘッダー／要求本文／応答／例 |
| EV-048 | [man-pages(7) - Linux manual page](https://man7.org/linux/man-pages/man7/man-pages.7.html) Sections within a manual page | NAME／LIBRARY／SYNOPSIS／CONFIGURATION／DESCRIPTION／OPTIONS／PARAMETERS／EXIT STATUS／RETURN VALUE／ERRORS |
| EV-049 | [JavaScript API Reference \| Supabase Docs](https://supabase.com/docs/reference/javascript/auth-signup) signUp | signUp(credentials)／Creates a new user.／Parameters／Return Type |
| EV-050 | [IEEE 1016-2009 - Systems Design](https://standards.ieee.org/ieee/1016/4502/) 5.8.2.1 | This attribute provides a description of the input ranges, the meaning of inputs and outputs, the type and format of each input or output, and output error codes. |
| EV-051 | [Introduction](https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap01.html) Format of Entries | This section describes the functionality of the function or header. |
| EV-052 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) \post | Starts a paragraph where the postcondition of an entity can be described. |
| EV-053 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) \pre | Starts a paragraph where the precondition of an entity can be described. |
| EV-054 | [OpenAPI Specification v3.2.1](https://spec.openapis.org/oas/latest.html) Security Requirement Object | Lists the required security schemes to execute this operation. |
| EV-055 | [Method: projects.get \| Resource Manager \| Google Cloud Documentation](https://docs.cloud.google.com/resource-manager/reference/rest/v3/projects/get) Authorization scopes | Requires one of the following OAuth scopes: |
| EV-056 | [Invoke - AWS Lambda](https://docs.aws.amazon.com/ja_jp/lambda/latest/api/API_Invoke.html) | このオペレーションには lambda:InvokeFunction アクションに対するアクセス許可が必要です。 |
| EV-057 | [Core concepts, architecture and lifecycle \| gRPC](https://grpc.io/docs/what-is-grpc/core-concepts/) Service definition | gRPC lets you define four kinds of service method:／Unary RPCs where the client sends a single request to the server and gets a single response back／Server streaming RPCs where the client sends a request to the server and gets a stream to read a sequence of messages／Client streaming RPCs where the client writes a sequence of messages and sends them to the server／Bidirectional streaming RPCs where both sides send a sequence of messages using a read-write stream. |
| EV-058 | [3.0.0 \| AsyncAPI Initiative for event-driven APIs](https://www.asyncapi.com/docs/reference/specification/v3.0.0) Channel Object | The address is typically the "topic name", "routing key", "event type", or "path". |
| EV-059 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) \param | The \param command has an optional attribute, <dir>, specifying the direction of the parameter. Possible values are "[in]", "[out]", and "[in,out]"; |
| EV-060 | [ユーザーを取得する - Microsoft Graph v1.0 \| Microsoft Learn](https://learn.microsoft.com/ja-jp/graph/api/user-get?view=graph-rest-1.0) 要求本文 | このメソッドには、要求本文を指定しません。 |
| EV-061 | [Introduction](https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap01.html) Format of Entries | This section indicates the possible return values, if any. |
| EV-062 | [API仕様書～告示API、中間API編～](https://www.digital.go.jp/assets/contents/node/information/field_ref_resources/0ac7897f-acd6-47c6-a579-48339d4805e0/8849d4f4/20241218_news_laws-digital-hackathon_api-specification-document_02.pdf) 3 c | 下記一覧記載のフィールドで構成するJSON 形式のデータを返却します。 |
| EV-063 | [ユーザーを取得する - Microsoft Graph v1.0 \| Microsoft Learn](https://learn.microsoft.com/ja-jp/graph/api/user-get?view=graph-rest-1.0) 応答 | 成功した場合、このメソッドは 200 OK 応答コードと、応答本文で user オブジェクトを返します。 |
| EV-064 | [Invoke - AWS Lambda](https://docs.aws.amazon.com/ja_jp/lambda/latest/api/API_Invoke.html) レスポンス要素 | アクションが成功すると、以下の HTTP レスポンスが返されます。 |
| EV-065 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) \exception | Starts an exception description for an exception object with name <exception-object>. |
| EV-066 | [Invoke - AWS Lambda](https://docs.aws.amazon.com/ja_jp/lambda/latest/api/API_Invoke.html) エラー | すべてのアクションに共通のエラーについては、「共通エラー」を参照してください。 |
| EV-067 | [Amazon SQS でのデッドレターキューの使用 - Amazon Simple Queue Service](https://docs.aws.amazon.com/ja_jp/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html) | Amazon SQS は、デッドレターキュー (DLQ) をサポートしています。これは、正常に処理されなかったメッセージをソースキューから送信する先のターゲットキューとなります。／`maxReceiveCount` は、メッセージがデッドレターキューに移動するまでに、コンシューマがソースキューからメッセージを受信できる回数です。 |
| EV-068 | [attributes(7) - Linux manual page](https://man7.org/linux/man-pages/man7/attributes.7.html) DESCRIPTION | Various function manual pages include a section ATTRIBUTES that describes the safety of calling the function in various contexts. |
| EV-069 | [Invoke - AWS Lambda](https://docs.aws.amazon.com/ja_jp/lambda/latest/api/API_Invoke.html) | 関数は、同期的に (レスポンスを待って)、または非同期的に呼び出すことが可能です。 |
| EV-070 | [PreAuth and Capture - PayPay Open Payment API Documentation](https://www.paypay.ne.jp/opa/doc/jp/v1.0/preauth_capture) Timeout | 推奨タイムアウト値は各APIで指定されています。／タイムアウトが発生した場合、それは状態が不明な決済として扱ってください。 |
| EV-071 | [Web API 設計のベスト プラクティス - Azure Architecture Center \| Microsoft Learn](https://learn.microsoft.com/ja-jp/azure/architecture/best-practices/api-design) PUT 要求 | PUT 要求は*べき等*である必要があります。 |
| EV-072 | [Introduction](https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap01.html) Format of Entries | This section gives examples of usage, where appropriate. |
| EV-073 | [OpenAPI Specification v3.2.1](https://spec.openapis.org/oas/latest.html) Parameter Object | Example of the parameter’s potential value; see Working With Examples. |
| EV-074 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 3.1 | 構成する項目の型、桁数、説明などを規定する。 |
| EV-075 | [OpenAPI Specification v3.2.1](https://spec.openapis.org/oas/latest.html) Parameter Object | The location of the parameter. |
| EV-076 | [API標準設計ガイド・基礎編（付録：サイト利用規約テンプレート）](https://www.ipa.go.jp/digital/data/jod03a000000a82y-att/api_standard_design_guide.pdf) 2.4 | クエリパラメータ、パスパラメータ、ヘッダパラメータ、クッキーパラメータ等を定義する。 |
| EV-077 | [Language Guide (proto 3) \| Protocol Buffers Documentation](https://protobuf.dev/programming-guides/proto3/) Assigning Field Numbers | You must give each field in your message definition a number between `1` and `536,870,911` with the following restrictions: |
| EV-078 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 3.2 | データ項目を特定するための名称を記述する。／データが繰り返される場合、その繰り返し回数を記述する。／当該システムでの使い方、意味と記述する。 |
| EV-079 | [API仕様書～告示API、中間API編～](https://www.digital.go.jp/assets/contents/node/information/field_ref_resources/0ac7897f-acd6-47c6-a579-48339d4805e0/8849d4f4/20241218_news_laws-digital-hackathon_api-specification-document_02.pdf) 3 b | ※ 告示 ID、告示名称のどちらかを必須指定 |
| EV-080 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 3.2 | データ項目のデータ型（半角英数字、年月日型など）を記述する。 |
| EV-081 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 3.2 | 項目の桁数やバイト数を記述をする。／可変長データか固定長データかの区別を記述する。 |
| EV-082 | [AIP-161: Field masks](https://google.aip.dev/161) Specifying specific fields | Field masks must permit the specification of specific fields in a defined struct, using the `.` character for traversal. |
| EV-083 | [RFC 8259: The JavaScript Object Notation (JSON) Data Interchange Format](https://www.rfc-editor.org/rfc/rfc8259) 1. Introduction | JSON can represent four primitive types (strings, numbers, booleans, and null) and two structured types (objects and arrays). |
| EV-084 | [JSON Schema Validation: A Vocabulary for Structural Validation of JSON](https://json-schema.org/draft/2020-12/json-schema-validation) 6.1.1 | String values MUST be one of the six primitive types ("null", "boolean", "object", "array", "number", or "string"), or "integer" which matches any number with a zero fractional part. |
| EV-085 | [AIP-180: Backwards compatibility](https://google.aip.dev/180) Adding components | In general, new components (interfaces, methods, messages, fields, enums, or enum values) may be added to existing APIs in the same major version. |
| EV-086 | [AIP-180: Backwards compatibility](https://google.aip.dev/180) Adding components | New required fields must not be added to existing request messages or resources. |
| EV-087 | [AIP-180: Backwards compatibility](https://google.aip.dev/180) Removing or renaming components | Removing a component is a backwards incompatible change. |
| EV-088 | [AIP-180: Backwards compatibility](https://google.aip.dev/180) Semantic changes | Therefore, APIs must not change visible behavior or semantics in ways that are likely to break reasonable user code, as such changes will be seen as breaking by those users. |
| EV-089 | [AIP-185: API Versioning](https://google.aip.dev/185) Deprecating API functionality | Deprecations and breaking changes are gated by incorporating them in a new API version. |
| EV-090 | [Policies/Binary Compatibility Issues With C++](https://community.kde.org/Policies/Binary_Compatibility_Issues_With_C%2B%2B) Definition | A library is binary compatible, if a program linked dynamically to a former version of the library continues running with newer versions of the library without the need to recompile. |
| EV-091 | [Policies/Binary Compatibility Issues With C++](https://community.kde.org/Policies/Binary_Compatibility_Issues_With_C%2B%2B) Adding new data members to classes without d-pointer | The biggest problem when writing libraries is, that one cannot safely add data members since this would change the size and layout of every class, struct, or array containing objects of the type, including subclasses. |
| EV-092 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) \deprecated | Starts a paragraph indicating that this documentation block belongs to a deprecated entity. Can be used to describe alternatives, expected life span, etc. |
| EV-093 | [OpenAPI Specification v3.2.1](https://spec.openapis.org/oas/latest.html) Operation Object | Declares this operation to be deprecated. Consumers SHOULD refrain from usage of the declared operation. |
-->
