# テストガイドライン

## 1 はじめに

### 1.1 目的

本書は、テストによるソフトウェアの品質の安定化を目的とする。

### 1.2 適用範囲

本書は、テスト対象、テストケースの選定方法及び検証内容を規定する。本書は、[ソフトウェア設計ガイドライン](software-design-guidelines.md)を前提とする。

### 1.3 用語及び定義

本書で用いる主な用語及び定義は、[テスト文書作成ガイドライン](../documentation/test-documentation-guidelines.md#13-用語及び定義)の表1による。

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

テストは、ユニットテスト、ユニット統合テスト、システムテスト、システム統合テスト及び受け入れテストのテストレベルに分ける。上位のテストレベルほど、テストの粒度が粗く、テストの分離が少なく、テストの実行時間が長いため、同じ振る舞いは、確認できる最も下位のテストレベルで検証する。<!-- EV-001、EV-002 -->

テストレベルは、[表2](#table-2)による。括弧内は、JSTQB Foundation Levelシラバスが示す名称である。ユニット統合テスト及びシステム統合テストをまとめて、統合テストという。<!-- EV-003、EV-004、EV-005 -->

<a id="table-2"></a>表2−テストレベル

| テストレベル | 担当する範囲 | 呼び方の例 |
| --- | --- | --- |
| ユニットテスト（コンポーネントテスト） | コンポーネントを単独でテストする。 | unit<!-- EV-003、EV-006 --> |
| ユニット統合テスト（コンポーネント統合テスト） | コンポーネント間のインターフェース及び相互処理をテストする。 | integration<!-- EV-004、EV-007 --> |
| システムテスト | システム全体の振る舞い及び能力をテストする。エンドツーエンドのタスクに対する機能テスト及び品質特性に対する非機能テストを含む。 | e2e<!-- EV-008、EV-009 --> |
| システム統合テスト | テスト対象のシステムと、他のシステム及び外部サービスとのインターフェースをテストする。 | integration<!-- EV-010、EV-011 --> |
| 受け入れテスト | 妥当性確認と、デプロイの準備ができていることの実証をする。システムがユーザーのビジネスニーズを満たしていることを確認する。 | UAT、アルファテスト、ベータテスト<!-- EV-012、EV-013 --> |

## 4 テストケースの設計

### 4.1 テストモデルからテストケースを導く

テストケースは、次の順序で導く。

a) テストベースを分析し、テストモデルを作成する。<!-- EV-014 -->

b) テストモデルとカバレッジ基準とから、カバレッジアイテムを識別する。<!-- EV-015 -->

c) カバレッジアイテムを通すように、テストケースの入力及び期待結果を決定する。<!-- EV-015 -->

### 4.2 テスト技法を選ぶ

テスト技法は、テストベースの特徴に合わせて選ぶ。テスト技法の選択の目安を[表3](#table-3)に示す。

<a id="table-3"></a>表3−テスト技法の選択の目安

| テストベースの特徴 | テスト技法 | テストモデル |
| --- | --- | --- |
| 入力、出力、内部値などのデータがパーティションに分かれる | 同値分割法 | 同値パーティション<!-- EV-016、EV-017 --> |
| 順序性のあるパーティションに境界がある | 境界値分析 | 同値パーティションの境界値<!-- EV-018 --> |
| 条件の組合せによって結果が決まる | デシジョンテーブルテスト | デシジョンテーブル<!-- EV-019 --> |
| 状態及び遷移によって振る舞いが決まる | 状態遷移テスト | 状態遷移図及び状態表<!-- EV-020、EV-021 --> |
| パラメーター値の組合せによって故障が起こり得る | ペアワイズテスト | 因子水準表<!-- EV-022、EV-023 --> |
| 現実的なシナリオの中での振る舞いを評価する | シナリオベースドテスト | ユースケース又はアクティビティ図<!-- EV-024、EV-025 --> |
| 仕様がほとんどない若しくは不十分である、又はテストのスケジュールに余裕がない | 探索的テスト | テストチャーター<!-- EV-026、EV-027 --> |

### 4.3 同値分割法

テスト対象が同等に処理すると想定できるデータの集合（同値パーティション）に、データを分割する。同値パーティションは、入力、出力、構成アイテム、内部値、時間関連の値、インタフェースパラメーターなど、テスト対象に関連するあらゆるデータについて識別できる。同値パーティションは、互いに重ならない、空でない集合とする。<!-- EV-016、EV-017、EV-028 -->

有効な値の集合を有効パーティション、無効な値の集合を無効パーティションとして区別する。有効な値は、テスト対象が処理すべき値、又は仕様で処理が定義されている値である。無効な値は、テスト対象が無視又は拒絶すべき値、又は仕様で処理が定義されていない値である。<!-- EV-029、EV-030 -->

同値分割法のカバレッジアイテムは、同値パーティションである。無効パーティションを含む全ての同値パーティションを、少なくとも1回は通す。<!-- EV-031 -->

複数の入力項目がある場合は、各入力項目の各パーティションを少なくとも1回は通す（イーチチョイスカバレッジ）。<!-- EV-032 -->

### 4.4 境界値分析

境界値分析は、順序性のある同値パーティションの境界を対象にする。一つのパーティションの最小値と最大値とが、その境界値となる。<!-- EV-018、EV-033 -->

境界値分析には、2値BVAと3値BVAとがある。2値BVAでは、境界値と、隣接するパーティションに属する最も近い隣接値との二つをカバレッジアイテムとする。3値BVAでは、境界値とその両方の隣接値との三つをカバレッジアイテムとする。どちらを使用するかは、テスト計画書のテスト技法及びカバレッジ基準に記載する。<!-- EV-034、EV-035 -->

例 パスワードの文字数が4文字以上15文字以下である場合、2値BVAのカバレッジアイテムを[表4](#table-4)のように記載する。<!-- EV-036、EV-034 -->

<a id="table-4"></a>表4−2値BVAのカバレッジアイテムの例

| 文字数 | 同値パーティション |
| --- | --- |
| 3 | 無効パーティション（0文字以上3文字以下） |
| 4 | 有効パーティション（4文字以上15文字以下） |
| 15 | 有効パーティション（4文字以上15文字以下） |
| 16 | 無効パーティション（16文字以上） |

### 4.5 デシジョンテーブルテスト

#### 4.5.1 デシジョンテーブルの構成

デシジョンテーブルは、条件とアクションとを行とし、各列に条件の一意な組合せと、そのときのアクションとを記載する。デシジョンテーブルで用いる記号は、[表5](#table-5)による。<!-- EV-037 -->

<a id="table-5"></a>表5−デシジョンテーブルの記号

| 記号 | 記載する行 | 意味 |
| --- | --- | --- |
| T | 条件 | 条件が満たされている。<!-- EV-038 --> |
| F | 条件 | 条件が満たされていない。<!-- EV-039 --> |
| − | 条件 | 条件の値がアクションの結果に無関係である。<!-- EV-040 --> |
| N/A | 条件 | その列では、条件が実行不可能である。<!-- EV-041 --> |
| X | アクション | アクションが発生すべきである。<!-- EV-042 --> |
| − | アクション | アクションが発生すべきではない。<!-- EV-043、EV-044、EV-045、EV-046 --> |

条件及びアクションの値には、範囲のある数値、同値パーティションなどの複数の値を使用してもよい。<!-- EV-047 -->

例 タクシーの料金が、月曜日から金曜日の7:00から21:59までは通常料金、それ以外の曜日及び時間帯は割増料金である場合、[表6](#table-6)のように記載する。平日でない場合は時間帯にかかわらず割増料金になるため、時間帯の条件を“−”として列をまとめる。<!-- EV-048、EV-049 -->

<a id="table-6"></a>表6−デシジョンテーブルの例

| 区分 | 条件又はアクション | 列1 | 列2 | 列3 |
| --- | --- | --- | --- | --- |
| 条件 | 月曜日から金曜日である | T | T | F |
| 条件 | 7:00から21:59までである | T | F | − |
| アクション | 通常料金を適用する | X | − | − |
| アクション | 割増料金を適用する | − | X | X |

注記 T、F、−及びXの意味は、[表5](#table-5)による。

デシジョンテーブルテストのカバレッジアイテムは、実行可能な条件の組合せを含む列である。全ての実行可能な列を、テストケースで通す。テストケースへ展開する際は、条件を事前条件又は入力に、アクションを期待結果に記載する。<!-- EV-050 -->

#### 4.5.2 表の簡略化

実行不可能な条件の組合せを含む列は、削除する。一部の条件が結果に影響しない列は、一つの列にまとめる。<!-- EV-049 -->

条件が多い場合は、最小化したデシジョンテーブル又はリスクベースドアプローチによって、確認する列の数を減らす。<!-- EV-051 -->

### 4.6 状態遷移テスト

#### 4.6.1 状態遷移図及び状態表

状態によって振る舞いが変化する対象は、状態遷移図と状態表とで整理する。状態遷移図は、取り得る状態と有効な遷移とを示す。遷移には、“イベント［ガード条件］／アクション”の形でラベルを付ける。状態表は、行を状態、列をイベント（ガード条件がある場合はそれを含む）とし、セルに遷移後の状態及びアクションを記載する。状態表では、無効な遷移を“−”で表す。状態が遷移することだけでなく、状態が遷移しないことも期待結果に記載する。<!-- EV-020、EV-052、EV-021、EV-053、EV-046、EV-054 -->

例 リモコンの電源ボタンで電源のON及びOFFが切り替わり、一定時間が経つと電源がOFFになるテレビの状態表を、[表7](#table-7)のように記載する。電源がOFFの状態で一定時間が経っても、状態は遷移しない。<!-- EV-055 -->

<a id="table-7"></a>表7−状態表の例

| 状態 | 電源ボタンの押下 | 一定時間の経過 |
| --- | --- | --- |
| OFF | ON | − |
| ON | OFF | OFF |

注記 セルには遷移後の状態を記載し、“−”は無効な遷移を表す。

許可された遷移が成立することに加えて、禁止された遷移が拒否されることも検証する。

#### 4.6.2 カバレッジ基準

状態遷移テストのカバレッジ基準は、[表8](#table-8)から選ぶ。どの基準を満たすかは、テストアイテムのリスクに応じてテスト計画書で決定する。<!-- EV-056 -->

<a id="table-8"></a>表8−状態遷移テストのカバレッジ基準

| カバレッジ基準 | カバレッジアイテム | 特徴 |
| --- | --- | --- |
| 全状態カバレッジ | 状態| 全ての遷移を通さなくても達成できるため、有効遷移カバレッジより弱い。<!-- EV-057、EV-058 --> |
| 有効遷移カバレッジ（0スイッチカバレッジ） | 単一の有効な遷移| 最も広く使用されている。<!-- EV-059、EV-060 --> |
| 全遷移カバレッジ | 状態表に示される全ての遷移。無効な遷移を含む。| ミッションクリティカル及びセーフティクリティカルなソフトウェアでは、最低要件とすべきである。<!-- EV-061、EV-062 --> |
| 1スイッチカバレッジ | 一つの状態における入出遷移のペア| 0スイッチカバレッジとともに、実際に頻繁に使用される。2スイッチ以上は、イベントの予期しないシーケンスによって故障が起こるリスクが高い場合に限って使用する。<!-- EV-063、EV-064 --> |

全遷移カバレッジでは、無効な遷移を1件のテストケースで一つだけ確認する。ある欠陥が別の欠陥の検出を妨げる欠陥のマスキングを避けるためである。<!-- EV-065 -->

1件のテストケースは、状態間の複数の遷移を通してもよい。<!-- EV-066 -->

### 4.7 ペアワイズテスト

#### 4.7.1 因子水準表

パラメーター値の特定の組合せから故障が発生し得る対象は、組合せテストを行う。組合せテストでは、テスト対象の条件（因子）と、その取り得る値（水準）とを因子水準表にまとめる。<!-- EV-022、EV-023 -->

因子には、構成パラメーター及び入力データを使用する。多くの値を持つ因子の水準は、同値分割法及び境界値分析で選ぶ。<!-- EV-067、EV-068、EV-069 -->

#### 4.7.2 組合せ表の作成

ペアワイズテストでは、任意の二つの因子の水準の組合せを全て含める組合せ表を作成する。カバレッジアイテムは、任意の二つの因子の水準の組合せである。<!-- EV-070、EV-071 -->

例 映画館のチケットの料金を、因子“性別”“年齢”“曜日”“会員登録”の各2水準で確認する場合、ペアワイズテストの組合せ表は[表9](#table-9)の5件になる。全ての組合せの16件に比べて件数が減るが、三つ以上の因子の組合せの一部は含まれない。<!-- EV-072、EV-073、EV-074 -->

<a id="table-9"></a>表9−ペアワイズテストの組合せ表の例

| テストケース | 性別 | 年齢 | 曜日 | 会員登録 |
| --- | --- | --- | --- | --- |
| 1 | 男性 | 中学生以下 | レディースデー（水曜日） | 登録済 |
| 2 | 男性 | 大人（16歳以上） | レディースデー以外 | 未登録 |
| 3 | 女性 | 中学生以下 | レディースデー以外 | 未登録 |
| 4 | 女性 | 大人（16歳以上） | レディースデー（水曜日） | 未登録 |
| 5 | 女性 | 大人（16歳以上） | レディースデー以外 | 登録済 |

組合せ表の作成方法は、[表10](#table-10)から選ぶ。どの方法を採用するかは、テストに使用できる工数及び求められるテストの品質によって決定する。<!-- EV-075 -->

<a id="table-10"></a>表10−組合せ表の作成方法

| 作成方法 | 特徴 |
| --- | --- |
| 直交表 | ペアワイズテストより網羅性を高めやすいが、テストケースの数が増えやすく、表の作成が難しい。<!-- EV-076 --> |
| ペアワイズテスト（オールペア法） | 直交表よりテストケースの数を少なくしやすいが、三つ以上の因子の組合せの網羅度は直交表より低い。<!-- EV-074 --> |

組合せ表から、システムの仕様又は論理上あり得ない組合せ（禁則組合せ）を除く。除く際は、ほかの組合せで二つの因子の組合せを網羅できるかを確認する。<!-- EV-077 -->

### 4.8 シナリオベースドテスト

シナリオベースドテストは、現実的なシナリオの中でテストアイテムの振る舞いを評価するテストである。システムテスト及び受け入れテストで実施することが多い。<!-- EV-024、EV-078 -->

#### 4.8.1 ユースケース

シナリオベースドテストのテストモデルには、ユースケース又はアクティビティ図を使用する。ユースケースは、ユーザーとシステムとの間、又はシステム間の相互作用を表す、アクションの記述である。ユースケースには、[表11](#table-11)の要素を記載する。<!-- EV-025、EV-079 -->

<a id="table-11"></a>表11−ユースケースの要素

| 要素 | 明確にする内容 |
| --- | --- |
| アクター | テスト対象のシステムとやり取りするユーザー又はシステム<!-- EV-080 --> |
| 事前条件 | ユースケースを実行する前に満たしておくべき条件<!-- EV-081 --> |
| メインシナリオ | ユーザーの視点から特定のゴールの達成につながる、典型的で期待される一連のアクション。ユースケースは一つのメインシナリオだけをもつ。<!-- EV-082 --> |
| 代替シナリオ | メインシナリオ以外の一連のアクションで、最終的にメインシナリオのゴールの達成につながるもの<!-- EV-083 --> |
| 例外 | 予期せぬアクションにより、メインシナリオのゴールを達成できない一連のアクション<!-- EV-084 --> |
| 事後条件 | ユースケースを実行した後に満たすべき条件<!-- EV-085 --> |

ユースケースには、ユーザー及び連携する外部のシステムを含めた一連の流れが分かるように、フロー図などの図を添える。<!-- EV-086 -->

#### 4.8.2 シナリオの決定

ユースケースから、テストするシナリオを、時系列及び条件に着目して洗い出す。シナリオはカバレッジアイテムであり、シナリオを通すテストケースを、リスクに基づく優先順位に従って設計する。カバレッジは、実行したシナリオの数を、識別した全てのシナリオの数で割って測定する。<!-- EV-087、EV-088、EV-089 -->

### 4.9 誤りやすい入力を加える

仕様から導いたケースに加えて、空の値、null、重複した値、桁あふれする値、過去に欠陥が見つかった入力のように、誤りやすいと分かっている入力をケースへ加えることが望ましい。これらの入力は仕様に明記されないことが多く、仕様から導いたケースだけでは漏れやすい。

### 4.10 フォールトインジェクションテストで異常時の振る舞いを確かめる

依存先のタイムアウト、接続の切断、不正な応答、資源の枯渇のような故障をStubなどで意図的に発生させ（フォールトインジェクションテスト）、対象がエラーの通知、再試行、処理の中止、安全な状態への移行のような定められた振る舞いをとることを検証することが望ましい。<!-- EV-090 -->

### 4.11 処理の間で受け渡す値を検証する

組み合わせた処理の間や外部との間で値を受け渡す箇所では、範囲の端の値、単位、精度、欠落した値が受け手で意図どおりに扱われることを、組み合わせた結果として検証することが望ましい。

### 4.12 機能の間の依存から影響を洗い出す

ある機能が別の機能の状態や出力を使う場合は、その依存を整理し、一方の機能の異常や設定の変更が他方へ与える影響をケースへ加えることが望ましい。

### 4.13 実際の利用の流れからケースを導く

個々の機能の仕様に加えて、利用者が実際に行う操作の流れと、長時間の稼働、再起動、データの蓄積のような運用の条件からもケースを導くことが望ましい。

### 4.14 カバレッジ基準

分岐や条件のカバレッジは、要求された振る舞いから作ったテストで届いていない箇所を探すために使う。カバレッジ率は実行された箇所を示すだけで、期待する振る舞いを確認したことは示さないため、テストが十分であることの根拠にしない。

テスト技法ごとに、満たすカバレッジ基準を一つだけ決定する。上位のカバレッジ基準は下位のカバレッジ基準を包含するためである。例えば、全遷移カバレッジは有効遷移カバレッジ及び全状態カバレッジを、3値境界値分析（3値BVA）は2値境界値分析（2値BVA）より厳密なカバレッジを保証する。カバレッジは、テストケースが通したカバレッジアイテムの数を、識別したカバレッジアイテムの総数で割った値で測定し、パーセンテージで表す。<!-- EV-091、EV-092、EV-093、EV-094 -->

カバレッジ基準は、テスト対象とその認識されるリスクに基づいて選ぶ。システムの部分ごとにリスクへの影響が異なるため、部分ごとに異なる基準を定めてもよい。<!-- EV-095、EV-056、EV-096 -->

ブラックボックステスト技法でテストケースを作成して実行した後に、ホワイトボックスカバレッジを測定する。<!-- EV-097 -->

ホワイトボックスカバレッジの基準は、[表12](#table-12)から一つだけ選び、100 %で指定する。実行不可能なカバレッジアイテムは、計算から除く。<!-- EV-091、EV-098 -->

<a id="table-12"></a>表12−ホワイトボックスカバレッジの基準

| カバレッジ基準 | 包含する基準 | 選ぶ場面 |
| --- | --- | --- |
| ステートメントカバレッジ | − | テストする全てのコードで最低限考慮する。<!-- EV-099 --> |
| デシジョンカバレッジ（ブランチカバレッジ） | ステートメントカバレッジ | テストするコードが重要又はクリティカルである。<!-- EV-100、EV-101 --> |
| MC/DC（改良条件判定カバレッジ） | デシジョンカバレッジ及びブランチカバレッジ | 判定が複数の条件を含み、故障が重大な損害を引き起こす可能性がある。判定に複数の条件を含まないコードでは選ばない。<!-- EV-100、EV-102、EV-103 --> |
| 複合条件カバレッジ | MC/DC | リスクの高いソフトウェア、又は長時間確実に動作することが求められる組込みソフトウェアである。<!-- EV-100、EV-104 --> |

統合テストでは、全ての関数を少なくとも一度は呼び出したかを測ることが望ましい。<!-- EV-105 -->

命令や分岐がテストで実行されない箇所を見つけた場合は、ケースを加えるだけでなく、仕様にない不要なコードではないかも確かめることが望ましい。仕様に対応しないコードは、テストされないまま意図しない振る舞いを生む。

## 5 検証の方針

### 5.1 実装の手順ではなく期待する振る舞いを検証する

実装の手順を書き写したテストは、本番コードを変更するだけで失敗する一方で、変更前後のどちらについても正しさを確認できない。欠陥を見つけないまま保守の手間だけを増やすため、検証するのは対象に期待する振る舞いだけにする。

### 5.2 観測できる結果があるときは状態を検証する

戻り値、対象や協力先の状態、永続化された内容など、処理の後に観測できるものが検証する結果である。呼び出しの検証は対象が正しく動いたことまでは示さないのに対し、状態の検証は結果そのものを確認するため、同じ振る舞いを保ったまま内部構造を変更してもテストを維持できる。

### 5.3 状態で確認できない場合にインタラクションを検証する

検証するのは、呼び出し先、引数、回数、順序など、正しさに関わるやり取りである。該当するのは次の場合である。

状態で確認できない場合にインタラクションを検証するは、[表13](#table-13)による。

<a id="table-13"></a>表13−状態で確認できない場合にインタラクションを検証する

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

Test Doubleの選び方の要点は、[表14](#table-14)による。

<a id="table-14"></a>表14−Test Doubleの選び方の要点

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

自分たちの変更とは別に更新される依存先をTest Doubleへ置き換える場合は、契約テストを設け、Test Doubleの応答が実物の依存先の応答と一致していることを定期的に確認する。依存先の変更にTest Doubleが追随できないと、テストは通るのに本番では動かない状態になる。<!-- EV-106、EV-107、EV-108 -->

## 8 tidy

プロジェクトの構成、方針及びドキュメントが整っていることは、テストレベルのテストとは別に、tidyで検査する。<!-- EV-109 -->

tidyでは、例えば、コードの書式、ファイル名、依存関係のライセンス、ソースツリーへ混入したバイナリ及びドキュメントの不足を検査する。<!-- EV-110 -->

tidyの配置及び実行方法は、[リポジトリガイドライン](../development/repository-guidelines.md)の[表1](../development/repository-guidelines.md#table-1)による。

## 参考文献

| 本書の章 | 参考文献 | 概要 |
| --- | --- | --- |
| 4章 | [ユースケーステストとシナリオテストの違いとユースケースの記述方法\| Qbook](https://www.qbook.jp/column/722.html) | ユースケースの記載項目を説明する、バルテスの記事。 |
| 4章 | [シナリオテストとは？実施の目的やシナリオ作成の流れ・ポイントを解説\| Qbook](https://www.qbook.jp/column/1643.html) | シナリオテストの目的及びシナリオの作成手順を説明する、バルテスの記事。 |
| 4章 | [「状態遷移図」と「状態遷移表」とは？書き方やテストのポイントを解説\| Qbook](https://www.qbook.jp/column/629.html) | 状態遷移図及び状態遷移表の書き方と状態遷移テストのポイントを説明する、バルテスの記事。 |
| 4章 | [テスト技法「境界値分析」とは？境界値テスト3つの手順と注意点を解説\| Qbook](https://www.qbook.jp/column/646.html) | 境界値分析の手順と注意点を説明する、バルテスの記事。 |
| 4章 | [組合せテストとは？技法や手順と使いこなす4つのポイント\| Qbook](https://www.qbook.jp/column/662.html) | 組合せテストの技法、手順及び使いこなすポイントを説明する、バルテスの記事。<!-- EV-113 --> |
| 4章 | [JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01.pdf) | 組み合わせテスト、状態遷移テストのNスイッチカバレッジ及びシナリオベースドテストを含むテスト技法を扱う、JSTQBのシラバス。<!-- EV-112、EV-196、EV-114 --> |
| 2章 | [ISO/IEC 25010:2023 - Systems and software engineering — Systems and software Quality Requirements and Evaluation (SQuaRE) — Product quality model](https://www.iso.org/standard/78176.html) | 製品が満たす品質特性を定義する。 |
| 3章 | [Test Organization - The Rust Programming Language](https://doc.rust-lang.org/book/ch11-03-test-organization.html) | Rustのunit tests及びintegration testsを説明する。 |
| 3章 | [Installation \| Playwright](https://playwright.dev/docs/intro) | end-to-endテストのフレームワークを示す。 |
| 3章 | [airflow/contributing-docs/testing/integration_tests.rst at main · apache/airflow · GitHub](https://github.com/apache/airflow/blob/main/contributing-docs/testing/integration_tests.rst) | 外部サービスとの相互作用を確認するAirflowのintegration testsを説明する。 |
| 4章 | [ISO/IEC/IEEE 29119-4:2021 - Software and systems engineering — Software testing — Part 4: Test techniques](https://www.iso.org/standard/79430.html) | テスト設計技法を定義する。 |
| 2章<br>4章 | [Certified Tester Foundation Level (CTFL) v4.0 Overview](https://www.istqb.org/certifications/certified-tester-foundation-level/) | テスト技術者の基礎知識を示すシラバスを公開している。 |
| 5章<br>6章 | [Mocks Aren't Stubs](https://martinfowler.com/articles/mocksArentStubs.html) | 状態検証と振る舞い検証との違いを説明する。 |
| 5章 | [Google Testing Blog: Testing on the Toilet: Testing State vs. Testing Interactions](https://testing.googleblog.com/2013/03/testing-on-toilet-testing-state-vs.html) | 状態の検証を既定とする理由を示す。 |
| 2章 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch12.html) | 公開APIを利用者と同じ方法で呼び出すテストの考え方を示す。 |
| 5章<br>7章 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch13.html) | Test Doubleの使い方の指針を示す。 |
| 7章 | [Contract Test](https://martinfowler.com/bliki/ContractTest.html) | Test Doubleの応答が実物の外部サービスの応答と一致することを確かめる契約テストを説明する。 |
| 2章<br>6章 | [Google Testing Blog: Testing on the Toilet: Change-Detector Tests Considered Harmful](https://testing.googleblog.com/2015/01/testing-on-toilet-change-detector-tests.html) | 実装の写しになったテストが欠陥を捉えず、保守の費用だけを増やすことを示す。 |
| 5章 | [ISO 26262-6:2018 - Road vehicles — Functional safety — Part 6: Product development at the software level](https://www.iso.org/standard/68388.html) | モデルとコードのバックツーバックテストを含むソフトウェアの検証方法を示す。 |
| 7章 | [Test Double](https://martinfowler.com/bliki/TestDouble.html) | Test Doubleの種類を説明する。 |
| 3章<br>4章 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) | テストと品質保証との関係、テストレベルの名称及び焦点、テストピラミッド並びにデシジョンテーブルテストを説明したJSTQBのシラバス。 |
| 3章<br>4章<br>7章 | [ISTQB Glossary](https://glossary.istqb.org/ja_JP/search) | ソフトウェアテストの用語の定義を示したISTQBの用語集。日本語版はJSTQBが翻訳しており、CC BY 4.0で提供されている。 |
| 4章 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) | ホワイトボックスカバレッジの基準と選び方、及びフォールトインジェクションテストを含む信頼性テストを説明したJSTQBのシラバス。 |
| 4章 | [技術文書作成ガイドライン](../documentation/technical-document-guidelines.md) | 表の空欄の書き方を含む、技術文書の書き方の規則。 |
| 4章 | [デシジョンテーブル(決定表)とは｜概要・目的と作り方３ステップ\| Qbook](https://www.qbook.jp/column/663.html) | デシジョンテーブルの目的、作り方及び簡略化の方法を説明する、バルテスの記事。 |
| 8章 | [rust/src/tools/tidy/Readme.md at main · rust-lang/rust · GitHub](https://github.com/rust-lang/rust/blob/main/src/tools/tidy/Readme.md) | Rustプロジェクトの構成、方針及びドキュメントを検査するtidyの検査項目と実行方法を説明する。 |

<!--
根拠表

根拠IDは、本文の文末及び表の行末に記載したIDに対応する。箇条書きの項目は“／”で区切って示す。英語の資料は、英語の原文を引用する。

| 根拠ID | 資料 | 引用 |
| --- | --- | --- |
| EV-001 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 5.1.6 | また、ユニット（コンポーネント）テスト、統合（コンポーネント統合）テスト、エンドツーエンドテストを定義する一般的なモデルもある。 |
| EV-002 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 5.1.6 | レイヤーが高いほど、テストの粒度が粗くなり、テストの分離が少なくなり、テスト実行時間は遅くなる。最下位レイヤーのテストは、小さく、分離され、速く、機能の一部をチェックするため、通常、妥当なカバレッジを達成するためには多くのテストが必要となる。 |
| EV-003 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 2.2.1 | コンポーネントテスト（ユニットテストとも呼ばれる）は、コンポーネントを単独でテストすることに焦点を当てる。 |
| EV-004 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 2.2.1 | コンポーネント統合テスト（ユニット統合テストとも呼ばれる）は、コンポーネント間のインターフェース、および相互処理に焦点を当てる。 |
| EV-005 | [ISTQB Glossary](https://glossary.istqb.org/ja_JP/search?term=%E7%B5%B1%E5%90%88%E3%83%86%E3%82%B9%E3%83%88&exact_matches_first=true) “統合テスト” | 統合テスト（integration testing）：コンポーネント間、またはシステム間の相互作用に焦点を当てたテストレベル。／コンポーネント統合テスト：複数コンポーネントの統合テスト。／システム統合テスト：複数システムの統合テスト。 |
| EV-006 | [Test Organization - The Rust Programming Language](https://doc.rust-lang.org/book/ch11-03-test-organization.html) “Test Organization” | Unit tests are small and more focused, testing one module in isolation at a time, and can test private interfaces. |
| EV-007 | [Test Organization - The Rust Programming Language](https://doc.rust-lang.org/book/ch11-03-test-organization.html) “Test Organization” | Integration tests are entirely external to your library and use your code in the same way any other external code would, using only the public interface and potentially exercising multiple modules per test. |
| EV-008 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 2.2.1 | システムテストは、多くの場合、エンドツーエンドのタスクに対する機能テストや品質特性に対する非機能テストといったシステムやプロダクト全体の振る舞いや能力の全般に焦点を当てる。 |
| EV-009 | [Installation \| Playwright](https://playwright.dev/docs/intro) “Introduction” | Playwright Test is an end-to-end test framework for modern web apps. |
| EV-010 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 2.2.1 | システム統合テストは、テスト対象システムと他のシステム、外部サービスとのインターフェースのテストに焦点を当てる。 |
| EV-011 | [airflow/contributing-docs/testing/integration_tests.rst at main · apache/airflow · GitHub](https://github.com/apache/airflow/blob/main/contributing-docs/testing/integration_tests.rst) “Airflow Integration Tests” | Integration tests in Airflow check the interactions between Airflow components and external services that could run as separate Docker containers, without connecting to an external API on the internet.／The integration tests are all stored in the tests/integration folder |
| EV-012 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 2.2.1 | 受け入れテストは、妥当性確認と、デプロイの準備ができていることの実証に焦点を当てる。これは、システムがユーザーのビジネスニーズを満たしていることを意味する。 |
| EV-013 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 2.2.1 | 受け入れテストの主な形式としては、ユーザー受け入れテスト(UAT)、運用受け入れテスト、契約、および規制による受け入れテスト、アルファテストおよびベータテストがある。 |
| EV-014 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 1.4.1 | テスト分析は、テストベースを分析して、テスト可能なフィーチャーを識別し、関連するテスト条件を定義して優先順位を付けるとともに、関連するリスクとリスクレベルを分析することを含む |
| EV-015 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 1.4.1 | この活動には、多くの場合、テストケースの入力を指定するためのガイドとして機能するカバレッジアイテムの識別が含まれる。 |
| EV-016 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.1 | 同値分割法(EP)は、ある特定のパーティションのすべての要素がテスト対象によって同等に処理されることを想定して、データをパーティション（これを同値パーティションと呼ぶ）に分割する。 |
| EV-017 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.1 | 同値パーティションは、入力、出力、構成アイテム、内部値、時間関連の値、インターフェースパラメーターなど、テスト対象に関連するあらゆるデータ要素について識別できる。 |
| EV-018 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.2 | 境界値分析（BVA）は、同値パーティションの境界を確認することに基づいた技法である。したがって、BVA は順序性のあるパーティションにのみ使用できる。 |
| EV-019 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.3 | デシジョンテーブルは、条件のさまざまな組み合わせがどのようにさまざまな結果をもたらすかを仕様化しているシステム要件の実装をテストするために使用する。 |
| EV-020 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.4 | 状態遷移図は、システムの取り得る状態と有効な遷移を示すことで、システムの振る舞いをモデル化する。 |
| EV-021 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.4 | 状態表は、状態遷移図に相当するモデルである。行は状態を表し、列はイベント（存在する場合はガード条件）を表す。テーブルの項目（セル）は遷移を表し、ターゲット状態、ガード条件、および定義されている場合は結果のアクションを含む。 |
| EV-022 | [JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01.pdf) 3.1.2 | ソフトウェアの故障の中には、パラメーター値の特定の組み合わせから発生するものがあり、相互作用の故障として知られている。 |
| EV-023 | [組合せテストとは？技法や手順と使いこなす4つのポイント\| Qbook](https://www.qbook.jp/column/662.html) 1 | 組合せテストでは、テスト対象における条件を「因子」、各条件が取りうるパターンを「水準」と呼びます。 |
| EV-024 | [JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01.pdf) 3.2.3 | シナリオベースドテストは、現実的なシナリオの中でテストアイテムの振る舞いを評価する。 |
| EV-025 | [JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01.pdf) 3.2.3 | 本シラバスでは、アクティビティ図とユースケースの2つのモデルについて説明する。 |
| EV-026 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.4.2 | 探索的テストは、仕様がほとんどなかったり、不十分であったり、テストのスケジュールに余裕がなかったりする場合に役立つ。 |
| EV-027 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.4.2 | 探索的テストでは、活動を体系的にするためにセッションベースドテストを使用する場合がある。セッションベースドアプローチでは、探索的テストをあらかじめ決められた時間枠内で行う。テスト担当者はテスト目的を含むテストチャーターに従ってテスト実行をする。 |
| EV-028 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.1 | パーティションは、重複してはならず、空でない集合でなければならない。 |
| EV-029 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.1 | 有効な値を包含するパーティションを有効パーティションと呼ぶ。無効な値を包含するパーティションは、無効パーティションと呼ぶ。 |
| EV-030 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.1 | 例えば、有効な値は、テスト対象が処理すべきもの、また仕様書に処理が定義されているものと解釈できる。無効な値は、テスト対象が無視または拒絶すべきもの、あるいはテスト対象の仕様書に処理が定義されていないものと解釈できる。 |
| EV-031 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.1 | EP では、カバレッジアイテムは同値パーティションである。カバレッジ 100％を達成するために、この技法では、テストケースは、識別されたすべてのパーティション（無効パーティションを含む）を、少なくとも 1 回はカバーするように通過しなければならない。 |
| EV-032 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.1 | イーチチョイスカバレッジは、テストケースが各パーティションセットから各パーティションを少なくとも 1 回は通すことを要件とする。 |
| EV-033 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.2 | 1 つのパーティションの最小値と最大値はその境界値となる。 |
| EV-034 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.2 | 2 値 BVA（Craig 2002、Myers 2011）では、境界値ごとに 2 つのカバレッジアイテムがある。2 つのカバレッジアイテムとは、この境界値と、隣接するパーティションに属するその最も近い隣接値である。 |
| EV-035 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.2 | 3 値 BVA（Koomen 2006、O’Regan 2019）では、境界値ごとに 3 つのカバレッジアイテム（この境界値とその両方の隣接値）がある。 |
| EV-036 | [テスト技法「境界値分析」とは？境界値テスト3つの手順と注意点を解説\| Qbook](https://www.qbook.jp/column/646.html) 2 | 例えば「パスワードの文字数は４文字以上、１５文字以下」といった仕様があった場合、その同値パーティションは以下の３つが抽出できます。／有効同値パーティション：４文字以上、１５文字以下／無効同値パーティション：０文字以上、 ３文字以下／無効同値パーティション：１６文字以上 |
| EV-037 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.3 | 条件とアクションは表の行となる。各列は、条件の一意な組み合わせを定義する判定のルールと、関連するアクションに対応する。 |
| EV-038 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.3 | "T"（真）は、条件が満たされていることを意味する。 |
| EV-039 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.3 | "F"（偽）は、条件が満たされていないことを意味する。 |
| EV-040 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.3 | "-"は、その条件の値がアクションの結果に無関係であることを意味する。 |
| EV-041 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.3 | "N/A"は、その条件が与えられたルールに対して実行不可能であることを意味する。 |
| EV-042 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.3 | "X"は、そのアクションが発生すべきことを意味する。 |
| EV-043 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.3 | 空白は、そのアクションが発生すべきではないことを意味する。 |
| EV-044 | [デシジョンテーブル(決定表)とは｜概要・目的と作り方３ステップ\| Qbook](https://www.qbook.jp/column/663.html) 2 | X：その動作を行う ※YやT、1、○などと記述することもある／-：その動作を行わない ※N、F、0、空白などと記述することもある |
| EV-045 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.3 | その他の表記を使うこともある。 |
| EV-046 | [技術文書作成ガイドライン](../documentation/technical-document-guidelines.md#16-表) 16 | 表の一部に空欄がある場合は、“−”を入れる。 |
| EV-047 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.3 | 拡張指定デシジョンテーブルでは、条件やアクションの一部または全部が複数の値（例えば、範囲のある数値、同値パーティション、離散値）を取ることもある。 |
| EV-048 | [デシジョンテーブル(決定表)とは｜概要・目的と作り方３ステップ\| Qbook](https://www.qbook.jp/column/663.html) 2 | 例えば、タクシーの割増料金の仕様が、以下のように定義されていたとします。／月曜～金曜は通常料金、土日および祝祭日は割増料金／7:00～21:59は通常料金、それ以外（深夜・早朝）は割増 |
| EV-049 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.3 | 実行不可能な条件の組み合わせを含む列を削除することで、表を簡略化することができる。また、いくつかの条件が結果に影響しない列を 1 つの列に統合することで、表を最小化することができる。 |
| EV-050 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.3 | デシジョンテーブルテストでは、カバレッジアイテムは、実行可能な条件の組み合わせを含む列である。カバレッジを 100%にするために、この技法では、テストケースはこれらの列をすべて通過する必要がある。 |
| EV-051 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.3 | このような場合、確認する必要のあるルールの数を減らすために、最小化したデシジョンテーブルやリスクベースドアプローチを使用することがある。 |
| EV-052 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.4 | 一般的な遷移の構文は次の通りラベル付けする：「イベント［ガード条件］／アクション」。 |
| EV-053 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.4 | 状態遷移図とは対照的に、状態表は無効な遷移を明示的に示し、空のセルで表す。 |
| EV-054 | [「状態遷移図」と「状態遷移表」とは？書き方やテストのポイントを解説\| Qbook](https://www.qbook.jp/column/629.html) 5-3 | しかし、「状態が遷移するか」だけでなく「状態が遷移しない」ということにも注目してテストを実施するようにしましょう。 |
| EV-055 | [「状態遷移図」と「状態遷移表」とは？書き方やテストのポイントを解説\| Qbook](https://www.qbook.jp/column/629.html) 1、5-2 | 例えば、テレビの電源がOFFの状態でリモコンの電源ボタンを押すと電源がONになり、もう一度ボタンを押すと電源がOFFになる場合／一方で「一定時間が経つと電源がオフになる」「人やモノを検知するとランプが点く」などシステムの挙動がイベントになる場合もあります。 |
| EV-056 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 5.2.3 | その結果は、以下のように使用する：実施するテスト範囲の決定／該当するテストレベルの決定と、実施するテストタイプの提案／採用するテスト技法と達成すべきカバレッジの決定／各タスクに必要なテスト工数の見積り／重要な欠陥をできるだけ早く発見するためのテストの優先順位づけ |
| EV-057 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.4 | 全状態カバレッジでは、カバレッジアイテムは状態である。 |
| EV-058 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.4 | 全状態カバレッジは、すべての遷移を通さなくても達成できることが一般的であるため、有効遷移カバレッジよりも弱い。 |
| EV-059 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.4 | 有効遷移カバレッジ（0 スイッチカバレッジとも呼ばれる）では、カバレッジアイテムは単一の有効な遷移である。 |
| EV-060 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.4 | 有効遷移カバレッジは、最も広く使われているカバレッジ基準である。 |
| EV-061 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.4 | 全遷移カバレッジでは、カバレッジアイテムは、状態表に示されるすべての遷移である。100%の全遷移カバレッジを達成するためには、テストケースはすべての有効な遷移を通過し、無効な遷移の実行を試みなければならない。 |
| EV-062 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.4 | 全遷移カバレッジは、ミッションクリティカルおよびセーフティクリティカルソフトウェアの最低要件とすべきである。 |
| EV-063 | [JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01.pdf) 3.2.2 | 1スイッチとは、1つの状態における入出遷移のペアである。N-スイッチをその末端で有効な次の状態遷移に拡張すると、N+1スイッチとなる。0スイッチと1スイッチのカバレッジは、実際には頻繁に使用される。 |
| EV-064 | [JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01.pdf) 3.2.2 | Nスイッチの数はNに比例して指数関数的に増加するため、2スイッチ以上での100%カバレッジは、イベントの予期しないシーケンスによって故障が起こるリスクが高い場合に限って適切である。 |
| EV-065 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.4 | 1 つのテストケースで無効な遷移を 1 つだけテストすることで、欠陥のマスキング（ある欠陥が別の欠陥の検出を妨げてしまうこと）を避けることができる。 |
| EV-066 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.4 | 通常、1 つのテストケースは、状態間のいくつかの遷移をカバーすることができる。 |
| EV-067 | [JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01.pdf) 3.1.2 | 組み合わせテストでは、テスト条件は通常、構成パラメーターまたは入力データを組み合わせる。 |
| EV-068 | [JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01.pdf) 3.1.2 | 多くの値を持つパラメーターについては、まずEPを適用して、その数と、結果として得られる組み合わせの集合を減らすことができる。 |
| EV-069 | [組合せテストとは？技法や手順と使いこなす4つのポイント\| Qbook](https://www.qbook.jp/column/662.html) 3-2 | なお、水準の洗い出しにおいては「同値分割法」や「境界値分析」といった技法が有効です。 |
| EV-070 | [ISTQB Glossary](https://glossary.istqb.org/ja_JP/search?term=%E3%83%9A%E3%82%A2%E3%83%AF%E3%82%A4%E3%82%BA%E3%83%86%E3%82%B9%E3%83%88&exact_matches_first=true) “ペアワイズテスト” | ブラックボックステスト技法の一つ。パラメータと値のペアの組み合わせを使うためのテストケースを設計する。 |
| EV-071 | [JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01.pdf) 3.1.2 | ペアワイズカバレッジでは、カバレッジアイテムは任意の2つのパラメーターに関するパラメーター - 値ペアの組み合わせである。 |
| EV-072 | [組合せテストとは？技法や手順と使いこなす4つのポイント\| Qbook](https://www.qbook.jp/column/662.html) 4-1 | このとき考慮すべき因子は、「性別」「年齢」「曜日」「会員登録状態」の4つで、それぞれの水準は下記のようになります。／性別：男性、女性／年齢：中学生以下、大人（16歳以上）／曜日：レディースデー（水曜日）、レディースデー以外／会員登録：登録済、未登録 |
| EV-073 | [組合せテストとは？技法や手順と使いこなす4つのポイント\| Qbook](https://www.qbook.jp/column/662.html) 2-2 | 直交表では8パターンでしたが、ペアワイズ法だと5パターンに抑えられました。 |
| EV-074 | [組合せテストとは？技法や手順と使いこなす4つのポイント\| Qbook](https://www.qbook.jp/column/662.html) 2-2 | このように、オールペア法は直交表と比べるとテストケース数を圧縮しやすいのがメリットです。一方で、組み合わせによってバラつきがあり、3因子間以上の網羅度は直交表よりも低くなります。 |
| EV-075 | [組合せテストとは？技法や手順と使いこなす4つのポイント\| Qbook](https://www.qbook.jp/column/662.html) 3-4 | どの手法を採用するかは、テストに使える工数や求められるテスト品質などにより選びましょう。 |
| EV-076 | [組合せテストとは？技法や手順と使いこなす4つのポイント\| Qbook](https://www.qbook.jp/column/662.html) 2-1 | 直交表は、後述するオールペア法よりも網羅性を高めやすいといえます。その反面、テストケース数が増大しやすく、パターン作成の難易度が高いのがデメリットです。 |
| EV-077 | [組合せテストとは？技法や手順と使いこなす4つのポイント\| Qbook](https://www.qbook.jp/column/662.html) 3-3 | 禁則組合せとは、システムの仕様や論理上あり得ない組み合わせパターンのことです。／禁則組合せを除外する際には、ほかの組み合わせでn因子間網羅を達成できるかも考えて慎重に行うべきです。 |
| EV-078 | [JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01.pdf) 3.2.3 | シナリオベースドテストは、システムテストや受け入れテストで実施することが多い。 |
| EV-079 | [JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01.pdf) 3.2.3 | ユースケースは、ユーザーとシステム、またはシステム間の相互作用を表す、アクションのテキストまたはグラフィカルな記述である。 |
| EV-080 | [ユースケーステストとシナリオテストの違いとユースケースの記述方法\| Qbook](https://www.qbook.jp/column/722.html) 1 | アクター（テスト対象のシステムとやりとりするユーザーあるいはシステム） |
| EV-081 | [ユースケーステストとシナリオテストの違いとユースケースの記述方法\| Qbook](https://www.qbook.jp/column/722.html) ユースケースの記述方法 | ユースケースを実行する前に満たしておくべき条件を記載します。 |
| EV-082 | [JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01.pdf) 3.2.3 | メインシナリオ（いわゆる「ハッピーパス」） - ユーザーの視点から特定のゴール達成につながる、典型的で期待される一連のアクション。ユースケースは1つのメインシナリオしか持つことができない。 |
| EV-083 | [JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01.pdf) 3.2.3 | 拡張（または代替シナリオ）-メインシナリオ以外の一連のアクションで、最終的にメインシナリオのゴール達成につながる。 |
| EV-084 | [JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01.pdf) 3.2.3 | 例外 - 予期せぬアクション（異常な使用や無効な入力など）により、メインシナリオのゴールを達成できない一連のアクション。 |
| EV-085 | [ユースケーステストとシナリオテストの違いとユースケースの記述方法\| Qbook](https://www.qbook.jp/column/722.html) ユースケースの記述方法 | ユースケースを実行した後に満たすべき条件を記載します。 |
| EV-086 | [シナリオテストとは？実施の目的やシナリオ作成の流れ・ポイントを解説\| Qbook](https://www.qbook.jp/column/1643.html) ステップ1 | まずはフロー図などを用い、ソフトウェアの業務フローを可視化します。 |
| EV-087 | [シナリオテストとは？実施の目的やシナリオ作成の流れ・ポイントを解説\| Qbook](https://www.qbook.jp/column/1643.html) ステップ2 | シナリオの洗い出しでは、時系列や条件にフォーカスして考えることがポイントです。 |
| EV-088 | [JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01.pdf) 3.2.3 | シナリオベースドテストでは、TAは、シナリオ（すなわち、カバレッジアイテム）をカバーするテストケースを、多くの場合、リスクベースの優先順位に従って設計する。 |
| EV-089 | [JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01.pdf) 3.2.3 | シナリオベースのカバレッジは、実行したシナリオ数を識別した全シナリオ数で割った数で測定できる。 |
| EV-090 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 4.4.4 | フォールトインジェクションテストは、システムの環境における欠陥（例えば、電源の故障、形式が正しくない入力メッセージ、プロセスやサービスが利用できない、ファイルが見つからない、メモリが利用できない）、及び、システム自体の欠陥（例えば、宇宙線によるビットの反転、設計不良、コーディング不良）が存在する場合のシステムの堅牢性をテストするものである。 |
| EV-091 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 2.8 | テスト対象に対して要求されるホワイトボックスカバレッジを指定する場合、カバレッジ基準を 1 つだけ指定することが必要となる。（例えば、100%のステートメントカバレッジと 100%の MC/DC の両方を要求する必要はない）。 |
| EV-092 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.4 | 有効遷移カバレッジを完全に達成すると、全状態カバレッジを完全に保証する。全遷移カバレッジを達成することは、全状態カバレッジと有効遷移カバレッジの両方を保証することになる。 |
| EV-093 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.2 | 3 値 BVA は、2 値 BVA では見落とされた欠陥を検出する可能性があるため、2 値 BVA よりも厳密である。 |
| EV-094 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.1 | カバレッジは、少なくとも 1 つのテストケースによって通したパーティションの数を、識別されたパーティションの総数で割った値として測定し、パーセンテージで表す。 |
| EV-095 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 2.8 | どのホワイトボックステスト技法を使用するかの選択は、一般的にテスト対象の性質とその認識されるリスクに基づく。 |
| EV-096 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 2.8 | システムに対して達成すべきホワイトボックスのカバレッジレベルを決める際は、システムのさまざまな部分に対してそれぞれ異なったレベルを定義するのがごく普通であることに留意する。これは、システムの異なる部分がリスクに与える影響が異なるためである。 |
| EV-097 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 2.8 | しかし、通常、ブラックボックステスト技法を、最初に適用し、その後、カバレッジを測定し、要求したホワイトボックスのカバレッジレベルを達成しなかった場合にのみ、ホワイトボックステスト技法を使用する。 |
| EV-098 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 2.8 | ホワイトボックスカバレッジの要求レベルを指定する場合は、100%で指定するのが良い。／ISO 29119-4 で規定されているものでは、実行不可能なカバレッジアイテムを計算から除外できるため、カバレッジ 100%を達成可能な目標にすることができる。 |
| EV-099 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 2.2 | ステートメントカバレッジを完全に達成することは、テストされるすべてのコードに対して最低限考慮されるべきだが、実際には必ずしも可能ではない。 |
| EV-100 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 2.8 | このシラバスで扱うホワイトボックステスト技法では、ブランチカバレッジとデシジョンカバレッジはステートメントカバレッジを包含し、MC/DC はデシジョンカバレッジとブランチカバレッジを包含し、複合条件カバレッジは MC/DC を包含して |
| EV-101 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 2.3 | このレベルのカバレッジは、テストされるコードが重要、あるいはクリティカルである場合に考慮されるべきである |
| EV-102 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 2.4 | この技法は、複数の条件を含む判定がある場合に、ステートメントカバレッジやデシジョンカバレッジよりも強いレベルのカバレッジを提供する。／故障が大惨事を引き起こす可能性のあるソフトウェアをテストするときに使われる。 |
| EV-103 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 2.8.1 | コーディングスタイル - 判定の中に複数条件がないようなコードの書き方であれば、MC/DCや複数条件カバレッジなどのホワイトボックスカバレッジレベルを要件とするのは無駄である |
| EV-104 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 2.5 | この技法は、リスクの高いソフトウェアや、長時間クラッシュすることなく確実に動作することが求められる組込みソフトウェアなどのテストに用いられる。 |
| EV-105 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 2.7 | より徹底した API テストは、呼び出し可能なエンティティが少なくとも一度は確認できること、または可能なすべての関数を少なくとも一度は呼び出すことができることを確認する。 |
| EV-106 | [ISTQB Glossary](https://glossary.istqb.org/ja_JP/search?term=%E5%A5%91%E7%B4%84&exact_matches_first=true) “契約” | 契約テスト（contract testing）：統合テストの一種。インターフェースが契約における定義どおりに使用されることを検証する。 |
| EV-107 | [Contract Test](https://martinfowler.com/bliki/ContractTest.html) 第2段落 | These check that all the calls against your test doubles return the same results as a call to the external service would. |
| EV-108 | [Contract Test](https://martinfowler.com/bliki/ContractTest.html) 第2段落 | A good way to deal with this is to continue to run your own tests against the double, but in addition to periodically run a separate set of contract tests. |
| EV-109 | [rust/src/tools/tidy/Readme.md at main · rust-lang/rust · GitHub](https://github.com/rust-lang/rust/blob/main/src/tools/tidy/Readme.md) Tidy | Tidy is the Rust project's custom internal linter and a crucial part of our testing and continuous integration (CI) infrastructure. It is designed to enforce a consistent style and formatting across the entire codebase, but its role extends beyond simple linting. Tidy also helps with infrastructure, policy, and documentation, ensuring the project remains organized, functional, and... tidy. |
| EV-110 | [rust/src/tools/tidy/Readme.md at main · rust-lang/rust · GitHub](https://github.com/rust-lang/rust/blob/main/src/tools/tidy/Readme.md) Tidy Checks | `style`: Check to enforce various stylistic guidelines on the Rust codebase.／`filenames`: Check to prevent invalid characters in file names.／`bins`: Prevent stray binaries from being checked into the source tree.／`deps` / `extdeps`: Check for valid licenses and sources for external dependencies.／`error_codes`: Check to ensure error codes are properly documented and tested. |
-->
