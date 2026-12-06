# API仕様書作成ガイドライン

## 1 はじめに

### 1.1 目的

本書は、API仕様書の作成方法を示し、APIの設計者、実装者、利用者及びテスト担当者の間で拘束力をもつ契約として、APIを記述できるようにすることを目的とする。<!-- EV-001 -->

### 1.2 適用範囲

本書は、他のプログラム又は外部システムに提供するAPIの、契約ファイル及び補足文書の作成方法について規定する。[4 リソース及びHTTPメソッド](#4-リソース及びhttpメソッド)から[7 バージョン及び提供終了の通知](#7-バージョン及び提供終了の通知)までは、HTTPを使用するAPIに適用する。

注記 HTTP、gRPC、GraphQLなどの通信方式の選択は、本書では扱わない。本書は、選択した通信方式のAPIを文書に記載する方法を扱う。

### 1.3 用語及び定義

本書で用いる主な用語及び定義は、[表1](#table-1)による。

<a id="table-1"></a>表1−用語及び定義

| 用語 | 定義 |
| --- | --- |
| 契約ファイル | リクエスト、レスポンス及び型を、機械で処理できる形式で定義したファイル。 |
| 冪等 | 同じ要求を複数回行った場合に、サーバーで意図される効果が、一度の要求の効果と同じになる性質。<!-- EV-002 --> |
| ページトークン | 一覧の続きを取得する位置だけを示す値。<!-- EV-003 --> |

## 2 文書の構成

### 2.1 契約ファイル及び補足文書

API仕様書は、契約ファイル及び補足文書で構成する。契約ファイルは、実装の詳細設計に進む前に確定する。<!-- EV-004 -->

契約ファイルは、ソースコードを読まなくても、人及びプログラムがAPIの機能を理解できるように記述する。文書の生成、クライアント及びサーバーのコードの生成、並びにテストでは、同じ契約ファイルを使用する。<!-- EV-005、EV-006 -->

補足文書には、契約ファイルでは表せない、データのやりとりに必要な手順、例外が発生した場合の対応、業務上の制約及び設計判断の理由を記載する。契約ファイルにある項目は、補足文書に写さず、契約ファイルの定義を参照する。<!-- EV-007 -->

### 2.2 契約ファイルの形式

契約ファイルは、[表2](#table-2)の形式で記述する。

<a id="table-2"></a>表2−契約ファイルの形式

| APIの種類 | 形式 | ファイル |
| --- | --- | --- |
| HTTP API | OpenAPI | `openapi.yaml`<!-- EV-005 --> |
| メッセージ駆動のAPI（AMQP、MQTT、WebSocket、Kafkaなど） | AsyncAPI | `asyncapi.yaml`<!-- EV-008 --> |
| gRPC | Protocol Buffers | `<package>.proto`<!-- EV-009 --> |
| GraphQL | 型システム定義言語 | `schema.graphql`<!-- EV-010、EV-011 --> |

### 2.3 他の文書との関係

外部システムとの間でデータをやりとりするAPIの一覧は、[ソフトウェア要求仕様書](../../templates/documentation/software-requirements-specification.md)の外部インタフェースの要件に記載する。API仕様書には、各APIの詳細を[表3](#table-3)のように記載する。<!-- EV-012、EV-013、EV-014 -->

<a id="table-3"></a>表3−外部インタフェースの記載内容と記載先

| 記載内容 | 記載先 |
| --- | --- |
| 当該システムと関連するシステムとの間でデータをやりとりするインタフェースの一覧 | ソフトウェア要求仕様書の外部インタフェースの要件<!-- EV-012 --> |
| インタフェースに用いるデータ項目及びその属性 | 契約ファイルのスキーマ<!-- EV-013 --> |
| データのやりとりの方式、手順及び例外発生時の対応 | 補足文書<!-- EV-014、EV-007 --> |

[ソフトウェア設計記述書](../../templates/documentation/software-design-description.md)の、種別がインタフェースの設計要素には、ソフトウェア要求仕様書に記載していない外部及び内部のインタフェースを記載する。インタフェースの詳細は、API仕様書を参照する。<!-- EV-015、EV-016 -->

## 3 ファイル構成

API名でディレクトリを分け、APIをパスから識別できるようにする。公開用、管理用及び内部用のAPIに同名のリソースがあっても、定義を区別できる。

ファイル構成は、[表4](#table-4)による。

<a id="table-4"></a>表4−ファイル構成

| パス | 記載内容 |
| --- | --- |
| `docs/specifications/api/<api-name>/<契約ファイル>` | [表2](#table-2)の契約ファイル。エンドポイント又は操作、スキーマ及び認証方式を定義する。 |
| `docs/specifications/api/<api-name>/<resource>.md` | リソース単位の補足文書。 |
| `docs/specifications/api/<api-name>/errors.md` | API全体のエラー種別。 |

`<api-name>`には、`public`、`admin`又は`internal`のように、APIを識別する名称を使用する。APIが一つの場合もこの階層を設け、APIが増えた場合にも同じ配置を維持する。

## 4 リソース及びHTTPメソッド

### 4.1 リソース名

リソースの集合を表すパスの区画は、`/users`、`/orders`のように、リソースを表す名詞の複数形とする。個別のリソースは、`/users/{userId}`のように識別子で指定する。<!-- EV-017 -->

標準のメソッドで簡単に表せない操作だけを、カスタムメソッドとして定義する。副作用がある操作、又はリソース若しくはデータを変更する操作は、`POST`で要求する。カスタムメソッドのパスは、`POST /users/{userId}:activate`のように、`:`の後に動詞を付ける。<!-- EV-018、EV-019、EV-020、EV-021 -->

### 4.2 HTTPメソッドの意味

HTTPメソッドは、[表5](#table-5)の用途で使用する。冪等なメソッドでは、同じ要求を再送しても、意図される効果が一度の要求と同じになるようにする。<!-- EV-002、EV-022 -->

<a id="table-5"></a>表5−HTTPメソッドの用途及び冪等性

| メソッド | 用途 | 冪等性 |
| --- | --- | --- |
| `GET` | リソースの現在の表現を取得する。 | あり<!-- EV-023、EV-022 --> |
| `POST` | リソース独自の意味に従って、要求に含めた表現を処理させる。作成及びカスタムメソッドに使う。 | なし<!-- EV-021、EV-022 --> |
| `PUT` | リソースの状態を、要求に含めた表現で作成又は置換する。 | あり<!-- EV-024、EV-022 --> |
| `PATCH` | 要求に含めた変更の集合を、リソースに適用する。 | なし。冪等になるように要求することはできる。<!-- EV-025、EV-026、EV-027 --> |
| `DELETE` | リソースと、その現在の機能との関連付けを削除する。 | あり<!-- EV-028、EV-022 --> |

`PATCH`の再送を許す場合は、冪等になる要求の方法及び競合の検出方法を契約ファイルに記載する。<!-- EV-027 -->

## 5 一覧のページ分割

一覧を取得する要求には、次のページへ進むためのページトークンを受け取るパラメーターを設ける。レスポンスには、次のページを取得するためのページトークンを含め、一覧の終わりに達した場合は空にする。<!-- EV-029、EV-030、EV-031 -->

ページトークンは、URLで安全に使える不透明な文字列とし、クライアントに解析させない。ページトークンには、一覧の続きを取得する位置だけを含める。<!-- EV-032、EV-003 -->

## 6 エラー

### 6.1 エラーの形式

HTTP APIのエラーレスポンスは、Problem Details形式とする。API全体で同じ形式を使用し、新しいエラーの形式を定義しない。<!-- EV-033 -->

Problem Detailsのメンバーは、[表6](#table-6)による。必須とするメンバー及び省略時の扱いは、契約ファイルに記載する。

<a id="table-6"></a>表6−Problem Detailsのメンバー

| メンバー | 意味 |
| --- | --- |
| `type` | エラー種別を識別するURI参照。省略時は`about:blank`とみなされる。<!-- EV-034、EV-035 --> |
| `title` | エラー種別を人が理解するための短い要約。<!-- EV-036 --> |
| `status` | このエラーの発生に対してサーバーが返したHTTPステータスコード。<!-- EV-037 --> |
| `detail` | このエラーの発生に固有の、人が読むための説明。<!-- EV-038 --> |
| `instance` | このエラーの発生を識別するURI参照。<!-- EV-039 --> |

エラー種別は、`type`ごとに`errors.md`で管理する。入力項目ごとのエラー情報が必要な場合は、そのエラー種別に固有のメンバーとして定義する。<!-- EV-040 -->

### 6.2 HTTPステータスコード

HTTPステータスコードは、[表7](#table-7)によって選択する。成功時のレスポンス本文の有無も、契約ファイルに記載する。

<a id="table-7"></a>表7−HTTPステータスコードの選択

| コード | 使用する場面 |
| --- | --- |
| `200` | 要求が成功した場合。<!-- EV-041 --> |
| `201` | 要求が成功し、一つ以上の新しいリソースを作成した場合。<!-- EV-042 --> |
| `204` | 要求が成功し、レスポンスに本文がない場合。<!-- EV-043 --> |
| `400` | リクエストの構文の誤りなど、クライアントの誤りによって要求を処理できない場合。<!-- EV-044 --> |
| `401` | 有効な認証情報がないため、要求を適用しなかった場合。<!-- EV-045 --> |
| `403` | 要求を理解したが、実行を拒否する場合。<!-- EV-046 --> |
| `404` | 対象のリソースの現在の表現が見つからない場合、又はその存在を開示しない場合。<!-- EV-047 --> |
| `409` | 対象のリソースの現在の状態と競合するため、要求を完了できない場合。<!-- EV-048 --> |
| `422` | 要求の形式及び構文は正しいが、含まれる指示を処理できない場合。<!-- EV-049 --> |
| `429` | 一定時間内の要求が多すぎる場合。<!-- EV-050 --> |
| `500` | サーバーが予期しない状態になり、要求を処理できない場合。<!-- EV-051 --> |

## 7 バージョン及び提供終了の通知

APIのメジャーバージョンは、`/v1/users`のように、URLパスの最初の区画に置く。<!-- EV-052 -->

インタフェース、メソッド、フィールドなどの追加は、同じメジャーバージョンに含める。ただし、既存の要求又はリソースに、必須のフィールドを追加しない。既存の要素の削除及び名前の変更、並びに利用者のコードを壊すおそれのある振る舞い又は意味の変更は、互換性を失う変更として扱い、新しいメジャーバージョンで行う。<!-- EV-053、EV-054、EV-055、EV-056、EV-057 -->

利用を非推奨とするリソースには、`Deprecation`ヘッダーを付け、非推奨とする時点を通知する。応答を終了する日時が確定している場合は、`Sunset`ヘッダーで通知する。移行先及び移行方法の情報は、`Link`ヘッダーの`deprecation`又は`sunset`のリンク関係で参照できるようにする。<!-- EV-058、EV-059、EV-060、EV-061 -->

## 参考文献

| 本書の章 | 参考文献 | 概要 |
| --- | --- | --- |
| 1章<br>2章 | [IEEE 1016-2009 - Systems Design](https://standards.ieee.org/ieee/1016/4502/) | ソフトウェア設計記述の情報内容及び構成を定めるIEEEの規格。 |
| 2章 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) | 外部インタフェース一覧、外部インタフェース項目説明及び外部インタフェース処理説明の定義を示す、IPAのガイド。 |
| 2章 | [OpenAPI Specification v3.2.1](https://spec.openapis.org/oas/latest.html) | HTTP APIのインタフェースを記述する形式を定めた仕様。 |
| 2章 | [AsyncAPI 3.1.0](https://www.asyncapi.com/docs/reference/specification/v3.1.0) | メッセージ駆動のAPIを機械で処理できる形式で記述する仕様。 |
| 2章 | [Introduction to gRPC](https://grpc.io/docs/what-is-grpc/introduction/) | gRPC及びProtocol Buffersの仕組みを示す、gRPCの公式文書。 |
| 2章 | [GraphQL Specification](https://spec.graphql.org/September2025/) | GraphQLの型システム及び型システム定義言語を定めた仕様。 |
| 4章 | [AIP-122: Resource names](https://google.aip.dev/122) | リソース名の構成を定めた、GoogleのAPI設計指針。 |
| 4章 | [AIP-136: Custom methods](https://google.aip.dev/136) | カスタムメソッドの定義方法を定めた、GoogleのAPI設計指針。 |
| 1章<br>4章<br>6章 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) | HTTPメソッド及びステータスコードの意味を定めた仕様。 |
| 4章 | [RFC 5789: PATCH Method for HTTP](https://www.rfc-editor.org/rfc/rfc5789.html) | HTTPの部分更新メソッドを定めた仕様。 |
| 1章<br>5章 | [AIP-158: Pagination](https://google.aip.dev/158) | 一覧のページ分割の方法を定めた、GoogleのAPI設計指針。 |
| 6章 | [RFC 9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html) | HTTP APIのエラー情報の表現形式を定めた仕様。 |
| 6章 | [RFC 6585: Additional HTTP Status Codes](https://www.rfc-editor.org/rfc/rfc6585.html) | 要求の頻度制限などを示すHTTPステータスコードを追加した仕様。 |
| 7章 | [AIP-185: API Versioning](https://google.aip.dev/185) | APIのバージョンの付け方を定めた、GoogleのAPI設計指針。 |
| 7章 | [AIP-180: Backwards compatibility](https://google.aip.dev/180) | 後方互換性を保つ変更と失う変更とを定めた、GoogleのAPI設計指針。 |
| 7章 | [RFC 9745: The Deprecation HTTP Response Header Field](https://www.rfc-editor.org/rfc/rfc9745.html) | リソースの利用を非推奨とする時点の通知方法を定めた仕様。 |
| 7章 | [RFC 8594: The Sunset HTTP Header Field](https://www.rfc-editor.org/rfc/rfc8594.html) | リソースが応答を終了する日時の通知方法を定めた仕様。 |

<!--
根拠表

根拠IDは、本文の文末及び表の行末に記載したIDに対応する。箇条書きの項目は“／”で区切って示す。英語の資料は、英語の原文を引用する。

| 根拠ID | 資料 | 引用 |
| --- | --- | --- |
| EV-001 | [IEEE 1016-2009 - Systems Design](https://standards.ieee.org/ieee/1016/4502/) 5.8.1 | An Interface view description serves as a binding contract among designers, programmers, customers, and testers. |
| EV-002 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 9.2.2 | A request method is considered "idempotent" if the intended effect on the server of multiple identical requests with that method is the same as the effect for a single such request. |
| EV-003 | [AIP-158: Pagination](https://google.aip.dev/158) Opacity | Page tokens must be limited to providing an indication of where to continue the pagination process only. |
| EV-004 | [IEEE 1016-2009 - Systems Design](https://standards.ieee.org/ieee/1016/4502/) 5.8.1 | It provides them with an agreement needed before proceeding with the detailed design of entities. |
| EV-005 | [OpenAPI Specification v3.2.1](https://spec.openapis.org/oas/latest.html) Introduction | The OpenAPI Specification (OAS) defines a standard, programming language-agnostic interface description for HTTP APIs, which allows both humans and computers to discover and understand the capabilities of a service without requiring access to source code, additional documentation, or inspection of network traffic. |
| EV-006 | [OpenAPI Specification v3.2.1](https://spec.openapis.org/oas/latest.html) Introduction | An OpenAPI Description (OAD) can then be used by documentation generation tools to display the API, code generation tools to generate servers and clients in various programming languages, testing tools, and many other use cases. |
| EV-007 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 4.1 | 外部システムとのデータのやりとりに必要な手順と内容を明確にする。／例外が発生した場合の対応を明確にする。 |
| EV-008 | [AsyncAPI 3.1.0](https://www.asyncapi.com/docs/reference/specification/v3.1.0) Introduction | The AsyncAPI Specification is a project used to describe message-driven APIs in a machine-readable format. |
| EV-009 | [Introduction to gRPC](https://grpc.io/docs/what-is-grpc/introduction/) Overview | gRPC can use protocol buffers as both its Interface Definition Language (IDL) and as its underlying message interchange format. |
| EV-010 | [GraphQL Specification](https://spec.graphql.org/September2025/) 3 | The GraphQL Type system describes the capabilities of a GraphQL service and is used to determine if a requested operation is valid, to guarantee the type of response results, and describes the input types of variables to determine if values provided at request time are valid. |
| EV-011 | [GraphQL Specification](https://spec.graphql.org/September2025/) 3 | The type system definition language is used throughout the remainder of this specification document when illustrating example type systems. |
| EV-012 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 1.1 | 当該システムと関連するシステムとの間でデータのやりとりが行われるインタフェースを一覧形式にまとめたもの |
| EV-013 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 3.1 | 外部インタフェースに用いられるデータ項目とそれを構成する詳細の属性情報を一覧表形式で表したもの |
| EV-014 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 4.1 | 外部システムとのデータのやりとりの方式について、その概要を記述したもの |
| EV-015 | [IEEE 1016-2009 - Systems Design](https://standards.ieee.org/ieee/1016/4502/) 5.8 | This description includes the details of external and internal interfaces not provided in the SRS. |
| EV-016 | [IEEE 1016-2009 - Systems Design](https://standards.ieee.org/ieee/1016/4502/) 5.8.3 | Interface definition languages (IDL), UML component diagram (OMG [B28]). |
| EV-017 | [AIP-122: Resource names](https://google.aip.dev/122) Collection identifiers | The collection identifier segments in a resource name must be the plural form of the noun used for the resource. |
| EV-018 | [AIP-136: Custom methods](https://google.aip.dev/136) Guidance | Custom methods should only be used for functionality that can not be easily expressed via standard methods; prefer standard methods if possible, due to their consistent semantics. |
| EV-019 | [AIP-136: Custom methods](https://google.aip.dev/136) Guidance | POST must be used if the method has side effects or mutates resources or data. |
| EV-020 | [AIP-136: Custom methods](https://google.aip.dev/136) Guidance | The HTTP URI must use a : character followed by the custom verb (:archive in the above example), and the verb in the URI must match the verb in the name of the RPC. |
| EV-021 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 9.3.3 | The POST method requests that the target resource process the representation enclosed in the request according to the resource's own specific semantics. |
| EV-022 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 9.2.2 | Of the request methods defined by this specification, PUT, DELETE, and safe request methods are idempotent. |
| EV-023 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 9.3.1 | The GET method requests transfer of a current selected representation for the target resource. |
| EV-024 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 9.3.4 | The PUT method requests that the state of the target resource be created or replaced with the state defined by the representation enclosed in the request message content. |
| EV-025 | [RFC 5789: PATCH Method for HTTP](https://www.rfc-editor.org/rfc/rfc5789.html) 2 | The PATCH method requests that a set of changes described in the request entity be applied to the resource identified by the Request-URI. |
| EV-026 | [RFC 5789: PATCH Method for HTTP](https://www.rfc-editor.org/rfc/rfc5789.html) 2 | PATCH is neither safe nor idempotent as defined by [RFC2616], Section 9.1. |
| EV-027 | [RFC 5789: PATCH Method for HTTP](https://www.rfc-editor.org/rfc/rfc5789.html) 2 | A PATCH request can be issued in such a way as to be idempotent, which also helps prevent bad outcomes from collisions between two PATCH requests on the same resource in a similar time frame. |
| EV-028 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 9.3.5 | The DELETE method requests that the origin server remove the association between the target resource and its current functionality. |
| EV-029 | [AIP-158: Pagination](https://google.aip.dev/158) Guidance | Request messages for collections should define a string page_token field, allowing users to advance to the next page in the collection. |
| EV-030 | [AIP-158: Pagination](https://google.aip.dev/158) Guidance | Response messages for collections should define a string next_page_token field, providing the user with a page token that may be used to retrieve the next page. |
| EV-031 | [AIP-158: Pagination](https://google.aip.dev/158) Guidance | If the end of the collection has been reached, the next_page_token field must be empty. |
| EV-032 | [AIP-158: Pagination](https://google.aip.dev/158) Opacity | Page tokens provided by APIs must be opaque (but URL-safe) strings, and must not be user-parseable. |
| EV-033 | [RFC 9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html) Abstract | This document defines a "problem detail" to carry machine-readable details of errors in HTTP response content to avoid the need to define new error response formats for HTTP APIs. |
| EV-034 | [RFC 9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html) 3.1.1 | The "type" member is a JSON string containing a URI reference [URI] that identifies the problem type. |
| EV-035 | [RFC 9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html) 3.1.1 | When this member is not present, its value is assumed to be "about:blank". |
| EV-036 | [RFC 9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html) 3.1.3 | The "title" member is a JSON string containing a short, human-readable summary of the problem type. |
| EV-037 | [RFC 9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html) 3.1.2 | The "status" member is a JSON number indicating the HTTP status code ([HTTP], Section 15) generated by the origin server for this occurrence of the problem. |
| EV-038 | [RFC 9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html) 3.1.4 | The "detail" member is a JSON string containing a human-readable explanation specific to this occurrence of the problem. |
| EV-039 | [RFC 9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html) 3.1.5 | The "instance" member is a JSON string containing a URI reference that identifies the specific occurrence of the problem. |
| EV-040 | [RFC 9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html) 3.2 | Problem type definitions MAY extend the problem details object with additional members that are specific to that problem type. |
| EV-041 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 15.3.1 | The 200 (OK) status code indicates that the request has succeeded. |
| EV-042 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 15.3.2 | The 201 (Created) status code indicates that the request has been fulfilled and has resulted in one or more new resources being created. |
| EV-043 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 15.3.5 | The 204 (No Content) status code indicates that the server has successfully fulfilled the request and that there is no additional content to send in the response content. |
| EV-044 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 15.5.1 | The 400 (Bad Request) status code indicates that the server cannot or will not process the request due to something that is perceived to be a client error (e.g., malformed request syntax, invalid request message framing, or deceptive request routing). |
| EV-045 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 15.5.2 | The 401 (Unauthorized) status code indicates that the request has not been applied because it lacks valid authentication credentials for the target resource. |
| EV-046 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 15.5.4 | The 403 (Forbidden) status code indicates that the server understood the request but refuses to fulfill it. |
| EV-047 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 15.5.5 | The 404 (Not Found) status code indicates that the origin server did not find a current representation for the target resource or is not willing to disclose that one exists. |
| EV-048 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 15.5.10 | The 409 (Conflict) status code indicates that the request could not be completed due to a conflict with the current state of the target resource. |
| EV-049 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 15.5.21 | The 422 (Unprocessable Content) status code indicates that the server understands the content type of the request content (hence a 415 (Unsupported Media Type) status code is inappropriate), and the syntax of the request content is correct, but it was unable to process the contained instructions. |
| EV-050 | [RFC 6585: Additional HTTP Status Codes](https://www.rfc-editor.org/rfc/rfc6585.html) 4 | The 429 status code indicates that the user has sent too many requests in a given amount of time ("rate limiting"). |
| EV-051 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 15.6.1 | The 500 (Internal Server Error) status code indicates that the server encountered an unexpected condition that prevented it from fulfilling the request. |
| EV-052 | [AIP-185: API Versioning](https://google.aip.dev/185) Guidance | All Google API interfaces must provide a major version number, which is encoded at the end of the protobuf package, and included as the first part of the URI path for REST APIs. |
| EV-053 | [AIP-180: Backwards compatibility](https://google.aip.dev/180) Adding components | In general, new components (interfaces, methods, messages, fields, enums, or enum values) may be added to existing APIs in the same major version. |
| EV-054 | [AIP-180: Backwards compatibility](https://google.aip.dev/180) Adding components | New required fields must not be added to existing request messages or resources. |
| EV-055 | [AIP-180: Backwards compatibility](https://google.aip.dev/180) Removing or renaming components | Removing a component is a backwards incompatible change. |
| EV-056 | [AIP-180: Backwards compatibility](https://google.aip.dev/180) Semantic changes | Therefore, APIs must not change visible behavior or semantics in ways that are likely to break reasonable user code, as such changes will be seen as breaking by those users. |
| EV-057 | [AIP-185: API Versioning](https://google.aip.dev/185) Deprecating API functionality | Deprecations and breaking changes are gated by incorporating them in a new API version. |
| EV-058 | [RFC 9745: The Deprecation HTTP Response Header Field](https://www.rfc-editor.org/rfc/rfc9745.html) Abstract | The Deprecation HTTP response header field is used to signal to consumers of a resource (identified by a URI) that the resource will be or has been deprecated. |
| EV-059 | [RFC 9745: The Deprecation HTTP Response Header Field](https://www.rfc-editor.org/rfc/rfc9745.html) Abstract | Additionally, the deprecation link relation can be used to link to a resource that provides further information about planned or existing deprecation. |
| EV-060 | [RFC 8594: The Sunset HTTP Header Field](https://www.rfc-editor.org/rfc/rfc8594.html) Abstract | This specification defines the Sunset HTTP response header field, which indicates that a URI is likely to become unresponsive at a specified point in the future. |
| EV-061 | [RFC 8594: The Sunset HTTP Header Field](https://www.rfc-editor.org/rfc/rfc8594.html) Abstract | It also defines a sunset link relation type that allows linking to resources providing information about an upcoming resource or service sunset. |
-->
