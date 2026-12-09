<!-- API仕様書のテンプレート。APIを提供するシステム又はソフトウェアごとに作成する。契約ファイルに記載した内容は本書に写さず、契約ファイルの該当箇所へのリンクとする。APIの方式によって該当しない項目は、“−”とする。 -->

# API仕様書 <システム又はソフトウェアの名称>

<!-- 作成方法：[API仕様書作成ガイドライン](../../guidelines/documentation/api-specification-guidelines.md) -->

| 項目 | 内容 |
| --- | --- |
| 文書番号 | <文書番号> |
| 版 | <版> |
| ステータス | <原案、承認済み、廃止などのステータス> |
| 発行者 | <文書を発行する組織> |
| 責任者 | <内容の最終決定権をもつ人又は組織> |

## 1 はじめに

### 1.1 目的

<!-- 本書によって実現しようとする効果を記載する。効果を達成するためのプロセスは記載しない。 -->

<本書を作成する目的>

### 1.2 範囲

本書は、<システム又はソフトウェアの名称>が提供するAPIの仕様について規定する。

### 1.3 上位文書

<!-- ソフトウェア要求仕様書、ソフトウェアアーキテクチャ設計書などを記載する。 -->

次に掲げる上位文書は、本書に引用されることによって、その一部又は全部が本書の要求事項を構成している。

<a id="table-1"></a>表1−上位文書

| 文書番号 | 名称 |
| --- | --- |
| <文書番号及び必要な場合は西暦年又は版> | <名称又は名称を表記したリンク> |

## 2 API共通定義

### 2.1 一般

<!-- 全てのAPIに共通する事項を記載する。APIごとに異なる事項は、各APIの章に記載する。 [根拠：EV-001] -->

全てのAPIに共通する事項は、[表2](#table-2)による。

<a id="table-2"></a>表2−API共通定義

| 項目 | 内容 |
| --- | --- |
| 目的 | <APIが提供する機能の概要> |
| 接続先相手 | <APIと関連するプログラム、ソフトウェア部品又は外部システムを識別する名称> |
| 接続方式 | <APIが具体的にどのような仕組みで実現されるかの方式の説明（関数呼び出し、HTTP、gRPCなど）> |
| 契約ファイル | <契約ファイルへのリンク> |
| データ形式 | <データの形式及び文字コード> |
| 認証方式 | <APIキー、OAuthなどの認証方式> |
| 共通パラメーター | <全てのAPIに共通するヘッダー、引数などのパラメーター又は“−”><!-- EV-001 --> |
| 利用制限 | <呼び出しの回数、データの大きさなどの上限、及び上限を超えた場合の応答> |
| バージョン | <APIのバージョン> |

### 2.2 接続情報

<!-- HTTPなどのネットワークを介して呼び出すAPIの場合に、試験環境、本番環境などの環境ごとに、APIの接続先を記載する。関数呼び出しのAPIなど、接続先がない場合は、本節を削除する。 [根拠：EV-002] -->

接続情報は、[表3](#table-3)による。

<a id="table-3"></a>表3−接続情報

| 環境 | 接続先 | 説明 |
| --- | --- | --- |
| <試験環境、本番環境などの環境> | <APIのベースURLなど> | <環境の説明> |

## 3 API一覧

<!-- パスには、HTTPメソッド及びパス、RPCのメソッド名、メッセージのチャネルなどを記載する。関数呼び出しのAPIでは、列の名称を“関数”とし、関数名を記載する。本APIから呼び出し元へ送るWebhookなどの通知も、APIとして記載する。 [根拠：EV-003、EV-004] -->

APIの一覧は、[表4](#table-4)による。

<a id="table-4"></a>表4−API一覧

| API名 | パス | 概要 |
| --- | --- | --- |
| [<API名>](#7-api名) | <HTTPメソッド及びパス> | <APIの目的の要約> |

## 4 処理説明

<!-- 処理ごとに項を設け、APIを用いたデータのやりとりの方式について、その概要を記載する。複数のAPIを決められた順に呼び出す処理は、呼び出し元、本API及び外部システムの間でAPIを呼び出す順序を示すシーケンス図をUMLで作成する。該当する処理がない場合は、本章を削除する。 [根拠：EV-005、EV-006、EV-007、EV-008、EV-009、EV-010、EV-011] -->

### 4.1 <処理の名称>

<処理の名称>の処理説明は、[表5](#table-5)による。

<a id="table-5"></a>表5−<処理の名称>の処理説明

| 項目 | 内容 |
| --- | --- |
| 事前条件 | <当該処理の事前処理の概要> |
| 本処理 | <主処理の概要。データのやりとりに必要な手順及び内容を明確にする。> |
| 終了条件 | <当該処理の終了処理の概要> |
| 例外条件 | <例外が発生した場合の対応、回復手順などの概要。タイムアウトなどで結果が不明な場合の、照会、取り消しなどの対処を含める。><!-- EV-012 --> |

<処理の名称>シーケンス図は、[図1](#figure-1)による。

![<シーケンス図の代替テキスト>](<シーケンス図の画像のパス>)

<a id="figure-1"></a>図1−<処理の名称>シーケンス図

## 5 状態遷移

<!-- APIの呼び出し又は事象によって状態が変わるデータがある場合に、APIの呼び出し又は事象ごとに、実施前の状態、実施後の状態及び呼び出し元へ送る通知を記載する。該当しない場合は、本章を削除する。 [根拠：EV-013] -->

状態遷移は、[表6](#table-6)による。

<a id="table-6"></a>表6−状態遷移

| API又は事象 | 実施前の状態 | 実施後の状態 | 通知 |
| --- | --- | --- | --- |
| <API名、又は有効期限の超過などの事象> | <状態又は“−”> | <状態> | <呼び出し元へ送る通知又は“−”> |

## 6 エラー一覧

<!-- 全てのAPIで使うエラーを記載する。識別子には、エラーコード、例外の名前、HTTPのProblem Detailsのtypeなどを記載する。対処には、エラーが発生した場合に呼び出し側が行うことを記載する。 [根拠：EV-014、EV-015、EV-016、EV-005] -->

エラー一覧は、[表7](#table-7)による。

<a id="table-7"></a>表7−エラー一覧

| 識別子 | HTTPステータスコード | 意味 | 対処 |
| --- | --- | --- | --- |
| <エラーの識別子> | <HTTPステータスコード> | <エラーの意味> | <呼び出し側の対処> |

## 7 <API名>

<!-- APIごとに章を設ける。関数呼び出しのAPIでは、“パス”、“リクエスト”及び“レスポンス”の節の名称を、それぞれ“関数”、“入力”及び“出力”とする。 [根拠：EV-017、EV-018、EV-019、EV-020] -->

### 7.1 説明

<!-- APIが提供する機能、呼び出す前に成り立っている必要がある条件、及び呼び出しの後に成り立つ条件を記載する。データの変更などの副作用も含める。非推奨のAPIは、非推奨であること、移行先及び廃止の予定時期を記載する。 [根拠：EV-021、EV-022、EV-023、EV-024] -->

<APIが提供する機能、事前条件及び事後条件>

### 7.2 パス

<!-- 関数呼び出しのAPIでは、関数の宣言、及び利用に必要なヘッダーファイル、ライブラリなどを記載する。 [根拠：EV-025、EV-019、EV-020] -->

<HTTPメソッド及びパス>

### 7.3 権限

<!-- APIを呼び出すために必要な権限、OAuthのスコープなどを記載する。権限が不要な場合は、本節を削除する。 [根拠：EV-026、EV-018、EV-027] -->

<APIを呼び出すために必要な権限>

### 7.4 リクエスト

<!-- 入力と出力とを兼ねる引数は、リクエスト及びレスポンスの両方に記載する。入力がない場合は、表を設けず、その旨を記載する。契約ファイルのスキーマ又は型の定義に記載した場合は、本表を設けず、その定義へのリンクとする。 [根拠：EV-028、EV-029] -->

リクエストのパラメーターは、[表8](#table-8)による。

<a id="table-8"></a>表8−<API名>のリクエスト

| 項目名 | 識別子 | 位置 | 階層レベル | 項目説明 | 必須 | 型 | 桁数 | 繰り返し数 | 既定値 | 値域 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <項目名> | <フィールド名、引数名など> | <クエリ、パス、ヘッダー、クッキー、本文など> | <階層レベル> | <当該APIでの使い方及び意味> | <必須、任意又は条件付きで必須（その条件）> | <データ型> | <桁数又はバイト数、及び可変長データか固定長データかの区別> | <繰り返し回数> | <既定値又は“−”> | <範囲、列挙する値、形式、単位及びnullを許すかどうか> |

### 7.5 レスポンス

<!-- HTTPのAPIでは、成功した場合に返すHTTPステータスコードも記載する。データ形式がAPI共通定義と異なる場合は、その形式も記載する。 [根拠：EV-030、EV-031] -->

成功した場合は、<HTTPステータスコード又は戻り値>を返す。レスポンスのパラメーターは、[表9](#table-9)による。

<a id="table-9"></a>表9−<API名>のレスポンス

| 項目名 | 識別子 | 位置 | 階層レベル | 項目説明 | 必須 | 型 | 桁数 | 繰り返し数 | 既定値 | 値域 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <項目名> | <フィールド名、引数名など> | <ヘッダー、本文、戻り値、出力引数など> | <階層レベル> | <当該APIでの使い方及び意味> | <必須、任意又は条件付きで必須（その条件）> | <データ型> | <桁数又はバイト数、及び可変長データか固定長データかの区別> | <繰り返し回数> | <既定値又は“−”> | <範囲、列挙する値、形式、単位及びnullを許すかどうか> |

### 7.6 エラー

<!-- このAPIで発生するエラーを、エラー一覧の識別子で記載する。 [根拠：EV-032、EV-014] -->

エラーは、[表10](#table-10)による。

<a id="table-10"></a>表10−<API名>のエラー

| 識別子 | 発生条件 |
| --- | --- |
| <エラー一覧の識別子> | <このAPIでエラーが発生する条件> |

### 7.7 並行性

<!-- スレッドセーフ又は非同期シグナル安全であるか、及び同期か非同期かを記載する。並行して呼び出すことがない場合は、本節を削除する。 [根拠：EV-033、EV-034] -->

<並行して呼び出す場合の性質>

### 7.8 タイムアウト

<!-- 呼び出し側が設定するタイムアウトの推奨値、及びタイムアウトした場合の対処を記載する。該当しない場合は、本節を削除する。 [根拠：EV-035] -->

<タイムアウトの推奨値及びタイムアウトした場合の対処>

### 7.9 例

<!-- 呼び出しのコード、又はリクエスト及びレスポンスの例を記載する。 [根拠：EV-036、EV-020] -->

<呼び出しのコード、又はリクエスト及びレスポンスの例>

## 参考文献

<!-- 文書の作成時に参照し、記述の根拠として採用した資料がある場合に設ける。 -->

| 本書の章 | 参考文献 | 概要 |
| --- | --- | --- |
| <資料を用いた章> | [<参照した記述が書かれているページの題名>](<そのページのURL>) | <その資料の概要> |

## 変更履歴

<!-- 新しい版を下の行に追加する。互換性を失う変更には、その旨を記載する。 -->

| 版 | 日付 | 変更内容 |
| --- | --- | --- |
| <版> | <YYYY-MM-DD> | <変更した章番号及び変更の要点> |

<!--
根拠表

根拠IDは、本文の文末及び表の行末に記載したIDに対応する。箇条書きの項目は“／”で区切って示す。

| 根拠ID | 資料 | 引用 |
| --- | --- | --- |
| EV-001 | [共通パラメータ - AWS Lambda](https://docs.aws.amazon.com/ja_jp/lambda/latest/api/CommonParameters.html) | 次のリストには、すべてのアクションが署名バージョン 4 リクエストにクエリ文字列で署名するために使用するパラメータを示します。アクション固有のパラメータは、アクションのトピックに示されています。 |
| EV-002 | [Cloud Resource Manager API \| Google Cloud Documentation](https://docs.cloud.google.com/resource-manager/reference/rest) Service endpoint | A service endpoint is a base URL that specifies the network address of an API service. One service might have multiple service endpoints. |
| EV-003 | [Cloud Resource Manager API \| Google Cloud Documentation](https://docs.cloud.google.com/resource-manager/reference/rest) Service endpoint | This service has the following service endpoint and all URIs below are relative to this service endpoint: |
| EV-004 | [PreAuth and Capture - PayPay Open Payment API Documentation](https://www.paypay.ne.jp/opa/doc/jp/v1.0/preauth_capture) Webhookの設定 | PayPayは、アカウントでイベントが発生したときにアプリケーションに通知するWebhookを送信します。／Webhook処理が正常に終了した場合、`200 OK` のHTTPステータスコードを返してください。 |
| EV-005 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 4.1 | 外部システムとのデータのやりとりに必要な手順と内容を明確にする。／例外が発生した場合の対応を明確にする。 |
| EV-006 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 4.2 | 処理説明（事前条件）／当該処理の事前処理について概要を記述する。 |
| EV-007 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 4.2 | 処理説明（本処理）／主処理について概要を記述する。 |
| EV-008 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 4.2 | 処理説明（終了条件）／当該処理の終了処理について概要を記述する。 |
| EV-009 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 4.2 | 処理説明（例外条件）／例外が発生した場合の対応や、回復手順などの概要を記述する。 |
| EV-010 | [DS-464-2 APIテクニカルガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/fe5f0631-c978-42db-8416-6759cfa7e53a/f6ca1b7b/20241001_policies_development_management_outline_04.pdf) 2.2 2) | 特に手続API（一連の処理を通じ、手続に関する機能を提供するものをいう。）では、既定のフローに従って順次APIを呼び出すことが多いため、API間の繋がりを示すAPI管理等の仕組みがあることが望ましい。 |
| EV-011 | [PreAuth and Capture - PayPay Open Payment API Documentation](https://www.paypay.ne.jp/opa/doc/jp/v1.0/preauth_capture) 変更履歴 | 増額ReAuthorize処理と減額ReAuthorize処理のシーケンスフロー図を追加しました。 |
| EV-012 | [PreAuth and Capture - PayPay Open Payment API Documentation](https://www.paypay.ne.jp/opa/doc/jp/v1.0/preauth_capture) 状態が不明な決済の処理 | 取引の状況を照会するには、照会APIを使用してください。PayPayにおいて元の取引が失敗になっているか存在しない場合は、同じ取引として新しいトランザクションを開始できます。／キャンセルAPIが提供されている場合は、取引をキャンセルすることもできます。 |
| EV-013 | [PreAuth and Capture - PayPay Open Payment API Documentation](https://www.paypay.ne.jp/opa/doc/jp/v1.0/preauth_capture) 基本的なステータスの遷移 | イベント毎の基本的なステータスの遷移と、WEBHOOK通知については下記の通りとなります。／実施処理／実施前／実施後／WEBHOOK通知 |
| EV-014 | [共通エラー - AWS Lambda](https://docs.aws.amazon.com/ja_jp/lambda/latest/api/CommonErrors.html) | このセクションでは、AWS のすべてのサービスの API アクションに共通のエラーを一覧表示しています。このサービスの API アクションに固有のエラーについては、その API アクションのトピックを参照してください。 |
| EV-015 | [Microsoft Graph のエラー応答とリソースの種類 - Microsoft Graph \| Microsoft Learn](https://learn.microsoft.com/ja-jp/graph/errors) HTTP 状態コード | 次の表は、返される可能性のある HTTP ステータス コードの一覧とその説明を示します。 |
| EV-016 | [Introduction](https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap01.html) Format of Entries | This section gives the symbolic names of the error values returned by a function or stored into a variable accessed through the symbol errno if an error occurs. |
| EV-017 | [Invoke - AWS Lambda](https://docs.aws.amazon.com/ja_jp/lambda/latest/api/API_Invoke.html) | リクエストの構文／URI リクエストパラメータ／リクエストボディ／レスポンスの構文／レスポンス要素／エラー |
| EV-018 | [ユーザーを取得する - Microsoft Graph v1.0 \| Microsoft Learn](https://learn.microsoft.com/ja-jp/graph/api/user-get?view=graph-rest-1.0) | アクセス許可／HTTP 要求／オプションのクエリ パラメーター／要求ヘッダー／要求本文／応答／例 |
| EV-019 | [man-pages(7) - Linux manual page](https://man7.org/linux/man-pages/man7/man-pages.7.html) Sections within a manual page | NAME／LIBRARY／SYNOPSIS／CONFIGURATION／DESCRIPTION／OPTIONS／PARAMETERS／EXIT STATUS／RETURN VALUE／ERRORS |
| EV-020 | [JavaScript API Reference \| Supabase Docs](https://supabase.com/docs/reference/javascript/auth-signup) signUp | signUp(credentials)／Creates a new user.／Parameters／Return Type |
| EV-021 | [Introduction](https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap01.html) Format of Entries | This section describes the functionality of the function or header. |
| EV-022 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) \pre | Starts a paragraph where the precondition of an entity can be described. |
| EV-023 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) \post | Starts a paragraph where the postcondition of an entity can be described. |
| EV-024 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) \deprecated | Starts a paragraph indicating that this documentation block belongs to a deprecated entity. Can be used to describe alternatives, expected life span, etc. |
| EV-025 | [Introduction](https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap01.html) Format of Entries | This section summarizes the use of the entry being described. If it is necessary to include a header to use this function, the names of such headers are shown |
| EV-026 | [Method: projects.get \| Resource Manager \| Google Cloud Documentation](https://docs.cloud.google.com/resource-manager/reference/rest/v3/projects/get) Authorization scopes | Requires one of the following OAuth scopes: |
| EV-027 | [Invoke - AWS Lambda](https://docs.aws.amazon.com/ja_jp/lambda/latest/api/API_Invoke.html) | このオペレーションには lambda:InvokeFunction アクションに対するアクセス許可が必要です。 |
| EV-028 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) \param | The \param command has an optional attribute, <dir>, specifying the direction of the parameter. Possible values are "[in]", "[out]", and "[in,out]"; |
| EV-029 | [ユーザーを取得する - Microsoft Graph v1.0 \| Microsoft Learn](https://learn.microsoft.com/ja-jp/graph/api/user-get?view=graph-rest-1.0) 要求本文 | このメソッドには、要求本文を指定しません。 |
| EV-030 | [ユーザーを取得する - Microsoft Graph v1.0 \| Microsoft Learn](https://learn.microsoft.com/ja-jp/graph/api/user-get?view=graph-rest-1.0) 応答 | 成功した場合、このメソッドは 200 OK 応答コードと、応答本文で user オブジェクトを返します。 |
| EV-031 | [Invoke - AWS Lambda](https://docs.aws.amazon.com/ja_jp/lambda/latest/api/API_Invoke.html) レスポンス要素 | アクションが成功すると、以下の HTTP レスポンスが返されます。 |
| EV-032 | [Invoke - AWS Lambda](https://docs.aws.amazon.com/ja_jp/lambda/latest/api/API_Invoke.html) エラー | すべてのアクションに共通のエラーについては、「共通エラー」を参照してください。 |
| EV-033 | [attributes(7) - Linux manual page](https://man7.org/linux/man-pages/man7/attributes.7.html) DESCRIPTION | Various function manual pages include a section ATTRIBUTES that describes the safety of calling the function in various contexts. |
| EV-034 | [Invoke - AWS Lambda](https://docs.aws.amazon.com/ja_jp/lambda/latest/api/API_Invoke.html) | 関数は、同期的に (レスポンスを待って)、または非同期的に呼び出すことが可能です。 |
| EV-035 | [PreAuth and Capture - PayPay Open Payment API Documentation](https://www.paypay.ne.jp/opa/doc/jp/v1.0/preauth_capture) Timeout | 推奨タイムアウト値は各APIで指定されています。／タイムアウトが発生した場合、それは状態が不明な決済として扱ってください。 |
| EV-036 | [Introduction](https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap01.html) Format of Entries | This section gives examples of usage, where appropriate. |
-->
