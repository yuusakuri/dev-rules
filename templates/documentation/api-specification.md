<!-- API仕様書のテンプレート。APIを提供するシステム又はソフトウェアごとに作成する。契約ファイルに記載した内容は本書に写さず、契約ファイルの該当箇所へのリンクとする。使わない方式の章及び節は削除する。 -->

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

### 1.1 範囲

本書は、<システム又はソフトウェアの名称>が提供するAPIの仕様について規定する。

### 1.2 目的

<!-- 本書によって実現しようとする効果を記載する。効果を達成するためのプロセスは記載しない。 -->

<本書を作成する目的>

### 1.3 上位文書

<!-- 要件、設計などを記載した上位の文書を記載する。 -->

次に掲げる上位文書は、本書に引用されることによって、その一部又は全部が本書の要求事項を構成している。

<a id="table-1"></a>表1−上位文書

| 文書番号 | 名称 |
| --- | --- |
| <文書番号及び必要な場合は西暦年又は版> | <名称又は名称を表記したリンク> |

## 2 API共通定義

<!-- 全てのAPIに共通する事項を記載する。APIごとに異なる事項は、各APIの節に記載する。 [根拠：EV-001] -->

### 2.1 概要

<!-- APIが提供する機能の概要、APIのバージョン及び契約ファイルへのリンクを記載する。特定のプログラム、ソフトウェア部品又は外部システムと連携するAPIの場合は、接続先も記載する。 -->

- 目的：<APIが提供する機能の概要>
- バージョン：<APIのバージョン>
- 契約ファイル：<契約ファイルへのリンク又は“−”>
- 接続先：<連携するプログラム、ソフトウェア部品又は外部システムの名称>

### 2.2 接続方式

<!-- 関数呼び出し、HTTP、gRPCなどの接続方式、並びにデータの形式及び文字コードを記載する。ネットワークを介して呼び出すAPIの場合は、試験環境、本番環境などの環境ごとのアドレスを表で記載する。ネットワークを介さない場合は、表を削除する。 [根拠：EV-002、EV-003] -->

<接続方式、並びにデータの形式及び文字コード>

環境ごとのアドレスは、[表2](#table-2)による。

<a id="table-2"></a>表2−環境ごとのアドレス

| 環境 | アドレス | 説明 |
| --- | --- | --- |
| <試験環境、本番環境などの環境> | <APIのベースURL、ホスト名及びポート番号など> | <環境の説明> |

### 2.3 認証

<!-- APIキー、OAuthなどの認証及び認可の方式を記載する。認証がない場合は、本節を削除する。 -->

<認証及び認可の方式>

### 2.4 共通パラメーター

<!-- 全てのAPIに共通するヘッダー、引数などのパラメーターを、各APIのリクエストと同じ形式で記載する。最初の列は、方式に合わせて“パラメーター”、“引数”、“フィールド”などとし、RESTでは位置の列も設ける。該当しない場合は、本節を削除する。 [根拠：EV-001] -->

共通パラメーターは、[表3](#table-3)による。

<a id="table-3"></a>表3−共通パラメーター

| パラメーター | 位置 | 項目名 | 項目説明 | 必須 | 型 | 既定値 | 値域 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <パラメーター名> | <クエリ、ヘッダーなど> | <項目名> | <使い方及び意味> | <必須、任意又は条件付きで必須（その条件）> | <データ型> | <既定値又は“−”> | <範囲、桁数、要素数、列挙する値、形式、単位及びnullを許すかどうか> |

### 2.5 利用制限

<!-- 単位時間当たりの呼び出しの回数、返す項目の数、データの大きさなどの上限、及び上限を超えた場合の応答を記載する。該当しない場合は、本節を削除する。 [根拠：EV-004] -->

<呼び出しの回数、データの大きさなどの上限、及び上限を超えた場合の応答>

## 3 API一覧

<!-- APIの方式ごとに節を設けて、APIを列挙する。本APIから呼び出し元へ送るWebhookなどの通知も、メッセージのAPIとして記載する。使わない方式の節は削除する。 [根拠：EV-003、EV-005] -->

### 3.1 関数

関数の一覧は、[表4](#table-4)による。

<a id="table-4"></a>表4−関数の一覧

| 関数 | 概要 |
| --- | --- |
| [<関数名>](#711-関数名) | <関数の目的の要約> |

### 3.2 REST

RESTのAPIの一覧は、[表5](#table-5)による。

<a id="table-5"></a>表5−RESTのAPIの一覧

| API名 | HTTPメソッド及びパス | 概要 |
| --- | --- | --- |
| [<API名>](#721-api名) | <HTTPメソッド及びパス> | <APIの目的の要約> |

### 3.3 gRPC

gRPCのメソッドの一覧は、[表6](#table-6)による。

<a id="table-6"></a>表6−gRPCのメソッドの一覧

| メソッド | 概要 |
| --- | --- |
| [<メソッド名>](#731-メソッド名) | <メソッドの目的の要約> |

### 3.4 メッセージ

メッセージの一覧は、[表7](#table-7)による。

<a id="table-7"></a>表7−メッセージの一覧

| メッセージ | 宛先 | 概要 |
| --- | --- | --- |
| [<メッセージの名称>](#741-メッセージの名称) | <トピック、キュー、WebhookのURLなどの宛先> | <通知する事象の要約> |

## 4 処理説明

<!-- 処理ごとに節を設け、APIを用いたデータのやりとりの方式を記載する。各節には、概要、前提条件、処理フロー、エラー処理、制約事項及びシーケンス図の項を、この順に設ける。該当する処理がない場合は、本章を削除する。 [根拠：EV-006] -->

### 4.1 <処理の名称>

#### 4.1.1 概要

<!-- 処理の目的及び概要を記載する。 [根拠：EV-006] -->

<処理の概要>

#### 4.1.2 前提条件

<!-- 処理を始める前に成り立っている必要がある条件、及び事前に行う処理を記載する。該当しない場合は、本項を削除する。 [根拠：EV-007] -->

<処理を始める前に成り立っている必要がある条件及び事前に行う処理>

#### 4.1.3 処理フロー

<!-- データのやりとりに必要な手順及び内容を、実行する順に記載する。終了処理も含める。シーケンス図で足りる場合は、本項を削除する。 [根拠：EV-008、EV-009、EV-010] -->

1. <手順の内容>
2. <手順の内容>

#### 4.1.4 エラー処理

<!-- エラーが発生した場合の対処及び回復手順を記載する。タイムアウトなどで結果が不明な場合の、照会、取り消しなどの対処も含める。該当しない場合は、本項を削除する。 [根拠：EV-011、EV-012] -->

<エラーが発生した場合の対処及び回復手順>

#### 4.1.5 制約事項

<!-- 処理時間などの制約事項を記載する。該当しない場合は、本項を削除する。 -->

<処理時間などの制約事項>

#### 4.1.6 シーケンス図

<!-- 呼び出し元、本API及び外部システムの間でAPIを呼び出す順序を示すシーケンス図を、UMLで作成する。一つのAPIで完結する処理などで、呼び出す順序を示す必要がない場合は、本項を削除する。 [根拠：EV-010、EV-013] -->

<処理の名称>シーケンス図は、[図1](#figure-1)による。

![<シーケンス図の代替テキスト>](<シーケンス図の画像のパス>)

<a id="figure-1"></a>図1−<処理の名称>シーケンス図

## 5 状態遷移

<!-- APIの呼び出し又は事象によって状態が変わるデータがある場合に、APIの呼び出し又は事象ごとに、実施前の状態、実施後の状態及び呼び出し元へ送る通知を記載する。該当しない場合は、本章を削除する。 [根拠：EV-014] -->

状態遷移は、[表8](#table-8)による。

<a id="table-8"></a>表8−状態遷移

| API又は事象 | 実施前の状態 | 実施後の状態 | 通知 |
| --- | --- | --- | --- |
| <API名、又は有効期限の超過などの事象> | <状態又は“−”> | <状態> | <呼び出し元へ送る通知又は“−”> |

## 6 エラー一覧

<!-- 全てのAPIで使うエラーを記載する。識別子には、エラーコード、例外の名前、HTTPのProblem Detailsのtypeなどを記載する。ステータスコードには、HTTPのAPIではHTTPステータスコードを、gRPCのAPIではgRPCのステータスコードを記載する。ステータスコードがない方式では、その列を削除する。対処には、エラーが発生した場合に呼び出し元が行うことを記載する。エラーを返すAPIがない場合は、本章を削除する。 [根拠：EV-015、EV-016、EV-017、EV-006] -->

エラー一覧は、[表9](#table-9)による。

<a id="table-9"></a>表9−エラー一覧

| 識別子 | ステータスコード | 意味 | 対処 |
| --- | --- | --- | --- |
| <エラーの識別子> | <HTTPステータスコードなど> | <エラーの意味> | <呼び出し元の対処> |

## 7 API

<!-- APIを、関数、REST、gRPC及びメッセージの方式ごとに節を設けて記載する。使わない方式の節は削除する。 [根拠：EV-020、EV-018] -->

### 7.1 関数

<!-- 関数として提供するAPIを、関数ごとに節を設けて記載する。各節には、概要、前提条件、関数、入力、出力、エラー、制約事項及び例の項を、この順に設ける。関数として提供するAPIがない場合は、本節を削除する。 [根拠：EV-018、EV-019] -->

#### 7.1.1 <関数名>

##### 7.1.1.1 概要

<!-- 関数が提供する機能、及び呼び出しの後に成り立つ条件を記載する。データの変更などの副作用も含める。非推奨の関数は、非推奨であること、移行先及び廃止の予定時期を記載する。 [根拠：EV-020、EV-021、EV-022] -->

<関数が提供する機能、呼び出しの後に成り立つ条件及び副作用>

##### 7.1.1.2 前提条件

<!-- 呼び出す前に成り立っている必要がある条件を記載する。該当しない場合は、本項を削除する。 [根拠：EV-023] -->

<呼び出す前に成り立っている必要がある条件>

##### 7.1.1.3 関数

<!-- 関数の宣言、及び利用に必要なヘッダーファイル、ライブラリなどを記載する。 [根拠：EV-024、EV-018、EV-019] -->

```<言語名>
<関数の宣言>
```

##### 7.1.1.4 入力

<!-- 引数ごとに記載する。入力と出力とを兼ねる引数は、入力及び出力の両方に記載する。入力がない場合は、表を設けず、その旨を記載する。契約ファイル又は型の定義に記載した場合は、表を設けず、その定義へのリンクとする。 [根拠：EV-025、EV-019] -->

入力は、[表10](#table-10)による。

<a id="table-10"></a>表10−<関数名>の入力

| 引数 | 項目名 | 項目説明 | 必須 | 型 | 既定値 | 値域 |
| --- | --- | --- | --- | --- | --- | --- |
| <引数名> | <項目名> | <当該関数での使い方及び意味> | <必須、任意又は条件付きで必須（その条件）> | <データ型> | <既定値又は“−”> | <範囲、桁数、要素数、列挙する値、形式、単位及びnullを許すかどうか> |

##### 7.1.1.5 出力

<!-- 正常に終了した場合に返す戻り値及び出力引数を記載する。出力がない場合は、表を設けず、その旨を記載する。 [根拠：EV-025、EV-019] -->

正常に終了した場合は、<戻り値>を返す。出力は、[表11](#table-11)による。

<a id="table-11"></a>表11−<関数名>の出力

| 戻り値又は引数 | 項目名 | 項目説明 | 型 | 値域 |
| --- | --- | --- | --- | --- |
| <戻り値又は出力引数の名前> | <項目名> | <当該関数での使い方及び意味> | <データ型> | <範囲、桁数、要素数、列挙する値、形式、単位及びnullを許すかどうか> |

##### 7.1.1.6 エラー

<!-- この関数で発生するエラーを、エラー一覧の識別子で記載する。エラーが発生しない場合は、本項を削除する。 [根拠：EV-026、EV-015] -->

エラーは、[表12](#table-12)による。

<a id="table-12"></a>表12−<関数名>のエラー

| 識別子 | 発生条件 |
| --- | --- |
| <エラー一覧の識別子> | <エラーが発生する条件> |

##### 7.1.1.7 制約事項

<!-- スレッドセーフ又は非同期シグナル安全であるか、同期か非同期かなどの制約事項を記載する。該当しない場合は、本項を削除する。 [根拠：EV-027、EV-028] -->

<制約事項>

##### 7.1.1.8 例

<!-- 呼び出しのコードの例を記載する。契約ファイルに記載した例で足りる場合は、本項を削除する。 [根拠：EV-029、EV-019] -->

<呼び出しのコードの例>

### 7.2 REST

<!-- HTTPで提供するAPIを、APIごとに節を設けて記載する。各節には、概要、前提条件、パス、リクエスト、レスポンス、エラー、制約事項及び例の項を、この順に設ける。HTTPで提供するAPIがない場合は、本節を削除する。 [根拠：EV-030、EV-031] -->

#### 7.2.1 <API名>

##### 7.2.1.1 概要

<!-- APIが提供する機能、及び呼び出しの後に成り立つ条件を記載する。データの変更などの副作用も含める。非推奨のAPIは、非推奨であること、移行先及び廃止の予定時期を記載する。 [根拠：EV-020、EV-021、EV-022] -->

<APIが提供する機能、呼び出しの後に成り立つ条件及び副作用>

##### 7.2.1.2 前提条件

<!-- APIを呼び出すために必要な権限、OAuthのスコープなどの、呼び出す前に成り立っている必要がある条件を記載する。該当しない場合は、本項を削除する。 [根拠：EV-023、EV-032、EV-031、EV-033] -->

<呼び出す前に成り立っている必要がある条件>

##### 7.2.1.3 パス

<!-- HTTPメソッド及びパスを記載する。 [根拠：EV-030、EV-031] -->

<HTTPメソッド及びパス>

##### 7.2.1.4 リクエスト

<!-- パス、クエリ、ヘッダー及びクッキーのパラメーターと、本文の項目とを、別の表に記載する。該当しない表は削除する。入力がない場合は、表を設けず、その旨を記載する。契約ファイルのスキーマに記載した場合は、表を設けず、その定義へのリンクとする。本文の項目は、“パス”の列に、本文のJSONでの項目の位置を“parent”、“parent.child”のように親の項目からたどって示す。この“パス”は、HTTPのパスとは異なる。型は、String、Number、Integer、Boolean、Object、Array又はArray<要素の型>のいずれかとする。 [根拠：EV-030、EV-034、EV-035、EV-036、EV-037] -->

パラメーターは、[表13](#table-13)による。本文は、[表14](#table-14)による。

<a id="table-13"></a>表13−<API名>のパラメーター

| パラメーター | 位置 | 項目名 | 項目説明 | 必須 | 型 | 既定値 | 値域 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <パラメーター名> | <パス、クエリ、ヘッダー又はクッキー> | <項目名> | <当該APIでの使い方及び意味> | <必須、任意又は条件付きで必須（その条件）> | <データ型> | <既定値又は“−”> | <範囲、桁数、要素数、列挙する値、形式、単位及びnullを許すかどうか> |

<a id="table-14"></a>表14−<API名>のリクエストの本文

| パス | 項目名 | 項目説明 | 必須 | 型 | 既定値 | 値域 |
| --- | --- | --- | --- | --- | --- | --- |
| <“parent.child”のような項目の位置> | <項目名> | <当該APIでの使い方及び意味> | <必須、任意又は条件付きで必須（その条件）> | <データ型> | <既定値又は“−”> | <範囲、桁数、要素数、列挙する値、形式、単位及びnullを許すかどうか> |

##### 7.2.1.5 レスポンス

<!-- 成功した場合に返すHTTPステータスコードを記載する。ヘッダーと本文の項目とを、別の表に記載する。該当しない表は削除する。本文がない場合は、表を設けず、その旨を記載する。データ形式がAPI共通定義と異なる場合は、その形式も記載する。本文の項目は、リクエストと同じ規則で記載する。 [根拠：EV-038、EV-039] -->

成功した場合は、<HTTPステータスコード>を返す。ヘッダーは、[表15](#table-15)による。本文は、[表16](#table-16)による。

<a id="table-15"></a>表15−<API名>のレスポンスのヘッダー

| ヘッダー | 項目名 | 項目説明 | 必須 | 型 | 値域 |
| --- | --- | --- | --- | --- | --- |
| <ヘッダー名> | <項目名> | <当該APIでの使い方及び意味> | <必須、任意又は条件付きで必須（その条件）> | <データ型> | <範囲、桁数、要素数、列挙する値、形式、単位及びnullを許すかどうか> |

<a id="table-16"></a>表16−<API名>のレスポンスの本文

| パス | 項目名 | 項目説明 | 必須 | 型 | 値域 |
| --- | --- | --- | --- | --- | --- |
| <“parent.child”のような項目の位置> | <項目名> | <当該APIでの使い方及び意味> | <必須、任意又は条件付きで必須（その条件）> | <データ型> | <範囲、桁数、要素数、列挙する値、形式、単位及びnullを許すかどうか> |

##### 7.2.1.6 エラー

<!-- このAPIで発生するエラーを、エラー一覧の識別子で記載する。エラーが発生しない場合は、本項を削除する。 [根拠：EV-026、EV-015] -->

エラーは、[表17](#table-17)による。

<a id="table-17"></a>表17−<API名>のエラー

| 識別子 | 発生条件 |
| --- | --- |
| <エラー一覧の識別子> | <エラーが発生する条件> |

##### 7.2.1.7 制約事項

<!-- 呼び出し元が設定するタイムアウトの推奨値及びタイムアウトした場合の対処、べき等であるかどうかなどの制約事項を記載する。該当しない場合は、本項を削除する。 [根拠：EV-040、EV-041] -->

<制約事項>

##### 7.2.1.8 例

<!-- リクエスト及びレスポンスの例を記載する。契約ファイルに記載した例で足りる場合は、本項を削除する。 [根拠：EV-029、EV-019] -->

<リクエスト及びレスポンスの例>

### 7.3 gRPC

<!-- gRPCで提供するAPIを、メソッドごとに節を設けて記載する。各節には、概要、前提条件、メソッド、リクエスト、レスポンス、エラー、制約事項及び例の項を、この順に設ける。gRPCで提供するAPIがない場合は、本節を削除する。 [根拠：EV-042] -->

#### 7.3.1 <メソッド名>

##### 7.3.1.1 概要

<!-- メソッドが提供する機能、及び呼び出しの後に成り立つ条件を記載する。データの変更などの副作用も含める。非推奨のメソッドは、非推奨であること、移行先及び廃止の予定時期を記載する。 [根拠：EV-020、EV-021、EV-022] -->

<メソッドが提供する機能、呼び出しの後に成り立つ条件及び副作用>

##### 7.3.1.2 前提条件

<!-- メソッドを呼び出すために必要な権限などの、呼び出す前に成り立っている必要がある条件を記載する。該当しない場合は、本項を削除する。 [根拠：EV-023、EV-031] -->

<呼び出す前に成り立っている必要がある条件>

##### 7.3.1.3 メソッド

<!-- サービス名を含むメソッド名、定義したprotoファイル、及びUnary RPC、Server streaming RPC、Client streaming RPC又はBidirectional streaming RPCの区別を記載する。呼び出しに付けるメタデータがある場合は、そのキー及び意味も記載する。 [根拠：EV-042、EV-043] -->

<サービス名を含むメソッド名、protoファイル及びRPCの種類>

##### 7.3.1.4 リクエスト

<!-- リクエストのメッセージ型及びそのフィールドを記載する。入れ子のメッセージ型のフィールドは、“parent.child”のように親のフィールドからたどって示す。protoファイルの定義に記載した場合は、表を設けず、その定義へのリンクとする。 [根拠：EV-044、EV-045、EV-035] -->

リクエストのメッセージ型は、<メッセージ型>とする。フィールドは、[表18](#table-18)による。

<a id="table-18"></a>表18−<メソッド名>のリクエスト

| フィールド | フィールド番号 | 項目名 | 項目説明 | 必須 | 型 | 既定値 | 値域 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <フィールド名> | <フィールド番号> | <項目名> | <当該メソッドでの使い方及び意味> | <必須、任意又は条件付きで必須（その条件）> | <データ型及びoptional、repeatedなどの指定> | <既定値又は“−”> | <範囲、桁数、要素数、列挙する値、形式、単位及びnullを許すかどうか> |

##### 7.3.1.5 レスポンス

<!-- レスポンスのメッセージ型及びそのフィールドを記載する。ストリーミングの場合は、メッセージを送受信する順序及び完了する条件も記載する。フィールドは、リクエストと同じ規則で記載する。 [根拠：EV-044、EV-042] -->

レスポンスのメッセージ型は、<メッセージ型>とする。フィールドは、[表19](#table-19)による。

<a id="table-19"></a>表19−<メソッド名>のレスポンス

| フィールド | フィールド番号 | 項目名 | 項目説明 | 必須 | 型 | 値域 |
| --- | --- | --- | --- | --- | --- | --- |
| <フィールド名> | <フィールド番号> | <項目名> | <当該メソッドでの使い方及び意味> | <必須、任意又は条件付きで必須（その条件）> | <データ型及びoptional、repeatedなどの指定> | <範囲、桁数、要素数、列挙する値、形式、単位及びnullを許すかどうか> |

##### 7.3.1.6 エラー

<!-- このメソッドで発生するエラーを、エラー一覧の識別子で記載する。エラーが発生しない場合は、本項を削除する。 [根拠：EV-026、EV-015] -->

エラーは、[表20](#table-20)による。

<a id="table-20"></a>表20−<メソッド名>のエラー

| 識別子 | 発生条件 |
| --- | --- |
| <エラー一覧の識別子> | <エラーが発生する条件> |

##### 7.3.1.7 制約事項

<!-- クライアントが設定するデッドラインの推奨値、べき等であるかどうかなどの制約事項を記載する。該当しない場合は、本項を削除する。 [根拠：EV-046、EV-041] -->

<制約事項>

##### 7.3.1.8 例

<!-- 呼び出しのコード、又はリクエスト及びレスポンスの例を記載する。契約ファイルに記載した例で足りる場合は、本項を削除する。 [根拠：EV-029、EV-019] -->

<呼び出しのコード、又はリクエスト及びレスポンスの例>

### 7.4 メッセージ

<!-- 本APIがトピック、キュー、Webhookなどを通じて送るメッセージを、メッセージごとに節を設けて記載する。イベントの通知も含める。各節には、概要、前提条件、宛先、メッセージ、エラー、制約事項及び例の項を、この順に設ける。メッセージを送らない場合は、本節を削除する。 [根拠：EV-047、EV-038] -->

#### 7.4.1 <メッセージの名称>

##### 7.4.1.1 概要

<!-- 通知する事象、及びメッセージを送る契機を記載する。非推奨のメッセージは、非推奨であること、移行先及び廃止の予定時期を記載する。 [根拠：EV-048、EV-022] -->

<通知する事象及びメッセージを送る契機>

##### 7.4.1.2 前提条件

<!-- 購読の登録、WebhookのURLの登録などの、メッセージを受け取るために必要な条件を記載する。該当しない場合は、本項を削除する。 [根拠：EV-023] -->

<メッセージを受け取るために必要な条件>

##### 7.4.1.3 宛先

<!-- メッセージを送るトピック、キュー、WebhookのURLなどの宛先、及びデータ形式を記載する。 [根拠：EV-049] -->

<トピック、キュー、WebhookのURLなどの宛先及びデータ形式>

##### 7.4.1.4 メッセージ

<!-- メッセージのヘッダーと本文の項目とを、別の表に記載する。該当しない表は削除する。イベントの識別子、事象が発生した文脈及びイベントの種類を示す項目を含める。Webhookでは、受け取った側が返すHTTPステータスコードも記載する。契約ファイルのスキーマに記載した場合は、表を設けず、その定義へのリンクとする。本文の項目は、“パス”の列に、本文のJSONでの項目の位置を“parent”、“parent.child”のように親の項目からたどって示す。この“パス”は、HTTPのパスとは異なる。型は、String、Number、Integer、Boolean、Object、Array又はArray<要素の型>のいずれかとする。 [根拠：EV-050、EV-051、EV-035、EV-036、EV-037] -->

ヘッダーは、[表21](#table-21)による。本文は、[表22](#table-22)による。

<a id="table-21"></a>表21−<メッセージの名称>のヘッダー

| ヘッダー | 項目名 | 項目説明 | 必須 | 型 | 値域 |
| --- | --- | --- | --- | --- | --- |
| <ヘッダー名又は属性名> | <項目名> | <使い方及び意味> | <必須、任意又は条件付きで必須（その条件）> | <データ型> | <範囲、桁数、要素数、列挙する値、形式、単位及びnullを許すかどうか> |

<a id="table-22"></a>表22−<メッセージの名称>の本文

| パス | 項目名 | 項目説明 | 必須 | 型 | 値域 |
| --- | --- | --- | --- | --- | --- |
| <“parent.child”のような項目の位置> | <項目名> | <使い方及び意味> | <必須、任意又は条件付きで必須（その条件）> | <データ型> | <範囲、桁数、要素数、列挙する値、形式、単位及びnullを許すかどうか> |

##### 7.4.1.5 エラー

<!-- 受け取った側がメッセージを処理できなかった場合に、本APIが行う再送の回数及び間隔などを記載する。再送しない場合は、本項を削除する。 [根拠：EV-052] -->

<再送の回数及び間隔などの対処>

##### 7.4.1.6 制約事項

<!-- 配信の保証、順序を保証するかどうか及び順序を保証する単位、メッセージの大きさの上限などの制約事項を記載する。同じメッセージが複数回届く場合は、受け取った側が重複して受け取っても結果が変わらないように処理する必要があることを記載する。該当しない場合は、本項を削除する。 [根拠：EV-053、EV-054、EV-055] -->

<制約事項>

##### 7.4.1.7 例

<!-- メッセージの例を記載する。契約ファイルに記載した例で足りる場合は、本項を削除する。 [根拠：EV-029、EV-019] -->

<メッセージの例>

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
| EV-004 | [Web API 設計のベスト プラクティス - Azure Architecture Center \| Microsoft Learn](https://learn.microsoft.com/ja-jp/azure/architecture/best-practices/api-design) データの改ページとフィルター処理を実装する | サービス拒否攻撃を防ぐには、返される項目の数に上限を課すことをご検討ください。 |
| EV-005 | [PreAuth and Capture - PayPay Open Payment API Documentation](https://www.paypay.ne.jp/opa/doc/jp/v1.0/preauth_capture) Webhookの設定 | PayPayは、アカウントでイベントが発生したときにアプリケーションに通知するWebhookを送信します。／Webhook処理が正常に終了した場合、`200 OK` のHTTPステータスコードを返してください。 |
| EV-006 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 4.1 | 外部システムとのデータのやりとりに必要な手順と内容を明確にする。／例外が発生した場合の対応を明確にする。 |
| EV-007 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 4.2 | 処理説明（事前条件）／当該処理の事前処理について概要を記述する。 |
| EV-008 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 4.2 | 処理説明（本処理）／主処理について概要を記述する。 |
| EV-009 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 4.2 | 処理説明（終了条件）／当該処理の終了処理について概要を記述する。 |
| EV-010 | [DS-464-2 APIテクニカルガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/fe5f0631-c978-42db-8416-6759cfa7e53a/f6ca1b7b/20241001_policies_development_management_outline_04.pdf) 2.2 2) | 特に手続API（一連の処理を通じ、手続に関する機能を提供するものをいう。）では、既定のフローに従って順次APIを呼び出すことが多いため、API間の繋がりを示すAPI管理等の仕組みがあることが望ましい。 |
| EV-011 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 4.2 | 処理説明（例外条件）／例外が発生した場合の対応や、回復手順などの概要を記述する。 |
| EV-012 | [PreAuth and Capture - PayPay Open Payment API Documentation](https://www.paypay.ne.jp/opa/doc/jp/v1.0/preauth_capture) 状態が不明な決済の処理 | 取引の状況を照会するには、照会APIを使用してください。PayPayにおいて元の取引が失敗になっているか存在しない場合は、同じ取引として新しいトランザクションを開始できます。／キャンセルAPIが提供されている場合は、取引をキャンセルすることもできます。 |
| EV-013 | [PreAuth and Capture - PayPay Open Payment API Documentation](https://www.paypay.ne.jp/opa/doc/jp/v1.0/preauth_capture) 変更履歴 | 増額ReAuthorize処理と減額ReAuthorize処理のシーケンスフロー図を追加しました。 |
| EV-014 | [PreAuth and Capture - PayPay Open Payment API Documentation](https://www.paypay.ne.jp/opa/doc/jp/v1.0/preauth_capture) 基本的なステータスの遷移 | イベント毎の基本的なステータスの遷移と、WEBHOOK通知については下記の通りとなります。／実施処理／実施前／実施後／WEBHOOK通知 |
| EV-015 | [共通エラー - AWS Lambda](https://docs.aws.amazon.com/ja_jp/lambda/latest/api/CommonErrors.html) | このセクションでは、AWS のすべてのサービスの API アクションに共通のエラーを一覧表示しています。このサービスの API アクションに固有のエラーについては、その API アクションのトピックを参照してください。 |
| EV-016 | [Microsoft Graph のエラー応答とリソースの種類 - Microsoft Graph \| Microsoft Learn](https://learn.microsoft.com/ja-jp/graph/errors) HTTP 状態コード | 次の表は、返される可能性のある HTTP ステータス コードの一覧とその説明を示します。 |
| EV-017 | [Introduction](https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap01.html) Format of Entries | This section gives the symbolic names of the error values returned by a function or stored into a variable accessed through the symbol errno if an error occurs. |
| EV-018 | [man-pages(7) - Linux manual page](https://man7.org/linux/man-pages/man7/man-pages.7.html) Sections within a manual page | NAME／LIBRARY／SYNOPSIS／CONFIGURATION／DESCRIPTION／OPTIONS／PARAMETERS／EXIT STATUS／RETURN VALUE／ERRORS |
| EV-019 | [JavaScript API Reference \| Supabase Docs](https://supabase.com/docs/reference/javascript/auth-signup) signUp | signUp(credentials)／Creates a new user.／Parameters／Return Type |
| EV-020 | [Introduction](https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap01.html) Format of Entries | This section describes the functionality of the function or header. |
| EV-021 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) \post | Starts a paragraph where the postcondition of an entity can be described. |
| EV-022 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) \deprecated | Starts a paragraph indicating that this documentation block belongs to a deprecated entity. Can be used to describe alternatives, expected life span, etc. |
| EV-023 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) \pre | Starts a paragraph where the precondition of an entity can be described. |
| EV-024 | [Introduction](https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap01.html) Format of Entries | This section summarizes the use of the entry being described. If it is necessary to include a header to use this function, the names of such headers are shown |
| EV-025 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) \param | The \param command has an optional attribute, <dir>, specifying the direction of the parameter. Possible values are "[in]", "[out]", and "[in,out]"; |
| EV-026 | [Invoke - AWS Lambda](https://docs.aws.amazon.com/ja_jp/lambda/latest/api/API_Invoke.html) エラー | すべてのアクションに共通のエラーについては、「共通エラー」を参照してください。 |
| EV-027 | [attributes(7) - Linux manual page](https://man7.org/linux/man-pages/man7/attributes.7.html) DESCRIPTION | Various function manual pages include a section ATTRIBUTES that describes the safety of calling the function in various contexts. |
| EV-028 | [Invoke - AWS Lambda](https://docs.aws.amazon.com/ja_jp/lambda/latest/api/API_Invoke.html) | 関数は、同期的に (レスポンスを待って)、または非同期的に呼び出すことが可能です。 |
| EV-029 | [Introduction](https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap01.html) Format of Entries | This section gives examples of usage, where appropriate. |
| EV-030 | [Invoke - AWS Lambda](https://docs.aws.amazon.com/ja_jp/lambda/latest/api/API_Invoke.html) | リクエストの構文／URI リクエストパラメータ／リクエストボディ／レスポンスの構文／レスポンス要素／エラー |
| EV-031 | [ユーザーを取得する - Microsoft Graph v1.0 \| Microsoft Learn](https://learn.microsoft.com/ja-jp/graph/api/user-get?view=graph-rest-1.0) | アクセス許可／HTTP 要求／オプションのクエリ パラメーター／要求ヘッダー／要求本文／応答／例 |
| EV-032 | [Method: projects.get \| Resource Manager \| Google Cloud Documentation](https://docs.cloud.google.com/resource-manager/reference/rest/v3/projects/get) Authorization scopes | Requires one of the following OAuth scopes: |
| EV-033 | [Invoke - AWS Lambda](https://docs.aws.amazon.com/ja_jp/lambda/latest/api/API_Invoke.html) | このオペレーションには lambda:InvokeFunction アクションに対するアクセス許可が必要です。 |
| EV-034 | [ユーザーを取得する - Microsoft Graph v1.0 \| Microsoft Learn](https://learn.microsoft.com/ja-jp/graph/api/user-get?view=graph-rest-1.0) 要求本文 | このメソッドには、要求本文を指定しません。 |
| EV-035 | [AIP-161: Field masks](https://google.aip.dev/161) Specifying specific fields | Field masks must permit the specification of specific fields in a defined struct, using the `.` character for traversal. |
| EV-036 | [RFC 8259: The JavaScript Object Notation (JSON) Data Interchange Format](https://www.rfc-editor.org/rfc/rfc8259) 1. Introduction | JSON can represent four primitive types (strings, numbers, booleans, and null) and two structured types (objects and arrays). |
| EV-037 | [JSON Schema Validation: A Vocabulary for Structural Validation of JSON](https://json-schema.org/draft/2020-12/json-schema-validation) 6.1.1 | String values MUST be one of the six primitive types ("null", "boolean", "object", "array", "number", or "string"), or "integer" which matches any number with a zero fractional part. |
| EV-038 | [ユーザーを取得する - Microsoft Graph v1.0 \| Microsoft Learn](https://learn.microsoft.com/ja-jp/graph/api/user-get?view=graph-rest-1.0) 応答 | 成功した場合、このメソッドは 200 OK 応答コードと、応答本文で user オブジェクトを返します。 |
| EV-039 | [Invoke - AWS Lambda](https://docs.aws.amazon.com/ja_jp/lambda/latest/api/API_Invoke.html) レスポンス要素 | アクションが成功すると、以下の HTTP レスポンスが返されます。 |
| EV-040 | [PreAuth and Capture - PayPay Open Payment API Documentation](https://www.paypay.ne.jp/opa/doc/jp/v1.0/preauth_capture) Timeout | 推奨タイムアウト値は各APIで指定されています。／タイムアウトが発生した場合、それは状態が不明な決済として扱ってください。 |
| EV-041 | [Web API 設計のベスト プラクティス - Azure Architecture Center \| Microsoft Learn](https://learn.microsoft.com/ja-jp/azure/architecture/best-practices/api-design) PUT 要求 | PUT 要求は*べき等*である必要があります。 |
| EV-042 | [Core concepts, architecture and lifecycle \| gRPC](https://grpc.io/docs/what-is-grpc/core-concepts/) Service definition | gRPC lets you define four kinds of service method:／Unary RPCs where the client sends a single request to the server and gets a single response back／Server streaming RPCs where the client sends a request to the server and gets a stream to read a sequence of messages／Client streaming RPCs where the client writes a sequence of messages and sends them to the server／Bidirectional streaming RPCs where both sides send a sequence of messages using a read-write stream. |
| EV-043 | [Core concepts, architecture and lifecycle \| gRPC](https://grpc.io/docs/what-is-grpc/core-concepts/) Metadata | User-defined metadata is not used by gRPC, which allows the client to provide information associated with the call to the server and vice versa. |
| EV-044 | [Language Guide (proto 3) \| Protocol Buffers Documentation](https://protobuf.dev/programming-guides/proto3/) Assigning Field Numbers | You must give each field in your message definition a number between `1` and `536,870,911` with the following restrictions: |
| EV-045 | [Language Guide (proto 3) \| Protocol Buffers Documentation](https://protobuf.dev/programming-guides/proto3/) Specifying Field Cardinality | Message fields can be one of the following:／`repeated`: this field type can be repeated zero or more times in a well-formed message. |
| EV-046 | [Deadlines \| gRPC](https://grpc.io/docs/guides/deadlines/) Deadlines on the Client | By default, gRPC does not set a deadline／To avoid this you should always explicitly set a realistic deadline in your clients. |
| EV-047 | [CloudEvents - Version 1.0.2](https://github.com/cloudevents/spec/blob/v1.0.2/cloudevents/spec.md) Event | An "event" is a data record expressing an occurrence and its context. |
| EV-048 | [3.0.0 \| AsyncAPI Initiative for event-driven APIs](https://www.asyncapi.com/docs/reference/specification/v3.0.0) Operation Object | Use `send` when it's expected that the application will send a message to the given／and `receive` when the application should expect receiving messages from the given |
| EV-049 | [3.0.0 \| AsyncAPI Initiative for event-driven APIs](https://www.asyncapi.com/docs/reference/specification/v3.0.0) Channel Object | The address is typically the "topic name", "routing key", "event type", or "path". |
| EV-050 | [3.0.0 \| AsyncAPI Initiative for event-driven APIs](https://www.asyncapi.com/docs/reference/specification/v3.0.0) Message | A message MAY contain a payload and MAY also contain headers. |
| EV-051 | [CloudEvents - Version 1.0.2](https://github.com/cloudevents/spec/blob/v1.0.2/cloudevents/spec.md) REQUIRED Attributes | The following attributes are REQUIRED to be present in all CloudEvents:／id: Identifies the event.／source: Identifies the context in which an event happened.／type: This attribute contains a value describing the type of event related to the originating occurrence. |
| EV-052 | [Amazon SQS でのデッドレターキューの使用 - Amazon Simple Queue Service](https://docs.aws.amazon.com/ja_jp/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html) | Amazon SQS は、デッドレターキュー (DLQ) をサポートしています。これは、正常に処理されなかったメッセージをソースキューから送信する先のターゲットキューとなります。／`maxReceiveCount` は、メッセージがデッドレターキューに移動するまでに、コンシューマがソースキューからメッセージを受信できる回数です。 |
| EV-053 | [Amazon SQS の標準キュー - Amazon Simple Queue Service](https://docs.aws.amazon.com/ja_jp/AWSSimpleQueueService/latest/SQSDeveloperGuide/standard-queues.html) | 標準キューでは、少なくとも 1 回のメッセージ配信が保証されますが、分散性の高いアーキテクチャにより、メッセージの複数のコピーが配信されたり、メッセージが順不同で着信したりすることがあります。 |
| EV-054 | [Amazon SQS FIFO キュー - Amazon Simple Queue Service](https://docs.aws.amazon.com/ja_jp/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-fifo-queues.html) | FIFO キューは*メッセージグループ*をサポートしており、単一のキュー内で複数のメッセージグループを順序付けて使用できます。 |
| EV-055 | [Amazon SQS のメッセージキュー - Amazon Simple Queue Service](https://docs.aws.amazon.com/ja_jp/AWSSimpleQueueService/latest/SQSDeveloperGuide/quotas-messages.html) | デフォルトでは、メッセージは4日間保持されます。最小の期間は60秒(1分) です。最大は1,209,600秒(14日)です。／最小メッセージサイズは1バイト(1文字) です。最大は 1,048,576 バイト (1 MiB) です。 |
-->
