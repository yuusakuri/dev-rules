# テストガイドライン

## 1 はじめに

### 1.1 目的

本書は、テストによるソフトウェアの品質の安定化を目的とする。

### 1.2 適用範囲

本書は、テスト対象、テストケースの選定方法及び検証内容を規定する。本書は、[ソフトウェア設計ガイドライン](software-design-guidelines.md)を前提とする。

### 1.3 用語及び定義

本書で用いる主な用語及び定義は、[テスト文書作成ガイドライン](../documentation/test-documentation-guidelines.md#13-用語及び定義)の表1による。

注記 テストは、品質コントロール（QC）の主要な形式であり、プロセス指向の予防的アプローチである品質保証（QA）とは異なる。<!-- EV-001、EV-002、EV-003 -->

## 2 テスト対象の決定

### 2.1 利用者に価値のある振る舞いだけを検証する

テストの観点は、利用者が観測でき、壊れると利用者が目的を果たせなくなる振る舞いに限定する。利用者には、画面を操作する人に加えて、公開されたAPIを呼び出すプログラム、出力されたファイルを読み込む別のシステム、ログやメトリクスで監視する運用者のように、対象の外側から依存するものを含める。

観点を加える前に、そのテストが失敗したときに、どの利用者の何が損なわれるかを説明できるかを確かめる。説明できない観点のテストは、失敗しても利用者に影響する欠陥を示さず、振る舞いを変えない変更のたびに修正を求めるため、テストへ加えない。

利用者に価値のある振る舞いだけを検証するは、[表1](#table-1)による。

<a id="table-1"></a>表1−利用者に価値のある振る舞いだけを検証する

| 観点 | 判断 |
| --- | --- |
| 在庫が不足しているときに注文が拒否される | 対象にする。購入者が受け取れない商品の代金を請求される。 |
| 公開APIが不正な引数に対して定められたエラーを返す | 対象にする。呼び出し側のプログラムがエラーを処理できなくなる。 |
| 監視に使う障害のログが定められた項目を出力する | 対象にする。運用者が障害を検知できなくなる。 |
| 計算結果が内部のキャッシュへ格納される | 対象にしない。応答時間に要求があるときは、その応答時間を検証する。 |
| 処理の途中で内部の補助関数が呼ばれる | 対象にしない。補助関数を使った結果として利用者が観測する値を検証する。 |
| 外部ライブラリがオブジェクトをJSONへ変換する | 対象にしない。変換の正しさはライブラリ自身のテストで担保される。自分たちが定めた項目名や形式は、公開APIの応答として検証する。 |

選んだ観点は、正常時、異常時、境界条件のそれぞれについて、仕様が定める振る舞いを期待する結果としてテストする。実装から読み取った動作をそのままテストへ書き写すと、仕様との食い違いをテストが追認してしまう。

### 2.2 品質特性への要求も検証対象にする

性能、信頼性、セキュリティ、互換性など、品質特性に要求がある場合は、機能の結果に加えて、その要求を満たしていることを検証する。機能が正しくても、応答時間や権限の扱いが要求に届かなければ、製品は使える状態にならない。

### 2.3 リスクに応じて重点を決める

すべての組み合わせを同じ深さで検証せず、故障の起こりやすさと、故障したときの影響が大きい箇所を厚く検証する。限られた時間の中で、重大な欠陥から先に見つけられる。

### 2.4 自分たちが書いていない振る舞いはテストしない

フレームワークやライブラリが提供する動作、生成されたGetterやSetter、判断を持たないデータ構造の値の入れ替えは、テスト対象にしない。これらのテストは自分たちのコードの欠陥を見つけず、実装をなぞった写しとして保守の手間だけを増やす。フレームワークやライブラリの動作は提供元のテストで担保するものであり、欠陥を見つけた場合も利用する側のテストは加えず、提供元へ修正を求める。

自分たちが書いた処理と組み合わせて初めて成立する振る舞いは、その組み合わせを対象として検証する。

## 3 テストレベル

テストは、ユニットテスト、ユニット統合テスト、システムテスト、システム統合テスト及び受け入れテストのテストレベルに分ける。上位のテストレベルほど、テストの粒度が粗く、テストの分離が少なく、テストの実行時間が長いため、同じ振る舞いは、確認できる最も下位のテストレベルで検証する。<!-- EV-004、EV-005 -->

テストレベルは、[表2](#table-2)による。テストレベルの名称は、JSTQB Foundation Levelシラバス及びISTQB用語集による。括弧内は、JSTQB Foundation Levelシラバスが示す名称である。ユニット統合テスト及びシステム統合テストをまとめて、統合テストという。<!-- EV-006、EV-007、EV-008 -->

<a id="table-2"></a>表2−テストレベル

| テストレベル | 担当する範囲 | 呼び方の例 |
| --- | --- | --- |
| ユニットテスト（コンポーネントテスト） | コンポーネントを単独でテストする。 | unit。例えば、Rustのunit tests。<!-- EV-006、EV-009 --> |
| ユニット統合テスト（コンポーネント統合テスト） | コンポーネント間のインターフェース及び相互処理をテストする。 | integration。例えば、Rustのintegration tests。<!-- EV-007、EV-010 --> |
| システムテスト | システム全体の振る舞い及び能力をテストする。エンドツーエンドのタスクに対する機能テスト及び品質特性に対する非機能テストを含む。 | e2e。例えば、Playwrightのテスト。Flutterでは、アプリ全体のテストをintegration testという。<!-- EV-011、EV-012、EV-013 --> |
| システム統合テスト | テスト対象のシステムと、他のシステム及び外部サービスとのインターフェースをテストする。 | integration。例えば、Airflowの`tests/integration/`のテスト。<!-- EV-014、EV-015 --> |
| 受け入れテスト | 妥当性確認と、デプロイの準備ができていることの実証をする。システムがユーザーのビジネスニーズを満たしていることを確認する。 | UAT、アルファテスト及びベータテスト。<!-- EV-016、EV-017 --> |

## 4 テストケースの設計

### 4.1 同じ振る舞いになる入力をまとめる

入力の範囲を、同じ振る舞いが期待されるグループへ分け、各グループの代表値をテストする。有効な入力だけでなく、無効な入力のグループも対象にする。

### 4.2 境界の値を選ぶ

数値、日時、件数、長さなどに境界がある場合は、境界の値とその前後を選ぶ。欠陥は境界に集まりやすく、範囲の内側の値だけでは見落とす。有効範囲が1から100までであれば、0、1、100、101を検討する。

### 4.3 誤りやすい入力を加える

仕様から導いたケースに加えて、空の値、null、重複した値、桁あふれする値、過去に欠陥が見つかった入力のように、誤りやすいと分かっている入力をケースへ加えることが望ましい。これらの入力は仕様に明記されないことが多く、仕様から導いたケースだけでは漏れやすい。

### 4.4 条件の組み合わせはデシジョンテーブルで整理する

複数の条件の組み合わせによって結果が変わる場合は、条件とアクションとを行とし、各列に条件の一意な組み合わせと、そのときのアクションとを記載したデシジョンテーブルで整理する。実行可能な条件の組み合わせを含む列を、全てテストケースで通す。結果に影響しない条件は“−”として列をまとめ、表を最小化する。条件が多い場合は、最小化したデシジョンテーブル又はリスクベースドアプローチで、確認する列の数を減らす。<!-- EV-018、EV-019、EV-020、EV-021、EV-022 -->

例えば、ゴーカートに乗るには小学校3年生以上かつ身長140 cm以上でなければならないという規則は、[表3](#table-3)のように整理する。小学校3年生以上でない場合は身長にかかわらず乗車できないため、身長の条件を“−”として二つの列を一つにまとめ、3列をそれぞれテストケースにする。<!-- EV-023 -->

<a id="table-3"></a>表3−ゴーカートの乗車条件のデシジョンテーブル

| 区分 | 条件又はアクション | 列1 | 列2 | 列3 |
| --- | --- | --- | --- | --- |
| 条件 | 小学校3年生以上である | T | T | F |
| 条件 | 身長140 cm以上である | T | F | − |
| アクション | 乗車を許可する | X | − | − |

注記 Tは条件を満たす、Fは条件を満たさない、条件の行の“−”は条件の値が結果に影響しない、Xはアクションが発生する、アクションの行の“−”はアクションが発生しないことを表す。<!-- EV-024、EV-025、EV-026、EV-027、EV-028、EV-029、EV-030 -->

### 4.5 状態遷移は禁止された遷移も検証する

状態によって許可される操作や結果が変わる場合は、状態、操作、遷移先を基準にケースを選ぶ。許可された遷移が成立することに加えて、禁止された遷移が拒否されることも検証する。

### 4.6 フォールトインジェクションテストで異常時の振る舞いを確かめる

依存先のタイムアウト、接続の切断、不正な応答、資源の枯渇のような故障をStubなどで意図的に発生させ（フォールトインジェクションテスト）、対象がエラーの通知、再試行、処理の中止、安全な状態への移行のような定められた振る舞いをとることを検証することが望ましい。正常に応答する依存先だけで検証すると、故障時に誤ったデータを書き込む、応答を返さないといった欠陥を見落とす。<!-- EV-031 -->

### 4.7 処理の間で受け渡す値を検証する

組み合わせた処理の間や外部との間で値を受け渡す箇所では、範囲の端の値、単位、精度、欠落した値が受け手で意図どおりに扱われることを、組み合わせた結果として検証することが望ましい。それぞれの処理を単独で検証しても、送り手と受け手で値の解釈が食い違う欠陥は見つからない。

### 4.8 機能の間の依存から影響を洗い出す

ある機能が別の機能の状態や出力を使う場合は、その依存を整理し、一方の機能の異常や設定の変更が他方へ与える影響をケースへ加えることが望ましい。機能ごとに検証するだけでは、機能の間の相互作用で起きる欠陥を見落とす。

### 4.9 実際の利用の流れからケースを導く

個々の機能の仕様に加えて、利用者が実際に行う操作の流れと、長時間の稼働、再起動、データの蓄積のような運用の条件からもケースを導くことが望ましい。機能の仕様から導いたケースだけでは、運用を続けたときに初めて現れる欠陥を見落とす。

### 4.10 カバレッジはテストの不足を見つけるために使う

分岐や条件のカバレッジは、要求された振る舞いから作ったテストで届いていない箇所を探すために使う。カバレッジ率は実行された箇所を示すだけで、期待する振る舞いを確認したことは示さないため、テストが十分であることの根拠にしない。

ユニットテストでは、テスト対象のリスクに応じて、ステートメント、デシジョン（ブランチ）又はMC/DCのうち一つの基準を選んで測ることが望ましい。判定に複数の条件を含むコードでは、MC/DCを選ぶと、デシジョンだけでは気づけない判定の中の一部の条件の検証漏れに気づける。判定に複数の条件を含まないコードでMC/DCを選ぶことは無駄である。統合テストでは、全ての関数を少なくとも一度は呼び出したかを測ることが望ましい。<!-- EV-032、EV-033、EV-034、EV-035、EV-036 -->

命令や分岐がテストで実行されない箇所を見つけた場合は、ケースを加えるだけでなく、仕様にない不要なコードではないかも確かめることが望ましい。仕様に対応しないコードは、テストされないまま意図しない振る舞いを生む。

## 5 検証の方針

### 5.1 実装の手順ではなく期待する振る舞いを検証する

実装の手順を書き写したテストは、本番コードを変更するだけで失敗する一方で、変更前後のどちらについても正しさを確認できない。欠陥を見つけないまま保守の手間だけを増やすため、検証するのは対象に期待する振る舞いだけにする。

### 5.2 観測できる結果があるときは状態を検証する

戻り値、対象や協力先の状態、永続化された内容など、処理の後に観測できるものが検証する結果である。呼び出しの検証は対象が正しく動いたことまでは示さないのに対し、状態の検証は結果そのものを確認するため、同じ振る舞いを保ったまま内部構造を変更してもテストを維持できる。

### 5.3 状態で確認できない場合にインタラクションを検証する

検証するのは、呼び出し先、引数、回数、順序など、正しさに関わるやり取りである。該当するのは次の場合である。

状態で確認できない場合にインタラクションを検証するは、[表4](#table-4)による。

<a id="table-4"></a>表4−状態で確認できない場合にインタラクションを検証する

| 場合 | 例 |
| --- | --- |
| 実物やFakeを使えず、結果を状態として観測できない | メール送信、イベント発行、決済要求など、外部への作用が期待する振る舞いである処理 |
| 呼び出しの回数や順序の違いが望まない振る舞いを生む | 重複した送信、余分なディスク読み取り、順序の誤りによるデッドロック |
| 出力の内容だけでなく、その求め方が仕様に含まれる | 特定のアルゴリズムを使うことが仕様で決まっている処理 |
| 描画の詳細を分離したUIで、表示側への指示が対象の責務である | 画面を描画する部品へ表示内容を渡すPresenter、ViewModel、Controller |

応答時間のように達成すべき値だけが要求されている場合は、内部の呼び出しではなく、その値を満たしていることを検証する。

### 5.4 外部への作用は作用の内容まで検証する

呼び出しの有無だけでなく、宛先、内容、回数など、要件が定める作用の中身まで確認する。確認したいのは特定の関数が呼ばれたことではなく、要件どおりの作用が発生したことである。

### 5.5 同じ仕様を満たす別の実装と結果を比べる

設計モデル、置き換え前の実装、参照実装のように、同じ仕様を満たす別の実装がある場合は、同じ入力に対する両者の出力を比べることが望ましい。期待する結果を1件ずつ書き出せないほど多くの入力でも、出力の食い違いとして欠陥を見つけられる。

## 6 内部実装の呼び出し

### 6.1 観測できる結果があるときは内部実装の呼び出しを検証しない

内部で利用する関数や協力先の構成は、利用者から観測できない。呼び出しを検証すると、振る舞いを変えないリファクタリングでもテストが失敗する。

### 6.2 private関数は公開された振る舞いを通して検証する

公開された振る舞いから十分に検証できない場合は、テストの方法ではなく責務の分割を見直す。

## 7 Test Doubleの選び方

### 7.1 Test Doubleの選び方の要点

Test Doubleには、テストで果たす役割ごとに次の種類がある。

Test Doubleの選び方の要点は、[表5](#table-5)による。

<a id="table-5"></a>表5−Test Doubleの選び方の要点

| 種類 | 役割 |
| --- | --- |
| Dummy | 引数を埋めるためだけに渡し、処理では使用しない。 |
| Fake | 実物と同じ働きをする軽量な実装を持つが、本番では使えない近道を含む。 |
| Stub | テストで決めた値を返し、対象を目的の状態にする。 |
| Spy | Stubとして応答しながら、呼び出された内容を記録する。 |
| Mock | 期待する呼び出しをあらかじめ設定し、そのとおりに呼ばれたかを判定する。 |

### 7.2 実物を優先し、代わりはテストの目的で選ぶ

依存先には実物の実装を優先する。実物に近いほどテストは本番の動作を再現するため、対象が正しく動いていることを確かめられる。

実物を使えない場合は、依存先の振る舞いが結果に影響するならFakeを使い、特定の値、異常、応答の遅延など、実物やFakeでは作りにくい状況を再現するならStubを使う。

SpyとMockも依存先を置き換えるが、選ぶ理由は振る舞いの再現ではなく、やり取りの記録と判定にある。使うのは、インタラクションを検証する場合に限る。

### 7.3 独立して変更される依存先は契約テストで裏付ける

自分たちの変更とは別に更新される依存先をTest Doubleへ置き換える場合は、契約テストを設け、Test Doubleの応答が実物の契約と一致していることを定期的に確認する。依存先の変更にTest Doubleが追随できないと、テストは通るのに本番では動かない状態になる。<!-- EV-037 -->

## 8 tidy

プロジェクトの構成、方針及びドキュメントが整っていることは、テストレベルのテストとは別に、tidyで検査する。<!-- EV-038 -->

tidyでは、例えば、コードの書式、ファイル名、依存関係のライセンス、ソースツリーへ混入したバイナリ及びドキュメントの不足を検査する。<!-- EV-039 -->

tidyは、独立したプログラムとして作る場合は`tools/tidy/`に、テストフレームワークのテストとして作る場合は`tests/tidy/`に配置する。<!-- EV-040、EV-041 -->

tidyは、テストを実行するコマンドに`tidy`を指定し、`test tidy`の形で実行する。<!-- EV-042、EV-043 -->

例 Rustのコンパイラーでは、`./x test tidy`でtidyを実行する。<!-- EV-042 -->

## 参考文献

| 本書の章 | 参考文献 | 概要 |
| --- | --- | --- |
| 2章 | [ISO/IEC 25010:2023 - Systems and software engineering — Systems and software Quality Requirements and Evaluation (SQuaRE) — Product quality model](https://www.iso.org/standard/78176.html) | 製品が満たす品質特性を定義する。 |
| 3章 | [Test Organization - The Rust Programming Language](https://doc.rust-lang.org/book/ch11-03-test-organization.html) | Rustのunit tests及びintegration testsを説明する。 |
| 3章 | [Installation \| Playwright](https://playwright.dev/docs/intro) | end-to-endテストのフレームワークを示す。 |
| 3章 | [Testing Flutter apps](https://docs.flutter.dev/testing/overview) | Flutterアプリケーションのテストの種類を示す。 |
| 3章 | [airflow/contributing-docs/testing/integration_tests.rst at main · apache/airflow · GitHub](https://github.com/apache/airflow/blob/main/contributing-docs/testing/integration_tests.rst) | 外部サービスとの相互作用を確認するAirflowのintegration testsを説明する。 |
| 4章 | [ISO/IEC/IEEE 29119-4:2021 - Software and systems engineering — Software testing — Part 4: Test techniques](https://www.iso.org/standard/79430.html) | テスト設計技法を定義する。 |
| 2章<br>4章 | [Certified Tester Foundation Level (CTFL) v4.0 Overview](https://www.istqb.org/certifications/certified-tester-foundation-level/) | テスト技術者の基礎知識を示すシラバスを公開している。 |
| 5章<br>6章 | [Mocks Aren't Stubs](https://martinfowler.com/articles/mocksArentStubs.html) | 状態検証と振る舞い検証との違いを説明する。 |
| 5章 | [Google Testing Blog: Testing on the Toilet: Testing State vs. Testing Interactions](https://testing.googleblog.com/2013/03/testing-on-toilet-testing-state-vs.html) | 状態の検証を既定とする理由を示す。 |
| 2章 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch12.html) | 公開APIを利用者と同じ方法で呼び出すテストの考え方を示す。 |
| 5章<br>7章 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch13.html) | Test Doubleの使い方の指針を示す。 |
| 2章<br>6章 | [Google Testing Blog: Testing on the Toilet: Change-Detector Tests Considered Harmful](https://testing.googleblog.com/2015/01/testing-on-toilet-change-detector-tests.html) | 実装の写しになったテストが欠陥を捉えず、保守の費用だけを増やすことを示す。 |
| 5章 | [ISO 26262-6:2018 - Road vehicles — Functional safety — Part 6: Product development at the software level](https://www.iso.org/standard/68388.html) | モデルとコードのバックツーバックテストを含むソフトウェアの検証方法を示す。 |
| 7章 | [Test Double](https://martinfowler.com/bliki/TestDouble.html) | Test Doubleの種類を説明する。 |
| 1章<br>3章<br>4章 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) | テストと品質保証との関係、テストレベルの名称及び焦点、テストピラミッド並びにデシジョンテーブルテストを説明したJSTQBのシラバス。 |
| 3章<br>7章 | [ISTQB Glossary](https://glossary.istqb.org/ja_JP/search) | ソフトウェアテストの用語の定義を示したISTQBの用語集。日本語版はJSTQBが翻訳しており、CC BY 4.0で提供されている。 |
| 4章 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) | ホワイトボックスカバレッジの基準と選び方、及びフォールトインジェクションテストを含む信頼性テストを説明したJSTQBのシラバス。 |
| 4章 | [技術文書作成ガイドライン](../documentation/technical-document-guidelines.md) | 表の空欄の書き方を含む、技術文書の書き方の規則。 |
| 4章 | [デシジョンテーブル(決定表)とは｜概要・目的と作り方３ステップ\| Qbook](https://www.qbook.jp/column/663.html) | デシジョンテーブルの目的、作り方及び簡略化の方法を説明する、バルテスの記事。 |
| 8章 | [rust/src/tools/tidy/Readme.md at main · rust-lang/rust · GitHub](https://github.com/rust-lang/rust/blob/main/src/tools/tidy/Readme.md) | Rustプロジェクトの構成、方針及びドキュメントを検査するtidyの検査項目と実行方法を説明する。 |
| 8章 | [rust/src/tools/tidy at main · rust-lang/rust · GitHub](https://github.com/rust-lang/rust/tree/main/src/tools/tidy) | Rustのコンパイラーのtidyを、独立したプログラムとして配置している。 |
| 8章 | [rust-analyzer/lib/smol_str/tests/tidy.rs at master · rust-lang/rust-analyzer · GitHub](https://github.com/rust-lang/rust-analyzer/blob/master/lib/smol_str/tests/tidy.rs) | smol_strのtidyを、テストのフォルダに配置している。 |
| 8章 | [rust-analyzer/docs/book/src/contributing/architecture.md at master · rust-lang/rust-analyzer · GitHub](https://github.com/rust-lang/rust-analyzer/blob/master/docs/book/src/contributing/architecture.md) | rust-analyzerでは、書式の検査及びtidyを`cargo test`で実行することを説明する。 |

<!--
根拠表

根拠IDは、本文の文末及び表の行末に記載したIDに対応する。箇条書きの項目は“／”で区切って示す。英語の資料は、英語の原文を引用する。

| 根拠ID | 資料 | 引用 |
| --- | --- | --- |
| EV-001 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 1.2.2 | 「テスト」と「品質保証」（QA）という用語を同じように使う人が多くいる。しかし、テストと品質保証は同じではない。テストは品質コントロール（QC）の形式の 1 つである。 |
| EV-002 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 1.2.2 | QA は、プロセスの実装と改善に焦点を当てた、プロセス指向の予防的アプローチである。 |
| EV-003 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 1.2.2 | QC は、適切な品質の達成を支援する活動に焦点を当てた、プロダクト指向の是正アプローチである。テストは品質コントロールの主要な形式であり、その他に形式的手法（モデル検査や定理証明）、シミュレーション、プロトタイピングなどがある。 |
| EV-004 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 5.1.6 | また、ユニット（コンポーネント）テスト、統合（コンポーネント統合）テスト、エンドツーエンドテストを定義する一般的なモデルもある。 |
| EV-005 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 5.1.6 | レイヤーが高いほど、テストの粒度が粗くなり、テストの分離が少なくなり、テスト実行時間は遅くなる。最下位レイヤーのテストは、小さく、分離され、速く、機能の一部をチェックするため、通常、妥当なカバレッジを達成するためには多くのテストが必要となる。 |
| EV-006 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 2.2.1 | コンポーネントテスト（ユニットテストとも呼ばれる）は、コンポーネントを単独でテストすることに焦点を当てる。 |
| EV-007 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 2.2.1 | コンポーネント統合テスト（ユニット統合テストとも呼ばれる）は、コンポーネント間のインターフェース、および相互処理に焦点を当てる。 |
| EV-008 | [ISTQB Glossary](https://glossary.istqb.org/ja_JP/search?term=%E7%B5%B1%E5%90%88%E3%83%86%E3%82%B9%E3%83%88&exact_matches_first=true) “統合テスト” | 統合テスト（integration testing）：コンポーネント間、またはシステム間の相互作用に焦点を当てたテストレベル。／コンポーネント統合テスト：複数コンポーネントの統合テスト。／システム統合テスト：複数システムの統合テスト。 |
| EV-009 | [Test Organization - The Rust Programming Language](https://doc.rust-lang.org/book/ch11-03-test-organization.html) “Test Organization” | Unit tests are small and more focused, testing one module in isolation at a time, and can test private interfaces. |
| EV-010 | [Test Organization - The Rust Programming Language](https://doc.rust-lang.org/book/ch11-03-test-organization.html) “Test Organization” | Integration tests are entirely external to your library and use your code in the same way any other external code would, using only the public interface and potentially exercising multiple modules per test. |
| EV-011 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 2.2.1 | システムテストは、多くの場合、エンドツーエンドのタスクに対する機能テストや品質特性に対する非機能テストといったシステムやプロダクト全体の振る舞いや能力の全般に焦点を当てる。 |
| EV-012 | [Installation \| Playwright](https://playwright.dev/docs/intro) “Introduction” | Playwright Test is an end-to-end test framework for modern web apps. |
| EV-013 | [Testing Flutter apps](https://docs.flutter.dev/testing/overview) | An integration test tests a complete app or a large part of an app. |
| EV-014 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 2.2.1 | システム統合テストは、テスト対象システムと他のシステム、外部サービスとのインターフェースのテストに焦点を当てる。 |
| EV-015 | [airflow/contributing-docs/testing/integration_tests.rst at main · apache/airflow · GitHub](https://github.com/apache/airflow/blob/main/contributing-docs/testing/integration_tests.rst) “Airflow Integration Tests” | Integration tests in Airflow check the interactions between Airflow components and external services that could run as separate Docker containers, without connecting to an external API on the internet.／The integration tests are all stored in the tests/integration folder |
| EV-016 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 2.2.1 | 受け入れテストは、妥当性確認と、デプロイの準備ができていることの実証に焦点を当てる。これは、システムがユーザーのビジネスニーズを満たしていることを意味する。 |
| EV-017 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 2.2.1 | 受け入れテストの主な形式としては、ユーザー受け入れテスト(UAT)、運用受け入れテスト、契約、および規制による受け入れテスト、アルファテストおよびベータテストがある。 |
| EV-018 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.3 | 条件とアクションは表の行となる。各列は、条件の一意な組み合わせを定義する判定のルールと、関連するアクションに対応する。 |
| EV-019 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.3 | デシジョンテーブルは、条件のさまざまな組み合わせがどのようにさまざまな結果をもたらすかを仕様化しているシステム要件の実装をテストするために使用する。 |
| EV-020 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.3 | デシジョンテーブルテストでは、カバレッジアイテムは、実行可能な条件の組み合わせを含む列である。カバレッジを 100%にするために、この技法では、テストケースはこれらの列をすべて通過する必要がある。 |
| EV-021 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.3 | 実行不可能な条件の組み合わせを含む列を削除することで、表を簡略化することができる。また、いくつかの条件が結果に影響しない列を 1 つの列に統合することで、表を最小化することができる。 |
| EV-022 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.3 | このような場合、確認する必要のあるルールの数を減らすために、最小化したデシジョンテーブルやリスクベースドアプローチを使用することがある。 |
| EV-023 | [デシジョンテーブル(決定表)とは｜概要・目的と作り方３ステップ\| Qbook](https://www.qbook.jp/column/663.html) 3-2 | 例えば、ある遊園地ではゴーカートに乗るためには小学校3年生以上かつ身長140cm以上でなければならないという規則を設けているとします。／「小学校3年生以上」がN、「身長140cm以上」が「-」（Y/Nの意味）、「ゴーカート乗車」がNという1つのルールにまとめることができます。 |
| EV-024 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.3 | "T"（真）は、条件が満たされていることを意味する。 |
| EV-025 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.3 | "F"（偽）は、条件が満たされていないことを意味する。 |
| EV-026 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.3 | "-"は、その条件の値がアクションの結果に無関係であることを意味する。 |
| EV-027 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.3 | "X"は、そのアクションが発生すべきことを意味する。 |
| EV-028 | [デシジョンテーブル(決定表)とは｜概要・目的と作り方３ステップ\| Qbook](https://www.qbook.jp/column/663.html) 2 | X：その動作を行う ※YやT、1、○などと記述することもある／-：その動作を行わない ※N、F、0、空白などと記述することもある |
| EV-029 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.3 | その他の表記を使うこともある。 |
| EV-030 | [技術文書作成ガイドライン](../documentation/technical-document-guidelines.md#16-表) 16 | 表の一部に空欄がある場合は、“−”を入れる。 |
| EV-031 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 4.4.4 | フォールトインジェクションテストは、システムの環境における欠陥（例えば、電源の故障、形式が正しくない入力メッセージ、プロセスやサービスが利用できない、ファイルが見つからない、メモリが利用できない）、及び、システム自体の欠陥（例えば、宇宙線によるビットの反転、設計不良、コーディング不良）が存在する場合のシステムの堅牢性をテストするものである。 |
| EV-032 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 2.8 | テスト対象に対して要求されるホワイトボックスカバレッジを指定する場合、カバレッジ基準を 1 つだけ指定することが必要となる。（例えば、100%のステートメントカバレッジと 100%の MC/DC の両方を要求する必要はない）。 |
| EV-033 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 2.8 | どのホワイトボックステスト技法を使用するかの選択は、一般的にテスト対象の性質とその認識されるリスクに基づく。 |
| EV-034 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 2.4 | この技法は、複数の条件を含む判定がある場合に、ステートメントカバレッジやデシジョンカバレッジよりも強いレベルのカバレッジを提供する。／故障が大惨事を引き起こす可能性のあるソフトウェアをテストするときに使われる。 |
| EV-035 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 2.8.1 | コーディングスタイル - 判定の中に複数条件がないようなコードの書き方であれば、MC/DCや複数条件カバレッジなどのホワイトボックスカバレッジレベルを要件とするのは無駄である |
| EV-036 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 2.7 | より徹底した API テストは、呼び出し可能なエンティティが少なくとも一度は確認できること、または可能なすべての関数を少なくとも一度は呼び出すことができることを確認する。 |
| EV-037 | [ISTQB Glossary](https://glossary.istqb.org/ja_JP/search?term=%E5%A5%91%E7%B4%84&exact_matches_first=true) “契約” | 契約テスト（contract testing）：統合テストの一種。インターフェースが契約における定義どおりに使用されることを検証する。 |
| EV-038 | [rust/src/tools/tidy/Readme.md at main · rust-lang/rust · GitHub](https://github.com/rust-lang/rust/blob/main/src/tools/tidy/Readme.md) Tidy | Tidy is the Rust project's custom internal linter and a crucial part of our testing and continuous integration (CI) infrastructure. It is designed to enforce a consistent style and formatting across the entire codebase, but its role extends beyond simple linting. Tidy also helps with infrastructure, policy, and documentation, ensuring the project remains organized, functional, and... tidy. |
| EV-039 | [rust/src/tools/tidy/Readme.md at main · rust-lang/rust · GitHub](https://github.com/rust-lang/rust/blob/main/src/tools/tidy/Readme.md) Tidy Checks | `style`: Check to enforce various stylistic guidelines on the Rust codebase.／`filenames`: Check to prevent invalid characters in file names.／`bins`: Prevent stray binaries from being checked into the source tree.／`deps` / `extdeps`: Check for valid licenses and sources for external dependencies.／`error_codes`: Check to ensure error codes are properly documented and tested. |
| EV-040 | [rust/src/tools/tidy at main · rust-lang/rust · GitHub](https://github.com/rust-lang/rust/tree/main/src/tools/tidy) | `src/tools/tidy` |
| EV-041 | [rust-analyzer/lib/smol_str/tests/tidy.rs at master · rust-lang/rust-analyzer · GitHub](https://github.com/rust-lang/rust-analyzer/blob/master/lib/smol_str/tests/tidy.rs) | `lib/smol_str/tests/tidy.rs` |
| EV-042 | [rust/src/tools/tidy/Readme.md at main · rust-lang/rust · GitHub](https://github.com/rust-lang/rust/blob/main/src/tools/tidy/Readme.md) Tidy Checks | `./x test tidy` |
| EV-043 | [rust-analyzer/docs/book/src/contributing/architecture.md at master · rust-lang/rust-analyzer · GitHub](https://github.com/rust-lang/rust-analyzer/blob/master/docs/book/src/contributing/architecture.md) Testing | There's no additional checks in CI, formatting and tidy tests are run with `cargo test`. |
-->
