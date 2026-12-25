<!-- ソフトウェアアーキテクチャ設計書のテンプレート。要件の実現方法を、ソフトウェア構成、API、処理、データ、設定、及びエラー処理、ログ、可用性などの方式として記載する。 [根拠：EV-001] -->

# ソフトウェアアーキテクチャ設計書 <ソフトウェアの名称>

<!-- 作成方法：[ソフトウェアアーキテクチャ設計書作成ガイドライン](../../guidelines/documentation/software-architecture-design-guidelines.md) -->

| 項目 | 内容 |
| --- | --- |
| 文書番号 | <文書番号> |
| バージョン | <バージョン> |
| ステータス | <原案、承認済み、廃止などのステータス> |
| 発行者 | <文書を発行する組織> |
| 責任者 | <内容の最終決定権をもつ人又は組織> |

## 1 はじめに

### 1.1 範囲

本書は、<ソフトウェアの名称>のソフトウェア構成、API、処理、データ及び設定、並びにエラー処理、ログ、可用性などの方式について規定する。

本書は、<対象範囲>に適用する。

### 1.2 上位文書

<!-- 要件などを記載した上位の文書を記載する。 [根拠：EV-002] -->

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

## 2 システム構成

<!-- システム全体の構成とソフトウェアの位置付け、及びソフトウェアを取り巻く関係及び条件を記載する。システム、業務、ハードウェア、ソフトウェア、ネットワークなどの視点から、システム全体を俯瞰できるようにする。設計で選んだOS、言語などのソフトウェアの作成条件を含める。 [根拠：EV-003、EV-004、EV-005] -->

<システム全体の構成とソフトウェアの位置付け、並びにソフトウェアを取り巻く関係及び条件>

<!-- コンポーネント内部の関数の処理は記載しない。 -->

## 3 ソフトウェア構成

### 3.1 構成図

<!-- サブシステム構成、機能分割などの、コンポーネントの位置及び関係が分かる構成図をUMLで作成する。 [根拠：EV-006、EV-007] -->

ソフトウェア構成は、[図1](#figure-1)による。

![<構成図の代替テキスト>](<構成図の画像のパス>)

<a id="figure-1"></a>図1−ソフトウェア構成

### 3.2 コンポーネント一覧

<!-- ソフトウェアを構成するコンポーネントごとに、名称及び機能概要を記載する。上位要件には、コンポーネントに割り付けた要件の識別子を記載する。 [根拠：EV-008、EV-009] -->

<!-- 名称及び概要の表記は、[技術文書作成ガイドラインの4.3.8 コンポーネントの名称](../../guidelines/documentation/technical-document-guidelines.md#438-コンポーネントの名称)による。 -->

コンポーネントは、[表3](#table-3)による。

<a id="table-3"></a>表3−コンポーネント一覧

| コンポーネントID | 名称 | 機能概要 | 上位要件 |
| --- | --- | --- | --- |
| <コンポーネントID> | <英語のコンポーネント名> | <日本語による機能の概要> | <要件の識別子><!-- EV-009 --> |

## 4 API

<!-- コンポーネント間、及びコンポーネントと外部システムとの間のAPIごとに、提供元、利用元及び概要を記載する。パラメーターなどのAPIの詳細は、API仕様書などの詳細を記載した文書に記載し、詳細の列にそのリンクを示す。ユーザーインターフェースは、UI仕様書及び画面設計書に記載し、本書には記載しない。 [根拠：EV-010] -->

APIは、[表4](#table-4)による。

<a id="table-4"></a>表4−API一覧

| API ID | 名称 | 提供元 | 利用元 | 概要 | 詳細 |
| --- | --- | --- | --- | --- | --- |
| <API ID> | <APIの名称> | <コンポーネントID> <英語のコンポーネント名> | <コンポーネントID> <英語のコンポーネント名>、又は<外部システムの名称> | <APIの目的の要約> | [<詳細を記載した文書の名称>](<詳細へのリンク>)<!-- EV-010 --> |

## 5 処理説明

<!-- 処理ごとに節を設け、コンポーネントが連携して行う処理を記載する。各節には、概要、前提条件、処理フロー、エラー処理、制約事項及びシーケンス図の項を、この順に設ける。コンポーネントが連携する処理がない場合は、本章を削除する。 -->

### 5.1 <処理の名称>

#### 5.1.1 概要

<!-- 処理の目的及び概要を記載する。 [根拠：EV-011] -->

<処理の概要>

#### 5.1.2 前提条件

<!-- 処理を始める前に成り立っている必要がある条件を記載する。該当しない場合は、本項を削除する。 [根拠：EV-012] -->

<処理を始める前に成り立っている必要がある条件>

#### 5.1.3 処理フロー

<!-- 処理の流れを、文章又はUMLの図で記載する。図を作成する場合は、データフロー及び制御フローを含め、データ及びその流れと各コンポーネントとの関係が分かるようにする。バッチ処理は、ジョブフローとして記載する。シーケンス図で足りる場合は、本項を削除する。 [根拠：EV-013、EV-014、EV-015、EV-016] -->

<処理の名称>処理フローは、[図2](#figure-2)による。

![<処理フロー図の代替テキスト>](<処理フロー図の画像のパス>)

<a id="figure-2"></a>図2−<処理の名称>処理フロー

#### 5.1.4 エラー処理

<!-- エラーが発生した場合の対処及び回復手順を記載する。該当しない場合は、本項を削除する。 [根拠：EV-017] -->

<エラーが発生した場合の対処及び回復手順>

#### 5.1.5 制約事項

<!-- 処理時間などの制約事項を記載する。該当しない場合は、本項を削除する。 [根拠：EV-018] -->

<処理時間などの制約事項>

#### 5.1.6 シーケンス図

<!-- コンポーネント間でやりとりするメッセージ及びデータの処理、通知及び格納を時系列に示すシーケンス図を、正常な場合、エラーの場合などのケースごとにUMLで作成する。コンポーネント間の相互作用がない場合は、本項を削除する。 [根拠：EV-019] -->

<処理の名称>シーケンス図は、[図3](#figure-3)による。

![<シーケンス図の代替テキスト>](<シーケンス図の画像のパス>)

<a id="figure-3"></a>図3−<処理の名称>シーケンス図

## 6 状態遷移

<!-- コンポーネント内部及びコンポーネント間の状態の定義及び状態遷移を、UMLの状態マシン図で記載する。該当しない場合は、本章を削除する。 [根拠：EV-020] -->

状態遷移は、[図4](#figure-4)による。

![<状態遷移図の代替テキスト>](<状態遷移図の画像のパス>)

<a id="figure-4"></a>図4−状態遷移

## 7 データ

<!-- データに関する設計は、本章に漏れなく一元的に記載する。ソフトウェアが扱うデータがない場合は、本章を削除する。 [根拠：EV-021] -->

### 7.1 データモデル

<!-- データベース、ファイル、テーブルなどの全てのデータと、データ間の関連を示すER図、UMLのクラス図などを作成する。データ間の関連を示す必要がない場合は、本節を削除する。 [根拠：EV-022、EV-023] -->

データモデルは、[図5](#figure-5)による。

![<ER図の代替テキスト>](<ER図の画像のパス>)

<a id="figure-5"></a>図5−データモデル

### 7.2 データ一覧

<!-- データごとに、テーブル、コレクション、キーと値のストア、端末内のストレージ、ファイルなどの種類、マスターデータなどの区分、使用目的、保存期間及びデータ件数を記載する。排他制御が必要なデータには、その方法を記載する。ファイルの場合は、種類の列に格納場所、形式及び文字コードも記載する。 [根拠：EV-024、EV-025、EV-026、EV-027] -->

データは、[表5](#table-5)による。

<a id="table-5"></a>表5−データ一覧

| データ | 種類 | 区分 | 使用目的 | 保存期間 | データ件数 | 排他制御 |
| --- | --- | --- | --- | --- | --- | --- |
| <データの名称> | <テーブル、コレクション、キーと値のストア、端末内のストレージ、ファイルなどの種類> | <マスターデータなどの区分> | <使用目的> | <保存期間> | <想定するデータ件数> | <排他制御の方法又は“−”> |

### 7.3 データ項目

<!-- コードを含む全てのデータ項目の意味を定義する。 [根拠：EV-024] -->

データ項目は、[表6](#table-6)による。

<a id="table-6"></a>表6−データ項目

| データ | データ項目 | 意味 |
| --- | --- | --- |
| <データの名称> | <データ項目の名称> | <データ項目の意味> |

### 7.4 CRUD

<!-- データとコンポーネントとの組み合わせごとに、生成（C）、参照（R）、更新（U）及び削除（D）のうち、コンポーネントが行う処理を記載する。データの生成から削除までのライフサイクルが分かるようにする。 [根拠：EV-028、EV-026] -->

データとコンポーネントとの処理の対応は、[表7](#table-7)による。

<a id="table-7"></a>表7−CRUD

| データ | <コンポーネントID> | <コンポーネントID> |
| --- | --- | --- |
| <データの名称> | <C、R、U、D又は“−”> | <C、R、U、D又は“−”> |

### 7.5 コード一覧

<!-- データ項目に格納する区分、状態などのコードごとに、用途を記載する。桁ごとに意味をもたせるなどの構造をもつコードは、用途に構造も記載する。コードの値ごとに意味をもたせる場合は、コード値及び意味も記載する。コードを使用しない場合は、本節を削除する。 [根拠：EV-029、EV-030] -->

コードは、[表8](#table-8)による。

<a id="table-8"></a>表8−コード一覧

| コード | 用途 | コード値 | 意味 |
| --- | --- | --- | --- |
| <コードの名称> | <用途及び必要な場合はコードの構造> | <コード値又は“−”> | <コード値の意味又は“−”> |

## 8 設定

<!-- 設定ファイル、環境変数、クラウドサービスの設定などの、設定を格納する場所ごとに節を設ける。設定値の決定に検討や調査が必要な設定項目を記載し、他の設計から自明に決まる設定項目は省略してよい。設定がない場合は、本章を削除する。 [根拠：EV-031、EV-032] -->

### 8.1 <設定の名称>

- 格納場所：<ファイルのパス、環境変数、サービスの名称など>
- 形式：<JSON、YAMLなどの形式及び文字コード、又は“−”>
- 読み込むコンポーネント：<コンポーネントID> <英語のコンポーネント名>

設定項目は、[表9](#table-9)による。

<a id="table-9"></a>表9−<設定の名称>の設定項目

| 設定項目 | 既定値 | 設定できる範囲 | 反映方法 |
| --- | --- | --- | --- |
| <設定項目の名称及び意味> | <既定値> | <設定できる値の範囲> | <再起動の要否などの反映方法> |

## 9 セキュリティ

<!-- セキュリティの要件がない場合は、本章を削除する。 -->

### 9.1 認証及び認可

<!-- 利用者及び他のシステムの主体認証の方式、並びに利用者の権限に応じたアクセス制御の方式を記載する。該当しない場合は、本節を削除する。 [根拠：EV-033] -->

<主体認証の方式及びアクセス制御の方式>

### 9.2 データ保護及び暗号化

<!-- 機密性の高いデータの保管方法、暗号化の有無及び方式、並びにアクセス制限を記載する。該当しない場合は、本節を削除する。 [根拠：EV-034、EV-035] -->

<データの保管方法、暗号化の方式及びアクセス制限>

## 10 エラー処理

<!-- 該当しない場合は、本章を削除する。 -->

### 10.1 エラー処理方式

<!-- エラーを検出したときの処理、通知及び復帰の方式を記載する。 [根拠：EV-036] -->

<エラーを処理する方式>

### 10.2 エラー一覧

<!-- コンポーネントに共通するエラーのコード、メッセージ、意味及び対処を記載する。APIごとのエラーは、API仕様書のエラー一覧に記載する。該当しない場合は、本節を削除する。 [根拠：EV-037] -->

エラーは、[表10](#table-10)による。

<a id="table-10"></a>表10−エラー一覧

| コード | メッセージ | 意味 | 対処 |
| --- | --- | --- | --- |
| <エラーのコード> | <メッセージ> | <意味> | <対処> |

## 11 ログ

<!-- ログを出力しない場合は、本章を削除する。 -->

### 11.1 ログの種類

<!-- 出力するログの種類ごとに、目的、出力するコンポーネント、出力先及び保存期間を記載する。種類には、アプリケーションログ、アクセスログ、認証ログ、監査ログ、データベースのログなどがある。 [根拠：EV-038、EV-039] -->

ログの種類は、[表11](#table-11)による。

<a id="table-11"></a>表11−ログの種類

| ログの種類 | 目的 | 出力するコンポーネント | 出力先 | 保存期間 |
| --- | --- | --- | --- | --- |
| <アプリケーションログ、アクセスログなど> | <障害の調査、利用状況の分析、監査などの目的> | <コンポーネントID> <英語のコンポーネント名> | <ファイル、ログの収集サービスなどの出力先> | <保存期間> |

### 11.2 ログの項目

<!-- 全てのログに共通して記録する項目、及びログの形式を記載する。発生日時、レベル、出力したコンポーネント及び発生箇所、利用者又は呼び出し元、事象の種類及び内容、並びに複数のコンポーネントにまたがる処理を関連付けるトレースIDを含める。ログの種類ごとに加える項目がある場合は、その項目も記載する。 [根拠：EV-040、EV-041] -->

ログの形式は、<JSONなどの形式>とする。ログの項目は、[表12](#table-12)による。

<a id="table-12"></a>表12−ログの項目

| 項目 | 内容 | 形式 |
| --- | --- | --- |
| <発生日時、レベル、トレースIDなど> | <記録する内容> | <ISO 8601の日時などの形式> |

### 11.3 ログレベル

<!-- レベルごとに、出力する事象を記載する。試験環境、本番環境などの環境ごとに出力する最低のレベルも記載する。 [根拠：EV-042] -->

ログレベルは、[表13](#table-13)による。<環境ごとに出力する最低のレベル>

<a id="table-13"></a>表13−ログレベル

| レベル | 出力する事象 |
| --- | --- |
| <FATAL、ERROR、WARN、INFO、DEBUGなどのレベル> | <そのレベルで出力する事象> |

### 11.4 記録しない情報

<!-- パスワード、アクセストークン、セッションの識別子、個人情報などの、ログに記録しない情報を記載する。記録する必要がある場合は、マスク、ハッシュ化などの処理の方法を記載する。 [根拠：EV-043] -->

<ログに記録しない情報及び処理の方法>

### 11.5 収集及び監視

<!-- ログを収集、保管及び検索する方法、並びにログから検知して通知する事象、通知先及び通知の方法を記載する。該当しない場合は、本節を削除する。 [根拠：EV-044、EV-039] -->

<ログの収集、保管及び検索の方法、並びに通知する事象、通知先及び通知の方法>

### 11.6 障害調査データの取得

<!-- クラッシュレポート、ダンプ、トレースなどの、障害の調査に用いるデータの、格納から取得及び解析までの流れを記載する。該当しない場合は、本節を削除する。 [根拠：EV-045] -->

<障害調査データの格納から取得及び解析までの流れ>

## 12 可用性

<!-- 可用性の要件がない場合は、本章を削除する。 -->

### 12.1 障害時の振る舞い

<!-- ソフトウェア、ハードウェア、ネットワークなどの障害時の振る舞いと、要件の復旧時間及びデータ復旧ポイントを満たすための冗長化、バックアップなどの方式とを記載する。 [根拠：EV-046] -->

<障害時の振る舞い、復旧時間及びデータ復旧ポイント>

### 12.2 リカバリ方式

<!-- エラーの発生から再起動までの処理の流れを記載する。該当しない場合は、本節を削除する。 [根拠：EV-047] -->

<エラーの発生から再起動までの処理の流れ>

## 13 性能

<!-- 性能の要件がない場合は、本章を削除する。 -->

### 13.1 性能実現方式

<!-- 要求される性能を実現する並行処理などの方式を記載する。 [根拠：EV-048] -->

<要求される性能を実現する方式>

### 13.2 性能見積もり

<!-- 性能を定量的に見積もる。最悪条件での性能を見積もり、根拠には、各処理要素の見積もりを記載する。 [根拠：EV-049、EV-050] -->

性能見積もりは、[表14](#table-14)による。

<a id="table-14"></a>表14−性能見積もり

| 対象 | 必要な性能 | 対象条件及び処理シーケンス | 見積もり | 根拠 |
| --- | --- | --- | --- | --- |
| <対象の処理> | <必要な性能又は時間> | <対象条件及びその処理シーケンス> | <見積もった値> | <各処理要素の見積もり及びその根拠> |

## 14 多言語対応

<!-- 複数の言語又は地域に対応する方式を記載する。複数の言語又は地域に対応しない場合は、本章を削除する。 [根拠：EV-051] -->

### 14.1 対応する言語

<!-- 対応する言語ごとに、言語タグ及び翻訳する対象を記載する。既定の言語は、翻訳がない場合にも使う言語として記載する。 [根拠：EV-052] -->

対応する言語は、[表15](#table-15)による。既定の言語は、<既定の言語>とする。

<a id="table-15"></a>表15−対応する言語

| 言語 | 言語タグ | 翻訳する対象 |
| --- | --- | --- |
| <日本語、英語などの言語> | <ja、en-USなどの言語タグ> | <画面、メッセージ、メール、帳票などの対象> |

### 14.2 言語の選択

<!-- 表示する言語を決める方法及び優先順位を記載する。端末又はブラウザーの言語の設定、HTTPのAccept-Language、利用者が選んだ言語などから決める。利用者が言語を切り替えられるかどうかも記載する。 [根拠：EV-053] -->

<表示する言語を決める方法及び優先順位>

### 14.3 翻訳する文字列の管理

<!-- 画面、メッセージなどの翻訳する文字列を、ソースコードから分離して管理する方法及び形式を記載する。マスターデータなどのデータを言語ごとに持つ場合は、その持ち方も記載する。 [根拠：EV-054] -->

<翻訳する文字列を管理する方法及び形式>

### 14.4 書式

<!-- 日付、時刻、数値、通貨、並び順などの、言語又は地域によって変わる書式を扱う方法を記載する。複数のタイムゾーンを扱う場合は、日時を保存するときのタイムゾーン、及び表示するときの変換方法も記載する。 [根拠：EV-055] -->

<言語又は地域によって変わる書式を扱う方法>

### 14.5 文字

<!-- 文字コード、及び右から左に書く言語などの文字の扱いを記載する。該当しない場合は、本節を削除する。 [根拠：EV-056] -->

<文字コード及び文字の扱い>

## 15 ソフトウェアの更新

<!-- リリース後のソフトウェアの更新方式を記載する。該当しない場合は、本章を削除する。 [根拠：EV-057] -->

<リリース後のソフトウェアの更新方式>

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
| EV-001 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW205） | ソフトウェア・アーキテクチャ設計書には、ソフトウェア・アーキテクチャ設計の作業で検討した、要求事項の実現方法（ソフトウェア構成、制御方式など）を記載します。 |
| EV-002 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP2.1 | ソフトウェア要求仕様書で定義された要求の実現方法（ソフトウェア・アーキテクチャ）を検討し、ソフトウェア・アーキテクチャ設計書としてまとめる。 |
| EV-003 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW205） | ハードウェアを含めたシステム全体の構成とソフトウェアの位置づけ、およびソフトウェアを取り巻く関係/条件を記載する。 |
| EV-004 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第7章 Step.2 2 E 表7-5 1-1 | システム全体図／システム、業務、Ｈ／Ｗ，Ｓ／Ｗ，Ｎ／Ｗ等の各々視点から全体俯瞰する資料 |
| EV-005 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP2 2.1.1 | ・ソフトウェア作成条件（使用OS、言語など）／・性能条件、稼動環境など |
| EV-006 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP2 2.1.2 | 機能ユニットの位置 / 関係が分かる構成図（機能ユニット関連図）を作成する。 |
| EV-007 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第7章 Step.2 2 E 表7-5 1-3 | 機能分割／サブシステム構成、機能分割、処理方式など基本的な設計の考え方を記載 |
| EV-008 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW205） | ソフトウェアを構成する機能ユニットの名称/基本機能/動作形態／（動作形態とは、タスク/非タスク、タスクプライオリティ、システム空間動作/ユーザ空間動作、常駐/非常駐 共通関数、保守用など） |
| EV-009 | [JIS X 0166:2021 システム及びソフトウェア技術―ライフサイクルプロセス―要求エンジニアリング \| 日本規格協会](https://webdesk.jsa.or.jp/books/W11M0090/index/?bunsyo_id=JIS%20X%200166%3A2021) 9.5.8 | ソフトウェア要求事項をソフトウェア要素に配分する。／機能とソフトウェア要素との間の相互参照表を用いて，配分を要約することが望ましい。 |
| EV-010 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP2 2.1.4 | ③機能ユニット間インタフェースを設計する／呼び出し手順、パラメータ、復帰情報等を設計する。 |
| EV-011 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第7章 Step.2 2 E 表7-5 2-3 | 各機能別処理内容／機能毎の処理概要、入出力（データベース、ファイル、画面、帳票など）関連図、チェック／編集要領など定型標準フォームに記載 |
| EV-012 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) \pre | Starts a paragraph where the precondition of an entity can be described. |
| EV-013 | [JIS X 0171:2020 システム及びソフトウェア技術―ライフサイクルにおける情報項目の内容（ドキュメンテーション） \| 日本規格協会](https://webdesk.jsa.or.jp/books/W11M0090/index/?bunsyo_id=JIS%20X%200171%3A2020) 10.76 | ソフトウェア設計記述は，一つ以上のシステム，サブシステム，ソフトウェア品目，又は他のシステム構成部品，及びそれらのインタフェースの特性を示す。／データフロー及び制御フローを含めた実行の概念 |
| EV-014 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第7章 Step.2 2 E 表7-5 1-2 | データの流れと機能構成／データ及びその流れとそれぞれの機能との関係全体を記載 |
| EV-015 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第7章 Step.2 2 E 表7-5 2-2 | 画面・帳票フロー／バッチの場合はジョブフローとして記載 |
| EV-016 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第5章 Step.5 1 注記 | バッチ処理とは、データの処理を即時実行（オンライン処理）せず、「10 分ごと」や「毎日午前０時」などのあらかじめ決められたタイミングでまとめて実行する処理のこと。 |
| EV-017 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 4.2 | 処理説明（例外条件）／例外が発生した場合の対応や、回復手順などの概要を記述する。 |
| EV-018 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW305） | ・制約事項（処理時間など） |
| EV-019 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW205） | 機能ユニット間の処理シーケンス図等を利用し、信号、コマンド、データ等の検知、制御、変換、処理、通知、格納等を、ケースごとに記載する。 |
| EV-020 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP2 2.1.3 | 振る舞いの整理については状態遷移モデル他の手法を利用して整理する。／各機能ユニット内部および機能ユニット間の状態定義、状態遷移を明確化 |
| EV-021 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第7章 Step.2 2 E | データに関する設計・定義事項が一元的に漏れなく記載されるようになっているか |
| EV-022 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第7章 Step.2 2 E 表7-5 3-1 | データモデル／要件定義で作成した概念レベルのモデルを詳細化。全てのデータ（データベース、ファイル、テーブル等）を関連づけて記載 |
| EV-023 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第5章 Step.5 1 D 表5-7 | データモデル／画面や帳票などに含まれる情報を抜き出して、意味のある単位（識別キー）ごとにまとめた情報の集合体である「データ」と、他のデータとの関連を 1 枚に表現した図で、ER（Entity Relationship）図という表記法で記述します。 |
| EV-024 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第7章 Step.2 2 E 表7-5 3-2 | データベース、ファイル、テーブルなどのデータに関する説明（マスターデータ等の分類、標準化レベル等も記載）／全てのデータ項目（コード含む）の意味定義も記載 |
| EV-025 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第5章 Step.5 1 D 表5-7 | データ一覧／マスターデータとマスターデータ以外に分け、データの用途や保存期間、データ件数などを定義します。 |
| EV-026 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW205） | 共通データなどシステム全体で共通に扱うデータの使用目的、更新/参照元などを記載する。 |
| EV-027 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP2 2.1.4 | 排他的処理が必要な共通データについては更新 / 参照元を明確化する。 |
| EV-028 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第7章 Step.2 2 E 表7-5 3-3 | CRUD／データと機能の処理別マトリックス。データの生成から更新、参照、消滅までのライフサイクルを記載 |
| EV-029 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第5章 Step.5 1 D 表5-7 | コード一覧／その情報システム内で使用するコードの用途や構造を定義します。 |
| EV-030 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第5章 Step.5 1 D 表5-7 | コード内容定義／コードの値ごとに意味を持たせた場合の、コード値と意味の一覧です |
| EV-031 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第6章 Step.5 2 A | 実際に動くプログラム（実行モジュール）とそれを生み出すソースコードだけでは動きません。これら以外にも例えば以下のようなものが必要となります。／パラメータファイル、パッケージやクラウドサービスに設定する設定値 |
| EV-032 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第7章 参考7-6 | これらの設定には、設定値の決定に十分に検討や調査が必要なものから、他の設計により自明で決まるようなものまで様々な難易度のものがあります。／たしかに設定に関する設計書は必要ですが、全ての設定に対して機能の設計等と同じだけ工数がかかることは稀です。 |
| EV-033 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第5章 表5-21 | 情報セキュリティ対策／主体認証／アクセス制御／ログ取得及びログ管理／当該情報システムに実装する機能や画面に対して、利用者の権限に応じた管理レベルを記載します。 |
| EV-034 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第5章 | 整理する内容としては、データ名称、個人情報／特定個人情報の有無、保管方法（別の端末には置かない等）、暗号化有無、格付・取扱・アクセス制限設定（人、プログラムから等）、履歴管理（更新、参照者の特定レベル）、運用管理／手順のレベル等です。 |
| EV-035 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第7章 Step.4 3 B | 結合テストでは、データベースやファイルへの入出力、ログ出力、暗号化／復号化、同時アクセス・排他制御など、業務目線だけでなくシステム目線の観点についても網羅されているかチェックします。 |
| EV-036 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW105） | ・信頼性要求／- システムの異常処理方式／- システムの異常動作モードからの復帰手順や復帰方式 |
| EV-037 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW205） | 異常/例外時のコード、メッセージ、意味、対策などを一覧表として記載する。 |
| EV-038 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第9章 参考9-1 | 取得するログの例／ログの種類　説明／アクセスログ　Web サーバ等へのアクセスログ／アプリケーションログ　アプリケーションが出力するログ／API ログ　公開 API へのアクセスログ／DB ログ　データベースが出力するログ／ID 管理ログ／認証ログ　ID 管理や認証に関するログ |
| EV-039 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第9章 参考9-1 | 運用設計時にこれらのデータ取得要否について十分検討するとともに、運用業務の中でも取得したデータ内容を確認しながら取得対象や取得方法（取得タイミング、保管期限等）を適宜見直してください。 |
| EV-040 | [Logging - OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) Event attributes | Each log entry needs to include sufficient information for the intended subsequent monitoring and analysis.／The application logs must record "when, where, who and what" for each event. |
| EV-041 | [Logs Data Model \| OpenTelemetry](https://opentelemetry.io/docs/specs/otel/logs/data-model/) Log and Event Record Definition | Timestamp／ObservedTimestamp／TraceId／SpanId／TraceFlags／SeverityText／SeverityNumber／Body／Resource／InstrumentationScope／Attributes／EventName |
| EV-042 | [Logs Data Model \| OpenTelemetry](https://opentelemetry.io/docs/specs/otel/logs/data-model/) Field: SeverityNumber | TRACE　A fine-grained debugging event. Typically disabled in default configurations.／DEBUG　A debugging event.／INFO　An informational event. Indicates that an event happened.／WARN　A warning event. Not an error but is likely more important than an informational event.／ERROR　An error event. Something went wrong.／FATAL　A fatal error such as application or system crash. |
| EV-043 | [Logging - OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) Data to exclude | The following should usually not be recorded directly in the logs, but instead should be removed, masked, sanitized, hashed, or encrypted:／Session identification values (consider replacing with a hashed value if needed to track session specific events)／Access tokens／Sensitive personal data and some forms of personally identifiable information (PII) e.g. health, government identifiers, vulnerable people／Authentication passwords |
| EV-044 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第9章 参考9-1 | そして、これらのデータを適切に取得することで、情報システムの稼働状況を的確に把握し、問題発生時に原因究明を効率的に行えるようになります。 |
| EV-045 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW205） | ・障害調査データ取得方式：動作トレースなどの格納から取得/解析までの流れなど |
| EV-046 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第7章 Step.3 3 A | システム方式設計書／情報システムがユーザ数、データ量、リクエスト数、レスポンス等の性能要件やソフトウェア、ハードウェア、ネットワーク等の障害時の振る舞い、復旧時間、データ復旧ポイント等の可用性要件といった非機能要件を満たしていることを確認する。 |
| EV-047 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW205） | ・リカバリ方式：エラー発生から再立ち上げまでの制御の流れ |
| EV-048 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW205） | ・性能実現方式：要求される機器性能を実現する並行処理制御 |
| EV-049 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW205） | 定量的に性能を見積もる。／・必要性能/時間：ｘｘ(ms)／・性能実現方式：対象条件とその処理シーケンス／・各処理時間見積もり：各処理要素の見積もりおよび根拠 |
| EV-050 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP2 2.1.5 | 性能条件、メモリ量条件を検討し、性能、メモリ使用量を見積もる。／正確で、最悪条件での性能を見積もるようにする。 |
| EV-051 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW205） | ・他国語対応：複数の外国語に対応するための変化方式 |
| EV-052 | [アプリをローカライズする \| App architecture \| Android Developers](https://developer.android.com/guide/topics/resources/localization?hl=ja) | ロケール固有のテキストを提供していないロケールでアプリが実行されると、res/values/strings.xml からデフォルトの文字列が読み込まれます。 |
| EV-053 | [Accept-Language ヘッダー - HTTP \| MDN](https://developer.mozilla.org/ja/docs/Web/HTTP/Reference/Headers/Accept-Language) | HTTP の Accept-Language リクエストヘッダーは、クライアントがどの言語を理解できるか、どの種類のロケールが推奨されるかを示します。 |
| EV-054 | [Localization vs. Internationalization](https://www.w3.org/International/questions/qa-i18n.en.html) Internationalization | Separating localizable elements from source code or content, such that localized alternatives can be loaded or selected based on the user's international preferences as needed. |
| EV-055 | [Localization vs. Internationalization](https://www.w3.org/International/questions/qa-i18n.en.html) Internationalization | Enabling code to support local, regional, language, or culturally related preferences. Typically this involves incorporating predefined localization data and features derived from existing libraries or user preferences. Examples include date and time formats, local calendars, number formats and numeral systems, sorting and presentation of lists, handling of personal names and forms of address, etc. |
| EV-056 | [Localization vs. Internationalization](https://www.w3.org/International/questions/qa-i18n.en.html) Internationalization | This includes such things as enabling the use of Unicode, or ensuring the proper handling of legacy character encodings where appropriate／For example, adding markup in your DTD to support bidirectional text, or for identifying language. |
| EV-057 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW205） | ・出荷後のソフトウェアアップデート方式：フィールド出荷後のソフトウェア更新方式 |
-->

## 変更履歴

| バージョン | 日付 | 変更内容 |
| --- | --- | --- |
| <バージョン> | <YYYY-MM-DD> | <変更した章番号及び変更の要点> |
