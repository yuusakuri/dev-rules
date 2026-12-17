# ソフトウェアアーキテクチャ設計書作成ガイドライン

## 1 はじめに

### 1.1 範囲

本書は、ソフトウェアアーキテクチャ設計書の作成方法について規定する。

注記 責務の分け方、依存関係などの設計の規則は、[ソフトウェア設計ガイドライン](../software/software-design-guidelines.md)による。本書は、その規則に従って決めた内容を文書に記載する方法を扱う。

### 1.2 目的

本書は、ソフトウェアアーキテクチャ設計書の作成方法を示し、要件の実現方法を、詳細設計及びテストに使える水準で記録することを目的とする。<!-- EV-001 -->

### 1.3 用語及び定義

本書で用いる主な用語及び定義は、[表1](#table-1)による。

<a id="table-1"></a>表1−用語及び定義

| 用語 | 定義 |
| --- | --- |
| コンポーネント | ソフトウェアを構成する機能の単位。構成要素で構成する。<!-- EV-002 --> |

## 2 記載方法

### 2.1 役割

ソフトウェアアーキテクチャ設計書は、要件の実現方法を、ソフトウェア構成、API、処理、データ、設定、及びエラー処理、ログ、可用性などの方式として記載する。性能見積もりは、設計の妥当性を示し、仕様の変更及び障害への対処に用いるために記載する。<!-- EV-001、EV-003 -->


### 2.2 要件と設計との分担

ソフトウェアアーキテクチャ設計書には、要件を実現する方法を記載する。記載する事項が要件か設計かは、次によって判断する。<!-- EV-001、EV-004 -->

- 実現の方法を変えても変わらない、ソフトウェアが満たす条件は、要件とする。機能、性能の目標値、復旧時間、対応する言語、稼働環境の制約などがある。<!-- EV-004、EV-005 -->
- 要件を満たすために、複数の方法から選んだ事項は、設計とする。ソフトウェアの構成、処理の方式、データの持ち方、使う製品などがある。<!-- EV-001、EV-005 -->

設計の根拠となる要件は、上位要件の欄に要件の識別子で示す。

コンポーネント内部の関数の処理は詳細設計書に記載する。

### 2.3 記載する項目

ソフトウェアアーキテクチャ設計書には、[表2](#table-2)の項目を記載する。記載先には、[ソフトウェアアーキテクチャ設計書のテンプレート](../../templates/documentation/software-architecture-design.md)の章番号及び見出しを示す。該当しない章、節及び項は削除し、以降の番号を繰り上げる。

<a id="table-2"></a>表2−ソフトウェアアーキテクチャ設計書に記載する項目

| 項目 | 内容 | 記載先 |
| --- | --- | --- |
| システム構成 | システム全体の構成、ソフトウェアの位置付け、並びに設計で選んだOS、言語などの条件。システム、業務、ハードウェア、ソフトウェア、ネットワークなどの視点から、システム全体を俯瞰できるようにする。 | [2 システム構成](../../templates/documentation/software-architecture-design.md#2-システム構成)<!-- EV-006、EV-007、EV-008 --> |
| 構成図 | サブシステム構成、機能分割などの、コンポーネントの位置及び関係をUMLで示す図 | [3.1 構成図](../../templates/documentation/software-architecture-design.md#31-構成図)<!-- EV-009、EV-010 --> |
| コンポーネント一覧 | コンポーネントID、名称、機能概要及び上位要件 | [3.2 コンポーネント一覧](../../templates/documentation/software-architecture-design.md#32-コンポーネント一覧)<!-- EV-011、EV-012 --> |
| API | コンポーネント間、及びコンポーネントと外部システムとの間のAPIごとの、API ID、名称、提供元、利用元、概要、及び詳細を記載した文書へのリンク | [4 API](../../templates/documentation/software-architecture-design.md#4-api)<!-- EV-013 --> |
| 処理説明 | 処理ごとの、概要、前提条件、処理フロー、エラー処理、制約事項及びシーケンス図。処理フローは、文章又はUMLの図で記載する。図を作成する場合は、データフロー及び制御フローを含め、データ及びその流れと各コンポーネントとの関係が分かるようにし、バッチ処理はジョブフローとして記載する。シーケンス図は、コンポーネント間でやりとりするメッセージ及びデータの処理、通知及び格納を、正常な場合、エラーの場合などのケースごとに時系列に示すUMLの図とする。処理フロー及びシーケンス図は、どちらかで足りる場合は他方を削除する。 | [5 処理説明](../../templates/documentation/software-architecture-design.md#5-処理説明)<!-- EV-014、EV-015、EV-016、EV-017、EV-018、EV-019、EV-020、EV-021 --> |
| 状態遷移 | コンポーネント内部及びコンポーネント間の状態の定義及び状態遷移を示すUMLの状態マシン図 | [6 状態遷移](../../templates/documentation/software-architecture-design.md#6-状態遷移)<!-- EV-022 --> |
| データモデル | データベース、ファイル、テーブルなどの全てのデータと、データ間の関連を示すER図、UMLのクラス図など | [7.1 データモデル](../../templates/documentation/software-architecture-design.md#71-データモデル)<!-- EV-023、EV-024、EV-025 --> |
| データ一覧 | データごとの、テーブル、コレクション、キーと値のストア、端末内のストレージ、ファイルなどの種類、マスターデータなどの分類、使用目的、保存期間、データ件数及び排他制御。ファイルの場合は、格納場所、形式及び文字コードも記載する。 | [7.2 データ一覧](../../templates/documentation/software-architecture-design.md#72-データ一覧)<!-- EV-026、EV-027、EV-028、EV-029 --> |
| データ項目 | コードを含む全てのデータ項目の意味 | [7.3 データ項目](../../templates/documentation/software-architecture-design.md#73-データ項目)<!-- EV-026 --> |
| CRUD | データとコンポーネントとの組み合わせごとの、生成、参照、更新及び削除の対応 | [7.4 CRUD](../../templates/documentation/software-architecture-design.md#74-crud)<!-- EV-030、EV-028 --> |
| コード一覧 | データ項目に格納する区分、状態などのコードごとの用途、並びにコード値ごとの意味。桁ごとに意味をもたせるなどの構造をもつコードは、構造も記載する。 | [7.5 コード一覧](../../templates/documentation/software-architecture-design.md#75-コード一覧)<!-- EV-031、EV-032 --> |
| 設定 | 設定ファイル、環境変数、クラウドサービスの設定などの、設定を格納する場所ごとの、格納場所、形式及び読み込むコンポーネント、並びに設定項目ごとの既定値、設定できる範囲及び反映方法。設定値の決定に検討や調査が必要なものを記載し、他の設計から自明に決まるものは省略してよい。 | [8 設定](../../templates/documentation/software-architecture-design.md#8-設定)<!-- EV-033、EV-034 --> |
| セキュリティ | 主体認証及びアクセス制御の方式、並びに機密性の高いデータの保管方法、暗号化の方式及びアクセス制限 | [9 セキュリティ](../../templates/documentation/software-architecture-design.md#9-セキュリティ)<!-- EV-035、EV-036 --> |
| エラー処理 | エラーを検出したときの処理、通知及び復帰の方式、並びにコンポーネントに共通するエラーのコード、メッセージ、意味及び対処 | [10 エラー処理](../../templates/documentation/software-architecture-design.md#10-エラー処理)<!-- EV-037、EV-038 --> |
| ログ | ログの種類ごとの目的、出力するコンポーネント、出力先及び保存期間、全てのログに共通する項目及び形式、レベルごとに出力する事象、記録しない情報、収集及び監視の方法、並びに障害の調査に用いるクラッシュレポート、トレースなどのデータの、格納から取得及び解析までの流れ | [11 ログ](../../templates/documentation/software-architecture-design.md#11-ログ)<!-- EV-039、EV-040、EV-041、EV-042、EV-043、EV-044、EV-045、EV-046 --> |
| 可用性 | ソフトウェア、ハードウェア、ネットワークなどの障害時の振る舞い、要件の復旧時間及びデータ復旧ポイントを満たす方式、並びにエラーの発生から再起動までの処理の流れ | [12 可用性](../../templates/documentation/software-architecture-design.md#12-可用性)<!-- EV-047、EV-048 --> |
| 性能 | 要求される性能を実現する並行処理などの方式、並びに必要な性能、対象条件及び処理シーケンス、見積もり、及び各処理要素の見積もりの根拠 | [13 性能](../../templates/documentation/software-architecture-design.md#13-性能)<!-- EV-049、EV-050、EV-051 --> |
| 多言語対応 | 対応する言語、言語タグ、翻訳する対象及び既定の言語、表示する言語の選択方法、翻訳する文字列の管理方法、日付、数値などの書式の扱い、並びに文字コード及び文字の扱い | [14 多言語対応](../../templates/documentation/software-architecture-design.md#14-多言語対応)<!-- EV-052、EV-053、EV-054、EV-055、EV-056、EV-057 --> |
| ソフトウェアの更新 | リリース後のソフトウェアの更新方式 | [15 ソフトウェアの更新](../../templates/documentation/software-architecture-design.md#15-ソフトウェアの更新)<!-- EV-058 --> |

処理説明の各節には、同じ項を同じ順序で設ける。

### 2.4 コンポーネントの分け方

コンポーネントは、詳細設計を担当者に割り振ることができる粒度まで分ける。<!-- EV-059 -->

コンポーネントを分けるときは、保守性、開発効率、テストの効率、信頼性、拡張性及び安全性を考慮する。責務の分け方は、[ソフトウェア設計ガイドライン](../software/software-design-guidelines.md)の[2 責務の分離](../software/software-design-guidelines.md#2-責務の分離)による。<!-- EV-060 -->

### 2.5 性能の見積もり

性能は、最悪条件で見積もる。性能に大きく影響する処理要素は、実測に基づくデータを参考にして見積もる。<!-- EV-061 -->

### 2.6 識別子

ソフトウェアアーキテクチャ設計書で用いる識別子は、[表3](#table-3)による。識別子は、要件、設計及びテストケースの間で、同じ設計の対象を一意に指すために使う。<!-- EV-062、EV-063 -->

本文では、識別子でなく名称で対象を示す（技術文書作成ガイドラインの[6.3 識別子による参照](technical-document-guidelines.md#63-識別子による参照)参照）。

<a id="table-3"></a>表3−識別子

| 対象 | 形式 |
| --- | --- |
| コンポーネント | `CMP-<連番>` |
| API | `API-<連番>` |

### 2.7 文書番号及びファイル名

ソフトウェアアーキテクチャ設計書の文書番号及びファイル名は、[リファレンス文書作成ガイドライン](reference-guidelines.md)の[8 文書番号及びファイル名](reference-guidelines.md#8-文書番号及びファイル名)による。

## 3 確認

ソフトウェアアーキテクチャ設計書を作成したときは、[表4](#table-4)の観点で内容を確認する。

<a id="table-4"></a>表4−ソフトウェアアーキテクチャ設計書を確認する観点

| 確認する観点 |
| --- |
| コンポーネントの機能、コンポーネントの集合としての振る舞い、及びコンポーネント間のAPIが明確で妥当であること。<br>詳細設計ができる水準まで具体化されていること。<br>要件との間でトレーサビリティが取れていること。<!-- EV-064 --> |

## 参考文献

| 本書の章 | 参考文献 | 概要 |
| --- | --- | --- |
| 2章 | [Logging - OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) | ログに記録する項目及び記録しない情報を示すOWASPの文書。 |
| 2章 | [Logs Data Model \| OpenTelemetry](https://opentelemetry.io/docs/specs/otel/logs/data-model/) | ログの項目及び重大度を定めたOpenTelemetryの仕様。 |
| 2章 | [Localization vs. Internationalization](https://www.w3.org/International/questions/qa-i18n.en.html) | 国際化として行う事項を説明するW3Cの文書。 |
| 2章 | [Accept-Language ヘッダー - HTTP \| MDN](https://developer.mozilla.org/ja/docs/Web/HTTP/Reference/Headers/Accept-Language) | クライアントが理解できる言語を示すHTTPのヘッダーの説明。 |
| 2章 | [アプリをローカライズする \| App architecture \| Android Developers](https://developer.android.com/guide/topics/resources/localization?hl=ja) | 既定のリソース及び言語ごとのリソースを説明するAndroidの文書。 |
| 2章 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) | 関数の引数、戻り値、事前条件、事後条件などを記述するDoxygenのコマンドの説明。 |
| 2章 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) | 外部インタフェース一覧、外部インタフェース項目説明及び外部インタフェース処理説明の定義を示す、IPAのガイド。 |
| 1章<br>2章<br>3章 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) | ソフトウェアアーキテクチャ設計及びソフトウェア詳細設計の作業、並びにそれらの設計書の記載項目の例を示す、IPAのガイド。 |
| 2章 | [JIS X 0166:2021 システム及びソフトウェア技術―ライフサイクルプロセス―要求エンジニアリング \| 日本規格協会](https://webdesk.jsa.or.jp/books/W11M0090/index/?bunsyo_id=JIS%20X%200166%3A2021) | 要求エンジニアリングのプロセス及び情報項目を定めた日本産業規格。 |
| 2章 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) | デジタル庁が政府情報システムの整備及び管理の実務の手順及び留意点を示した実践ガイドブック。基本設計書の構成例を示す。 |
| 2章 | [ユースケーステストとシナリオテストの違いとユースケースの記述方法\| Qbook](https://www.qbook.jp/column/722.html) | ユースケースの記載項目を説明する、バルテスの記事。 |
| 2章 | [JIS X 0171:2020 システム及びソフトウェア技術―ライフサイクルにおける情報項目の内容（ドキュメンテーション） \| 日本規格協会](https://webdesk.jsa.or.jp/books/W11M0090/index/?bunsyo_id=JIS%20X%200171%3A2020) | ライフサイクルで作成する情報項目の内容を定めた日本産業規格。 |

<!--
根拠表

根拠IDは、本文の文末及び表の行末に記載したIDに対応する。箇条書きの項目は“／”で区切って示す。

| EV-001 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP2.1 | ソフトウェア要求仕様書で定義された要求の実現方法（ソフトウェア・アーキテクチャ）を検討し、ソフトウェア・アーキテクチャ設計書としてまとめる。 |
| EV-002 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 1 | 機能ユニットは、組込みソフトウェアを構成する機能の単位です。機能ユニットは、プログラムユニットで構成されます。／プログラムユニットは、機能ユニットを構成するプログラムの最小単位（たとえばコンパイルやテストの単位）です。 |
| EV-003 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP2 2.1.6 | 設計の妥当性を示す資料（性能見積もり、資源使用量見積もり、制御方式等）、およびどのような観点で設計したか（設計方針）を別資料で残すと、仕様変更、トラブル対処時に有効である。 |
| EV-004 | [JIS X 0166:2021 システム及びソフトウェア技術―ライフサイクルプロセス―要求エンジニアリング \| 日本規格協会](https://webdesk.jsa.or.jp/books/W11M0090/index/?bunsyo_id=JIS%20X%200166%3A2021) 5.2.5 | 利害関係者要求事項・システム要求事項・システム要素要求事項は，それぞれ次の特性を備えていなければならない。／必要である／実装独立である |
| EV-005 | [JIS X 0166:2021 システム及びソフトウェア技術―ライフサイクルプロセス―要求エンジニアリング \| 日本規格協会](https://webdesk.jsa.or.jp/books/W11M0090/index/?bunsyo_id=JIS%20X%200166%3A2021) 5.2.7 | 要求事項は， “ いかに ” ではなく， “ 何 ” が必要かを記載することが望ましい。 |
| EV-006 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW205） | ハードウェアを含めたシステム全体の構成とソフトウェアの位置づけ、およびソフトウェアを取り巻く関係/条件を記載する。 |
| EV-007 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第7章 Step.2 2 E 表7-5 1-1 | システム全体図／システム、業務、Ｈ／Ｗ，Ｓ／Ｗ，Ｎ／Ｗ等の各々視点から全体俯瞰する資料 |
| EV-008 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP2 2.1.1 | ・ソフトウェア作成条件（使用OS、言語など）／・性能条件、稼動環境など |
| EV-009 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP2 2.1.2 | 機能ユニットの位置 / 関係が分かる構成図（機能ユニット関連図）を作成する。 |
| EV-010 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第7章 Step.2 2 E 表7-5 1-3 | 機能分割／サブシステム構成、機能分割、処理方式など基本的な設計の考え方を記載 |
| EV-011 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW205） | ソフトウェアを構成する機能ユニットの名称/基本機能/動作形態／（動作形態とは、タスク/非タスク、タスクプライオリティ、システム空間動作/ユーザ空間動作、常駐/非常駐 共通関数、保守用など） |
| EV-012 | [JIS X 0166:2021 システム及びソフトウェア技術―ライフサイクルプロセス―要求エンジニアリング \| 日本規格協会](https://webdesk.jsa.or.jp/books/W11M0090/index/?bunsyo_id=JIS%20X%200166%3A2021) 9.5.8 | ソフトウェア要求事項をソフトウェア要素に配分する。／機能とソフトウェア要素との間の相互参照表を用いて，配分を要約することが望ましい。 |
| EV-013 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP2 2.1.4 | ③機能ユニット間インタフェースを設計する／呼び出し手順、パラメータ、復帰情報等を設計する。 |
| EV-014 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第7章 Step.2 2 E 表7-5 2-3 | 各機能別処理内容／機能毎の処理概要、入出力（データベース、ファイル、画面、帳票など）関連図、チェック／編集要領など定型標準フォームに記載 |
| EV-015 | [Doxygen: Special Commands](https://www.doxygen.nl/manual/commands.html) \pre | Starts a paragraph where the precondition of an entity can be described. |
| EV-016 | [JIS X 0171:2020 システム及びソフトウェア技術―ライフサイクルにおける情報項目の内容（ドキュメンテーション） \| 日本規格協会](https://webdesk.jsa.or.jp/books/W11M0090/index/?bunsyo_id=JIS%20X%200171%3A2020) 10.76 | ソフトウェア設計記述は，一つ以上のシステム，サブシステム，ソフトウェア品目，又は他のシステム構成部品，及びそれらのインタフェースの特性を示す。／データフロー及び制御フローを含めた実行の概念 |
| EV-017 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第7章 Step.2 2 E 表7-5 1-2 | データの流れと機能構成／データ及びその流れとそれぞれの機能との関係全体を記載 |
| EV-018 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第7章 Step.2 2 E 表7-5 2-2 | 画面・帳票フロー／バッチの場合はジョブフローとして記載 |
| EV-019 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 4.2 | 処理説明（例外条件）／例外が発生した場合の対応や、回復手順などの概要を記述する。 |
| EV-020 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW305） | ・制約事項（処理時間など） |
| EV-021 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW205） | 機能ユニット間の処理シーケンス図等を利用し、信号、コマンド、データ等の検知、制御、変換、処理、通知、格納等を、ケースごとに記載する。 |
| EV-022 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP2 2.1.3 | 各機能ユニット内部および機能ユニット間の状態定義、状態遷移を明確化 |
| EV-023 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第7章 Step.2 2 E | データに関する設計・定義事項が一元的に漏れなく記載されるようになっているか |
| EV-024 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第7章 Step.2 2 E 表7-5 3-1 | データモデル／要件定義で作成した概念レベルのモデルを詳細化。全てのデータ（データベース、ファイル、テーブル等）を関連づけて記載 |
| EV-025 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第5章 Step.5 1 D 表5-7 | データモデル／画面や帳票などに含まれる情報を抜き出して、意味のある単位（識別キー）ごとにまとめた情報の集合体である「データ」と、他のデータとの関連を 1 枚に表現した図で、ER（Entity Relationship）図という表記法で記述します。 |
| EV-026 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第7章 Step.2 2 E 表7-5 3-2 | データベース、ファイル、テーブルなどのデータに関する説明（マスターデータ等の分類、標準化レベル等も記載）／全てのデータ項目（コード含む）の意味定義も記載 |
| EV-027 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第5章 Step.5 1 D 表5-7 | データ一覧／マスターデータとマスターデータ以外に分け、データの用途や保存期間、データ件数などを定義します。 |
| EV-028 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW205） | 共通データなどシステム全体で共通に扱うデータの使用目的、更新/参照元などを記載する。 |
| EV-029 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP2 2.1.4 | 排他的処理が必要な共通データについては更新 / 参照元を明確化する。 |
| EV-030 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第7章 Step.2 2 E 表7-5 3-3 | CRUD／データと機能の処理別マトリックス。データの生成から更新、参照、消滅までのライフサイクルを記載 |
| EV-031 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第5章 Step.5 1 D 表5-7 | コード一覧／その情報システム内で使用するコードの用途や構造を定義します。 |
| EV-032 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第5章 Step.5 1 D 表5-7 | コード内容定義／コードの値ごとに意味を持たせた場合の、コード値と意味の一覧です |
| EV-033 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第6章 Step.5 2 A | 実際に動くプログラム（実行モジュール）とそれを生み出すソースコードだけでは動きません。これら以外にも例えば以下のようなものが必要となります。／パラメータファイル、パッケージやクラウドサービスに設定する設定値 |
| EV-034 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第7章 参考7-6 | これらの設定には、設定値の決定に十分に検討や調査が必要なものから、他の設計により自明で決まるようなものまで様々な難易度のものがあります。／たしかに設定に関する設計書は必要ですが、全ての設定に対して機能の設計等と同じだけ工数がかかることは稀です。 |
| EV-035 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第5章 表5-21 | 情報セキュリティ対策／主体認証／アクセス制御／ログ取得及びログ管理／当該情報システムに実装する機能や画面に対して、利用者の権限に応じた管理レベルを記載します。 |
| EV-036 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第5章 | 整理する内容としては、データ名称、個人情報／特定個人情報の有無、保管方法（別の端末には置かない等）、暗号化有無、格付・取扱・アクセス制限設定（人、プログラムから等）、履歴管理（更新、参照者の特定レベル）、運用管理／手順のレベル等です。 |
| EV-037 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW205） | 異常/例外時のコード、メッセージ、意味、対策などを一覧表として記載する。 |
| EV-038 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW105） | ・信頼性要求／- システムの異常処理方式／- システムの異常動作モードからの復帰手順や復帰方式 |
| EV-039 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第9章 参考9-1 | 取得するログの例／ログの種類　説明／アクセスログ　Web サーバ等へのアクセスログ／アプリケーションログ　アプリケーションが出力するログ／API ログ　公開 API へのアクセスログ／DB ログ　データベースが出力するログ／ID 管理ログ／認証ログ　ID 管理や認証に関するログ |
| EV-040 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第9章 参考9-1 | 運用設計時にこれらのデータ取得要否について十分検討するとともに、運用業務の中でも取得したデータ内容を確認しながら取得対象や取得方法（取得タイミング、保管期限等）を適宜見直してください。 |
| EV-041 | [Logging - OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) Event attributes | Each log entry needs to include sufficient information for the intended subsequent monitoring and analysis.／The application logs must record "when, where, who and what" for each event. |
| EV-042 | [Logs Data Model \| OpenTelemetry](https://opentelemetry.io/docs/specs/otel/logs/data-model/) Log and Event Record Definition | Timestamp／ObservedTimestamp／TraceId／SpanId／TraceFlags／SeverityText／SeverityNumber／Body／Resource／InstrumentationScope／Attributes／EventName |
| EV-043 | [Logs Data Model \| OpenTelemetry](https://opentelemetry.io/docs/specs/otel/logs/data-model/) Field: SeverityNumber | TRACE　A fine-grained debugging event. Typically disabled in default configurations.／DEBUG　A debugging event.／INFO　An informational event. Indicates that an event happened.／WARN　A warning event. Not an error but is likely more important than an informational event.／ERROR　An error event. Something went wrong.／FATAL　A fatal error such as application or system crash. |
| EV-044 | [Logging - OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) Data to exclude | The following should usually not be recorded directly in the logs, but instead should be removed, masked, sanitized, hashed, or encrypted:／Session identification values (consider replacing with a hashed value if needed to track session specific events)／Access tokens／Sensitive personal data and some forms of personally identifiable information (PII) e.g. health, government identifiers, vulnerable people／Authentication passwords |
| EV-045 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第9章 参考9-1 | そして、これらのデータを適切に取得することで、情報システムの稼働状況を的確に把握し、問題発生時に原因究明を効率的に行えるようになります。 |
| EV-046 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW205） | ・障害調査データ取得方式：動作トレースなどの格納から取得/解析までの流れなど |
| EV-047 | [DS-120 デジタル・ガバメント推進標準ガイドライン実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第3編第7章 Step.3 3 A | システム方式設計書／情報システムがユーザ数、データ量、リクエスト数、レスポンス等の性能要件やソフトウェア、ハードウェア、ネットワーク等の障害時の振る舞い、復旧時間、データ復旧ポイント等の可用性要件といった非機能要件を満たしていることを確認する。 |
| EV-048 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW205） | ・リカバリ方式：エラー発生から再立ち上げまでの制御の流れ |
| EV-049 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW205） | ・性能実現方式：要求される機器性能を実現する並行処理制御 |
| EV-050 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW205） | 定量的に性能を見積もる。／・必要性能/時間：ｘｘ(ms)／・性能実現方式：対象条件とその処理シーケンス／・各処理時間見積もり：各処理要素の見積もりおよび根拠 |
| EV-051 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP2 2.1.5 | 性能条件、メモリ量条件を検討し、性能、メモリ使用量を見積もる。 |
| EV-052 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW205） | ・他国語対応：複数の外国語に対応するための変化方式 |
| EV-053 | [アプリをローカライズする \| App architecture \| Android Developers](https://developer.android.com/guide/topics/resources/localization?hl=ja) | ロケール固有のテキストを提供していないロケールでアプリが実行されると、res/values/strings.xml からデフォルトの文字列が読み込まれます。 |
| EV-054 | [Accept-Language ヘッダー - HTTP \| MDN](https://developer.mozilla.org/ja/docs/Web/HTTP/Reference/Headers/Accept-Language) | HTTP の Accept-Language リクエストヘッダーは、クライアントがどの言語を理解できるか、どの種類のロケールが推奨されるかを示します。 |
| EV-055 | [Localization vs. Internationalization](https://www.w3.org/International/questions/qa-i18n.en.html) Internationalization | Separating localizable elements from source code or content, such that localized alternatives can be loaded or selected based on the user's international preferences as needed. |
| EV-056 | [Localization vs. Internationalization](https://www.w3.org/International/questions/qa-i18n.en.html) Internationalization | Enabling code to support local, regional, language, or culturally related preferences. Typically this involves incorporating predefined localization data and features derived from existing libraries or user preferences. Examples include date and time formats, local calendars, number formats and numeral systems, sorting and presentation of lists, handling of personal names and forms of address, etc. |
| EV-057 | [Localization vs. Internationalization](https://www.w3.org/International/questions/qa-i18n.en.html) Internationalization | This includes such things as enabling the use of Unicode, or ensuring the proper handling of legacy character encodings where appropriate／For example, adding markup in your DTD to support bidirectional text, or for identifying language. |
| EV-058 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW205） | ・出荷後のソフトウェアアップデート方式：フィールド出荷後のソフトウェア更新方式 |
| EV-059 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP2 2.1.2 | ソフトウェア・アーキテクチャ設計では、各ソフトウェア詳細設計担当者に割り振れるレベルまで機能ユニットを詳細化する。 |
| EV-060 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP2 2.1.2 | 保守性、開発効率、テスト効率性、信頼性、拡張性、安全性を考慮する。 |
| EV-061 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP2 2.1.5 | 正確で、最悪条件での性能を見積もるようにする。／・クリティカルな要素は実測に基づくデータを参考にする |
| EV-062 | [ユースケーステストとシナリオテストの違いとユースケースの記述方法\| Qbook](https://www.qbook.jp/column/722.html) ユースケースの記述方法 | ユースケースを一意に決められるIDを記載します。組織やプロジェクト等の規則に従い管理できるIDにします。 |
| EV-063 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP2 2.2.1 | ③ソフトウェア要求との対応（トレーサビリティ）が取れているか確認する |
| EV-064 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.2 SWP2 2.2.1 | ・機能ユニットの機能の明確性・妥当性／・機能ユニットの集合として振る舞いの明確性・妥当性／・機能ユニット間のインタフェースの明確性・妥当性／・具体化レベルと詳細設計の実現可能性／③ソフトウェア要求との対応（トレーサビリティ）が取れているか確認する |
-->
