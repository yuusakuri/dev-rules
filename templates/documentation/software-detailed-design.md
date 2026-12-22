<!-- ソフトウェア詳細設計書のテンプレート。コンポーネントごとに作成し、構成要素、処理及び内部APIを実装できる水準で記載する。 [根拠：EV-001] -->

# ソフトウェア詳細設計書 <英語のコンポーネント名>

<!-- 作成方法：[ソフトウェア詳細設計書作成ガイドライン](../../guidelines/documentation/software-detailed-design-guidelines.md) -->

<!-- 名称及び概要の表記は、[技術文書作成ガイドラインの4.3.8 コンポーネントの名称](../../guidelines/documentation/technical-document-guidelines.md#438-コンポーネントの名称)による。 -->

| 項目 | 内容 |
| --- | --- |
| 文書番号 | <文書番号> |
| バージョン | <バージョン> |
| ステータス | <原案、承認済み、廃止などのステータス> |
| 発行者 | <文書を発行する組織> |
| 責任者 | <内容の最終決定権をもつ人又は組織> |

## 1 はじめに

### 1.1 範囲

本書は、<英語のコンポーネント名>の構成要素、処理及び内部APIについて規定する。

本書は、<対象範囲>に適用する。

### 1.2 上位文書

<!-- 要件、設計などを記載した上位の文書を記載する。 -->

上位文書は、表1による。

<a id="table-1"></a>表1−上位文書

| 文書番号 | 名称 |
| --- | --- |
| <文書番号及び必要な場合は西暦年又は版> | <名称又は名称を表記したリンク> |

### 1.3 用語及び定義

<!-- 設計の解釈に影響する用語を記載する。 -->

本書で用いる主な用語及び定義は、[表2](#table-2)による。

<a id="table-2"></a>表2−用語及び定義

| 用語 | 定義 |
| --- | --- |
| <用語> | <定義>。<br><例又は注釈> |

## 2 コンポーネント構成

### 2.1 構成要素一覧

<!-- 全ての構成要素の名称及び機能概要を記載する。 [根拠：EV-002] -->

構成要素は、[表3](#table-3)による。

<a id="table-3"></a>表3−構成要素一覧

| 構成要素ID | 名称 | 機能概要 |
| --- | --- | --- |
| <構成要素ID> | <構成要素の名称> | <構成要素の機能の概要> |

### 2.2 インターフェース及び外部要素一覧

<!-- 図に登場するインターフェース及び外部の参加者を記載する。自コンポーネントの構成要素と区別し、提供元、実装及び使用先を対応付ける。 -->

| 名称 | 種類 | 提供元 | 実装又は役割 | 使用先 |
| --- | --- | --- | --- | --- |
| <名称> | <インターフェース又は外部要素> | <所属するコンポーネント又は製品> | <実装する構成要素又は処理での役割> | <利用する構成要素> |

### 2.3 構成図

<!-- 構成要素と、起動方法、インターフェースの概要などの構成要素間の相互関係を示す図をUMLで作成する。 [根拠：EV-002] -->

コンポーネント構成は、[図1](#figure-1)による。

![<構成図の代替テキスト>](<構成図の画像のパス>)

<a id="figure-1"></a>図1−コンポーネント構成

## 3 詳細処理

<!-- 処理フローには設計で決めた順序とデータの受け渡しを記載する。ライブラリ呼び出しなどの詳細な処理は、設計判断や全体の流れの把握に不可欠な場合にのみ記載する。 -->

<!-- 処理ごとに節を設け、APIの受付、定期的な実行、メッセージの受信などを契機として構成要素が行う処理を記載する。各節には、概要、前提条件、処理フロー、エラー処理、制約事項及びシーケンス図の項を、この順に設ける。外部に提供するAPIの入出力は、API仕様書に記載し、本章には記載しない。 [根拠：EV-003、EV-004] -->

### 3.1 初期化処理

<!-- ソフトウェア又はコンポーネントの起動時又は生成時に行う初期化処理を記載する。初期化処理がない場合は、本節を削除する。 [根拠：EV-005] -->

#### 3.1.1 概要

<!-- 初期化の目的、及び初期化を完了したとみなす状態を記載する。 -->

<初期化の目的及び初期化を完了したとみなす状態>

#### 3.1.2 前提条件

<!-- 初期化を始める前に成り立っている必要がある条件を記載する。該当しない場合は、本項を削除する。 [根拠：EV-006] -->

<初期化を始める前に成り立っている必要がある条件>

#### 3.1.3 処理フロー

<!-- 起動契機を記載したうえで、初期化する対象、並びに初期化の方法及び初期値を、初期化する順に記載する。対象には、リソース、OS、ライブラリ、外部機器などを含める。 [根拠：EV-005、EV-003] -->

- 起動契機：<初期化を始める契機>

1. <初期化する対象>：<初期化の方法及び初期値>
2. <初期化する対象>：<初期化の方法及び初期値>

#### 3.1.4 エラー処理

<!-- 初期化に失敗した場合の対応及び回復手順を記載する。該当しない場合は、本項を削除する。 [根拠：EV-003、EV-007] -->

<初期化に失敗した場合の対応及び回復手順>

#### 3.1.5 制約事項

<!-- 初期化の処理時間などの制約事項を記載する。該当しない場合は、本項を削除する。 [根拠：EV-003] -->

<初期化の処理時間などの制約事項>

#### 3.1.6 シーケンス図

<!-- 初期化で構成要素などが相互作用する順序を時系列に示すシーケンス図を、UMLで作成する。構成要素間の相互作用がない場合は、本項を削除する。 [根拠：EV-008] -->

初期化処理シーケンス図は、[図2](#figure-2)による。

![<シーケンス図の代替テキスト>](<シーケンス図の画像のパス>)

<a id="figure-2"></a>図2−初期化処理シーケンス図

### 3.2 <処理の名称>

<!-- 処理ごとに節を設ける。終了処理、定期的に実行する処理、不具合の解析に利用する機能なども記載する。 [根拠：EV-009] -->

#### 3.2.1 概要

<!-- 処理が実現する機能の概要を記載する。 [根拠：EV-004] -->

<処理の概要>

#### 3.2.2 前提条件

<!-- 認証及び認可の状態、データの状態などの、処理を始める前に成り立っている必要がある条件を記載する。該当しない場合は、本項を削除する。 [根拠：EV-006] -->

<処理を始める前に成り立っている必要がある条件>

#### 3.2.3 処理フロー

<!-- 起動契機を記載したうえで、処理の手順を実行する順に記載する。シーケンス図で足りる場合は、本項を削除する。手順ごとに、その手順を実行する構成要素の名称を示す。入力のチェック及び編集の方法、データベース、ファイル、画面などとの入出力、呼び出す内部API、並びに利用するシステムコール及びライブラリの引数値を含める。テーブル、ファイルなどのデータを読み書きする手順では、対象、及びSQL、クエリなどの操作を示し、トランザクションを開始する手順及び確定する手順も示す。複雑なSQLは、その手順の下に記載する。複数の処理から使うデータ操作は、それを提供する構成要素の内部APIとして記載する。 [根拠：EV-003、EV-004、EV-010] -->

- 起動契機：<API仕様書のAPI名、受信するメッセージ、実行する日時など>

1. <構成要素名>：<手順の内容>
2. <構成要素名>：<手順の内容>

#### 3.2.4 エラー処理

<!-- エラーが発生した場合の対処及び回復手順を記載する。取り消すデータの範囲、ログの出力、呼び出し元に返すエラーなどを含める。該当しない場合は、本項を削除する。 [根拠：EV-003、EV-007] -->

<エラーが発生した場合の対処及び回復手順>

#### 3.2.5 制約事項

<!-- 処理時間などの制約事項を記載する。該当しない場合は、本項を削除する。 [根拠：EV-003] -->

<処理時間などの制約事項>

#### 3.2.6 シーケンス図

<!-- 処理フロー及びエラー処理について、構成要素間の相互作用を時系列に示すシーケンス図を、UMLで作成する。構成要素の中で閉じた呼び出しは省略する。構成要素間の相互作用がない場合は、本項を削除する。 [根拠：EV-008] -->

<処理の名称>シーケンス図は、[図3](#figure-3)による。

![<シーケンス図の代替テキスト>](<シーケンス図の画像のパス>)

<a id="figure-3"></a>図3−<処理の名称>シーケンス図

## 4 状態管理

<!-- ソフトウェアの状態と、イベントを起因とする状態の遷移先を、状態遷移表又はUMLの状態マシン図で記載する。状態マシン図で記載する場合は、表に代えて図を示す。該当しない場合は、本章を削除する。 [根拠：EV-011] -->

状態遷移表は、[表4](#table-4)による。

<a id="table-4"></a>表4−状態遷移表

| イベント | <状態の名称> | <状態の名称> |
| --- | --- | --- |
| <イベントの名称> | <遷移先の状態の名称又は“−”> | <遷移先の状態の名称又は“−”> |

## 5 データ永続化

<!-- コンポーネントが永続化するデータの構造を、使用するデータストアの機能及び制約を考慮して設計する。データストアの種類ごとに節を設け、その中にテーブル、ファイルなどの格納先ごとの節を設ける。使わない種類の節は削除する。データを読み書きする操作及びトランザクションの範囲は、詳細処理の処理フローに記載する。データの意味及び関連は、論理データモデル及びデータ項目による。データを永続化しない場合は、本章を削除する。 [根拠：EV-012、EV-013] -->

### 5.1 テーブル

<!-- リレーショナルデータベースのテーブルごとに節を設ける。リレーショナルデータベースを使わない場合は、本節を削除する。 -->

#### 5.1.1 <テーブル名>

##### 5.1.1.1 列

<!-- 列ごとに、データ型及び制約を記載する。データ項目には、データ項目の名称を記載する。非正規化するテーブルは、その理由を表の前に記載する。 [根拠：EV-014、EV-015] -->

列は、[表5](#table-5)による。

<a id="table-5"></a>表5−<テーブル名>の列

| 列 | データ項目 | データ型 | 制約 |
| --- | --- | --- | --- |
| <列名> | <データ項目の名称> | <データ型> | <主キー、一意性、外部キー、NOT NULLなどの制約又は“−”> |

##### 5.1.1.2 インデックス

<!-- インデックスごとに、対象の列、及びインデックスを使うアクセス経路を記載する。アクセス経路には、インデックスを使う処理を、詳細処理の節番号で示す。インデックスを設けない場合は、本項を削除する。 [根拠：EV-016] -->

インデックスは、[表6](#table-6)による。

<a id="table-6"></a>表6−<テーブル名>のインデックス

| インデックス | 列 | アクセス経路 |
| --- | --- | --- |
| <インデックスの名称> | <列名> | <インデックスを使う処理の節番号及び検索の条件> |

##### 5.1.1.3 パーティショニング

<!-- パーティションキー及び分割の方法を記載する。パーティショニングしない場合は、本項を削除する。 [根拠：EV-015、EV-017] -->

- パーティションキー：<列名>
- 分割の方法：<分割の方法>

### 5.2 ドキュメント

<!-- ドキュメントデータベースのコレクションごとに節を設ける。ドキュメントデータベースを使わない場合は、本節を削除する。 -->

#### 5.2.1 <コレクション名>

##### 5.2.1.1 フィールド

<!-- フィールドごとに、データ型、必須及び制約を記載する。入れ子のフィールドは、“パス”の列に“parent.child”のように親のフィールドからたどって示す。関連するデータを埋め込むか参照するかも、表の前に記載する。 [根拠：EV-018、EV-019、EV-020] -->

フィールドは、[表7](#table-7)による。

<a id="table-7"></a>表7−<コレクション名>のフィールド

| パス | データ項目 | データ型 | 必須 | 制約 |
| --- | --- | --- | --- | --- |
| <“parent.child”のようなフィールドの位置> | <データ項目の名称> | <データ型> | <必須、任意又は条件付きで必須（その条件）> | <一意性などの制約又は“−”> |

##### 5.2.1.2 インデックス

<!-- インデックスごとに、対象のフィールド、及びインデックスを使うアクセス経路を記載する。アクセス経路には、インデックスを使う処理を、詳細処理の節番号で示す。インデックスを設けない場合は、本項を削除する。 [根拠：EV-016] -->

インデックスは、[表8](#table-8)による。

<a id="table-8"></a>表8−<コレクション名>のインデックス

| インデックス | フィールド | アクセス経路 |
| --- | --- | --- |
| <インデックスの名称> | <フィールドのパス> | <インデックスを使う処理の節番号及び検索の条件> |

### 5.3 キーと値

<!-- キーと値で格納するストア、端末内の設定の保存先などのストアごとに節を設ける。キーと値で格納しない場合は、本節を削除する。 -->

#### 5.3.1 <ストアの名称>

<!-- キーごとに、値のデータ型及び有効期限を記載する。キーに識別子などを含める場合は、キーの形式を記載する。 [根拠：EV-021、EV-022] -->

キーは、[表9](#table-9)による。

<a id="table-9"></a>表9−<ストアの名称>のキー

| キー | データ項目 | データ型 | 有効期限 |
| --- | --- | --- | --- |
| <キー又はキーの形式> | <データ項目の名称> | <値のデータ型> | <有効期限又は“−”> |

### 5.4 ファイル

<!-- ファイルごとに節を設ける。ファイルを永続化しない場合は、本節を削除する。 -->

#### 5.4.1 <ファイル名>

##### 5.4.1.1 形式

<!-- ファイルの格納場所、形式、文字コード及び書き込み方法を記載する。 [根拠：EV-023] -->

- 格納場所：<ファイルを格納するディレクトリ、バケットなど>
- 形式：<CSV、JSONなどの形式>
- 文字コード：<UTF-8などの文字コード>
- 書き込み方法：<追記、上書きなどの書き込み方法>

##### 5.4.1.2 項目

<!-- 項目ごとに、データ型及び制約を記載する。CSVなどの区切られた形式では、“項目”の列に列の順序を記載する。JSONでは、“項目”の列に“parent.child”のような項目の位置を記載する。 [根拠：EV-023、EV-020] -->

項目は、[表10](#table-10)による。

<a id="table-10"></a>表10−<ファイル名>の項目

| 項目 | データ項目 | データ型 | 制約 |
| --- | --- | --- | --- |
| <列の順序又は項目の位置> | <データ項目の名称> | <データ型> | <必須などの制約又は“−”> |

## 6 共通定義

<!-- エラー値、ビルドの条件、リソースのサイズなどの、プログラムの中で複数の構成要素が共通に使用する値を記載する。該当しない場合は、本章を削除する。 [根拠：EV-024] -->

共通定義は、[表11](#table-11)による。

<a id="table-11"></a>表11−共通定義

| 名称 | 値 | 意味 |
| --- | --- | --- |
| <名称> | <値> | <意味> |

## 7 内部API

<!-- 構成要素が他の構成要素又は他のコンポーネントに提供するAPIを、呼び出し方式ごとに節を設けて記載する。使わない呼び出し方式の節は削除する。構成要素の中だけで使うAPI、及びAPI仕様書に記載するAPIは記載しない。内部APIがない場合は、本章を削除する。 [根拠：EV-020] -->

### 7.1 関数

<!-- 構成要素が他の構成要素又は他のコンポーネントに関数として提供するAPIを、APIごとに節を設けて記載する。各節には、概要、前提条件、関数、入力、出力、エラー及び制約事項の項を、この順に設ける。該当しない場合は、本節を削除する。 [根拠：EV-025] -->

#### 7.1.1 <関数名>

##### 7.1.1.1 概要

<!-- 関数を提供する構成要素の構成要素ID、関数が提供する機能、及び呼び出しの後に成り立つ条件を記載する。データの変更などの副作用も含める。 [根拠：EV-026、EV-027] -->

- 提供する構成要素：<構成要素ID> <構成要素名>
- 機能：<提供する機能、呼び出しの後に成り立つ条件及び副作用>

##### 7.1.1.2 前提条件

<!-- 呼び出す前に成り立っている必要がある条件を記載する。該当しない場合は、本項を削除する。 [根拠：EV-006] -->

<呼び出す前に成り立っている必要がある条件>

##### 7.1.1.3 関数

<!-- 関数の宣言、及び利用に必要なヘッダーファイル、ライブラリなどを記載する。 [根拠：EV-028] -->

```<言語名>
<関数の宣言>
```

##### 7.1.1.4 入力

<!-- 引数ごとに記載する。入力と出力とを兼ねる引数は、入力及び出力の両方に記載する。入力がない場合は、表を設けず、その旨を記載する。 [根拠：EV-029] -->

入力は、[表12](#table-12)による。

<a id="table-12"></a>表12−<関数名>の入力

| 引数 | 項目名 | 項目説明 | 必須 | 型 | 既定値 | 値域 |
| --- | --- | --- | --- | --- | --- | --- |
| <引数名> | <項目名> | <使い方及び意味> | <必須、任意又は条件付きで必須（その条件）> | <データ型> | <既定値又は“−”> | <範囲、桁数、要素数、列挙する値、形式、単位及びnullを許すかどうか> |

##### 7.1.1.5 出力

<!-- 正常に終了した場合に返す戻り値及び出力引数を記載する。出力がない場合は、表を設けず、その旨を記載する。 [根拠：EV-030、EV-029] -->

正常に終了した場合は、<戻り値>を返す。出力は、[表13](#table-13)による。

<a id="table-13"></a>表13−<関数名>の出力

| 戻り値又は引数 | 項目名 | 項目説明 | 型 | 値域 |
| --- | --- | --- | --- | --- |
| <戻り値又は出力引数の名前> | <項目名> | <使い方及び意味> | <データ型> | <範囲、桁数、要素数、列挙する値、形式、単位及びnullを許すかどうか> |

##### 7.1.1.6 エラー

<!-- 関数が返すエラー値、送出する例外などを記載する。エラー値は、[6 共通定義](#6-共通定義)の名称で示す。対処には、再試行してよいかどうかを含める。エラーが発生しないAPIの場合は、本項を削除する。 [根拠：EV-030、EV-031] -->

エラーは、[表14](#table-14)による。

<a id="table-14"></a>表14−<関数名>のエラー

| エラー | 発生条件 | 対処 |
| --- | --- | --- |
| <エラー値、例外の型など> | <エラーが発生する条件> | <呼び出し元が行う対処> |

##### 7.1.1.7 制約事項

<!-- スレッドセーフであるかどうか、同期か非同期か、処理時間、トランザクションの範囲などの制約事項を記載する。該当しない場合は、本項を削除する。 [根拠：EV-032、EV-033、EV-003] -->

<制約事項>

### 7.2 REST

<!-- 構成要素が他の構成要素又は他のコンポーネントにHTTPで提供するAPIを、APIごとに節を設けて記載する。各節には、概要、前提条件、パス、リクエスト、レスポンス、エラー及び制約事項の項を、この順に設ける。該当しない場合は、本節を削除する。 [根拠：EV-025] -->

#### 7.2.1 <API名>

##### 7.2.1.1 概要

<!-- APIを提供する構成要素の構成要素ID、APIが提供する機能、及び呼び出しの後に成り立つ条件を記載する。データの変更などの副作用も含める。 [根拠：EV-026、EV-027] -->

- 提供する構成要素：<構成要素ID> <構成要素名>
- 機能：<提供する機能、呼び出しの後に成り立つ条件及び副作用>

##### 7.2.1.2 前提条件

<!-- 認証、認可などの、呼び出す前に成り立っている必要がある条件を記載する。該当しない場合は、本項を削除する。 [根拠：EV-006] -->

<呼び出す前に成り立っている必要がある条件>

##### 7.2.1.3 パス

<!-- HTTPメソッド、パス及びデータ形式を記載する。 [根拠：EV-034、EV-025] -->

<HTTPメソッド、パス及びデータ形式>

##### 7.2.1.4 リクエスト

<!-- パス、クエリ、ヘッダー及びクッキーのパラメーターと、本文の項目とを、別の表に記載する。該当しない表は削除する。入力がない場合は、表を設けず、その旨を記載する。契約ファイルのスキーマに記載した場合は、表を設けず、その定義へのリンクとする。本文の項目は、“パス”の列に、本文のJSONでの項目の位置を“parent”、“parent.child”のように親の項目からたどって示す。この“パス”は、HTTPのパスとは異なる。型は、String、Number、Integer、Boolean、Object、Array又はArray<要素の型>のいずれかとする。 [根拠：EV-020、EV-035、EV-036、EV-034、EV-037] -->

パラメーターは、[表15](#table-15)による。本文は、[表16](#table-16)による。

<a id="table-15"></a>表15−<API名>のパラメーター

| パラメーター | 位置 | 項目名 | 項目説明 | 必須 | 型 | 既定値 | 値域 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <パラメーター名> | <パス、クエリ、ヘッダー又はクッキー> | <項目名> | <使い方及び意味> | <必須、任意又は条件付きで必須（その条件）> | <データ型> | <既定値又は“−”> | <範囲、桁数、要素数、列挙する値、形式、単位及びnullを許すかどうか> |

<a id="table-16"></a>表16−<API名>のリクエストの本文

| パス | 項目名 | 項目説明 | 必須 | 型 | 既定値 | 値域 |
| --- | --- | --- | --- | --- | --- | --- |
| <“parent.child”のような項目の位置> | <項目名> | <使い方及び意味> | <必須、任意又は条件付きで必須（その条件）> | <データ型> | <既定値又は“−”> | <範囲、桁数、要素数、列挙する値、形式、単位及びnullを許すかどうか> |

##### 7.2.1.5 レスポンス

<!-- 成功した場合に返すHTTPステータスコードを記載する。ヘッダーと本文の項目とを、別の表に記載する。該当しない表は削除する。本文がない場合は、表を設けず、その旨を記載する。本文の項目は、リクエストと同じ規則で記載する。 [根拠：EV-038] -->

成功した場合は、<HTTPステータスコード>を返す。ヘッダーは、[表17](#table-17)による。本文は、[表18](#table-18)による。

<a id="table-17"></a>表17−<API名>のレスポンスのヘッダー

| ヘッダー | 項目名 | 項目説明 | 必須 | 型 | 値域 |
| --- | --- | --- | --- | --- | --- |
| <ヘッダー名> | <項目名> | <使い方及び意味> | <必須、任意又は条件付きで必須（その条件）> | <データ型> | <範囲、桁数、要素数、列挙する値、形式、単位及びnullを許すかどうか> |

<a id="table-18"></a>表18−<API名>のレスポンスの本文

| パス | 項目名 | 項目説明 | 必須 | 型 | 値域 |
| --- | --- | --- | --- | --- | --- |
| <“parent.child”のような項目の位置> | <項目名> | <使い方及び意味> | <必須、任意又は条件付きで必須（その条件）> | <データ型> | <範囲、桁数、要素数、列挙する値、形式、単位及びnullを許すかどうか> |

##### 7.2.1.6 エラー

<!-- 対処には、再試行してよいかどうかを含める。エラーが発生しないAPIの場合は、本項を削除する。 [根拠：EV-039、EV-031] -->

エラーは、[表19](#table-19)による。

<a id="table-19"></a>表19−<API名>のエラー

| HTTPステータスコード | エラー | 発生条件 | 対処 |
| --- | --- | --- | --- |
| <HTTPステータスコード> | <エラーの識別子又は“−”> | <エラーが発生する条件> | <呼び出し元が行う対処> |

##### 7.2.1.7 制約事項

<!-- 呼び出し元が設定するタイムアウトの推奨値、べき等であるかどうか、返す項目の数の上限などの制約事項を記載する。該当しない場合は、本項を削除する。 [根拠：EV-040、EV-041、EV-042] -->

<制約事項>

### 7.3 gRPC

<!-- 構成要素が他の構成要素又は他のコンポーネントにgRPCで提供するAPIを、APIごとに節を設けて記載する。各節には、概要、前提条件、メソッド、リクエスト、レスポンス、エラー及び制約事項の項を、この順に設ける。該当しない場合は、本節を削除する。 [根拠：EV-025] -->

#### 7.3.1 <メソッド名>

##### 7.3.1.1 概要

<!-- メソッドを提供する構成要素の構成要素ID、メソッドが提供する機能、及び呼び出しの後に成り立つ条件を記載する。データの変更などの副作用も含める。 [根拠：EV-026、EV-027] -->

- 提供する構成要素：<構成要素ID> <構成要素名>
- 機能：<提供する機能、呼び出しの後に成り立つ条件及び副作用>

##### 7.3.1.2 前提条件

<!-- 認証、認可などの、呼び出す前に成り立っている必要がある条件を記載する。該当しない場合は、本項を削除する。 [根拠：EV-006] -->

<呼び出す前に成り立っている必要がある条件>

##### 7.3.1.3 メソッド

<!-- サービス名を含むメソッド名、定義したprotoファイル、及びUnary RPC、Server streaming RPC、Client streaming RPC又はBidirectional streaming RPCの区別を記載する。呼び出しに付けるメタデータがある場合は、そのキー及び意味も記載する。 [根拠：EV-043、EV-044] -->

<サービス名を含むメソッド名、protoファイル及びRPCの種類>

##### 7.3.1.4 リクエスト

<!-- リクエストのメッセージ型及びそのフィールドを記載する。入れ子のメッセージ型のフィールドは、“parent.child”のように親のフィールドからたどって示す。protoファイルの定義に記載した場合は、表を設けず、その定義へのリンクとする。 [根拠：EV-045、EV-046、EV-020] -->

リクエストのメッセージ型は、<メッセージ型>とする。フィールドは、[表20](#table-20)による。

<a id="table-20"></a>表20−<メソッド名>のリクエスト

| フィールド | フィールド番号 | 項目名 | 項目説明 | 必須 | 型 | 既定値 | 値域 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <フィールド名> | <フィールド番号> | <項目名> | <使い方及び意味> | <必須、任意又は条件付きで必須（その条件）> | <データ型及びoptional、repeatedなどの指定> | <既定値又は“−”> | <範囲、桁数、要素数、列挙する値、形式、単位及びnullを許すかどうか> |

##### 7.3.1.5 レスポンス

<!-- レスポンスのメッセージ型及びそのフィールドを記載する。ストリーミングの場合は、メッセージを送受信する順序及び完了する条件も記載する。フィールドは、リクエストと同じ規則で記載する。 [根拠：EV-045、EV-043] -->

レスポンスのメッセージ型は、<メッセージ型>とする。フィールドは、[表21](#table-21)による。

<a id="table-21"></a>表21−<メソッド名>のレスポンス

| フィールド | フィールド番号 | 項目名 | 項目説明 | 必須 | 型 | 値域 |
| --- | --- | --- | --- | --- | --- | --- |
| <フィールド名> | <フィールド番号> | <項目名> | <使い方及び意味> | <必須、任意又は条件付きで必須（その条件）> | <データ型及びoptional、repeatedなどの指定> | <範囲、桁数、要素数、列挙する値、形式、単位及びnullを許すかどうか> |

##### 7.3.1.6 エラー

<!-- 対処には、再試行してよいかどうかを含める。エラーが発生しないAPIの場合は、本項を削除する。 [根拠：EV-047、EV-031] -->

エラーは、[表22](#table-22)による。

<a id="table-22"></a>表22−<メソッド名>のエラー

| ステータスコード | エラー | 発生条件 | 対処 |
| --- | --- | --- | --- |
| <gRPCのステータスコード> | <詳細なエラーの識別子又は“−”> | <エラーが発生する条件> | <呼び出し元が行う対処> |

##### 7.3.1.7 制約事項

<!-- クライアントが設定するデッドラインの推奨値、べき等であるかどうか、メッセージの大きさの上限などの制約事項を記載する。該当しない場合は、本項を削除する。 [根拠：EV-048、EV-041] -->

<制約事項>

### 7.4 メッセージ

<!-- 構成要素が他の構成要素又は他のコンポーネントにメッセージで通知するAPIを、メッセージごとに節を設けて記載する。イベントの通知も含める。各節には、概要、前提条件、宛先、メッセージ、エラー及び制約事項の項を、この順に設ける。該当しない場合は、本節を削除する。 [根拠：EV-025、EV-049] -->

#### 7.4.1 <メッセージの名称>

##### 7.4.1.1 概要

<!-- メッセージを発行する構成要素及び購読する構成要素、通知する事象、並びにメッセージを発行する契機を記載する。 [根拠：EV-050] -->

- 発行する構成要素：<構成要素ID> <構成要素名>
- 購読する構成要素：<構成要素ID> <構成要素名>、又は<コンポーネントID> <英語のコンポーネント名>
- 機能：<通知する事象及び発行する契機>

##### 7.4.1.2 前提条件

<!-- メッセージを発行する前に成り立っている必要がある条件を記載する。該当しない場合は、本項を削除する。 [根拠：EV-006] -->

<メッセージを発行する前に成り立っている必要がある条件>

##### 7.4.1.3 宛先

<!-- メッセージを送受信するトピック、キューなどの宛先、及びデータ形式を記載する。 [根拠：EV-051] -->

<トピック、キューなどの宛先及びデータ形式>

##### 7.4.1.4 メッセージ

<!-- メッセージのヘッダーと本文の項目とを、別の表に記載する。該当しない表は削除する。イベントの識別子、事象が発生した文脈及びイベントの種類を示す項目を含める。契約ファイルのスキーマに記載した場合は、表を設けず、その定義へのリンクとする。本文の項目は、“パス”の列に、本文のJSONでの項目の位置を“parent”、“parent.child”のように親の項目からたどって示す。この“パス”は、HTTPのパスとは異なる。型は、String、Number、Integer、Boolean、Object、Array又はArray<要素の型>のいずれかとする。 [根拠：EV-020、EV-035、EV-052、EV-053、EV-037] -->

ヘッダーは、[表23](#table-23)による。本文は、[表24](#table-24)による。

<a id="table-23"></a>表23−<メッセージの名称>のヘッダー

| ヘッダー | 項目名 | 項目説明 | 必須 | 型 | 値域 |
| --- | --- | --- | --- | --- | --- |
| <ヘッダー名又は属性名> | <項目名> | <使い方及び意味> | <必須、任意又は条件付きで必須（その条件）> | <データ型> | <範囲、桁数、要素数、列挙する値、形式、単位及びnullを許すかどうか> |

<a id="table-24"></a>表24−<メッセージの名称>の本文

| パス | 項目名 | 項目説明 | 必須 | 型 | 値域 |
| --- | --- | --- | --- | --- | --- |
| <“parent.child”のような項目の位置> | <項目名> | <使い方及び意味> | <必須、任意又は条件付きで必須（その条件）> | <データ型> | <範囲、桁数、要素数、列挙する値、形式、単位及びnullを許すかどうか> |

##### 7.4.1.5 エラー

<!-- 購読する構成要素がメッセージを処理できない場合の対処を記載する。対処には、再試行の回数及び間隔、デッドレターキューへの移動などを含める。エラーが発生しないAPIの場合は、本項を削除する。 [根拠：EV-054、EV-031] -->

エラーは、[表25](#table-25)による。

<a id="table-25"></a>表25−<メッセージの名称>のエラー

| エラー | 発生条件 | 対処 |
| --- | --- | --- |
| <エラーの名称> | <エラーが発生する条件> | <再試行の回数及び間隔、デッドレターキューへの移動などの対処> |

##### 7.4.1.6 制約事項

<!-- 配信の保証、順序を保証するかどうか及び順序を保証する単位、メッセージの保持期間、メッセージの大きさの上限などの制約事項を記載する。同じメッセージが複数回配信される場合は、購読する構成要素が重複して受け取っても結果が変わらないように処理することを記載する。該当しない場合は、本項を削除する。 [根拠：EV-055、EV-056、EV-057、EV-041] -->

<制約事項>

## 参考文献

<!-- 文書の作成時に参照し、記述の根拠として採用した資料がある場合に設ける。 -->

| 本書の章 | 参考文献 | 概要 |
| --- | --- | --- |
| <資料を用いた章> | [<参照した記述が書かれているページの題名>](<そのページのURL>) | <その資料の概要> |

<!--
根拠表

根拠IDは、本文の文末及び表の行末に記載したIDに対応する。箇条書きの項目は“／”で区切って示す。

| 根拠ID | 資料 | 引用 |
| --- | --- | --- |
| EV-001 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW305） | ソフトウェア詳細設計書には、ソフトウェア詳細設計の作業で検討した、プログラムユニットの構成、詳細処理およびプログラムユニット間のインタフェースなどを実装可能なレベルで記載します。 |
| EV-002 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW305） | 全プログラムユニットの名称と機能概要を一覧化する。／・プログラムユニット間の相互関係（起動方法、インタフェース概要など） |
| EV-003 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW305） | ・プログラムユニット名／・引数／・戻り値／・処理内容（タイミング、エラー処理、利用するOSシステムコールや汎用ライブラリの引数値、高速化が必要な場合はその条件と手法など）／・制約事項（処理時間など） |
| EV-004 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第7章 Step.2 2 E 表7-5 2-3 | 各機能別処理内容／機能毎の処理概要、入出力（データベース、ファイル、画面、帳票など）関連図、チェック／編集要領など定型標準フォームに記載 |
| EV-005 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW305） | ハードウェアおよびソフトウェアの初期化方法を記載する。／・初期化する順序／・リソース初期値（メモリ、DB など）／・OSの初期化／・汎用ライブラリの初期化／・外部機器の初期化 |
| EV-006 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) \pre | Starts a paragraph where the precondition of an entity can be described. |
| EV-007 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 4.2 | 処理説明（例外条件）／例外が発生した場合の対応や、回復手順などの概要を記述する。 |
| EV-008 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW305） | プログラムユニット間の相互作用を時系列に表す。 |
| EV-009 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW305） | プログラムユニットの処理内容を記載する。不具合を解析する際に利用する機能もプログラムユニットとして処理内容を記載する。実装に必要なすべての情報を記載することが望ましい。 |
| EV-010 | [データベーススペシャリスト試験（レベル4）シラバス](https://www.ipa.go.jp/shiken/syllabus/nq6ept00000014bm-att/syllabus_db_ver4_1.pdf) 4-2 | (1) トランザクションの特性を分析し，データの利用要件を詳細に定義する。／・ データ操作を設計する能力（SQLを設計し，ユーティリティを活用する能力，データ分析に統計処理を適用する能力） |
| EV-011 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW305） | ソフトウェアの状態と、その状態がイベントを起因として遷移する状態を記載する（状態遷移表）。 |
| EV-012 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第5章 Step.5 1 D 表5-7 | データモデルには「概念データモデル」「論理データモデル」「物理データモデル」の 3 種が存在します |
| EV-013 | [データベーススペシャリスト試験（レベル4）シラバス](https://www.ipa.go.jp/shiken/syllabus/nq6ept00000014bm-att/syllabus_db_ver4_1.pdf) 4-2 | (4) ターゲットRDBMSの機能や制約を考慮の上，物理データベース設計を行う。また，必要ディスク容量の計算や，ロック制御方式の設定を行う。 |
| EV-014 | [データベーススペシャリスト試験（レベル4）シラバス](https://www.ipa.go.jp/shiken/syllabus/nq6ept00000014bm-att/syllabus_db_ver4_1.pdf) 4-2、4-3 | ・ 列の設計／・ データタイプの選定に関する知識／・ インテグリティ制約を実装する能力 |
| EV-015 | [データベーススペシャリスト試験（レベル4）シラバス](https://www.ipa.go.jp/shiken/syllabus/nq6ept00000014bm-att/syllabus_db_ver4_1.pdf) 4-2 | ・ テーブルの区分化設計／・ テーブルの非正規化，アクセス経路の選定，インデックスの選定／(6) 代替データベース，複数ディスクへの分散，データの格納順序，障害対策などを考慮して，データベースの物理的な配置を決定する。 |
| EV-016 | [データベーススペシャリスト試験（レベル4）シラバス](https://www.ipa.go.jp/shiken/syllabus/nq6ept00000014bm-att/syllabus_db_ver4_1.pdf) 4-2、4-3 | ・ テーブルの非正規化，アクセス経路の選定，インデックスの選定／データベース定義→テーブル定義→インデックス定義→ビュー定義→アクセス権限定義 |
| EV-017 | [PostgreSQL: Documentation: 5.13. Table Partitioning](https://www.postgresql.org/docs/current/ddl-partitioning.html) | Partitioning refers to splitting what is logically one large table into smaller physical pieces. |
| EV-018 | [MongoDBでのデータモデリング - データベース マニュアル - MongoDB Docs](https://www.mongodb.com/ja-jp/docs/manual/data-modeling/) | MongoDBでは、データを埋め込みまたは参照することで関係をモデル化できます。 |
| EV-019 | [JSONスキーマ検証の指定 - データベース マニュアル - MongoDBドキュメント](https://www.mongodb.com/ja-jp/docs/manual/core/schema-validation/specify-json-schema/) | JSON schema を使用して、人間が判読できる形式でフィールドの検証ルールを指定します。 |
| EV-020 | [AIP-161: Field masks](https://google.aip.dev/161) Specifying specific fields | Field masks must permit the specification of specific fields in a defined struct, using the `.` character for traversal. |
| EV-021 | [EXPIRE \| Redis](https://redis.io/docs/latest/commands/expire/) | Set a timeout on `key`. After the timeout has expired, the key will automatically be deleted. |
| EV-022 | [DataStore \| Android Developers](https://developer.android.com/topic/libraries/architecture/datastore) | The Preferences DataStore implementation uses the DataStore and Preferences classes to persist key-value pairs to disk. |
| EV-023 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第5章 | やり取りするデータだけでなく、物理的なインタフェース、プロトコル、フロー図、文字コード、データフォーマット、取り扱う値の範囲、通信の速度等について、可能な限り詳細に記載する。 |
| EV-024 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW305） | ソフトウェア全体を通して共通に使用する値を記載する。／・エラー値／・コンパイル条件／・リソースのサイズ（メモリ、DBなど） |
| EV-025 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW305） | インタフェースの詳細内容を記載する。／・呼び出し方法（値、意味）／・結果（値、意味）／・データフォーマット（構造、値、意味、サイズ）／・制約事項 |
| EV-026 | [Introduction](https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap01.html) Format of Entries | This section describes the functionality of the function or header. |
| EV-027 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) \post | Starts a paragraph where the postcondition of an entity can be described. |
| EV-028 | [Introduction](https://pubs.opengroup.org/onlinepubs/9799919799/functions/V2_chap01.html) Format of Entries | This section summarizes the use of the entry being described. If it is necessary to include a header to use this function, the names of such headers are shown |
| EV-029 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) \param | The \param command has an optional attribute, <dir>, specifying the direction of the parameter. Possible values are "[in]", "[out]", and "[in,out]"; |
| EV-030 | [man-pages(7) - Linux manual page](https://man7.org/linux/man-pages/man7/man-pages.7.html) Sections within a manual page | NAME／LIBRARY／SYNOPSIS／CONFIGURATION／DESCRIPTION／OPTIONS／PARAMETERS／EXIT STATUS／RETURN VALUE／ERRORS |
| EV-031 | [Making retries safe with idempotent APIs](https://aws.amazon.com/jp/builders-library/making-retries-safe-with-idempotent-APIs/) Reducing client complexity with idempotent API design | An idempotent operation is one where a request can be retransmitted or retried with no additional side effects |
| EV-032 | [attributes(7) - Linux manual page](https://man7.org/linux/man-pages/man7/attributes.7.html) DESCRIPTION | Various function manual pages include a section ATTRIBUTES that describes the safety of calling the function in various contexts. |
| EV-033 | [Invoke - AWS Lambda](https://docs.aws.amazon.com/ja_jp/lambda/latest/api/API_Invoke.html) | 関数は、同期的に (レスポンスを待って)、または非同期的に呼び出すことが可能です。 |
| EV-034 | [Invoke - AWS Lambda](https://docs.aws.amazon.com/ja_jp/lambda/latest/api/API_Invoke.html) | リクエストの構文／URI リクエストパラメータ／リクエストボディ／レスポンスの構文／レスポンス要素／エラー |
| EV-035 | [RFC 8259: The JavaScript Object Notation (JSON) Data Interchange Format](https://www.rfc-editor.org/rfc/rfc8259) 1. Introduction | JSON can represent four primitive types (strings, numbers, booleans, and null) and two structured types (objects and arrays). |
| EV-036 | [ユーザーを取得する - Microsoft Graph v1.0 \| Microsoft Learn](https://learn.microsoft.com/ja-jp/graph/api/user-get?view=graph-rest-1.0) 要求本文 | このメソッドには、要求本文を指定しません。 |
| EV-037 | [JSON Schema Validation: A Vocabulary for Structural Validation of JSON](https://json-schema.org/draft/2020-12/json-schema-validation) 6.1.1 | String values MUST be one of the six primitive types ("null", "boolean", "object", "array", "number", or "string"), or "integer" which matches any number with a zero fractional part. |
| EV-038 | [ユーザーを取得する - Microsoft Graph v1.0 \| Microsoft Learn](https://learn.microsoft.com/ja-jp/graph/api/user-get?view=graph-rest-1.0) 応答 | 成功した場合、このメソッドは 200 OK 応答コードと、応答本文で user オブジェクトを返します。 |
| EV-039 | [Microsoft Graph のエラー応答とリソースの種類 - Microsoft Graph \| Microsoft Learn](https://learn.microsoft.com/ja-jp/graph/errors) HTTP 状態コード | 次の表は、返される可能性のある HTTP ステータス コードの一覧とその説明を示します。 |
| EV-040 | [ジッターを伴うタイムアウト、再試行、およびバックオフ](https://aws.amazon.com/jp/builders-library/timeouts-retries-and-backoff-with-jitter/) タイムアウト | Amazon のベストプラクティスは、リモートコールにタイムアウトを設定することです。 |
| EV-041 | [Web API 設計のベスト プラクティス - Azure Architecture Center \| Microsoft Learn](https://learn.microsoft.com/ja-jp/azure/architecture/best-practices/api-design) PUT 要求 | PUT 要求は*べき等*である必要があります。 |
| EV-042 | [Web API 設計のベスト プラクティス - Azure Architecture Center \| Microsoft Learn](https://learn.microsoft.com/ja-jp/azure/architecture/best-practices/api-design) データの改ページとフィルター処理を実装する | サービス拒否攻撃を防ぐには、返される項目の数に上限を課すことをご検討ください。 |
| EV-043 | [Core concepts, architecture and lifecycle \| gRPC](https://grpc.io/docs/what-is-grpc/core-concepts/) Service definition | gRPC lets you define four kinds of service method:／Unary RPCs where the client sends a single request to the server and gets a single response back／Server streaming RPCs where the client sends a request to the server and gets a stream to read a sequence of messages／Client streaming RPCs where the client writes a sequence of messages and sends them to the server／Bidirectional streaming RPCs where both sides send a sequence of messages using a read-write stream. |
| EV-044 | [Core concepts, architecture and lifecycle \| gRPC](https://grpc.io/docs/what-is-grpc/core-concepts/) Metadata | User-defined metadata is not used by gRPC, which allows the client to provide information associated with the call to the server and vice versa. |
| EV-045 | [Language Guide (proto 3) \| Protocol Buffers Documentation](https://protobuf.dev/programming-guides/proto3/) Assigning Field Numbers | You must give each field in your message definition a number between `1` and `536,870,911` with the following restrictions: |
| EV-046 | [Language Guide (proto 3) \| Protocol Buffers Documentation](https://protobuf.dev/programming-guides/proto3/) Specifying Field Cardinality | Message fields can be one of the following:／`repeated`: this field type can be repeated zero or more times in a well-formed message. |
| EV-047 | [Status Codes \| gRPC](https://grpc.io/docs/guides/status-codes/) Overview | All RPCs will result in a `status` being returned to the client. |
| EV-048 | [Deadlines \| gRPC](https://grpc.io/docs/guides/deadlines/) Deadlines on the Client | By default, gRPC does not set a deadline／To avoid this you should always explicitly set a realistic deadline in your clients. |
| EV-049 | [CloudEvents - Version 1.0.2](https://github.com/cloudevents/spec/blob/v1.0.2/cloudevents/spec.md) Event | An "event" is a data record expressing an occurrence and its context. |
| EV-050 | [3.0.0 \| AsyncAPI Initiative for event-driven APIs](https://www.asyncapi.com/docs/reference/specification/v3.0.0) Operation Object | Use `send` when it's expected that the application will send a message to the given／and `receive` when the application should expect receiving messages from the given |
| EV-051 | [3.0.0 \| AsyncAPI Initiative for event-driven APIs](https://www.asyncapi.com/docs/reference/specification/v3.0.0) Channel Object | The address is typically the "topic name", "routing key", "event type", or "path". |
| EV-052 | [3.0.0 \| AsyncAPI Initiative for event-driven APIs](https://www.asyncapi.com/docs/reference/specification/v3.0.0) Message | A message MAY contain a payload and MAY also contain headers. |
| EV-053 | [CloudEvents - Version 1.0.2](https://github.com/cloudevents/spec/blob/v1.0.2/cloudevents/spec.md) REQUIRED Attributes | The following attributes are REQUIRED to be present in all CloudEvents:／id: Identifies the event.／source: Identifies the context in which an event happened.／type: This attribute contains a value describing the type of event related to the originating occurrence. |
| EV-054 | [Amazon SQS でのデッドレターキューの使用 - Amazon Simple Queue Service](https://docs.aws.amazon.com/ja_jp/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html) | Amazon SQS は、デッドレターキュー (DLQ) をサポートしています。これは、正常に処理されなかったメッセージをソースキューから送信する先のターゲットキューとなります。／`maxReceiveCount` は、メッセージがデッドレターキューに移動するまでに、コンシューマがソースキューからメッセージを受信できる回数です。 |
| EV-055 | [Amazon SQS の標準キュー - Amazon Simple Queue Service](https://docs.aws.amazon.com/ja_jp/AWSSimpleQueueService/latest/SQSDeveloperGuide/standard-queues.html) | 標準キューでは、少なくとも 1 回のメッセージ配信が保証されますが、分散性の高いアーキテクチャにより、メッセージの複数のコピーが配信されたり、メッセージが順不同で着信したりすることがあります。 |
| EV-056 | [Amazon SQS FIFO キュー - Amazon Simple Queue Service](https://docs.aws.amazon.com/ja_jp/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-fifo-queues.html) | FIFO キューは*メッセージグループ*をサポートしており、単一のキュー内で複数のメッセージグループを順序付けて使用できます。 |
| EV-057 | [Amazon SQS のメッセージキュー - Amazon Simple Queue Service](https://docs.aws.amazon.com/ja_jp/AWSSimpleQueueService/latest/SQSDeveloperGuide/quotas-messages.html) | デフォルトでは、メッセージは4日間保持されます。最小の期間は60秒(1分) です。最大は1,209,600秒(14日)です。／最小メッセージサイズは1バイト(1文字) です。最大は 1,048,576 バイト (1 MiB) です。 |
-->

## 変更履歴

| バージョン | 日付 | 変更内容 |
| --- | --- | --- |
| <バージョン> | <YYYY-MM-DD> | <変更した章番号及び変更の要点> |
