# API仕様書作成ガイドライン

## 1 はじめに

### 1.1 目的

本書は、API仕様書の作成方法を示し、APIの設計者、実装者、利用者及びテスト担当者の間で拘束力をもつ契約として、APIを記述できるようにすることを目的とする。<!-- EV-001 -->

### 1.2 適用範囲

本書は、プログラム、ソフトウェア部品又は外部システムに機能を提供するAPIの、仕様書の作成方法について規定する。関数呼び出し、共有データ領域、メッセージ及び通信プロトコルのいずれで利用するAPIにも適用する。例えば、ライブラリ、OS、デバイスドライバー、車載ソフトウェアの部品、Webサービス及びメッセージングのAPIを対象とする。<!-- EV-002 -->

[5 HTTP APIの規則](#5-http-apiの規則)は、HTTPを使用するAPIだけに適用する。

注記 関数呼び出し、HTTP、gRPC、GraphQLなどの、APIの方式の選択は、本書では扱わない。本書は、選択した方式のAPIを文書に記載する方法を扱う。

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
| 冪等 | 同じ要求を複数回行った場合に、提供側で意図される効果が、一度の要求の効果と同じになる性質。<!-- EV-006 --> |

## 2 文書の構成

### 2.1 契約ファイル及び補足文書

API仕様書は、契約ファイル及び補足文書で構成する。契約ファイルは、実装の詳細設計に進む前に確定する。<!-- EV-007 -->

契約ファイルは、ソースコードの実装を読まなくても、人及びプログラムがAPIの機能を理解できるように記述する。文書の生成、コードの生成及びテストでは、同じ契約ファイルを使用する。<!-- EV-008、EV-009、EV-010 -->

補足文書には、契約ファイルでは表せない、データのやりとりに必要な手順、例外が発生した場合の対応、業務上の制約及び設計判断の理由を記載する。契約ファイルにある項目は、補足文書に写さず、契約ファイルの定義を参照する。<!-- EV-011 -->

### 2.2 契約ファイルの形式

契約ファイルは、[表2](#table-2)の形式で記述する。表2にない方式では、その方式で標準とされるインターフェース定義言語又はスキーマの定義を使用する。<!-- EV-012 -->

<a id="table-2"></a>表2−契約ファイルの形式

| 方式 | 形式 |
| --- | --- |
| 関数呼び出し | プログラミング言語の宣言と、Doxygen、Javadocなどのドキュメンテーションコメント<!-- EV-013、EV-014、EV-015 --> |
| HTTP | OpenAPI<!-- EV-008 --> |
| メッセージ駆動 | AsyncAPI<!-- EV-016 --> |
| gRPC | Protocol Buffers<!-- EV-017 --> |
| GraphQL | 型システム定義言語<!-- EV-018、EV-019 --> |

関数呼び出しのAPIでは、宣言及びドキュメンテーションコメントを記載したヘッダーファイルなどのソースコードを契約ファイルとし、補足文書からリンクする。OpenAPIの契約ファイルの名前は、`openapi.yaml`又は`openapi.json`とする。<!-- EV-013、EV-020 -->

### 2.3 他の文書との関係

外部システムとの間でデータをやりとりするAPIの一覧は、[ソフトウェア要求仕様書](../../templates/documentation/software-requirements-specification.md)の[2.1 外部インターフェース](../../templates/documentation/software-requirements-specification.md#21-外部インターフェース)に記載する。API仕様書には、各APIの詳細を[表3](#table-3)のように記載する。<!-- EV-021、EV-022、EV-023 -->

<a id="table-3"></a>表3−外部インターフェースの記載先

| 記載内容 | 記載先 |
| --- | --- |
| インターフェースの一覧 | ソフトウェア要求仕様書の外部インターフェース<!-- EV-021 --> |
| データ項目 | 契約ファイルのスキーマ又は型の定義<!-- EV-022 --> |
| やりとりの手順 | 補足文書<!-- EV-023、EV-011 --> |

[ソフトウェア設計記述書](../../templates/documentation/software-design-description.md)の、種別がインターフェースの設計要素には、ソフトウェア要求仕様書に記載していない外部及び内部のインターフェースを記載する。インターフェースの詳細は、API仕様書を参照する。<!-- EV-024、EV-012 -->

### 2.4 補足文書の構成

補足文書は、API全体の記載項目及び操作の一覧を記載する文書、操作又は機能のまとまりごとの文書、並びにエラー種別の一覧で構成する。APIが複数ある場合は、APIごとに分ける。

補足文書の文書番号及びファイル名は、[リファレンス文書作成ガイドライン](reference-guidelines.md)の[8 文書番号及びファイル名](reference-guidelines.md#8-文書番号及びファイル名)による。

## 3 記載する項目

### 3.1 API全体の記載項目

APIの方式によって該当しない項目は、“−”とする。

API全体に共通する事項は、[表4](#table-4)の項目で記載する。<!-- EV-025 -->

<a id="table-4"></a>表4−API全体の記載項目

| 項目 | 内容 |
| --- | --- |
| 目的 | APIが提供する機能の概要 |
| 相手先 | APIを利用するプログラム、ソフトウェア部品又はシステム<!-- EV-021 --> |
| 方式 | 関数呼び出し、通信プロトコルなどの、呼び出す方式<!-- EV-002、EV-025 --> |
| 接続先 | 通信のAPIでは環境ごとの接続先のURLなど、関数呼び出しのAPIではライブラリの名前など<!-- EV-026 --> |
| データ形式 | JSON、バイナリなどのデータの形式及び文字コード<!-- EV-025 --> |
| 認証及び認可 | 呼び出す者を確認する方式、及び操作ごとに必要な権限<!-- EV-027、EV-028 --> |
| 利用制限 | 単位時間当たりの呼び出しの回数、データの大きさなどの上限、及び上限を超えた場合の応答<!-- EV-029 --> |
| 呼び出しの頻度 | 想定する呼び出しの周期又は頻度<!-- EV-030 --> |
| バージョン | APIのバージョン<!-- EV-010、EV-031 --> |

APIの一覧は、[表5](#table-5)の項目で記載する。<!-- EV-021 -->

<a id="table-5"></a>表5−APIの一覧の項目

| 項目 | 内容 |
| --- | --- |
| 識別子 | 操作を一意に識別する名前又は番号 |
| 名前 | 操作の名前<!-- EV-032 --> |
| 概要 | 操作の目的の要約<!-- EV-032 --> |
| 方向 | 利用者からの呼び出し、提供側からのコールバック又は通知、メッセージの送信又は受信の別<!-- EV-033 --> |
| 呼び出し方法 | 関数名、HTTPメソッドとパス、RPCのメソッド名、メッセージのチャネルなど<!-- EV-013 --> |

### 3.2 操作ごとの記載項目

操作ごとに、[表6](#table-6)の項目を記載する。契約ファイルの記法で書ける項目は、契約ファイルに記載する。入力及び出力の各データ項目は、[3.3 データ項目の記載項目](#33-データ項目の記載項目)の属性で記載する。<!-- EV-034、EV-032、EV-013、EV-035、EV-036、EV-037 -->

<a id="table-6"></a>表6−操作ごとの記載項目

| 項目 | 内容 |
| --- | --- |
| 名前 | 操作の名前及び目的の要約<!-- EV-032 --> |
| 構文 | 関数の宣言、HTTPメソッドとパスなどの呼び出しの形式。利用に必要なヘッダーファイルなども記載する。<!-- EV-013 --> |
| 説明 | 操作が提供する機能<!-- EV-035 --> |
| 入力 | 引数、パラメーター又は要求の本文。入力と出力とを兼ねる引数も含める。<!-- EV-034、EV-014、EV-038 --> |
| 出力 | 戻り値、出力引数又は応答の本文。入力と出力とを兼ねる引数も含める。<!-- EV-034、EV-036、EV-015、EV-038 --> |
| エラー | エラーごとのエラーコード、例外又はステータスコードと、その発生条件<!-- EV-034、EV-037、EV-039 --> |
| 事前条件 | 呼び出す前に成り立っている必要がある条件<!-- EV-040 --> |
| 事後条件 | 呼び出しの後に成り立つ条件。データの変更などの副作用を含む。<!-- EV-041 --> |
| 資源の管理 | メモリ、ハンドルなどの資源を確保する側及び解放する側、並びにその資源を使える期間 |
| 並行性 | スレッドセーフ、再入可能又は非同期シグナル安全であるか、同期か非同期か、処理の完了まで待つかなどの、並行して呼び出す場合の性質。割り込み処理から呼び出せるかどうかも含める。<!-- EV-003、EV-004、EV-005、EV-042 --> |
| タイミング | 呼び出しの周期、呼び出しの順序、応答時間などの、時間に関する制約<!-- EV-030 --> |
| 使用例 | 呼び出しのコード、又は要求及び応答の例<!-- EV-043、EV-044 --> |

### 3.3 データ項目の記載項目

入力及び出力のデータ項目には、[表7](#table-7)の属性を記載する。<!-- EV-045、EV-022 -->

<a id="table-7"></a>表7−データ項目の属性

| 属性 | 内容 |
| --- | --- |
| 項目名 | データ項目を特定するための名称<!-- EV-046 --> |
| 識別子 | 契約ファイル又はソースコードでの、フィールド名、引数名などの名前 |
| 説明 | 項目の意味及び用途<!-- EV-045、EV-046 --> |
| 必須 | 必須か任意か |
| データ型 | 文字列、整数、真偽値、構造体などの型<!-- EV-045、EV-034 --> |
| 多重度 | 繰り返す回数<!-- EV-046 --> |
| 既定値 | 省略した場合に使われる値 |
| 値域 | 許容する値の範囲、列挙する値、桁数、形式及び単位。値がないこと（null）を許す場合は、その旨も記載する。<!-- EV-045、EV-034、EV-025 --> |

## 4 互換性及びバージョン

APIのバージョンは、メジャー、マイナー及びパッチの3つの数で表す。互換性のない変更ではメジャーバージョンを、後方互換性のある機能の追加ではマイナーバージョンを、後方互換性のある不具合の修正ではパッチバージョンを上げる。<!-- EV-031 -->

操作、フィールドなどの追加は、同じメジャーバージョンに含める。ただし、既存の入力に、必須の項目を追加しない。既存の要素の削除及び名前の変更、並びに利用者のコードを壊すおそれのある振る舞い又は意味の変更は、互換性を失う変更として扱い、新しいメジャーバージョンで行う。<!-- EV-047、EV-048、EV-049、EV-050、EV-051 -->

関数呼び出しのAPIでは、構造体へのメンバーの追加、引数の追加などによって、再コンパイルせずに動作していたプログラムが動作しなくなる場合がある。その変更は、互換性を失う変更として扱う。<!-- EV-052、EV-053 -->

非推奨にする操作及び項目には、非推奨であること、移行先及び廃止の予定時期を記載する。<!-- EV-054、EV-055 -->

## 5 HTTP APIの規則

### 5.1 リソース名

リソースの集合を表すパスの区画は、`/users`、`/orders`のように、リソースを表す名詞の複数形とする。個別のリソースは、`/users/{userId}`のように識別子で指定する。<!-- EV-056 -->

標準のメソッドで簡単に表せない操作だけを、カスタムメソッドとして定義する。副作用がある操作、又はリソース若しくはデータを変更するカスタムメソッドは、`POST`で要求する。<!-- EV-057、EV-058、EV-059 -->

### 5.2 HTTPメソッドの意味

HTTPメソッドは、[表8](#table-8)の用途で使用する。冪等なメソッドでは、同じ要求を再送しても、意図される効果が一度の要求と同じになるようにする。<!-- EV-006、EV-060 -->

<a id="table-8"></a>表8−HTTPメソッドの用途

| メソッド | 用途 | 冪等性 |
| --- | --- | --- |
| `GET` | リソースの現在の表現を取得する。 | あり<!-- EV-061、EV-060 --> |
| `POST` | リソース独自の意味に従って、要求に含めた表現を処理させる。作成及びカスタムメソッドに使う。 | なし<!-- EV-059、EV-060 --> |
| `PUT` | リソースの状態を、要求に含めた表現で作成又は置換する。 | あり<!-- EV-062、EV-060 --> |
| `PATCH` | 要求に含めた変更の集合を、リソースに適用する。 | なし。冪等になるように要求することはできる。<!-- EV-063、EV-064、EV-065 --> |
| `DELETE` | 対象のリソースを削除する。 | あり<!-- EV-066、EV-060 --> |

`PATCH`の再送を許す場合は、リソースが更新されていないことを前提条件とする要求（条件付き要求）など、冪等に要求する方法を契約ファイルに記載する。<!-- EV-065、EV-067 -->

### 5.3 一覧のページ分割

一覧を取得する操作では、ページ分割（ページネーション）を行う。要求には、1ページに返す件数の上限を指定するパラメーター、及び次のページへ進むためのページトークンを受け取るパラメーターを設ける。件数の上限の指定は任意とし、省略した場合の既定値及び指定できる最大値を契約ファイルに記載する。<!-- EV-068、EV-069、EV-070 -->

応答には、次のページを取得するためのページトークンを含め、一覧の終わりに達した場合は空にする。<!-- EV-071、EV-072 -->

ページトークンは、一覧の続きを取得する位置だけを示す、URLで安全に使える不透明な文字列とし、利用者に解析させない。<!-- EV-073、EV-074 -->

### 5.4 エラーの形式

HTTP APIのエラーの応答は、Problem Details形式とする。API全体で同じ形式を使用し、新しいエラーの形式を定義しない。<!-- EV-075 -->

Problem Detailsのメンバーは、[表9](#table-9)による。必須とするメンバー及び省略時の扱いは、契約ファイルに記載する。

<a id="table-9"></a>表9−Problem Detailsのメンバー

| メンバー | 意味 |
| --- | --- |
| `type` | エラー種別を識別するURI参照。省略時は`about:blank`とみなされる。<!-- EV-076、EV-077 --> |
| `title` | エラー種別を人が理解するための短い要約。<!-- EV-078 --> |
| `status` | このエラーの発生に対してサーバーが返したHTTPステータスコード。<!-- EV-079 --> |
| `detail` | このエラーの発生に固有の、人が読むための説明。<!-- EV-080 --> |
| `instance` | このエラーの発生を識別するURI参照。<!-- EV-081 --> |

エラー種別は、`type`ごとに、補足文書のエラー種別の一覧に記載する。入力項目ごとのエラー情報が必要な場合は、そのエラー種別に固有のメンバーとして定義する。<!-- EV-082 -->

### 5.5 HTTPステータスコード

HTTPステータスコードは、[表10](#table-10)によって選択する。操作ごとに、返すステータスコードとその処理結果を契約ファイルに記載する。成功時の応答の本文の有無も記載する。

<a id="table-10"></a>表10−HTTPステータスコードの選択

| コード | 使用する場面 |
| --- | --- |
| `200` | 要求が成功した場合。<!-- EV-083 --> |
| `201` | 要求が成功し、一つ以上の新しいリソースを作成した場合。<!-- EV-084 --> |
| `202` | 要求を受け付けたが、処理が完了していない場合。非同期の処理に使う。<!-- EV-085 --> |
| `204` | 要求が成功し、応答に本文がない場合。<!-- EV-086 --> |
| `400` | 構文の誤りなど、利用者側の誤りによって要求を処理できない場合。<!-- EV-087 --> |
| `401` | 有効な認証情報がないため、要求を適用しなかった場合。<!-- EV-088 --> |
| `403` | 要求を理解したが、実行を拒否する場合。<!-- EV-089 --> |
| `404` | 対象のリソースの現在の表現が見つからない場合、又はその存在を開示しない場合。<!-- EV-090 --> |
| `409` | 対象のリソースの現在の状態と競合するため、要求を完了できない場合。<!-- EV-091 --> |
| `422` | 要求の形式及び構文は正しいが、含まれる指示を処理できない場合。<!-- EV-092 --> |
| `429` | 一定時間内の要求が多すぎる場合。<!-- EV-029 --> |
| `500` | サーバーが予期しない状態になり、要求を処理できない場合。<!-- EV-093 --> |
| `503` | 一時的な過負荷又は保守のため、要求を処理できない場合。<!-- EV-094 --> |

### 5.6 バージョン及び提供終了の通知

HTTP APIのメジャーバージョンは、`/v1/users`のように、URLパスの最初の区画に置く。<!-- EV-095 -->

利用を非推奨とするリソースには、`Deprecation`ヘッダーを付け、非推奨とする時点を通知する。応答を終了する日時が確定している場合は、`Sunset`ヘッダーで通知する。移行先及び移行方法の情報は、`Link`ヘッダーの`deprecation`又は`sunset`のリンク関係で参照できるようにする。<!-- EV-096、EV-097、EV-098、EV-099 -->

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
| 5章 | [AIP-122: Resource names](https://google.aip.dev/122) | リソース名の構成を定めた、GoogleのAPI設計指針。 |
| 5章 | [AIP-136: Custom methods](https://google.aip.dev/136) | カスタムメソッドの定義方法を定めた、GoogleのAPI設計指針。 |
| 1章<br>5章 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) | HTTPメソッド及びステータスコードの意味を定めた仕様。 |
| 5章 | [RFC 5789: PATCH Method for HTTP](https://www.rfc-editor.org/rfc/rfc5789.html) | HTTPの部分更新メソッドを定めた仕様。 |
| 5章 | [AIP-158: Pagination](https://google.aip.dev/158) | 一覧のページ分割の方法を定めた、GoogleのAPI設計指針。 |
| 5章 | [RFC 9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html) | HTTP APIのエラー情報の表現形式を定めた仕様。 |
| 3章<br>5章 | [RFC 6585: Additional HTTP Status Codes](https://www.rfc-editor.org/rfc/rfc6585.html) | 要求の頻度制限などを示すHTTPステータスコードを追加した仕様。 |
| 4章<br>5章 | [AIP-185: API Versioning](https://google.aip.dev/185) | APIのバージョンの付け方を定めた、GoogleのAPI設計指針。 |
| 4章 | [AIP-180: Backwards compatibility](https://google.aip.dev/180) | 後方互換性を保つ変更と失う変更とを定めた、GoogleのAPI設計指針。 |
| 4章 | [Policies/Binary Compatibility Issues With C++](https://community.kde.org/Policies/Binary_Compatibility_Issues_With_C%2B%2B) | C++のライブラリのバイナリ互換性を保つ変更と失う変更とを示した、KDEの方針。 |
| 5章 | [RFC 9745: The Deprecation HTTP Response Header Field](https://www.rfc-editor.org/rfc/rfc9745.html) | リソースの利用を非推奨とする時点の通知方法を定めた仕様。 |
| 5章 | [RFC 8594: The Sunset HTTP Header Field](https://www.rfc-editor.org/rfc/rfc8594.html) | リソースが応答を終了する日時の通知方法を定めた仕様。 |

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
| EV-006 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 9.2.2 | A request method is considered "idempotent" if the intended effect on the server of multiple identical requests with that method is the same as the effect for a single such request. |
| EV-007 | [IEEE 1016-2009 - Systems Design](https://standards.ieee.org/ieee/1016/4502/) 5.8.1 | It provides them with an agreement needed before proceeding with the detailed design of entities. |
| EV-008 | [OpenAPI Specification v3.2.1](https://spec.openapis.org/oas/latest.html) Introduction | The OpenAPI Specification (OAS) defines a standard, programming language-agnostic interface description for HTTP APIs, which allows both humans and computers to discover and understand the capabilities of a service without requiring access to source code, additional documentation, or inspection of network traffic. |
| EV-009 | [OpenAPI Specification v3.2.1](https://spec.openapis.org/oas/latest.html) Introduction | An OpenAPI Description (OAD) can then be used by documentation generation tools to display the API, code generation tools to generate servers and clients in various programming languages, testing tools, and many other use cases. |
| EV-010 | [セマンティック バージョニング 2.0.0](https://semver.org/lang/ja/) 仕様 1 | セマンティック バージョニングを適用するソフトウェアはパブリックAPIを宣言しなければなりません（MUST）。このAPIはコード自体で表現されているかもしれませんし、明確に文書として存在してるかもしれません。 |
| EV-011 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 4.1 | 外部システムとのデータのやりとりに必要な手順と内容を明確にする。／例外が発生した場合の対応を明確にする。 |
| EV-012 | [IEEE 1016-2009 - Systems Design](https://standards.ieee.org/ieee/1016/4502/) 5.8.3 | Interface definition languages (IDL), UML component diagram (OMG [B28]). |
| EV-013 | [Introduction](https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap01.html) Format of Entries | This section summarizes the use of the entry being described. If it is necessary to include a header to use this function, the names of such headers are shown |
| EV-014 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) \param | Starts a parameter description for a function parameter with name <parameter-name>, followed by a description of the parameter. |
| EV-015 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) \return | Starts a return value description for a function. |
| EV-016 | [AsyncAPI 3.1.0](https://www.asyncapi.com/docs/reference/specification/v3.1.0) Introduction | The AsyncAPI Specification is a project used to describe message-driven APIs in a machine-readable format. |
| EV-017 | [Introduction to gRPC](https://grpc.io/docs/what-is-grpc/introduction/) Overview | gRPC can use protocol buffers as both its Interface Definition Language (IDL) and as its underlying message interchange format. |
| EV-018 | [GraphQL Specification](https://spec.graphql.org/September2025/) 3 | The GraphQL Type system describes the capabilities of a GraphQL service and is used to determine if a requested operation is valid, to guarantee the type of response results, and describes the input types of variables to determine if values provided at request time are valid. |
| EV-019 | [GraphQL Specification](https://spec.graphql.org/September2025/) 3 | The type system definition language is used throughout the remainder of this specification document when illustrating example type systems. |
| EV-020 | [OpenAPI Specification v3.2.1](https://spec.openapis.org/oas/latest.html) 4.1 | It is RECOMMENDED that the entry document of an OAD be named openapi.json or openapi.yaml. |
| EV-021 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 1.1 | 当該システムと関連するシステムとの間でデータのやりとりが行われるインタフェースを一覧形式にまとめたもの |
| EV-022 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 3.1 | 外部インタフェースに用いられるデータ項目とそれを構成する詳細の属性情報を一覧表形式で表したもの |
| EV-023 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 4.1 | 外部システムとのデータのやりとりの方式について、その概要を記述したもの |
| EV-024 | [IEEE 1016-2009 - Systems Design](https://standards.ieee.org/ieee/1016/4502/) 5.8 | This description includes the details of external and internal interfaces not provided in the SRS. |
| EV-025 | [IEEE 1016-2009 - Systems Design](https://standards.ieee.org/ieee/1016/4502/) 5.8.2.1 | The rules governing the interaction include the communications protocol, data format, acceptable values, and the meaning of each value. |
| EV-026 | [OpenAPI Specification v3.2.1](https://spec.openapis.org/oas/latest.html) 4.2.1 servers | An array of Server Objects, which provide connectivity information to a target server. |
| EV-027 | [OpenAPI Specification v3.2.1](https://spec.openapis.org/oas/latest.html) 4.2.1 security | A declaration of which security mechanisms can be used across the API. |
| EV-028 | [OpenAPI Specification v3.2.1](https://spec.openapis.org/oas/latest.html) Security Requirement Object | Lists the required security schemes to execute this operation. |
| EV-029 | [RFC 6585: Additional HTTP Status Codes](https://www.rfc-editor.org/rfc/rfc6585.html) 4 | The 429 status code indicates that the user has sent too many requests in a given amount of time ("rate limiting"). |
| EV-030 | [IEEE 1016-2009 - Systems Design](https://standards.ieee.org/ieee/1016/4502/) 5.5.2.1 | This attribute is used to describe the nature of each interaction including such characteristics as timing and conditions for interaction. |
| EV-031 | [セマンティック バージョニング 2.0.0](https://semver.org/lang/ja/) 概要 | APIの変更に互換性のない場合はメジャーバージョンを、 後方互換性があり機能性を追加した場合はマイナーバージョンを、 後方互換性を伴うバグ修正をした場合はパッチバージョンを上げます。 |
| EV-032 | [Introduction](https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap01.html) Format of Entries | This section gives the name or names of the entry and briefly states its purpose. |
| EV-033 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 1.2 | 関連する外部システムとやりとりされる情報の方向（出力［＝送り出し］、入力［＝受け取り］）を示す。 |
| EV-034 | [IEEE 1016-2009 - Systems Design](https://standards.ieee.org/ieee/1016/4502/) 5.8.2.1 | This attribute provides a description of the input ranges, the meaning of inputs and outputs, the type and format of each input or output, and output error codes. |
| EV-035 | [Introduction](https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap01.html) Format of Entries | This section describes the functionality of the function or header. |
| EV-036 | [Introduction](https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap01.html) Format of Entries | This section indicates the possible return values, if any. |
| EV-037 | [Introduction](https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap01.html) Format of Entries | This section gives the symbolic names of the error values returned by a function or stored into a variable accessed through the symbol errno if an error occurs. |
| EV-038 | [Specification of Basic Software Modules](https://www.autosar.org/fileadmin/standards/R23-11/CP/AUTOSAR_CP_SWS_BSWGeneral.pdf) 8.3.1 | Parameters (in):／Parameters (inout):／Parameters (out):／Return value: |
| EV-039 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) \exception | Starts an exception description for an exception object with name <exception-object>. |
| EV-040 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) \pre | Starts a paragraph where the precondition of an entity can be described. |
| EV-041 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) \post | Starts a paragraph where the postcondition of an entity can be described. |
| EV-042 | [Specification of Basic Software Modules](https://www.autosar.org/fileadmin/standards/R23-11/CP/AUTOSAR_CP_SWS_BSWGeneral.pdf) 8.3.1 | Sync/Async: Behavior of this service. One of these values: "Synchronous" or "Asynchronous" or "Depends on configuration" |
| EV-043 | [Introduction](https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap01.html) Format of Entries | This section gives examples of usage, where appropriate. |
| EV-044 | [OpenAPI Specification v3.2.1](https://spec.openapis.org/oas/latest.html) Parameter Object | Example of the parameter’s potential value; see Working With Examples. |
| EV-045 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 3.1 | 構成する項目の型、桁数、説明などを規定する。 |
| EV-046 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 3.2 | データ項目を特定するための名称を記述する。／データが繰り返される場合、その繰り返し回数を記述する。／当該システムでの使い方、意味と記述する。 |
| EV-047 | [AIP-180: Backwards compatibility](https://google.aip.dev/180) Adding components | In general, new components (interfaces, methods, messages, fields, enums, or enum values) may be added to existing APIs in the same major version. |
| EV-048 | [AIP-180: Backwards compatibility](https://google.aip.dev/180) Adding components | New required fields must not be added to existing request messages or resources. |
| EV-049 | [AIP-180: Backwards compatibility](https://google.aip.dev/180) Removing or renaming components | Removing a component is a backwards incompatible change. |
| EV-050 | [AIP-180: Backwards compatibility](https://google.aip.dev/180) Semantic changes | Therefore, APIs must not change visible behavior or semantics in ways that are likely to break reasonable user code, as such changes will be seen as breaking by those users. |
| EV-051 | [AIP-185: API Versioning](https://google.aip.dev/185) Deprecating API functionality | Deprecations and breaking changes are gated by incorporating them in a new API version. |
| EV-052 | [Policies/Binary Compatibility Issues With C++](https://community.kde.org/Policies/Binary_Compatibility_Issues_With_C%2B%2B) Definition | A library is binary compatible, if a program linked dynamically to a former version of the library continues running with newer versions of the library without the need to recompile. |
| EV-053 | [Policies/Binary Compatibility Issues With C++](https://community.kde.org/Policies/Binary_Compatibility_Issues_With_C%2B%2B) Adding new data members to classes without d-pointer | The biggest problem when writing libraries is, that one cannot safely add data members since this would change the size and layout of every class, struct, or array containing objects of the type, including subclasses. |
| EV-054 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) \deprecated | Starts a paragraph indicating that this documentation block belongs to a deprecated entity. Can be used to describe alternatives, expected life span, etc. |
| EV-055 | [OpenAPI Specification v3.2.1](https://spec.openapis.org/oas/latest.html) Operation Object | Declares this operation to be deprecated. Consumers SHOULD refrain from usage of the declared operation. |
| EV-056 | [AIP-122: Resource names](https://google.aip.dev/122) Collection identifiers | The collection identifier segments in a resource name must be the plural form of the noun used for the resource. |
| EV-057 | [AIP-136: Custom methods](https://google.aip.dev/136) Guidance | Custom methods should only be used for functionality that can not be easily expressed via standard methods; prefer standard methods if possible, due to their consistent semantics. |
| EV-058 | [AIP-136: Custom methods](https://google.aip.dev/136) Guidance | POST must be used if the method has side effects or mutates resources or data. |
| EV-059 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 9.3.3 | The POST method requests that the target resource process the representation enclosed in the request according to the resource's own specific semantics. |
| EV-060 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 9.2.2 | Of the request methods defined by this specification, PUT, DELETE, and safe request methods are idempotent. |
| EV-061 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 9.3.1 | The GET method requests transfer of a current selected representation for the target resource. |
| EV-062 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 9.3.4 | The PUT method requests that the state of the target resource be created or replaced with the state defined by the representation enclosed in the request message content. |
| EV-063 | [RFC 5789: PATCH Method for HTTP](https://www.rfc-editor.org/rfc/rfc5789.html) 2 | The PATCH method requests that a set of changes described in the request entity be applied to the resource identified by the Request-URI. |
| EV-064 | [RFC 5789: PATCH Method for HTTP](https://www.rfc-editor.org/rfc/rfc5789.html) 2 | PATCH is neither safe nor idempotent as defined by [RFC2616], Section 9.1. |
| EV-065 | [RFC 5789: PATCH Method for HTTP](https://www.rfc-editor.org/rfc/rfc5789.html) 2 | A PATCH request can be issued in such a way as to be idempotent, which also helps prevent bad outcomes from collisions between two PATCH requests on the same resource in a similar time frame. |
| EV-066 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 9.3.5 | The DELETE method requests that the origin server remove the association between the target resource and its current functionality. |
| EV-067 | [RFC 5789: PATCH Method for HTTP](https://www.rfc-editor.org/rfc/rfc5789.html) 2 | Clients using this kind of patch application SHOULD use a conditional request such that the request will fail if the resource has been updated since the client last accessed the resource. |
| EV-068 | [AIP-158: Pagination](https://google.aip.dev/158) Guidance | Request messages for collections should define an int32 page_size field, allowing users to specify the maximum number of results to return. |
| EV-069 | [AIP-158: Pagination](https://google.aip.dev/158) Guidance | The page_size field must not be required.／If the user does not specify page_size (or specifies 0), the API chooses an appropriate default, which the API should document.／If the user specifies page_size greater than the maximum permitted by the API, the API should coerce down to the maximum permitted page size. |
| EV-070 | [AIP-158: Pagination](https://google.aip.dev/158) Guidance | Request messages for collections should define a string page_token field, allowing users to advance to the next page in the collection. |
| EV-071 | [AIP-158: Pagination](https://google.aip.dev/158) Guidance | Response messages for collections should define a string next_page_token field, providing the user with a page token that may be used to retrieve the next page. |
| EV-072 | [AIP-158: Pagination](https://google.aip.dev/158) Guidance | If the end of the collection has been reached, the next_page_token field must be empty. |
| EV-073 | [AIP-158: Pagination](https://google.aip.dev/158) Opacity | Page tokens provided by APIs must be opaque (but URL-safe) strings, and must not be user-parseable. |
| EV-074 | [AIP-158: Pagination](https://google.aip.dev/158) Opacity | Page tokens must be limited to providing an indication of where to continue the pagination process only. |
| EV-075 | [RFC 9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html) Abstract | This document defines a "problem detail" to carry machine-readable details of errors in HTTP response content to avoid the need to define new error response formats for HTTP APIs. |
| EV-076 | [RFC 9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html) 3.1.1 | The "type" member is a JSON string containing a URI reference [URI] that identifies the problem type. |
| EV-077 | [RFC 9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html) 3.1.1 | When this member is not present, its value is assumed to be "about:blank". |
| EV-078 | [RFC 9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html) 3.1.3 | The "title" member is a JSON string containing a short, human-readable summary of the problem type. |
| EV-079 | [RFC 9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html) 3.1.2 | The "status" member is a JSON number indicating the HTTP status code ([HTTP], Section 15) generated by the origin server for this occurrence of the problem. |
| EV-080 | [RFC 9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html) 3.1.4 | The "detail" member is a JSON string containing a human-readable explanation specific to this occurrence of the problem. |
| EV-081 | [RFC 9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html) 3.1.5 | The "instance" member is a JSON string containing a URI reference that identifies the specific occurrence of the problem. |
| EV-082 | [RFC 9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html) 3.2 | Problem type definitions MAY extend the problem details object with additional members that are specific to that problem type. |
| EV-083 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 15.3.1 | The 200 (OK) status code indicates that the request has succeeded. |
| EV-084 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 15.3.2 | The 201 (Created) status code indicates that the request has been fulfilled and has resulted in one or more new resources being created. |
| EV-085 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 15.3.3 | The 202 (Accepted) status code indicates that the request has been accepted for processing, but the processing has not been completed. |
| EV-086 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 15.3.5 | The 204 (No Content) status code indicates that the server has successfully fulfilled the request and that there is no additional content to send in the response content. |
| EV-087 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 15.5.1 | The 400 (Bad Request) status code indicates that the server cannot or will not process the request due to something that is perceived to be a client error (e.g., malformed request syntax, invalid request message framing, or deceptive request routing). |
| EV-088 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 15.5.2 | The 401 (Unauthorized) status code indicates that the request has not been applied because it lacks valid authentication credentials for the target resource. |
| EV-089 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 15.5.4 | The 403 (Forbidden) status code indicates that the server understood the request but refuses to fulfill it. |
| EV-090 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 15.5.5 | The 404 (Not Found) status code indicates that the origin server did not find a current representation for the target resource or is not willing to disclose that one exists. |
| EV-091 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 15.5.10 | The 409 (Conflict) status code indicates that the request could not be completed due to a conflict with the current state of the target resource. |
| EV-092 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 15.5.21 | The 422 (Unprocessable Content) status code indicates that the server understands the content type of the request content (hence a 415 (Unsupported Media Type) status code is inappropriate), and the syntax of the request content is correct, but it was unable to process the contained instructions. |
| EV-093 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 15.6.1 | The 500 (Internal Server Error) status code indicates that the server encountered an unexpected condition that prevented it from fulfilling the request. |
| EV-094 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 15.6.4 | The 503 (Service Unavailable) status code indicates that the server is currently unable to handle the request due to a temporary overload or scheduled maintenance, which will likely be alleviated after some delay. |
| EV-095 | [AIP-185: API Versioning](https://google.aip.dev/185) Guidance | All Google API interfaces must provide a major version number, which is encoded at the end of the protobuf package, and included as the first part of the URI path for REST APIs. |
| EV-096 | [RFC 9745: The Deprecation HTTP Response Header Field](https://www.rfc-editor.org/rfc/rfc9745.html) Abstract | The Deprecation HTTP response header field is used to signal to consumers of a resource (identified by a URI) that the resource will be or has been deprecated. |
| EV-097 | [RFC 9745: The Deprecation HTTP Response Header Field](https://www.rfc-editor.org/rfc/rfc9745.html) Abstract | Additionally, the deprecation link relation can be used to link to a resource that provides further information about planned or existing deprecation. |
| EV-098 | [RFC 8594: The Sunset HTTP Header Field](https://www.rfc-editor.org/rfc/rfc8594.html) Abstract | This specification defines the Sunset HTTP response header field, which indicates that a URI is likely to become unresponsive at a specified point in the future. |
| EV-099 | [RFC 8594: The Sunset HTTP Header Field](https://www.rfc-editor.org/rfc/rfc8594.html) Abstract | It also defines a sunset link relation type that allows linking to resources providing information about an upcoming resource or service sunset. |
-->
