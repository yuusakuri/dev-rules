# HTTP API設計ガイドライン

## 1 はじめに

### 1.1 目的

本書は、HTTPのAPIの一貫性を保ち、利用者が誤用しにくいAPIを効率よく設計することを目的とする。

### 1.2 範囲

本書は、JSONを用いるHTTPのAPIの設計方法について規定する。ただし、GraphQLなど、操作の表し方が異なるAPIは除く。

通信方式によらない規則は、[API設計ガイドライン](api-design-guidelines.md)による。JSONでのエンティティの表し方は、[ソフトウェア設計ガイドラインの5.6](software-design-guidelines.md#56-apiで送受信するjsonはエンティティをidで参照する)による。

既存のAPIに機能を追加する場合は、本書よりも、そのAPIで使用している命名、エラーの形式及びページ分割の方式を優先する。<!-- EV-045 -->

## 2 HTTPのAPI

### 2.1 パス及び項目の名前

- パスは、対象を表す名詞で構成し、対象の集まりには複数形を使用する。例えば、`POST /orders`及び`GET /orders/{orderId}`とする。<!-- EV-001、EV-002 -->
- パスの単語は、小文字とし、`-`でつなぐ。<!-- EV-003 -->
- 項目及びクエリパラメーターの名前は、`camelCase`とする。<!-- EV-004、EV-005 -->
- 日時は、`2026-01-31T09:00:00Z`のように、UTCとの差を含むRFC 3339の形式とする。<!-- EV-046 -->
- 親を指定しなければ対象を特定できない場合に限り、パスを入れ子にする。対象の識別子だけで特定できる場合は、`GET /reviews?orderId=123`のように、絞り込みで表す。<!-- EV-047、EV-048 -->
- 作成、取得、更新及び削除で表せない操作は、`POST /orders/{orderId}/cancel`のように、対象の後に動詞を付ける。<!-- EV-006 -->

### 2.2 HTTPメソッド

HTTPメソッドは、[表1](#table-1)によって選ぶ。

<a id="table-1"></a>表1−HTTPメソッドの選び方

| メソッド | 用途 | 再送 |
| --- | --- | --- |
| `GET` | 取得。サーバーの状態を変更してはならない。<!-- EV-007 --> | 安全 |
| `POST` | 識別子をサーバーが決める作成、及び他のメソッドで表せない操作 | 冪等キーが必要<!-- EV-049、EV-050 --> |
| `PUT` | 全体の置き換え<!-- EV-008 --> | 安全 |
| `PATCH` | 一部の項目の更新 | 冪等になるように設計する<!-- EV-051、EV-052 --> |
| `DELETE` | 削除 | 安全<!-- EV-009 --> |

`PATCH`の本文は、JSON Merge Patchとする。省略した項目は変更せず、`null`を指定した項目は削除する。`null`を値として保存する必要がある項目では、この形式を使用しない。<!-- EV-010 -->

### 2.3 二重実行の防止

決済、注文などの、二重に実行してはならない`POST`では、`Idempotency-Key`ヘッダーで、利用者が生成した一意のキーを受け取る。<!-- EV-011 -->

- キーと要求の内容を、処理の結果と同じトランザクションで記録する。<!-- EV-053 -->
- 同じキー及び同じ内容の要求には、記録した結果を返す。<!-- EV-012 -->
- 同じキーで内容が異なる要求は、エラーとする。<!-- EV-013 -->
- 同じキーの要求を処理している間に受け取った要求には、`409`を返す。<!-- EV-054 -->
- キーを保存する期間を、契約に記載する。<!-- EV-055 -->

### 2.4 同時更新の防止

複数の利用者が同じ対象を更新する場合は、応答に`ETag`を付け、更新の要求に`If-Match`を必須とする。`If-Match`がない場合は`428`を返し、値が現在の`ETag`と一致しない場合は、`412`を返す。<!-- EV-014 -->

### 2.5 ステータスコード

ステータスコードは、[表2](#table-2)によって選ぶ。

<a id="table-2"></a>表2−ステータスコードの選び方

| コード | 返す場合 |
| --- | --- |
| `200` | 成功し、本文を返す。<!-- EV-056 --> |
| `201` | 対象を作成した。作成した対象のURLを`Location`ヘッダーで返す。<!-- EV-015 --> |
| `202` | 要求を受け付けたが、処理が完了していない。処理の状態を確認するURLを返す。<!-- EV-016 --> |
| `204` | 成功し、返す本文がない。<!-- EV-017 --> |
| `400` | 要求の構文が正しくない。<!-- EV-018 --> |
| `401` | 認証情報がない、又は有効でない。<!-- EV-019 --> |
| `403` | 認証されているが、権限がない。<!-- EV-020 --> |
| `404` | 対象がない、又は対象があることを利用者に知らせない。<!-- EV-021 --> |
| `409` | 対象の現在の状態と矛盾する。<!-- EV-022 --> |
| `412` | `If-Match`などの事前条件を満たさない。<!-- EV-023 --> |
| `422` | 構文は正しいが、必須の項目がない、又は値が条件を満たさない。<!-- EV-024 --> |
| `428` | `If-Match`などの事前条件が必要な要求に、事前条件がない。<!-- EV-025 --> |
| `429` | 利用制限を超えた。<!-- EV-026 --> |
| `500` | 想定外の誤りが発生した。<!-- EV-027 --> |
| `503` | 過負荷又は保守のため、一時的に処理できない。<!-- EV-028 --> |

### 2.6 エラーの応答

エラーの本文は、全ての操作で、RFC 9457のProblem Details（`application/problem+json`）とする。<!-- EV-029 -->

- `type`には、エラーの種類を識別するURIを記載する。利用者のプログラムは`type`で処理を分けるため、公開した後に変更しない。<!-- EV-030 -->
- `detail`には、利用者が問題を解決するための説明を記載する。<!-- EV-031 -->
- 複数の入力項目に誤りがある場合は、`errors`に、項目の位置と理由を全て記載する。<!-- EV-032 -->
- スタックトレース、SQL、内部のホスト名などの、実装の詳細を含めない。<!-- EV-033 -->

### 2.7 一覧の取得

一覧を返す操作には、最初の版からページ分割を設ける。後から設けると、既存の利用者が一部の結果を全件と誤認するためである。<!-- EV-034 -->

- 件数は`pageSize`で受け取り、既定値と上限を契約に記載する。上限を超える指定は、上限の件数として扱う。<!-- EV-035 -->
- 続きの位置は、応答の`nextPageToken`で返し、次の要求の`pageToken`で受け取る。最後のページでは、`nextPageToken`を省略する。利用者がトークンの内容に依存しないように、内容が分からない文字列とする。<!-- EV-036 -->
- 並び順は、識別子などの一意の項目を最後の条件に加え、常に一つに決まるようにする。<!-- EV-057 -->
- 絞り込みは、`status=active`のように項目名のクエリパラメーターで受け取る。使用できる項目を契約に記載し、それ以外の項目が指定された場合は`400`を返す。<!-- EV-058、EV-059 -->
- ページ番号を指定して移動する画面が必要であり、件数が少ない場合に限り、`page`によるページ番号の指定を使用してもよい。<!-- EV-060、EV-061 -->

### 2.8 利用制限

外部に公開するAPIでは、単位時間当たりの要求の回数、要求の本文の大きさ、一覧の件数及び一括操作の件数に、上限を設ける。<!-- EV-037、EV-038 -->

回数の上限を超えた場合は、`429`と、再試行できるまでの時間を示す`Retry-After`ヘッダーを返す。<!-- EV-039 -->

### 2.9 キャッシュ

取得の応答には、`Cache-Control`ヘッダーを付ける。利用者ごとに異なる応答は`private`とし、秘密情報を含む応答は`no-store`とする。<!-- EV-062、EV-063、EV-064 -->

### 2.10 版及び廃止

版は、`/v1/orders`のように、メジャーバージョンだけをパスの先頭に記載する。<!-- EV-040 -->

互換性を失う変更が避けられない場合に限り、新しいメジャーバージョンを追加する。古い版は、利用者が移行する期間を設けてから廃止する。<!-- EV-041 -->

廃止する版又は操作は、契約ファイルに非推奨と記載し、応答に`Deprecation`ヘッダーと、停止する日時を示す`Sunset`ヘッダーを付ける。停止する前に、残っている利用者を、アクセスの記録で確認する。<!-- EV-042、EV-043、EV-065、EV-066 -->

### 2.11 リダイレクト

外部のAPIの応答に含まれるリダイレクト先へは、許可した宛先に限って接続する。<!-- EV-044 -->

## 3 確認

設計を終えた後に、次の事項を確認する。

- 二重に実行してはならない操作が、再送されても一度だけ実行される。<!-- EV-011、EV-012 -->
- エラーの形式が全ての操作で同じであり、実装の詳細を含まない。<!-- EV-029、EV-033 -->
- 一覧にページ分割と件数の上限がある。<!-- EV-034、EV-035 -->

## 参考文献

| 本書の章 | 参考文献 | 概要 |
| --- | --- | --- |
| 2章 | [API10:2023 Unsafe Consumption of APIs - OWASP API Security Top 10](https://owasp.org/API-Security/editions/2023/en/0xaa-unsafe-consumption-of-apis/) | 外部のAPIの応答を検証せずに使用する危険と対策を示す。 |
| 2章 | [Microsoft Azure REST API Guidelines](https://github.com/microsoft/api-guidelines/blob/vNext/azure/Guidelines.md) | MicrosoftがAzureで使用するREST APIの設計方法を示す。 |
| 2章 | [AIP-122: Resource names](https://google.aip.dev/122) | 対象の名前の付け方を示す。 |
| 2章 | [AIP-136: Custom methods](https://google.aip.dev/136) | 標準のメソッドで表せない操作の設計方法を示す。 |
| 2章 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) | HTTPのメソッド、ステータスコード及び条件付き要求を定義する。 |
| 2章 | [RFC 7396: JSON Merge Patch](https://www.rfc-editor.org/rfc/rfc7396.html) | JSONの一部を更新する形式を定義する。 |
| 2章 | [Idempotent requests - Stripe API Reference](https://docs.stripe.com/api/idempotent_requests) | 冪等キーによって二重実行を防ぐ方法を示す。 |
| 2章 | [RFC 6585: Additional HTTP Status Codes](https://www.rfc-editor.org/rfc/rfc6585.html) | 利用制限を超えた場合などのステータスコードを定義する。 |
| 2章 | [RFC 9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html) | HTTPのAPIで使うエラーの本文の形式を定義する。 |
| 2章 | [AIP-158: Pagination](https://google.aip.dev/158) | 一覧のページ分割の設計方法を示す。 |
| 2章 | [API4:2023 Unrestricted Resource Consumption - OWASP API Security Top 10](https://owasp.org/API-Security/editions/2023/en/0xa4-unrestricted-resource-consumption/) | 資源の利用に上限がない場合の危険と対策を示す。 |
| 2章 | [AIP-185: API Versioning](https://google.aip.dev/185) | 版の付け方と廃止の進め方を示す。 |
| 2章 | [RFC 9745: The Deprecation HTTP Response Header Field](https://www.rfc-editor.org/rfc/rfc9745.html) | 非推奨であることを示すヘッダーを定義する。 |
| 2章 | [RFC 8594: The Sunset HTTP Header Field](https://www.rfc-editor.org/rfc/rfc8594.html) | 停止する日時を示すヘッダーを定義する。 |
| 2章 | [AIP-200: Precedent](https://google.aip.dev/200) | 標準と異なる既存のAPIに機能を追加するときの扱いを示す。 |
| 2章 | [Zalando RESTful API and Event Guidelines](https://opensource.zalando.com/restful-api-guidelines/) | ZalandoのAPIの設計方法を示す。 |
| 2章 | [RFC 5789: PATCH Method for HTTP](https://www.rfc-editor.org/rfc/rfc5789.html) | HTTPの`PATCH`メソッドを定義する。 |
| 2章 | [Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) | 再送しても安全なAPIの実装方法を示す。 |
| 2章 | [The Idempotency-Key HTTP Header Field](https://datatracker.ietf.org/doc/html/draft-ietf-httpapi-idempotency-key-header) | `Idempotency-Key`ヘッダーを定義するIETFの草案。 |
| 2章 | [PostgreSQL: Documentation: 7.6. LIMIT and OFFSET](https://www.postgresql.org/docs/current/queries-limit.html) | 結果の一部を取得するときの並び順の扱いを示す。 |
| 2章 | [RFC 9111: HTTP Caching](https://www.rfc-editor.org/rfc/rfc9111.html) | HTTPのキャッシュの動作と`Cache-Control`ヘッダーを定義する。 |

<!--
根拠表

根拠IDは、本文の文末及び表の行末に記載したIDに対応する。

| 根拠ID | 資料 | 引用 |
| --- | --- | --- |
| EV-001 | [Microsoft Azure REST API Guidelines](https://github.com/microsoft/api-guidelines/blob/vNext/azure/Guidelines.md) URLs | Name of the collection, unabbreviated, pluralized |
| EV-002 | [AIP-122: Resource names](https://google.aip.dev/122) | Resource name components should usually alternate between collection identifiers |
| EV-003 | [Microsoft Azure REST API Guidelines](https://github.com/microsoft/api-guidelines/blob/vNext/azure/Guidelines.md) URLs | use kebab-casing (preferred) or camel-casing for URL path segments. |
| EV-004 | [Microsoft Azure REST API Guidelines](https://github.com/microsoft/api-guidelines/blob/vNext/azure/Guidelines.md) JSON | use camel case for all JSON field names. |
| EV-005 | [Microsoft Azure REST API Guidelines](https://github.com/microsoft/api-guidelines/blob/vNext/azure/Guidelines.md) URLs | use camel case for query parameter names. |
| EV-006 | [AIP-136: Custom methods](https://google.aip.dev/136) | Custom methods should only be used for functionality that can not be easily expressed via standard methods |
| EV-007 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 9.2.1 | Request methods are considered "safe" if their defined semantics are essentially read-only |
| EV-008 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 9.3.4 | The PUT method requests that the state of the target resource be created or replaced with the state defined by the representation enclosed in the request message content. |
| EV-009 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 9.2.2 | Of the request methods defined by this specification, PUT, DELETE, and safe request methods are idempotent. |
| EV-010 | [RFC 7396: JSON Merge Patch](https://www.rfc-editor.org/rfc/rfc7396.html) 1 | Null values in the merge patch are given special meaning to indicate the removal of existing values in the target. |
| EV-011 | [Idempotent requests - Stripe API Reference](https://docs.stripe.com/api/idempotent_requests) | A client generates an idempotency key, which is a unique key that the server uses to recognize subsequent retries of the same request. |
| EV-012 | [Idempotent requests - Stripe API Reference](https://docs.stripe.com/api/idempotent_requests) | Retries with the same key return the saved response |
| EV-013 | [Idempotent requests - Stripe API Reference](https://docs.stripe.com/api/idempotent_requests) | The idempotency layer compares incoming parameters to those of the original request and errors if they’re not the same to prevent accidental misuse. |
| EV-014 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 13 | Conditionals can also be applied to state-changing methods, such as PUT and DELETE, to prevent the "lost update" problem: one client accidentally overwriting the work of another client that has been acting in parallel. |
| EV-015 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 15.3.2 | The primary resource created by the request is identified by either a Location header field in the response |
| EV-016 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 15.3.3 | The 202 (Accepted) status code indicates that the request has been accepted for processing, but the processing has not been completed. |
| EV-017 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 15.3.5 | The 204 (No Content) status code indicates that the server has successfully fulfilled the request and that there is no additional content to send in the response content. |
| EV-018 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 15.5.1 | malformed request syntax |
| EV-019 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 15.5.2 | it lacks valid authentication credentials for the target resource. |
| EV-020 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 15.5.4 | If authentication credentials were provided in the request, the server considers them insufficient to grant access. |
| EV-021 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 15.5.5 | did not find a current representation for the target resource or is not willing to disclose that one exists. |
| EV-022 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 15.5.10 | could not be completed due to a conflict with the current state of the target resource. |
| EV-023 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 15.5.13 | one or more conditions given in the request header fields evaluated to false when tested on the server |
| EV-024 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 15.5.21 | the syntax of the request content is correct, but it was unable to process the contained instructions. |
| EV-025 | [RFC 6585: Additional HTTP Status Codes](https://www.rfc-editor.org/rfc/rfc6585.html) 3 | the origin server requires the request to be conditional. |
| EV-026 | [RFC 6585: Additional HTTP Status Codes](https://www.rfc-editor.org/rfc/rfc6585.html) 4 | the user has sent too many requests in a given amount of time ("rate limiting"). |
| EV-027 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 15.6.1 | the server encountered an unexpected condition that prevented it from fulfilling the request. |
| EV-028 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 15.6.4 | the server is currently unable to handle the request due to a temporary overload or scheduled maintenance |
| EV-029 | [RFC 9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html) Abstract | to avoid the need to define new error response formats for HTTP APIs. |
| EV-030 | [RFC 9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html) 3.1.1 | Consumers MUST use the "type" URI (after resolution, if necessary) as the problem type's primary identifier. |
| EV-031 | [RFC 9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html) 3.1.4 | ought to focus on helping the client correct the problem, rather than giving debugging information. |
| EV-032 | [RFC 9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html) 3 | The fictional problem type here defines the "errors" extension, an array that describes the details of each validation error. |
| EV-033 | [RFC 9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html) 5 | avoid making implementation details such as a stack dump available through the HTTP interface |
| EV-034 | [AIP-158: Pagination](https://google.aip.dev/158) | RPCs returning collections of data must provide pagination at the outset, as it is a backwards-incompatible change to add pagination to an existing method. |
| EV-035 | [AIP-158: Pagination](https://google.aip.dev/158) | the API should coerce down to the maximum permitted page size. |
| EV-036 | [AIP-158: Pagination](https://google.aip.dev/158) | Page tokens provided by APIs must be opaque (but URL-safe) strings, and must not be user-parseable. |
| EV-037 | [API4:2023 Unrestricted Resource Consumption - OWASP API Security Top 10](https://owasp.org/API-Security/editions/2023/en/0xa4-unrestricted-resource-consumption/) How To Prevent | Implement a limit on how often a client can interact with the API within a defined timeframe (rate limiting). |
| EV-038 | [API4:2023 Unrestricted Resource Consumption - OWASP API Security Top 10](https://owasp.org/API-Security/editions/2023/en/0xa4-unrestricted-resource-consumption/) How To Prevent | Define and enforce a maximum size of data on all incoming parameters and payloads |
| EV-039 | [RFC 6585: Additional HTTP Status Codes](https://www.rfc-editor.org/rfc/rfc6585.html) 4 | MAY include a Retry-After header indicating how long to wait before making a new request. |
| EV-040 | [AIP-185: API Versioning](https://google.aip.dev/185) | Google APIs must not expose minor or patch version numbers. |
| EV-041 | [AIP-185: API Versioning](https://google.aip.dev/185) | Different versions of the same API must be able to work at the same time |
| EV-042 | [RFC 9745: The Deprecation HTTP Response Header Field](https://www.rfc-editor.org/rfc/rfc9745.html) 2 | The Deprecation HTTP response header field |
| EV-043 | [RFC 8594: The Sunset HTTP Header Field](https://www.rfc-editor.org/rfc/rfc8594.html) 3 | The Sunset HTTP response header field |
| EV-044 | [API10:2023 Unsafe Consumption of APIs - OWASP API Security Top 10](https://owasp.org/API-Security/editions/2023/en/0xaa-unsafe-consumption-of-apis/) Is the API Vulnerable? | Blindly follows redirections |
| EV-045 | [AIP-200: Precedent](https://google.aip.dev/200) Local consistency | it would be jarring and frustrating to users to break the existing pattern only for the sake of adhering to the global standard. |
| EV-046 | [Microsoft Azure REST API Guidelines](https://github.com/microsoft/api-guidelines/blob/vNext/azure/Guidelines.md) JSON | use strings formats that are well-known and easily parsable/formattable by many programming languages, e.g. RFC 3339 for date/time. |
| EV-047 | [Zalando RESTful API and Event Guidelines](https://opensource.zalando.com/restful-api-guidelines/) MAY consider using (non-) nested URLs | If a sub-resource is only accessible via its parent resource and may not exist without parent resource, consider using a nested URL structure |
| EV-048 | [Zalando RESTful API and Event Guidelines](https://opensource.zalando.com/restful-api-guidelines/) MAY consider using (non-) nested URLs | if the resource can be accessed directly via its unique id, then the API should expose it as a top-level resource. |
| EV-049 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 9.3.3 | Creating a new resource that has yet to be identified by the origin server |
| EV-050 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 9.2.2 | A client SHOULD NOT automatically retry a request with a non-idempotent method |
| EV-051 | [RFC 5789: PATCH Method for HTTP](https://www.rfc-editor.org/rfc/rfc5789.html) 2 | The PATCH method requests that a set of changes described in the request entity be applied to the resource identified by the Request-URI. |
| EV-052 | [RFC 5789: PATCH Method for HTTP](https://www.rfc-editor.org/rfc/rfc5789.html) 2 | A PATCH request can be issued in such a way as to be idempotent |
| EV-053 | [Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) | the process that combines recording the idempotent token and all mutating operations related to servicing the request must meet the properties for an atomic, consistent, isolated, and durable (ACID) operation. |
| EV-054 | [The Idempotency-Key HTTP Header Field](https://datatracker.ietf.org/doc/html/draft-ietf-httpapi-idempotency-key-header) 2.7 | If the request is retried, while the original request is still being processed, the resource SHOULD reply with an HTTP 409 status code |
| EV-055 | [The Idempotency-Key HTTP Header Field](https://datatracker.ietf.org/doc/html/draft-ietf-httpapi-idempotency-key-header) 2.3 | The resource SHOULD define such expiration policy and publish it in the documentation. |
| EV-056 | [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) 15.3.1 | The 200 (OK) status code indicates that the request has succeeded. |
| EV-057 | [PostgreSQL: Documentation: 7.6. LIMIT and OFFSET](https://www.postgresql.org/docs/current/queries-limit.html) | it is important to use an ORDER BY clause that constrains the result rows into a unique order. |
| EV-058 | [Zalando RESTful API and Event Guidelines](https://opensource.zalando.com/restful-api-guidelines/) SHOULD design simple query languages using query parameters | query elements based on property equality |
| EV-059 | [Zalando RESTful API and Event Guidelines](https://opensource.zalando.com/restful-api-guidelines/) SHOULD design APIs conservatively | Unknown input fields in payload or URL should not be ignored; servers should provide error feedback to clients via an HTTP 400 response code. |
| EV-060 | [Zalando RESTful API and Event Guidelines](https://opensource.zalando.com/restful-api-guidelines/) SHOULD prefer cursor-based pagination, avoid offset-based pagination | If jumping to a particular page in a range (e.g., 51 of 100) is really a required use case, cursor-based navigation may not be feasible. |
| EV-061 | [Zalando RESTful API and Event Guidelines](https://opensource.zalando.com/restful-api-guidelines/) SHOULD prefer cursor-based pagination, avoid offset-based pagination | efficient server-side processing using offset-based pagination is hardly feasible for: Very big data sets |
| EV-062 | [RFC 9111: HTTP Caching](https://www.rfc-editor.org/rfc/rfc9111.html) 4.2.2 | Since origin servers do not always provide explicit expiration times, a cache MAY assign a heuristic expiration time when an explicit time is not specified |
| EV-063 | [RFC 9111: HTTP Caching](https://www.rfc-editor.org/rfc/rfc9111.html) 5.2.2.7 | The unqualified private response directive indicates that a shared cache MUST NOT store the response |
| EV-064 | [RFC 9111: HTTP Caching](https://www.rfc-editor.org/rfc/rfc9111.html) 5.2.2.5 | The no-store response directive indicates that a cache MUST NOT store any part of either the immediate request or the response |
| EV-065 | [Zalando RESTful API and Event Guidelines](https://opensource.zalando.com/restful-api-guidelines/) MUST reflect deprecation in API specifications | The API deprecation must be part of the API specification. |
| EV-066 | [Zalando RESTful API and Event Guidelines](https://opensource.zalando.com/restful-api-guidelines/) | MUST monitor usage of deprecated API scheduled for sunset |
-->
