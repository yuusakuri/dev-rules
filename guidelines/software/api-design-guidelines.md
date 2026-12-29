# API設計ガイドライン

## 1 はじめに

### 1.1 目的

本書は、APIの互換性を保ち、利用者が誤用しにくいAPIを効率よく設計することを目的とする。

### 1.2 範囲

本書は、外部又は他の部品へ機能を提供するAPIの設計のうち、通信方式によらない規則について規定する。

HTTPのAPIの規則は、[HTTP API設計ガイドライン](http-api-design-guidelines.md)による。

APIの仕様を文書に記載する方法は、[API仕様書作成ガイドライン](../documentation/api-specification-guidelines.md)による。

## 2 共通の規則

### 2.1 契約を先に決める

実装を始める前に、入力、出力、エラー及び権限を契約ファイルに定義する。<!-- EV-010、EV-011、EV-012 -->

入力の型と出力の型は、分けて定義する。識別子、作成日時などのサーバーが決める項目は、出力の型だけに定義する。<!-- EV-001 -->

### 2.2 公開する範囲を絞る

利用者が必要とする項目及び操作だけを公開する。項目の順序、エラーの文面などの、契約に記載していない動作にも、利用者は依存する。<!-- EV-002、EV-013 -->

### 2.3 境界で検証する

外部から受け取った入力は、処理を始める前に一度だけ、型、必須の項目、長さ、範囲及び形式を検証する。<!-- EV-014、EV-015、EV-016 -->

外部のAPIから受け取った応答も、利用者の入力と同様に検証する。<!-- EV-003 -->

### 2.4 対象ごとに権限を確認する

認証に加えて、要求された対象を、その利用者が操作できるかを、全ての操作で確認する。<!-- EV-004 -->

応答には、利用者に閲覧を許可した項目だけを、明示的に選んで含める。<!-- EV-005 -->

### 2.5 互換性を保つ

公開したAPIには、互換性を失う変更を加えない。ただし、全ての利用者を同時に更新できるAPIは、この限りでない。変更の区分は、[表1](#table-1)による。<!-- EV-006、EV-024 -->

<a id="table-1"></a>表1−変更の区分

| 区分 | 変更 |
| --- | --- |
| 互換性を保つ | 任意の入力項目の追加、出力項目の追加、新しい操作の追加<!-- EV-017 --> |
| 互換性を失う | 項目又は操作の削除及び改名、型又は意味の変更、必須の入力項目の追加、任意の入力項目の必須への変更、既定値の変更<!-- EV-007、EV-018、EV-019、EV-020、EV-021、EV-022、EV-023 --> |
| 利用者の実装による | 応答に使う列挙値の追加<!-- EV-008 --> |

応答に使う列挙値を追加する可能性がある場合は、未知の値を受け取ったときの扱いを、最初の契約に記載する。<!-- EV-009 -->

ライブラリなどの関数呼び出しのAPIでは、構造体の項目又は引数を追加すると、再コンパイルしていない利用者のプログラムが動作しなくなる場合がある。その場合は、[表1](#table-1)によらず、互換性を失う変更として扱う。詳細は、[API仕様書作成ガイドラインの4章](../documentation/api-specification-guidelines.md#4-互換性及びバージョン)による。<!-- EV-025、EV-026 -->

契約ファイルを変更するPRでは、変更前の契約ファイルと比較し、互換性を失う変更をCIで検出する。<!-- EV-027、EV-028 -->

## 3 確認

設計を終えた後に、次の事項を確認する。

- 契約ファイルに、全ての操作の入力、出力、エラー及び必要な権限が記載されている。<!-- EV-010、EV-011、EV-012 -->
- 全ての操作で、対象ごとの権限を確認している。<!-- EV-004 -->
- 既存のAPIを変更する場合に、互換性を失う変更がない。<!-- EV-006 -->

## 参考文献

| 本書の章 | 参考文献 | 概要 |
| --- | --- | --- |
| 2章 | [API3:2023 Broken Object Property Level Authorization - OWASP API Security Top 10](https://owasp.org/API-Security/editions/2023/en/0xa3-broken-object-property-level-authorization/) | 項目ごとの権限の確認が不足した場合の危険と対策を示す。 |
| 2章 | [Hyrum's Law](https://www.hyrumslaw.com/) | 公開した全ての動作に利用者が依存することを示す。 |
| 2章 | [API10:2023 Unsafe Consumption of APIs - OWASP API Security Top 10](https://owasp.org/API-Security/editions/2023/en/0xaa-unsafe-consumption-of-apis/) | 外部のAPIの応答を検証せずに使用する危険と対策を示す。 |
| 2章 | [API1:2023 Broken Object Level Authorization - OWASP API Security Top 10](https://owasp.org/API-Security/editions/2023/en/0xa1-broken-object-level-authorization/) | 対象ごとの権限の確認が不足した場合の危険と対策を示す。 |
| 2章 | [Microsoft Azure REST API Guidelines](https://github.com/microsoft/api-guidelines/blob/vNext/azure/Guidelines.md) | MicrosoftがAzureで使用するREST APIの設計方法を示す。 |
| 2章 | [AIP-180: Backwards compatibility](https://google.aip.dev/180) | 互換性を保つ変更と失う変更の区分を示す。 |
| 2章 | [Zalando RESTful API and Event Guidelines](https://opensource.zalando.com/restful-api-guidelines/) | ZalandoのAPIの設計方法を示す。 |
| 2章 | [Considerations for Service Design](https://github.com/microsoft/api-guidelines/blob/vNext/azure/ConsiderationsForServiceDesign.md) | Microsoftが、サービスのAPIを設計する前に検討する事項を示す。 |
| 2章 | [REST Security - OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html) | REST APIの保護の方法を示す。 |
| 2章 | [Parse, don’t validate](https://lexi-lambda.github.io/blog/2019/11/05/parse-don-t-validate/) | 入力を境界で一度だけ確認し、確認済みの型で扱う設計を示す。 |
| 2章 | [Policies/Binary Compatibility Issues With C++](https://community.kde.org/Policies/Binary_Compatibility_Issues_With_C%2B%2B) | C++のライブラリで互換性を失う変更を示す。 |
| 2章 | [Detecting breaking changes - Buf Docs](https://buf.build/docs/breaking/) | 契約ファイルを比較して互換性を失う変更を検出する方法を示す。 |

<!--
根拠表

根拠IDは、本文の文末及び表の行末に記載したIDに対応する。

| 根拠ID | 資料 | 引用 |
| --- | --- | --- |
| EV-001 | [API3:2023 Broken Object Property Level Authorization - OWASP API Security Top 10](https://owasp.org/API-Security/editions/2023/en/0xa3-broken-object-property-level-authorization/) How To Prevent | Allow changes only to the object's properties that should be updated by the client. |
| EV-002 | [Hyrum's Law](https://www.hyrumslaw.com/) | all observable behaviors of your system |
| EV-003 | [API10:2023 Unsafe Consumption of APIs - OWASP API Security Top 10](https://owasp.org/API-Security/editions/2023/en/0xaa-unsafe-consumption-of-apis/) How To Prevent | Always validate and properly sanitize data received from integrated APIs before using it. |
| EV-004 | [API1:2023 Broken Object Level Authorization - OWASP API Security Top 10](https://owasp.org/API-Security/editions/2023/en/0xa1-broken-object-level-authorization/) Is the API Vulnerable? | Every API endpoint that receives an ID of an object, and performs any action on the object, should implement object-level authorization checks. |
| EV-005 | [API3:2023 Broken Object Property Level Authorization - OWASP API Security Top 10](https://owasp.org/API-Security/editions/2023/en/0xa3-broken-object-property-level-authorization/) How To Prevent | cherry-pick specific object properties you specifically want to return. |
| EV-006 | [Microsoft Azure REST API Guidelines](https://github.com/microsoft/api-guidelines/blob/vNext/azure/Guidelines.md) API Versioning | DO NOT** introduce any breaking changes into the service. |
| EV-007 | [AIP-180: Backwards compatibility](https://google.aip.dev/180) | New required fields must not be added to existing request messages or resources. |
| EV-008 | [AIP-180: Backwards compatibility](https://google.aip.dev/180) | For enum values specifically, be aware that it is possible that user code does not handle new values gracefully. |
| EV-009 | [AIP-180: Backwards compatibility](https://google.aip.dev/180) | Enums that are used in response messages or resources and which are expected to receive new values should document this. |
| EV-010 | [Zalando RESTful API and Event Guidelines](https://opensource.zalando.com/restful-api-guidelines/) MUST follow API first principle | You must define APIs first, before coding its implementation, using OpenAPI as specification language |
| EV-011 | [Zalando RESTful API and Event Guidelines](https://opensource.zalando.com/restful-api-guidelines/) MUST specify success and error responses | you must define all success and service specific error responses in your API specification |
| EV-012 | [Zalando RESTful API and Event Guidelines](https://opensource.zalando.com/restful-api-guidelines/) MUST define and assign permissions (scopes) | Endpoints must be equipped with permissions, if they require client authorization for protection |
| EV-013 | [Considerations for Service Design](https://github.com/microsoft/api-guidelines/blob/vNext/azure/ConsiderationsForServiceDesign.md) Focus on Hero Scenarios | ship with fewer features and only add new features over time as required by customers. |
| EV-014 | [REST Security - OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html) Input validation | Validate input: length / range / format and type. |
| EV-015 | [Zalando RESTful API and Event Guidelines](https://opensource.zalando.com/restful-api-guidelines/) SHOULD design APIs conservatively | check constraints and return dedicated error information in case of violations. |
| EV-016 | [Parse, don’t validate](https://lexi-lambda.github.io/blog/2019/11/05/parse-don-t-validate/) | once those checks have been performed, they never need to be checked again! |
| EV-017 | [AIP-180: Backwards compatibility](https://google.aip.dev/180) Adding components | new components (interfaces, methods, messages, fields, enums, or enum values) may be added to existing APIs in the same major version. |
| EV-018 | [AIP-180: Backwards compatibility](https://google.aip.dev/180) Removing or renaming components | Existing components (interfaces, methods, messages, fields, enums, or enum values) must not be removed from existing APIs in the same major version. |
| EV-019 | [AIP-180: Backwards compatibility](https://google.aip.dev/180) Removing or renaming components | Renaming a component is semantically equivalent to "remove and add". |
| EV-020 | [AIP-180: Backwards compatibility](https://google.aip.dev/180) Changing the type of fields | must not have their type changed |
| EV-021 | [AIP-180: Backwards compatibility](https://google.aip.dev/180) Semantic changes | APIs must not change visible behavior or semantics in ways that are likely to break reasonable user code |
| EV-022 | [Zalando RESTful API and Event Guidelines](https://opensource.zalando.com/restful-api-guidelines/) MUST not break backward compatibility | Make mandatory fields optional, but not vice-versa. |
| EV-023 | [AIP-180: Backwards compatibility](https://google.aip.dev/180) Default values must not change | Changing the default value is considered breaking and must not be done. |
| EV-024 | [AIP-180: Backwards compatibility](https://google.aip.dev/180) | Any API which has a more limited scope (for example, an API which is only called by client code written by the same team as the API producer, or deployed in a way which can enforce updates) should carefully consider its own |
| EV-025 | [Policies/Binary Compatibility Issues With C++](https://community.kde.org/Policies/Binary_Compatibility_Issues_With_C%2B%2B) Definition | A library is binary compatible, if a program linked dynamically to a former version of the library continues running with newer versions of the library without the need to recompile. |
| EV-026 | [Policies/Binary Compatibility Issues With C++](https://community.kde.org/Policies/Binary_Compatibility_Issues_With_C%2B%2B) Adding new data members to classes without d-pointer | one cannot safely add data members since this would change the size and layout of every class, struct, or array containing objects of the type, including subclasses. |
| EV-027 | [Detecting breaking changes - Buf Docs](https://buf.build/docs/breaking/) | compares the current version of your Protobuf schema against a past version and reports any changes that would break clients, servers, or the code generated from those schemas. |
| EV-028 | [Detecting breaking changes - Buf Docs](https://buf.build/docs/breaking/) Where breaking change detection runs | The same command fits into any pipeline. |
-->
