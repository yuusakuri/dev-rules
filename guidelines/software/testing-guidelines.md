# テストガイドライン

## 1 はじめに

### 1.1 目的

本書は、テストによるソフトウェアの品質の安定化を目的とする。

### 1.2 範囲

本書は、テスト対象、テストケースの選定方法、検証内容及びテストを実行する頻度を規定する。本書は、[ソフトウェア設計ガイドライン](software-design-guidelines.md)を前提とする。

### 1.3 用語及び定義

本書で用いる主な用語及び定義は、[テスト文書作成ガイドライン](../documentation/test-documentation-guidelines.md#13-用語及び定義)の表1による。

## 2 テスト対象の決定

### 2.1 利用者と同じ方法で振る舞いを検証する

テストは、テスト対象の利用者と同じ方法で、公開されたAPIだけを使って検証する。公開されたAPIとは、コードを所有するチームの外の第三者に公開しているAPIである。公開されたAPIだけを使うテストは、失敗した場合に既存の利用者も影響を受けることを示すため、現実的で壊れにくい。<!-- EV-001、EV-002、EV-003 -->

テストは、メソッドごとではなく、振る舞いごとに作成する。振る舞いとは、特定の状態で一連の入力に対してどのように応答するかについて、テスト対象が保証することである。<!-- EV-004 -->

期待結果は、テスト対象の実装ではなく、仕様上の振る舞いから導く。テスト対象のコードから導いたテストは、正しいプログラムでも誤ったプログラムでも同じように合格する。<!-- EV-005、EV-006 -->

### 2.2 品質特性への要求も検証対象にする

性能効率性、互換性、使用性、信頼性、セキュリティ、保守性、移植性などの品質特性に要求がある場合は、機能テストに加えて、非機能テストでその品質特性を検証する。<!-- EV-007 -->

### 2.3 リスクに応じて重点を決める

全てをテストすることは現実的でないため、リスクベースドテストを用いて、テストにかける労力を集中する。<!-- EV-008 -->

リスクレベルは、リスクの可能性とリスクの影響とから決定する。プロダクトリスク分析の結果は、重要な欠陥をできるだけ早く発見するためのテストの優先順位付けに使用する。<!-- EV-009、EV-010 -->

テスト技法及び達成するカバレッジを決めるために、テストアイテムを次のリスク区分のいずれかに分類し、テスト計画書に記載する。複数の区分に該当する場合は、先に挙げた区分とする。<!-- EV-069 -->

a) セーフティクリティカル：不適切に実行若しくは作成された場合、又は修正されないまま残された場合に、重大な傷害、重大な損害又はミッションの失敗を引き起こすおそれがある。<!-- EV-193 -->

b) ミッションクリティカル：主要な目的の達成に不可欠な能力の喪失を引き起こすおそれがある、その一因となるおそれがある、又はその喪失を軽減する。<!-- EV-194 -->

c) 通常：a)及びb)のいずれにも該当しない。

セーフティクリティカル及びミッションクリティカルをまとめて、高リスクという。<!-- EV-074 -->

### 2.4 それ自体では壊れない処理はテストしない

インスタンス変数の値を返すだけのGetter、別のオブジェクトのメソッドへ引数を渡すだけのメソッドのように、それ自体では壊れない処理は、テスト対象にしない。Setterも同様とするが、引数の検証又は副作用をもつ場合は、テストする。<!-- EV-011、EV-012 -->

## 3 テストレベル

テストは、ユニットテスト、ユニット統合テスト、システムテスト、システム統合テスト及び受け入れテストのテストレベルに分ける。上位のテストレベルほど、テストの粒度が粗く、テストの分離が少なく、テストの実行時間が長いため、同じ振る舞いは、確認できる最も下位のテストレベルで検証する。<!-- EV-013、EV-014、EV-196 -->

テストレベルは、[表1](#table-1)による。ユニット統合テスト及びシステム統合テストをまとめて、統合テストという。<!-- EV-015、EV-016、EV-017 -->

<a id="table-1"></a>表1−テストレベル

| テストレベル | 担当する範囲 | 呼び方の例 |
| --- | --- | --- |
| ユニットテスト（コンポーネントテスト） | コンポーネントを単独でテストする。 | unit<!-- EV-015、EV-018 --> |
| ユニット統合テスト（コンポーネント統合テスト） | コンポーネント間のインターフェース及び相互処理をテストする。 | integration<!-- EV-016、EV-019 --> |
| システムテスト | システム全体の振る舞い及び能力をテストする。エンドツーエンドのタスクに対する機能テスト及び品質特性に対する非機能テストを含む。 | e2e<!-- EV-020、EV-021 --> |
| システム統合テスト | テスト対象のシステムと、他のシステム及び外部サービスとのインターフェースをテストする。 | integration<!-- EV-022、EV-023 --> |
| 受け入れテスト | 妥当性確認と、デプロイの準備ができていることの実証をする。システムがユーザーのビジネスニーズを満たしていることを確認する。 | UAT、アルファテスト、ベータテスト<!-- EV-024、EV-025 --> |

## 4 テストケースの設計

### 4.1 テストモデルからテストケースを導く

テストケースは、次の順序で導く。

a) テストベースを分析し、テスト条件を定義する。<!-- EV-026 -->

b) [表2](#table-2)のテスト技法でテストモデルを作成し、テストモデルにカバレッジ基準を適用して、カバレッジアイテムを識別する。<!-- EV-205、EV-206、EV-099 -->

c) カバレッジアイテムを通すように、テストケースの入力及び期待結果を決定する。<!-- EV-027 -->

### 4.2 テスト技法を選ぶ

テストベースが[表2](#table-2)の特徴をもつ場合は、対応するテスト技法を適用する。複数の特徴をもつ場合は、該当する全てのテスト技法を適用する。

<a id="table-2"></a>表2−テストベースの特徴とテスト技法

| テストベースの特徴 | テスト技法 | テストモデル |
| --- | --- | --- |
| 入力、出力、内部値などのデータがパーティションに分かれる | 同値分割法 | 同値パーティション<!-- EV-028、EV-029 --> |
| 順序性のあるパーティションに境界がある | 境界値分析 | 同値パーティションの境界値<!-- EV-030 --> |
| 条件の組み合わせによって結果が決まる | デシジョンテーブルテスト | デシジョンテーブル<!-- EV-031 --> |
| 状態遷移によって振る舞いが決まる | 状態遷移テスト | 状態遷移図及び状態表<!-- EV-032、EV-033 --> |
| パラメーター値の組み合わせによって故障が起こり得る | ペアワイズテスト | 因子水準表<!-- EV-034、EV-035 --> |
| 現実的なシナリオの中での振る舞いを評価する | シナリオベースドテスト | ユースケース又はアクティビティ図<!-- EV-036、EV-037 --> |
| 仕様がほとんどない若しくは不十分である、又はテストのスケジュールに余裕がない | 探索的テスト | テストチャーター<!-- EV-038、EV-039 --> |

### 4.3 同値分割法

テスト対象が同等に処理すると想定できるデータの集合（同値パーティション）に、データを分割する。同値パーティションは、入力、出力、構成アイテム、内部値、時間関連の値、インタフェースパラメーターなど、テスト対象に関連するあらゆるデータについて識別できる。同値パーティションは、互いに重ならない、空でない集合とする。<!-- EV-028、EV-029、EV-040 -->

有効な値の集合を有効パーティション、無効な値の集合を無効パーティションとして区別する。有効な値は、テスト対象が処理すべき値、又は仕様で処理が定義されている値である。無効な値は、テスト対象が無視又は拒絶すべき値、又は仕様で処理が定義されていない値である。<!-- EV-041、EV-042 -->

同値分割法のカバレッジアイテムは、同値パーティションである。無効パーティションを含む全ての同値パーティションを、少なくとも1回は通す。<!-- EV-043 -->

複数の入力項目がある場合は、各入力項目の各パーティションを少なくとも1回は通す（イーチチョイスカバレッジ）。<!-- EV-044 -->

### 4.4 境界値分析

境界値分析は、順序性のある同値パーティションの境界を対象にする。一つのパーティションの最小値と最大値とが、その境界値となる。<!-- EV-030、EV-045 -->

境界値分析には、2値BVAと3値BVAとがある。2値BVAでは、境界値と、隣接するパーティションに属する最も近い隣接値との二つをカバレッジアイテムとする。3値BVAでは、境界値とその両方の隣接値との三つをカバレッジアイテムとする。<!-- EV-046、EV-047 -->

通常のテストアイテムでは2値BVAを、高リスクのテストアイテムでは2値BVAより厳密な3値BVAを使用する。<!-- EV-113、EV-087 -->

例 パスワードの文字数が4文字以上15文字以下である場合、2値BVAのカバレッジアイテムを[表3](#table-3)のように記載する。<!-- EV-046 -->

<a id="table-3"></a>表3−2値BVAのカバレッジアイテムの例

| 文字数 | 同値パーティション |
| --- | --- |
| 3 | 無効パーティション（0文字以上3文字以下） |
| 4 | 有効パーティション（4文字以上15文字以下） |
| 15 | 有効パーティション（4文字以上15文字以下） |
| 16 | 無効パーティション（16文字以上） |

### 4.5 デシジョンテーブルテスト

#### 4.5.1 デシジョンテーブルの構成

デシジョンテーブルは、条件とアクションとを行とし、各列に条件の一意な組み合わせと、そのときのアクションとを記載する。デシジョンテーブルで用いる記号は、[表4](#table-4)による。<!-- EV-049 -->

<a id="table-4"></a>表4−デシジョンテーブルの記号

| 記号 | 記載する行 | 意味 |
| --- | --- | --- |
| T | 条件 | 条件が満たされている。<!-- EV-050 --> |
| F | 条件 | 条件が満たされていない。<!-- EV-051 --> |
| − | 条件 | 条件の値がアクションの結果に無関係である。<!-- EV-052 --> |
| N/A | 条件 | その列では、条件が実行不可能である。<!-- EV-053 --> |
| X | アクション | アクションが発生すべきである。<!-- EV-054 --> |
| − | アクション | アクションが発生すべきではない。<!-- EV-055、EV-057、EV-058 --> |

条件及びアクションの値には、範囲のある数値、同値パーティションなどの複数の値を使用してもよい。<!-- EV-059 -->

例 タクシーの料金が、月曜日から金曜日の7:00から21:59までは通常料金、それ以外の曜日及び時間帯は割増料金である場合、[表5](#table-5)のように記載する。平日でない場合は時間帯にかかわらず割増料金になるため、時間帯の条件を“−”として列をまとめる。<!-- EV-061 -->

<a id="table-5"></a>表5−デシジョンテーブルの例

| 区分 | 条件又はアクション | 列1 | 列2 | 列3 |
| --- | --- | --- | --- | --- |
| 条件 | 月曜日から金曜日である | T | T | F |
| 条件 | 7:00から21:59までである | T | F | − |
| アクション | 通常料金を適用する | X | − | − |
| アクション | 割増料金を適用する | − | X | X |

注記 T、F、−及びXの意味は、[表4](#table-4)による。

デシジョンテーブルテストのカバレッジアイテムは、実行可能な条件の組み合わせを含む列である。全ての実行可能な列を、テストケースで通す。テストケースへ展開する際は、条件を事前条件又は入力に、アクションを期待結果に記載する。<!-- EV-062 -->

#### 4.5.2 表の簡略化

実行不可能な条件の組み合わせを含む列は、削除する。一部の条件が結果に影響しない列は、一つの列にまとめる。<!-- EV-061 -->

### 4.6 状態遷移テスト

#### 4.6.1 状態遷移図及び状態表

状態によって振る舞いが変化する対象は、状態遷移図と状態表とで整理する。状態遷移図は、取り得る状態と有効な遷移とを示す。遷移には、“イベント［ガード条件］／アクション”の形でラベルを付ける。状態表は、行を状態、列をイベント（ガード条件がある場合はそれを含む）とし、セルに遷移後の状態及びアクションを記載する。状態表では、無効な遷移を“−”で表す。状態が遷移することだけでなく、状態が遷移しないことも期待結果に記載する。<!-- EV-032、EV-064、EV-033、EV-065、EV-058、EV-068 -->

例 リモコンの電源ボタンで電源のON及びOFFが切り替わり、一定時間が経つと電源がOFFになるテレビの状態表を、[表6](#table-6)のように記載する。電源がOFFの状態で一定時間が経っても、状態は遷移しない。

<a id="table-6"></a>表6−状態表の例

| 状態 | 電源ボタンの押下 | 一定時間の経過 |
| --- | --- | --- |
| OFF | ON | − |
| ON | OFF | OFF |

注記 セルには遷移後の状態を記載し、“−”は無効な遷移を表す。

有効な遷移が成立することに加えて、無効な遷移の実行を試み、状態が遷移しないことも検証する。<!-- EV-068 -->

#### 4.6.2 カバレッジ基準

状態遷移テストのカバレッジ基準は、[表7](#table-7)から選ぶ。通常のテストアイテムでは有効遷移カバレッジを、高リスクのテストアイテムでは全遷移カバレッジを満たす。<!-- EV-069、EV-073、EV-074 -->

<a id="table-7"></a>表7−状態遷移テストのカバレッジ基準

| カバレッジ基準 | カバレッジアイテム | 特徴 |
| --- | --- | --- |
| 全状態カバレッジ | 状態| 全ての遷移を通さなくても達成できるため、有効遷移カバレッジより弱い。<!-- EV-070、EV-071 --> |
| 有効遷移カバレッジ（0スイッチカバレッジ） | 単一の有効な遷移| 最も広く使用されている。<!-- EV-072、EV-073 --> |
| 全遷移カバレッジ | 状態表に示される全ての遷移。無効な遷移を含む。| ミッションクリティカル及びセーフティクリティカルなソフトウェアでは、最低要件とすべきである。<!-- EV-068、EV-074 --> |
| 1スイッチカバレッジ | 一つの状態における入出遷移のペア| 0スイッチカバレッジとともに、実際に頻繁に使用される。2スイッチ以上は、イベントの予期しないシーケンスによって故障が起こるリスクが高い場合に限って使用する。<!-- EV-075、EV-076 --> |

全遷移カバレッジでは、無効な遷移を1件のテストケースで一つだけ確認する。ある欠陥が別の欠陥の検出を妨げる欠陥のマスキングを避けるためである。<!-- EV-077 -->

1件のテストケースは、状態間の複数の遷移を通してもよい。<!-- EV-078 -->

### 4.7 ペアワイズテスト

#### 4.7.1 因子水準表

パラメーター値の特定の組み合わせから故障が発生し得る対象は、組み合わせテストを行う。組み合わせテストでは、テスト対象のパラメーター（因子）と、その取り得る値（水準）とを因子水準表にまとめる。<!-- EV-034、EV-035、EV-190 -->

因子には、構成パラメーター及び入力データを使用する。多くの値を持つ因子の水準は、同値分割法及び境界値分析で選ぶ。<!-- EV-079、EV-080、EV-081 -->

#### 4.7.2 組み合わせ表の作成

ペアワイズテストでは、任意の二つの因子の水準の組み合わせを全て含める組み合わせ表を作成する。カバレッジアイテムは、任意の二つの因子の水準の組み合わせである。<!-- EV-082、EV-083 -->

例 映画館のチケットの料金を、因子“性別”“年齢”“曜日”“会員登録”の各2水準で確認する場合、ペアワイズテストの組み合わせ表は[表8](#table-8)の5件になる。全ての組み合わせの16件に比べて件数が減るが、三つ以上の因子の組み合わせの一部は含まれない。

<a id="table-8"></a>表8−ペアワイズテストの組み合わせ表の例

| テストケース | 性別 | 年齢 | 曜日 | 会員登録 |
| --- | --- | --- | --- | --- |
| 1 | 男性 | 中学生以下 | レディースデー（水曜日） | 登録済 |
| 2 | 男性 | 大人（16歳以上） | レディースデー以外 | 未登録 |
| 3 | 女性 | 中学生以下 | レディースデー以外 | 未登録 |
| 4 | 女性 | 大人（16歳以上） | レディースデー（水曜日） | 未登録 |
| 5 | 女性 | 大人（16歳以上） | レディースデー以外 | 登録済 |

組み合わせ表は、[表9](#table-9)のカバリングアレイとして作成する。<!-- EV-086、EV-088 -->

通常のテストアイテムでは、任意の二つの因子の水準の組み合わせ（2-way）を網羅する。高リスクのテストアイテムでは、任意の六つの因子の水準の組み合わせ（6-way）を網羅する。因子が6個以下の場合の6-wayは、全ての組み合わせとなる。<!-- EV-082、EV-087、EV-198 -->

ペアワイズカバレッジを満たす最小の組み合わせ表を求めることは一般に難しいため、組み合わせ表はツールで作成する。<!-- EV-191 -->

<a id="table-9"></a>表9−組み合わせ表の作成方法

| 作成方法 | 特徴 |
| --- | --- |
| 直交表 | 全ての組み合わせを同じ回数ずつ含める。全ての組み合わせを同じ回数にそろえることは難しい。<!-- EV-088 --> |
| カバリングアレイ | 全ての組み合わせを少なくとも1回含める。組み合わせの重複を許す代わりに、直交表より大きな問題でも作成できる。<!-- EV-086 --> |

システムの仕様又は論理上あり得ない組み合わせ（禁則組み合わせ）は、組み合わせ表に含めない。作成した組み合わせ表から行を削除すると、その行だけが含んでいた二つの因子の組み合わせが失われる。このため、禁則組み合わせは、ツールに制約として与えてから組み合わせ表を作成する。<!-- EV-089、EV-192 -->

### 4.8 シナリオベースドテスト

シナリオベースドテストは、現実的なシナリオの中でテストアイテムの振る舞いを評価するテストである。システムテスト及び受け入れテストで実施することが多い。<!-- EV-036、EV-090 -->

#### 4.8.1 ユースケース

シナリオベースドテストのテストモデルには、ユースケース又はアクティビティ図を使用する。ユースケースは、ユーザーとシステムとの間、又はシステム間の相互作用を表す、アクションの記述である。ユースケースには、[表10](#table-10)の要素を記載する。<!-- EV-037、EV-091 -->

<a id="table-10"></a>表10−ユースケースの要素

| 要素 | 明確にする内容 |
| --- | --- |
| アクター | テスト対象のシステムとやり取りする、ある役割の人、システム又は技術的な装置<!-- EV-092 --> |
| 事前条件 | ユースケースから導くテストの実行前に、テストアイテム及びテスト環境が満たすべき状態<!-- EV-093 --> |
| メインシナリオ | ユーザーの視点から特定のゴールの達成につながる、典型的で期待される一連のアクション。ユースケースは一つのメインシナリオだけをもつ。<!-- EV-094 --> |
| 代替シナリオ | メインシナリオ以外の一連のアクションで、最終的にメインシナリオのゴールの達成につながるもの<!-- EV-095 --> |
| 例外 | 予期せぬアクションにより、メインシナリオのゴールを達成できない一連のアクション<!-- EV-096 --> |
| 事後条件 | ユースケースから導くテストの実行終了時に、テストアイテム及びテスト環境が満たすべき状態<!-- EV-097 --> |

ユースケースには、ユーザー及び連携する外部のシステムを含めたワークフローを示すアクティビティ図を添える。<!-- EV-098 -->

#### 4.8.2 シナリオの決定

ユースケースから、テストするシナリオを、シナリオモデルにカバレッジ基準を適用して洗い出す。シナリオはカバレッジアイテムであり、シナリオを通すテストケースを、リスクに基づく優先順位に従って設計する。カバレッジは、実行したシナリオの数を、識別した全てのシナリオの数で割って測定する。<!-- EV-099、EV-100、EV-101 -->

### 4.9 エラー推測でケースを加える

仕様から導いたケースに加えて、エラー推測でケースを加える。エラー推測は、アプリケーションの過去の動作状況、開発担当者が起こしやすいエラーの種類、及び他の類似アプリケーションで発生した故障の種類の知識に基づいて、エラー、欠陥及び故障の発生を予測する技法である。<!-- EV-102、EV-103 -->

エラー、欠陥及び故障は、入力（例えば、正しい入力が受け付けられない、パラメーターの誤り又は不足）、出力（例えば、誤った形式、誤った結果）、論理（例えば、条件の不足、誤った演算子）、計算（例えば、誤ったオペランド、誤った計算）、インターフェース（例えば、パラメーターの不一致、互換性のない型）又はデータ（例えば、誤った初期化、誤った型）に関連することがある。<!-- EV-104 -->

### 4.10 フォールトインジェクションテストで異常時の振る舞いを確かめる

故障したときの振る舞いが仕様に定められている場合は、その故障をStubなどで意図的に発生させ（フォールトインジェクションテスト）、テスト対象が定められた振る舞いをとることを検証する。発生させる故障には、例外又はエラー、遅延、形式が正しくない入力メッセージ、プロセス又はサービスが利用できないこと、ファイルが見つからないこと、及びメモリが利用できないことがある。<!-- EV-105、EV-197 -->

### 4.11 変更の影響を影響度分析で洗い出す

変更を加えた場合は、影響度分析でソフトウェアのどの部分に影響が及ぶかを特定し、変更を加えたコンポーネント、同じシステム内の他のコンポーネント及び接続されている他システムに悪影響が生じないことを、リグレッションテストで確認する。<!-- EV-106 -->

### 4.12 運用プロファイルからテスト入力を導く

信頼性テスト、性能テストなど、要件に“指定された条件下で”という制約を含む非機能テストでは、運用プロファイルに基づいてテスト入力を生成する。運用プロファイルは、システムの利用者とシステムで実施される操作との観点から、システムの利用パターンを定義する。<!-- EV-107、EV-108 -->

### 4.13 カバレッジ基準

カバレッジは、テストで実行されていない箇所を見つけるために使う。カバレッジは、カバーした行又は分岐が正しくテストされたことを保証せず、テストで実行されたことだけを保証するため、カバレッジの値だけでテストが十分であると判断しない。<!-- EV-109、EV-110 -->

テスト技法ごとに、満たすカバレッジ基準を一つだけ決定する。上位のカバレッジ基準は下位のカバレッジ基準を包含するためである。例えば、全遷移カバレッジは有効遷移カバレッジ及び全状態カバレッジを、3値境界値分析（3値BVA）は2値境界値分析（2値BVA）より厳密なカバレッジを保証する。カバレッジは、テストケースが通したカバレッジアイテムの数を、識別したカバレッジアイテムの総数で割った値で測定し、パーセンテージで表す。<!-- EV-111、EV-112、EV-113、EV-114 -->

カバレッジ基準は、テストアイテムのリスク区分（[2.3](#23-リスクに応じて重点を決める)）に基づいて選ぶ。リスク区分はテストアイテムごとに決めるため、システムの部分ごとに異なる基準となる。<!-- EV-115、EV-069、EV-116 -->

ブラックボックステスト技法でテストケースを作成して実行した後に、ホワイトボックスカバレッジを測定する。<!-- EV-117 -->

高リスクのテストアイテムには、リスク区分に対応するホワイトボックスカバレッジの基準を[表11](#table-11)から一つだけ選び、そのテストアイテムのコードに対して100 %で指定する。実行不可能なカバレッジアイテムは、計算から除く。<!-- EV-111、EV-118、EV-116、EV-195 -->

プロジェクト全体のカバレッジを一律に100 %へ近づけることは、目標にしない。誤った安心感を生み、価値の低いテストの実行時間及び保守の費用を増やすためである。変更したコードのカバレッジは、90 %以上にする。<!-- EV-181、EV-182 -->

<a id="table-11"></a>表11−ホワイトボックスカバレッジの基準

| カバレッジ基準 | 包含する基準 | 選ぶリスク区分 |
| --- | --- | --- |
| ステートメントカバレッジ | − | 通常。100 %で指定せず、変更したコードのカバレッジで確認する。<!-- EV-119、EV-182 --> |
| デシジョンカバレッジ（ブランチカバレッジ） | ステートメントカバレッジ | ミッションクリティカル。判定に複数の条件を含まないセーフティクリティカルのコード。<!-- EV-120、EV-121、EV-123 --> |
| MC/DC（改良条件判定カバレッジ） | デシジョンカバレッジ及びブランチカバレッジ | 判定に複数の条件を含むセーフティクリティカルのコード。<!-- EV-120、EV-122、EV-123、EV-195 --> |
| 複合条件カバレッジ | MC/DC | 長時間クラッシュすることなく動作し続けることが要件にある、セーフティクリティカルの組み込みソフトウェア。<!-- EV-120、EV-124 --> |

APIのテストでは、呼び出し可能な全ての関数を少なくとも一度は呼び出す。<!-- EV-125 -->

命令又は分岐がテストで実行されない箇所を見つけた場合は、テストを加えるだけでなく、到達不能コードではないかも確かめる。到達不能コードは、ステートメントカバレッジを100 %にすることを不可能にし、一般に良いプログラミング手法とは考えられていない。<!-- EV-126 -->

## 5 検証の方針

### 5.1 実装の手順ではなく期待する振る舞いを検証する

実装の手順を書き写したテストは、本番コードを変更するたびに失敗する一方で、変更前後のどちらのコードについても正しい振る舞いを検証しない。欠陥を見つけず、保守の費用だけを増やすため、検証するのは対象に期待する振る舞いだけにする。<!-- EV-127、EV-128 -->

### 5.2 状態の検証を優先する

テスト対象を実行した後に、テスト対象及び協力先の状態を調べて、テスト対象が正しく動作したかを判断する（状態の検証）。<!-- EV-129 -->

インタラクションの検証は、特定の関数が期待どおりに呼ばれたことを確認できるだけで、テスト対象が正しく動作していることは示さない。状態の検証は、テストを壊れにくくし、コードの変更及び保守を容易にするため、インタラクションの検証より優先する。<!-- EV-130、EV-131 -->

### 5.3 インタラクションを検証する場合

インタラクションは、[表12](#table-12)の場合に検証する。

<a id="table-12"></a>表12−インタラクションを検証する場合

| 場合 | 例 |
| --- | --- |
| 実物の実装もFakeも使えず、状態を検証できない | 実物の実装が遅すぎ、Fakeも存在しない<!-- EV-132 --> |
| 関数の呼び出しの回数又は順序の違いが、望まない振る舞いを生む | 送信するメールを1通だけにする、ディスクの読み取りを一定の回数に抑える、誤った順序で呼び出すとデッドロックする、キャッシュによってデータベースの呼び出しの回数を減らす<!-- EV-133、EV-134 --> |
| 出力だけでなく、出力の求め方が正しさに関わる | 別のソートアルゴリズムでは処理が遅すぎるため、quicksortを使う必要がある<!-- EV-135 --> |
| UIの描画の詳細を、UIのロジックから分離している | MVC又はMVPのcontroller又はpresenterのテストで、viewの特定のメソッドが呼ばれたことを確認する<!-- EV-136 --> |

### 5.4 インタラクションは状態を変更する関数だけを検証する

インタラクションを検証する場合は、テスト対象の外部に副作用をもつ、状態を変更する関数の呼び出しだけを検証する。状態を変更しない関数の呼び出しは、テスト対象がその戻り値を使って行う処理を検証できるため、検証しない。<!-- EV-137、EV-138 -->

検証する関数及び引数は、必要以上に指定しない。<!-- EV-139 -->

### 5.5 バックツーバックテストで結果を比べる

テスト対象と同じ仕様を満たす、独立に開発されたシステム（疑似オラクル）がある場合は、同じテスト入力を与えて両者の結果を比較するバックツーバックテストを行う。疑似オラクルには、例えば、置き換え前のレガシーシステム、テスト対象の簡易版がある。<!-- EV-140、EV-141、EV-207 -->

## 6 内部実装の呼び出し

### 6.1 内部の関数の呼び出しを検証しない

内部の関数の呼び出しを検証するテストは、メソッド名の変更、補助クラスへの分離などのリファクタリングで、利用者から見えない変更であっても失敗する。インターフェースを変えずに内部をリファクタリングした場合に、テストを変更する必要がないようにする。<!-- EV-142、EV-143 -->

### 6.2 private関数は公開されたAPIを通して検証する

private関数、及び一つ又は二つのクラスだけを支える補助クラスは、直接テストせず、それを使うクラスの公開されたAPIを通して検証する。<!-- EV-144、EV-145 -->

## 7 Test Doubleの選び方

### 7.1 Test Doubleの種類

Test Doubleの種類は、[表13](#table-13)による。

<a id="table-13"></a>表13−Test Doubleの種類

| 種類 | 役割 |
| --- | --- |
| Dummy | 引数を埋めるためだけに渡し、処理では使用しない。<!-- EV-146 --> |
| Fake | 動作する実装をもつが、近道をしているため本番での使用には適さない。<!-- EV-147 --> |
| Stub | テストで決めた値を返す。<!-- EV-148 --> |
| Spy | Stubとして応答しながら、呼び出された内容を記録する。<!-- EV-149 --> |
| Mock | 受け取るべき呼び出しをあらかじめ設定し、そのとおりに呼ばれたかを判定する。<!-- EV-150 --> |

### 7.2 実物を優先し、代わりはテストの目的で選ぶ

依存先には、実物の実装を優先する。実物の実装を使うと、その全てのコードがテストで実行されるため、テストが現実的になり、テスト対象が正しく動作していることへの確信が高まる。<!-- EV-151、EV-152、EV-153 -->

実物の実装を使うのは、実物の実装が高速かつ決定的で、その依存関係が単純な場合である。各条件は、次による。<!-- EV-185 -->

a) 高速：実物の実装を使っても、テストが目標とする規模の資源（[表14](#table-14)）及び実行時間（[9.1](#91-テストを規模で分類する)）に収まる。<!-- EV-186、EV-168 -->

b) 決定的：テスト対象の同じバージョンに対してテストを実行すると、常に同じ結果になる。<!-- EV-199 -->

c) 依存関係が単純：実物の実装が必要とする全ての依存先を、a)の範囲でテストの中で構築できる。<!-- EV-188 -->

a)からc)までのいずれかを満たさない場合は、Test Doubleを使う。<!-- EV-186、EV-184、EV-188 -->

実物の実装を使えない場合は、Fakeを使う。特定の値を返してテスト対象を目的の状態にする場合、及び実物の実装やFakeでは発生させられない戻り値又はエラーを再現する場合は、Stubを使う。<!-- EV-154、EV-155、EV-156 -->

SpyとMockは、呼び出しを記録又は判定するため、インタラクションを検証する場合に使う。<!-- EV-149、EV-150 -->

テストで使えない依存先を置き換える場合は、それを呼び出す各クラスではなく、テストで使えないコードの根元を置き換える。例えば、データベースを使えない場合は、データベースを呼び出す各クラスではなく、データベースのAPIを置き換える。<!-- EV-200 -->

### 7.3 独立して変更される依存先は契約テストで裏付ける

本書の契約テストは、依存先の公開されたインターフェースに対するテストを、実物の依存先とTest Doubleとの両方に実行し、Test Doubleの結果が実物の依存先の結果と一致することを確かめるテストをいう。ISTQBの用語集の契約テストは、インターフェースが契約における定義どおりに使用されることを検証するテストであり、本書の契約テストとは検証する対象が異なる。<!-- EV-158、EV-201、EV-157 -->

自分たちの変更とは別に更新される依存先をTest Doubleへ置き換える場合は、契約テストを設ける。契約テストがないと、実物の依存先が変わるにつれて、Test Doubleの振る舞いが実物の依存先から離れていく。<!-- EV-159、EV-201 -->

契約テストは、変更ごとのCIとは別に、1日1回実行する。契約テストが失敗した場合は、変更ごとのCIを失敗させず、Test Double及びコードを実物の依存先に一致させる作業を起票する。<!-- EV-202、EV-203 -->

## 8 tidy

プロジェクトの構成、方針及びドキュメントが整っていることは、テストレベルのテストとは別に、tidyで検査する。<!-- EV-160 -->

tidyでは、例えば、コードの書式、ファイル名、依存関係のライセンス、ソースツリーへ混入したバイナリ及びドキュメントの不足を検査する。<!-- EV-161 -->

tidyの配置及び実行方法は、[リポジトリガイドライン](../development/repository-guidelines.md)の[表1](../development/repository-guidelines.md#table-1)による。

## 9 テストの実行時間及び実行頻度

### 9.1 テストを規模で分類する

テストの規模は、テストレベルとは別に、テストが使用できる資源で分類する。テストに求める最も重要な性質は、テストの範囲にかかわらず、速さと決定性とである。テストの規模の例を[表14](#table-14)に示す。<!-- EV-162、EV-163 -->

<a id="table-14"></a>表14−テストの規模の例

| 規模 | 使用できる資源 | 既定のタイムアウトの例 |
| --- | --- | --- |
| small | 単一のプロセス。スリープ、I/O及びその他のブロッキング呼び出しをしない。 | 60秒<!-- EV-164、EV-165 --> |
| medium | 単一のマシン。複数のプロセス、スレッド、及びlocalhostへのネットワーク呼び出しを含むブロッキング呼び出しを使用できる。 | 300秒<!-- EV-166、EV-165 --> |
| large | 複数のマシン。localhostの制限をもたない。 | 900秒<!-- EV-167、EV-165 --> |

注記 既定のタイムアウトは、テストケースごとではなく、テストターゲット全体に与える時間である。

ユニットテストは、高速かつ確実にする。ユニットテストのうち、メモリ内で完結するもの（L0）は1件当たりの平均実行時間を60ミリ秒未満、それ以外のもの（L1）は1件当たりの平均実行時間を400ミリ秒未満とし、どのテストケースも2秒を超えないようにする。<!-- EV-168、EV-169、EV-204 -->

### 9.2 変更ごとのCIでは高速で確実なテストだけを実行する

プルリクエスト、コミットなどの変更ごとに実行するCIでは、高速で確実なテストだけを実行する。変更ごとのCIは、10分以内に完了させる。<!-- EV-170、EV-171 -->

次のテストは、変更ごとのCIから除き、マージ後、定期実行、リリース前又は手動で実行する。<!-- EV-172、EV-173、EV-174 -->

a) largeのテスト（[表14](#table-14)）。localhost以外のネットワーク又はサービスに依存するテストは、largeに当たる。<!-- EV-167 -->

b) 変更ごとのCIを10分以内に完了させるために除くテスト。実行時間の長いテストから順に除く。<!-- EV-171、EV-175 -->

c) 結果が安定しないテスト。結果が安定しないテストとは、テスト対象の同じバージョンに対して、成功と失敗との両方の結果を出したテストをいう。<!-- EV-174、EV-199 -->

変更ごとのCIから除くテストには、テストフレームワークのタグなどで印を付け、既定の実行から除外する。除外したテストを実行する時点及び手順を決め、どこからも実行されないテストを残さない。<!-- EV-175、EV-176、EV-177 -->

変更ごとのCIを10分以内に完了させるために、b)の代わりに、変更の影響を受けるテストを選んで実行してもよい。<!-- EV-178 -->

### 9.3 実行時間に見合わないテストを作らない

テストの性質には、互いに干渉するものがある。例えば、テストを本番の振る舞いに近づけるほど、テストは遅くなる。<!-- EV-179 -->

速さと本番の振る舞いの予測性との釣り合いは、[7.2](#72-実物を優先し代わりはテストの目的で選ぶ)及び[9.2](#92-変更ごとのciでは高速で確実なテストだけを実行する)の基準で決める。

次のテストは、実行時間に見合う価値を生まないため、作成しない。

a) 下位のテストレベルで検証済みの振る舞いを、上位のテストレベルで重ねて検証するテスト。上位のテストレベルのテストは、健全性の確認に使用し、欠陥を見つける主な手段にしない。<!-- EV-013、EV-014、EV-180 -->

b) カバレッジの値を上げるためだけに加える、価値の低いテスト。<!-- EV-181 -->

c) 遅い依存先を、[7.2](#72-実物を優先し代わりはテストの目的で選ぶ)の条件を満たさないのに実物のまま使うテスト。<!-- EV-186 -->

ユニットテストでは、スリープしない。<!-- EV-164 -->

### 9.4 不安定なテストを放置しない

結果が安定しないテストは、失敗の調査に時間を費やさせ、テストへの信頼を失わせる。結果が安定しないテストは、変更ごとのCIから除き、原因を修正するか、非決定的な依存先をTest Doubleに置き換える。<!-- EV-183、EV-189、EV-174、EV-184 -->

## 参考文献

| 本書の章 | 参考文献 | 概要 |
| --- | --- | --- |
| 4章<br>5章 | [JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01.pdf) | 組み合わせテスト、状態遷移テストのNスイッチカバレッジ及びシナリオベースドテストを含むテスト技法を扱う、JSTQBのシラバス。<!-- EV-034、EV-075、EV-036 --> |
| 4章 | [NIST Special Publication 800-142, Practical Combinatorial Testing](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-142.pdf) | 組み合わせテストのカバリングアレイ、直交表、制約、入力パラメーターの値の選び方及び網羅する組み合わせの因子の数を説明した、NISTの文書。 |
| 4章 | [5.7. A Glossary of DOE Terminology](https://www.itl.nist.gov/div898/handbook/pri/section7/pri7.htm) | 実験計画法の因子及び水準の用語を定義した、NIST/SEMATECHの統計手法ハンドブックの用語集。 |
| 4章 | [CPRE Online Glossary – CPRE](https://cpre.ireb.org/en/downloads-and-resources/glossary#actor) | アクター及びユースケースを含む要求工学の用語を定義した、IREBの用語集。 |
| 3章 | [Test Organization - The Rust Programming Language](https://doc.rust-lang.org/book/ch11-03-test-organization.html) | Rustのunit tests及びintegration testsを説明する。 |
| 3章 | [Installation \| Playwright](https://playwright.dev/docs/intro) | end-to-endテストのフレームワークを示す。 |
| 3章 | [airflow/contributing-docs/testing/integration_tests.rst at main · apache/airflow · GitHub](https://github.com/apache/airflow/blob/main/contributing-docs/testing/integration_tests.rst) | 外部サービスとの相互作用を確認するAirflowのintegration testsを説明する。 |
| 5章 | [Mocks Aren't Stubs](https://martinfowler.com/articles/mocksArentStubs.html) | 状態検証と振る舞い検証との違いを説明する。 |
| 5章 | [Google Testing Blog: Testing on the Toilet: Testing State vs. Testing Interactions](https://testing.googleblog.com/2013/03/testing-on-toilet-testing-state-vs.html) | 状態の検証を既定とする理由を示す。 |
| 2章<br>6章 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch12.html) | 公開APIを利用者と同じ方法で呼び出すテストの考え方を示す。 |
| 5章<br>7章<br>9章 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch13.html) | Test Doubleの使い方の指針、実物の実装を使うかを実行時間、決定性及び依存先の構築で判断する方法、並びにFakeを実物と同じテストで検証する契約テストを示す。 |
| 3章<br>4章<br>9章 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch11.html) | テストの規模の定義、最も小さいテストを書く方針、故障を模擬するテスト、上位のテストレベルのテストの役割及び不安定なテストの費用を示す。 |
| 9章 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch23.html) | 変更ごとに実行するテストと、マージ後に実行するテストとの分け方を示す。 |
| 7章 | [Contract Test](https://martinfowler.com/bliki/ContractTest.html) | Test Doubleの応答が実物の外部サービスの応答と一致することを確かめる契約テストを説明する。 |
| 2章<br>5章 | [Google Testing Blog: Testing on the Toilet: Change-Detector Tests Considered Harmful](https://testing.googleblog.com/2015/01/testing-on-toilet-change-detector-tests.html) | 実装の写しになったテストが欠陥を捉えず、保守の費用だけを増やすことを示す。 |
| 7章 | [Test Double](https://martinfowler.com/bliki/TestDouble.html) | Test Doubleの種類を説明する。 |
| 2章 | [JUnit – Frequently Asked Questions](https://junit.org/junit4/faq.html) | JUnitの使い方及びテストの書き方に関するよくある質問に回答する。 |
| 4章<br>9章 | [Code Coverage Best Practices](https://testing.googleblog.com/2020/08/code-coverage-best-practices.html) | コードカバレッジの使い方と目標値の決め方の指針を示す。 |
| 2章<br>3章<br>4章<br>9章 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) | テストと品質保証との関係、テストレベルの名称及び焦点、テストピラミッド並びにデシジョンテーブルテストを説明したJSTQBのシラバス。 |
| 3章<br>4章<br>5章<br>7章 | [ISTQB Glossary](https://glossary.istqb.org/ja_JP/search) | ソフトウェアテストの用語の定義を示したISTQBの用語集。日本語版はJSTQBが翻訳しており、CC BY 4.0で提供されている。 |
| 4章 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) | ホワイトボックスカバレッジの基準と選び方、及びフォールトインジェクションテストを含む信頼性テストを説明したJSTQBのシラバス。 |
| 4章 | [技術文書作成ガイドライン](../documentation/technical-document-guidelines.md) | 表の空欄の書き方を含む、技術文書の書き方の規則。 |
| 8章 | [rust/src/tools/tidy/Readme.md at main · rust-lang/rust · GitHub](https://github.com/rust-lang/rust/blob/main/src/tools/tidy/Readme.md) | Rustプロジェクトの構成、方針及びドキュメントを検査するtidyの検査項目と実行方法を説明する。 |
| 2章<br>4章 | [NPR 7150.2D - AppendixA](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=AppendixA) | セーフティクリティカル及びミッションクリティカルソフトウェアを定義した、NASAのソフトウェア工学の要求事項。 |
| 4章 | [NPR 7150.2D - Chapter3](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter3) | セーフティクリティカルソフトウェアのコンポーネントに、MC/DCによる100 %のコードカバレッジを求める、NASAのソフトウェア工学の要求事項。 |
| 9章 | [Test encyclopedia - Bazel Documentation](https://bazel.build/reference/test-encyclopedia) | テストの規模と既定のタイムアウトとの対応を示す。 |
| 9章 | [Shift testing left with unit tests - Azure DevOps \| Microsoft Learn](https://learn.microsoft.com/en-us/devops/develop/shift-left-make-testing-fast-reliable) | ユニットテストの実行時間の目安と、信頼できないテストの費用を示す。 |
| 9章 | [Continuous Integration](https://martinfowler.com/articles/continuousIntegration.html) | 10分のビルドの目安と、遅いテストを後段のビルドで実行するデプロイメントパイプラインを説明する。 |
| 9章 | [Controlling How Tests Are Run - The Rust Programming Language](https://doc.rust-lang.org/book/ch11-02-running-tests.html) | 時間のかかるテストを通常の実行から除き、必要なときに実行する方法を示す。 |
| 9章 | [Tags \| Pester](https://pester.dev/docs/usage/tags) | タグを使って遅いテスト及び不安定なテストを実行から除外する方法を示す。 |
| 9章 | [TestDesiderata \| Optimize the value of your tests by choosing how to tradeoff among various valuable properties.](https://testdesiderata.com/) | テストに望まれる性質と、性質どうしの干渉を説明する。 |

<!--
根拠表

根拠IDは、本文の文末及び表の行末に記載したIDに対応する。箇条書きの項目は“／”で区切って示す。

| 根拠ID | 資料 | 引用 |
| --- | --- | --- |
| EV-001 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch12.html) Test via Public APIs | Tests using only public APIs are, by definition, accessing the system under test in the same manner that its users would. |
| EV-002 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch12.html) Test via Public APIs | When we say "public API" in this context, we’re really talking about the API exposed by that unit to third parties outside of the team that owns the code. |
| EV-003 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch12.html) Test via Public APIs | Such tests are more realistic and less brittle because they form explicit contracts: if such a test breaks, it implies that an existing user of the system will also be broken. |
| EV-004 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch12.html) Test Behaviors, Not Methods | There’s a better way: rather than writing a test for each method, write a test for each behavior. A behavior is any guarantee that a system makes about how it will respond to a series of inputs while in a particular state. |
| EV-005 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.1 | ブラックボックステスト技法（仕様ベース技法とも呼ばれる）は、テスト対象の内部構造を参照することなく、仕様上の振る舞いの分析に基づくものである。したがって、テストケースは、ソフトウェアの実装方法とは無関係である。 |
| EV-006 | [Google Testing Blog: Testing on the Toilet: Change-Detector Tests Considered Harmful](https://testing.googleblog.com/2015/01/testing-on-toilet-change-detector-tests.html) 第3段落 | That test is clearly not useful: it contains an exact copy of the code under test and acts like a checksum. A correct or incorrect program is equally likely to pass a test that is a derivative of the code under test. |
| EV-007 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 2.2.2 | 非機能テストの主な目的は、非機能的なソフトウェア品質特性をチェックすることである。ISO/IEC 25010 標準では、非機能ソフトウェア品質特性について、以下のように分類している：性能効率性／互換性／使用性／信頼性／セキュリティ／保守性／移植性 |
| EV-008 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 1.3 | 2.全数テストは不可能 すべてをテストすることは、ごく単純なソフトウェア以外では非現実的である（Manna 1978）。全数テストの代わりに、テスト技法（第 4 章参照）、テストケースの優先順位付け（5.1.5 項参照）、リスクベースドテスト（5.2 節参照）を用いて、テストにかける労力を集中すべきである。 |
| EV-009 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 5.2.3 | リスクアセスメントでは、識別したリスクを分類し、リスクの可能性、リスクの影響、レベルを決定し、優先順位を付け、対処法を提案する。 |
| EV-010 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 5.2.3 | その結果は、以下のように使用する：実施するテスト範囲の決定／該当するテストレベルの決定と、実施するテストタイプの提案／採用するテスト技法と達成すべきカバレッジの決定／各タスクに必要なテスト工数の見積り／重要な欠陥をできるだけ早く発見するためのテストの優先順位づけ／リスクを低減するためにテストに加えて何らかの活動を採用できるかどうかを判断 |
| EV-011 | [JUnit – Frequently Asked Questions](https://junit.org/junit4/faq.html) How simple is 'too simple to break'? | The general philosophy is this: if it can't break on its own, it's too simple to break. First example is the getX() method. Suppose the getX() method only answers the value of an instance variable. In that case, getX() cannot break unless either the compiler or the interpreter is also broken. For that reason, don't test getX(); there is no benefit. The same is true of the setX() method, although if your setX() method does any parameter validation or has any side effects, you likely need to test it. |
| EV-012 | [JUnit – Frequently Asked Questions](https://junit.org/junit4/faq.html) How simple is 'too simple to break'? | Next example: suppose you have written a method that does nothing but forward parameters into a method called on another object. That method is too simple to break. |
| EV-013 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 5.1.6 | また、ユニット（コンポーネント）テスト、統合（コンポーネント統合）テスト、エンドツーエンドテストを定義する一般的なモデルもある。 |
| EV-014 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 5.1.6 | レイヤーが高いほど、テストの粒度が粗くなり、テストの分離が少なくなり、テスト実行時間は遅くなる。最下位レイヤーのテストは、小さく、分離され、速く、機能の一部をチェックするため、通常、妥当なカバレッジを達成するためには多くのテストが必要となる。 |
| EV-015 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 2.2.1 | コンポーネントテスト（ユニットテストとも呼ばれる）は、コンポーネントを単独でテストすることに焦点を当てる。 |
| EV-016 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 2.2.1 | コンポーネント統合テスト（ユニット統合テストとも呼ばれる）は、コンポーネント間のインターフェース、および相互処理に焦点を当てる。 |
| EV-017 | [ISTQB Glossary](https://glossary.istqb.org/ja_JP/search?term=%E7%B5%B1%E5%90%88%E3%83%86%E3%82%B9%E3%83%88&exact_matches_first=true) “統合テスト” | 統合テスト（integration testing）：コンポーネント間、またはシステム間の相互作用に焦点を当てたテストレベル。／コンポーネント統合テスト：複数コンポーネントの統合テスト。／システム統合テスト：複数システムの統合テスト。 |
| EV-018 | [Test Organization - The Rust Programming Language](https://doc.rust-lang.org/book/ch11-03-test-organization.html) “Test Organization” | Unit tests are small and more focused, testing one module in isolation at a time, and can test private interfaces. |
| EV-019 | [Test Organization - The Rust Programming Language](https://doc.rust-lang.org/book/ch11-03-test-organization.html) “Test Organization” | Integration tests are entirely external to your library and use your code in the same way any other external code would, using only the public interface and potentially exercising multiple modules per test. |
| EV-020 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 2.2.1 | システムテストは、多くの場合、エンドツーエンドのタスクに対する機能テストや品質特性に対する非機能テストといったシステムやプロダクト全体の振る舞いや能力の全般に焦点を当てる。 |
| EV-021 | [Installation \| Playwright](https://playwright.dev/docs/intro) “Introduction” | Playwright Test is an end-to-end test framework for modern web apps. |
| EV-022 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 2.2.1 | システム統合テストは、テスト対象システムと他のシステム、外部サービスとのインターフェースのテストに焦点を当てる。 |
| EV-023 | [airflow/contributing-docs/testing/integration_tests.rst at main · apache/airflow · GitHub](https://github.com/apache/airflow/blob/main/contributing-docs/testing/integration_tests.rst) “Airflow Integration Tests” | Integration tests in Airflow check the interactions between Airflow components and external services that could run as separate Docker containers, without connecting to an external API on the internet.／The integration tests are all stored in the tests/integration folder |
| EV-024 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 2.2.1 | 受け入れテストは、妥当性確認と、デプロイの準備ができていることの実証に焦点を当てる。これは、システムがユーザーのビジネスニーズを満たしていることを意味する。 |
| EV-025 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 2.2.1 | 受け入れテストの主な形式としては、ユーザー受け入れテスト(UAT)、運用受け入れテスト、契約、および規制による受け入れテスト、アルファテストおよびベータテストがある。 |
| EV-026 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 1.4.1 | テスト分析は、テストベースを分析して、テスト可能なフィーチャーを識別し、関連するテスト条件を定義して優先順位を付けるとともに、関連するリスクとリスクレベルを分析することを含む |
| EV-027 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 1.4.1 | この活動には、多くの場合、テストケースの入力を指定するためのガイドとして機能するカバレッジアイテムの識別が含まれる。 |
| EV-028 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.1 | 同値分割法(EP)は、ある特定のパーティションのすべての要素がテスト対象によって同等に処理されることを想定して、データをパーティション（これを同値パーティションと呼ぶ）に分割する。 |
| EV-029 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.1 | 同値パーティションは、入力、出力、構成アイテム、内部値、時間関連の値、インターフェースパラメーターなど、テスト対象に関連するあらゆるデータ要素について識別できる。 |
| EV-030 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.2 | 境界値分析（BVA）は、同値パーティションの境界を確認することに基づいた技法である。したがって、BVA は順序性のあるパーティションにのみ使用できる。 |
| EV-031 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.3 | デシジョンテーブルは、条件のさまざまな組み合わせがどのようにさまざまな結果をもたらすかを仕様化しているシステム要件の実装をテストするために使用する。 |
| EV-032 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.4 | 状態遷移図は、システムの取り得る状態と有効な遷移を示すことで、システムの振る舞いをモデル化する。 |
| EV-033 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.4 | 状態表は、状態遷移図に相当するモデルである。行は状態を表し、列はイベント（存在する場合はガード条件）を表す。テーブルの項目（セル）は遷移を表し、ターゲット状態、ガード条件、および定義されている場合は結果のアクションを含む。 |
| EV-034 | [JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01.pdf) 3.1.2 | ソフトウェアの故障の中には、パラメーター値の特定の組み合わせから発生するものがあり、相互作用の故障として知られている。 |
| EV-035 | [JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01.pdf) 3.1.2 | 特定のパラメーター - 値ペアは、パラメーターとその値で構成される（例えば、'(色,赤)'）。 |
| EV-036 | [JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01.pdf) 3.2.3 | シナリオベースドテストは、現実的なシナリオの中でテストアイテムの振る舞いを評価する。 |
| EV-037 | [JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01.pdf) 3.2.3 | 本シラバスでは、アクティビティ図とユースケースの2つのモデルについて説明する。 |
| EV-038 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.4.2 | 探索的テストは、仕様がほとんどなかったり、不十分であったり、テストのスケジュールに余裕がなかったりする場合に役立つ。 |
| EV-039 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.4.2 | 探索的テストでは、活動を体系的にするためにセッションベースドテストを使用する場合がある。セッションベースドアプローチでは、探索的テストをあらかじめ決められた時間枠内で行う。テスト担当者はテスト目的を含むテストチャーターに従ってテスト実行をする。 |
| EV-040 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.1 | パーティションは、重複してはならず、空でない集合でなければならない。 |
| EV-041 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.1 | 有効な値を包含するパーティションを有効パーティションと呼ぶ。無効な値を包含するパーティションは、無効パーティションと呼ぶ。 |
| EV-042 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.1 | 例えば、有効な値は、テスト対象が処理すべきもの、また仕様書に処理が定義されているものと解釈できる。無効な値は、テスト対象が無視または拒絶すべきもの、あるいはテスト対象の仕様書に処理が定義されていないものと解釈できる。 |
| EV-043 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.1 | EP では、カバレッジアイテムは同値パーティションである。カバレッジ 100％を達成するために、この技法では、テストケースは、識別されたすべてのパーティション（無効パーティションを含む）を、少なくとも 1 回はカバーするように通過しなければならない。 |
| EV-044 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.1 | イーチチョイスカバレッジは、テストケースが各パーティションセットから各パーティションを少なくとも 1 回は通すことを要件とする。 |
| EV-045 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.2 | 1 つのパーティションの最小値と最大値はその境界値となる。 |
| EV-046 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.2 | 2 値 BVA（Craig 2002、Myers 2011）では、境界値ごとに 2 つのカバレッジアイテムがある。2 つのカバレッジアイテムとは、この境界値と、隣接するパーティションに属するその最も近い隣接値である。 |
| EV-047 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.2 | 3 値 BVA（Koomen 2006、O’Regan 2019）では、境界値ごとに 3 つのカバレッジアイテム（この境界値とその両方の隣接値）がある。 |
| EV-049 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.3 | 条件とアクションは表の行となる。各列は、条件の一意な組み合わせを定義する判定のルールと、関連するアクションに対応する。 |
| EV-050 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.3 | "T"（真）は、条件が満たされていることを意味する。 |
| EV-051 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.3 | "F"（偽）は、条件が満たされていないことを意味する。 |
| EV-052 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.3 | "-"は、その条件の値がアクションの結果に無関係であることを意味する。 |
| EV-053 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.3 | "N/A"は、その条件が与えられたルールに対して実行不可能であることを意味する。 |
| EV-054 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.3 | "X"は、そのアクションが発生すべきことを意味する。 |
| EV-055 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.3 | 空白は、そのアクションが発生すべきではないことを意味する。 |
| EV-057 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.3 | その他の表記を使うこともある。 |
| EV-058 | [技術文書作成ガイドライン](../documentation/technical-document-guidelines.md#16-表) 16 | 表の一部に空欄がある場合は、“−”を入れる。 |
| EV-059 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.3 | 拡張指定デシジョンテーブルでは、条件やアクションの一部または全部が複数の値（例えば、範囲のある数値、同値パーティション、離散値）を取ることもある。 |
| EV-061 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.3 | 実行不可能な条件の組み合わせを含む列を削除することで、表を簡略化することができる。また、いくつかの条件が結果に影響しない列を 1 つの列に統合することで、表を最小化することができる。 |
| EV-062 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.3 | デシジョンテーブルテストでは、カバレッジアイテムは、実行可能な条件の組み合わせを含む列である。カバレッジを 100%にするために、この技法では、テストケースはこれらの列をすべて通過する必要がある。 |
| EV-064 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.4 | 一般的な遷移の構文は次の通りラベル付けする：「イベント［ガード条件］／アクション」。 |
| EV-065 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.4 | 状態遷移図とは対照的に、状態表は無効な遷移を明示的に示し、空のセルで表す。 |
| EV-068 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.4 | 全遷移カバレッジでは、カバレッジアイテムは、状態表に示されるすべての遷移である。100%の全遷移カバレッジを達成するためには、テストケースはすべての有効な遷移を通過し、無効な遷移の実行を試みなければならない。 |
| EV-069 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 5.2.3 | その結果は、以下のように使用する：実施するテスト範囲の決定／該当するテストレベルの決定と、実施するテストタイプの提案／採用するテスト技法と達成すべきカバレッジの決定／各タスクに必要なテスト工数の見積り／重要な欠陥をできるだけ早く発見するためのテストの優先順位づけ |
| EV-070 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.4 | 全状態カバレッジでは、カバレッジアイテムは状態である。 |
| EV-071 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.4 | 全状態カバレッジは、すべての遷移を通さなくても達成できることが一般的であるため、有効遷移カバレッジよりも弱い。 |
| EV-072 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.4 | 有効遷移カバレッジ（0 スイッチカバレッジとも呼ばれる）では、カバレッジアイテムは単一の有効な遷移である。 |
| EV-073 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.4 | 有効遷移カバレッジは、最も広く使われているカバレッジ基準である。 |
| EV-074 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.4 | 全遷移カバレッジは、ミッションクリティカルおよびセーフティクリティカルソフトウェアの最低要件とすべきである。 |
| EV-075 | [JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01.pdf) 3.2.2 | 1スイッチとは、1つの状態における入出遷移のペアである。N-スイッチをその末端で有効な次の状態遷移に拡張すると、N+1スイッチとなる。0スイッチと1スイッチのカバレッジは、実際には頻繁に使用される。 |
| EV-076 | [JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01.pdf) 3.2.2 | Nスイッチの数はNに比例して指数関数的に増加するため、2スイッチ以上での100%カバレッジは、イベントの予期しないシーケンスによって故障が起こるリスクが高い場合に限って適切である。 |
| EV-077 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.4 | 1 つのテストケースで無効な遷移を 1 つだけテストすることで、欠陥のマスキング（ある欠陥が別の欠陥の検出を妨げてしまうこと）を避けることができる。 |
| EV-078 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.4 | 通常、1 つのテストケースは、状態間のいくつかの遷移をカバーすることができる。 |
| EV-079 | [JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01.pdf) 3.1.2 | 組み合わせテストでは、テスト条件は通常、構成パラメーターまたは入力データを組み合わせる。 |
| EV-080 | [JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01.pdf) 3.1.2 | 多くの値を持つパラメーターについては、まずEPを適用して、その数と、結果として得られる組み合わせの集合を減らすことができる。 |
| EV-081 | [NIST Special Publication 800-142, Practical Combinatorial Testing](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-142.pdf) 4.1 | Therefore, we must select representative values for the hour parameter. This problem occurs in all types of testing, not just with combinatorial methods, and good methods have been developed to deal with it. Most testers are already familiar with two of these: equivalence partitioning and boundary value analysis. |
| EV-082 | [ISTQB Glossary](https://glossary.istqb.org/ja_JP/search?term=%E3%83%9A%E3%82%A2%E3%83%AF%E3%82%A4%E3%82%BA%E3%83%86%E3%82%B9%E3%83%88&exact_matches_first=true) “ペアワイズテスト” | ブラックボックステスト技法の一つ。パラメータと値のペアの組み合わせを使うためのテストケースを設計する。 |
| EV-083 | [JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01.pdf) 3.1.2 | ペアワイズカバレッジでは、カバレッジアイテムは任意の2つのパラメーターに関するパラメーター - 値ペアの組み合わせである。 |
| EV-086 | [NIST Special Publication 800-142, Practical Combinatorial Testing](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-142.pdf) Appendix A | The covering array relaxes the restriction that each combination is covered exactly the same number of times. Thus covering arrays may result in some test duplication, but they offer the advantage that they can be computed for much larger problems than is possible for orthogonal arrays. |
| EV-087 | [JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01.pdf) 3.5.1 | リスクレベルが高いほど、より厳密なカバレッジが必要となる場合がある（例： ペアワイズカバレッジではなく、組み合わせカバレッジにおける全組み合わせ）。しかし、TAは常にカバレッジの強さと必要なテスト工数のトレードオフを考慮しなければならない。 |
| EV-088 | [NIST Special Publication 800-142, Practical Combinatorial Testing](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-142.pdf) Appendix A | In every N x t subarray, each t-tuple occurs exactly λ times.／As one might suspect, it can be very challenging to fit all combinations to be covered into a set of tests exactly the same number of times. |
| EV-089 | [JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01.pdf) 3.1.2 | 最終的なテストケースの数は、パラメーター-値ペア間の制約、問題のあることがわかっているため手動で追加した組み合わせ、あるいは無効な組み合わせや実行不可能な組み合わせによって影響を受ける場合がある。 |
| EV-090 | [JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01.pdf) 3.2.3 | シナリオベースドテストは、システムテストや受け入れテストで実施することが多い。 |
| EV-091 | [JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01.pdf) 3.2.3 | ユースケースは、ユーザーとシステム、またはシステム間の相互作用を表す、アクションのテキストまたはグラフィカルな記述である。 |
| EV-092 | [CPRE Online Glossary – CPRE](https://cpre.ireb.org/en/downloads-and-resources/glossary#actor) “Actor”（↑は用語集の別の項目へのリンクを表す。） | A person in some ↑role, a ↑system or a technical device in the context of a subject under consideration that interacts with that subject. |
| EV-093 | [ISTQB Glossary](https://glossary.istqb.org/ja_JP/search?term=%E4%BA%8B%E5%89%8D%E6%9D%A1%E4%BB%B6&exact_matches_first=true) “事前条件” | 事前条件：テスト実行前に、テストアイテムおよびテスト環境が満たすべき状態。 |
| EV-094 | [JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01.pdf) 3.2.3 | メインシナリオ（いわゆる「ハッピーパス」） - ユーザーの視点から特定のゴール達成につながる、典型的で期待される一連のアクション。ユースケースは1つのメインシナリオしか持つことができない。 |
| EV-095 | [JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01.pdf) 3.2.3 | 拡張（または代替シナリオ）-メインシナリオ以外の一連のアクションで、最終的にメインシナリオのゴール達成につながる。 |
| EV-096 | [JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01.pdf) 3.2.3 | 例外 - 予期せぬアクション（異常な使用や無効な入力など）により、メインシナリオのゴールを達成できない一連のアクション。 |
| EV-097 | [ISTQB Glossary](https://glossary.istqb.org/ja_JP/search?term=%E4%BA%8B%E5%BE%8C%E6%9D%A1%E4%BB%B6&exact_matches_first=true) “事後条件” | 事後条件：テストの実行終了時に、テストアイテムおよびテスト環境が満たすべき状態。 |
| EV-098 | [JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01.pdf) 3.2.3 | アクティビティ図とは、システム内のワークフローをグラフィカルに表現したものである。／アクティビティ図の主な要素は、開始ノードと終了ノード、アクション、遷移、判定ノード、マージノード、フォークノード、ジョインノード、スイムレーンである。 |
| EV-099 | [JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01.pdf) 3.2.3 | シナリオは、シナリオモデルにさまざまなカバレッジ基準を適用することによって識別できる（Koomen et al., 2006）。 |
| EV-100 | [JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01.pdf) 3.2.3 | シナリオベースドテストでは、TAは、シナリオ（すなわち、カバレッジアイテム）をカバーするテストケースを、多くの場合、リスクベースの優先順位に従って設計する。 |
| EV-101 | [JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01.pdf) 3.2.3 | シナリオベースのカバレッジは、実行したシナリオ数を識別した全シナリオ数で割った数で測定できる。 |
| EV-102 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.1 | 経験ベースのテスト技法は、ブラックボックスやホワイトボックスのテスト技法では見逃してしまうような欠陥も検出することができる。したがって、経験ベースのテスト技法は、ブラックボックスやホワイトボックスのテスト技法を補完するものである。 |
| EV-103 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.4.1 | エラー推測は、エラー、欠陥、故障の発生をテスト担当者の以下の知識に基づいて予測する技法である。アプリケーションの過去の動作状況／開発担当者が起こしやすいエラーの種類と、そのエラーに起因する欠陥の種類／他の類似アプリケーションで発生した故障の種類 |
| EV-104 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.4.1 | 一般に、エラー、欠陥および故障は、入力（例えば、正しい入力が受け付けられない、パラメーターの誤りまたは不足）、出力（例えば、誤った形式、誤った結果）、論理（例えば、条件の不足、誤った演算子）、計算（例えば、誤ったオペランド、誤った計算）、インターフェース（例えば、パラメーターの不一致、互換性のない型）またはデータ（例えば、誤った初期化、誤った型）に関連することがある。 |
| EV-105 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 4.4.4 | フォールトインジェクションテストは、システムの環境における欠陥（例えば、電源の故障、形式が正しくない入力メッセージ、プロセスやサービスが利用できない、ファイルが見つからない、メモリが利用できない）、及び、システム自体の欠陥（例えば、宇宙線によるビットの反転、設計不良、コーディング不良）が存在する場合のシステムの堅牢性をテストするものである。 |
| EV-106 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 2.2.3 | リグレッションテストでは、すでに確認テスト済みの修正を含め、変更によって悪影響が生じないことを確認する。これらの悪影響は、変更を加えた同じコンポーネント、同じシステム内の他のコンポーネント、あるいは接続されている他システムにも影響を及ぼす可能性がある。リグレッションテストは、テスト対象そのものに限らず、環境に関連する場合もある。まず、リグレッションテストの拡張を最適化するため、影響度分析を行うことが望ましい。影響度分析は、ソフトウェアのどの部分に影響が及ぶかを示す。 |
| EV-107 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 4.9 | 運用プロファイルは、信頼性テストや性能テストなどを含む、いくつかの非機能テストタイプでテスト仕様書の一部として使用される。これらは、テストする要件に「指定された条件下で」という制約が含まれる場合、これらの条件を定義するために使用することができるため、特に有用である。 |
| EV-108 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 4.9 | 運用プロファイルは、システムの利用パターンを定義するもので、通常、システムの利用者とシステムで実施される操作という観点から定義する。 |
| EV-109 | [Code Coverage Best Practices](https://testing.googleblog.com/2020/08/code-coverage-best-practices.html) 箇条書きの第4項目 | In fact a lot of the value of code coverage data is to highlight not what’s covered, but what’s not covered. |
| EV-110 | [Code Coverage Best Practices](https://testing.googleblog.com/2020/08/code-coverage-best-practices.html) 箇条書きの第3項目 | Code coverage does not guarantee that the covered lines or branches have been tested correctly, it just guarantees that they have been executed by a test. |
| EV-111 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 2.8 | テスト対象に対して要求されるホワイトボックスカバレッジを指定する場合、カバレッジ基準を 1 つだけ指定することが必要となる。（例えば、100%のステートメントカバレッジと 100%の MC/DC の両方を要求する必要はない）。 |
| EV-112 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.4 | 有効遷移カバレッジを完全に達成すると、全状態カバレッジを完全に保証する。全遷移カバレッジを達成することは、全状態カバレッジと有効遷移カバレッジの両方を保証することになる。 |
| EV-113 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.2 | 3 値 BVA は、2 値 BVA では見落とされた欠陥を検出する可能性があるため、2 値 BVA よりも厳密である。 |
| EV-114 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.2.1 | カバレッジは、少なくとも 1 つのテストケースによって通したパーティションの数を、識別されたパーティションの総数で割った値として測定し、パーセンテージで表す。 |
| EV-115 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 2.8 | どのホワイトボックステスト技法を使用するかの選択は、一般的にテスト対象の性質とその認識されるリスクに基づく。 |
| EV-116 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 2.8 | システムに対して達成すべきホワイトボックスのカバレッジレベルを決める際は、システムのさまざまな部分に対してそれぞれ異なったレベルを定義するのがごく普通であることに留意する。これは、システムの異なる部分がリスクに与える影響が異なるためである。 |
| EV-117 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 2.8 | しかし、通常、ブラックボックステスト技法を、最初に適用し、その後、カバレッジを測定し、要求したホワイトボックスのカバレッジレベルを達成しなかった場合にのみ、ホワイトボックステスト技法を使用する。 |
| EV-118 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 2.8 | ホワイトボックスカバレッジの要求レベルを指定する場合は、100%で指定するのが良い。／ISO 29119-4 で規定されているものでは、実行不可能なカバレッジアイテムを計算から除外できるため、カバレッジ 100%を達成可能な目標にすることができる。 |
| EV-119 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 2.2 | ステートメントカバレッジを完全に達成することは、テストされるすべてのコードに対して最低限考慮されるべきだが、実際には必ずしも可能ではない。 |
| EV-120 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 2.8 | このシラバスで扱うホワイトボックステスト技法では、ブランチカバレッジとデシジョンカバレッジはステートメントカバレッジを包含し、MC/DC はデシジョンカバレッジとブランチカバレッジを包含し、複合条件カバレッジは MC/DC を包含して |
| EV-121 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 2.3 | このレベルのカバレッジは、テストされるコードが重要、あるいはクリティカルである場合に考慮されるべきである |
| EV-122 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 2.4 | この技法は、複数の条件を含む判定がある場合に、ステートメントカバレッジやデシジョンカバレッジよりも強いレベルのカバレッジを提供する。／故障が大惨事を引き起こす可能性のあるソフトウェアをテストするときに使われる。 |
| EV-123 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 2.8.1 | コーディングスタイル - 判定の中に複数条件がないようなコードの書き方であれば、MC/DCや複数条件カバレッジなどのホワイトボックスカバレッジレベルを要件とするのは無駄である |
| EV-124 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 2.5 | この技法は、リスクの高いソフトウェアや、長時間クラッシュすることなく確実に動作することが求められる組込みソフトウェアなどのテストに用いられる。 |
| EV-125 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 2.7 | より徹底した API テストは、呼び出し可能なエンティティが少なくとも一度は確認できること、または可能なすべての関数を少なくとも一度は呼び出すことができることを確認する。 |
| EV-126 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 2.2 | 多くの場合、到達不可能なコードのために、ステートメントカバレッジを 100%にすることは不可能である。到達不能コードは一般に良いプログラミング手法とは考えられていないが、 |
| EV-127 | [Google Testing Blog: Testing on the Toilet: Change-Detector Tests Considered Harmful](https://testing.googleblog.com/2015/01/testing-on-toilet-change-detector-tests.html) 第4段落 | This is a change-detector test—it is a transformation of the same information in the code under test—and it breaks in response to any change to the production code, without verifying correct behavior of either the original or modified production code. |
| EV-128 | [Google Testing Blog: Testing on the Toilet: Change-Detector Tests Considered Harmful](https://testing.googleblog.com/2015/01/testing-on-toilet-change-detector-tests.html) 第5段落 | Change detectors provide negative value, since the tests do not catch any defects, and the added maintenance cost slows down development. |
| EV-129 | [Mocks Aren't Stubs](https://martinfowler.com/articles/mocksArentStubs.html) Regular Tests | This style of testing uses state verification: which means that we determine whether the exercised method worked correctly by examining the state of the SUT and its collaborators after the method was exercised. |
| EV-130 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch13.html) Prefer State Testing Over Interaction Testing | The primary issue with interaction testing is that it can’t tell you that the system under test is working properly; it can only validate that certain functions are called as expected. |
| EV-131 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch13.html) Prefer State Testing Over Interaction Testing | At Google, we’ve found that emphasizing state testing is more scalable; it reduces test brittleness, making it easier to change and maintain code over time. |
| EV-132 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch13.html) When Is Interaction Testing Appropriate? | You cannot perform state testing because you are unable to use a real implementation or a fake (e.g., if the real implementation is too slow and no fake exists). |
| EV-133 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch13.html) When Is Interaction Testing Appropriate? | Differences in the number or order of calls to a function would cause undesired behavior. Interaction testing is useful because it could be difficult to validate this behavior with state testing. For example, if you expect a caching feature to reduce the number of calls to a database, you can verify that the database object is not accessed more times than expected. |
| EV-134 | [Google Testing Blog: Testing on the Toilet: Testing State vs. Testing Interactions](https://testing.googleblog.com/2013/03/testing-on-toilet-testing-state-vs.html) What are some other examples of cases where you want to test interactions? | The code under test calls a method where differences in the number or order of calls would cause undesired behavior, such as side effects (e.g. you only want one email to be sent), latency (e.g. you only want a certain number of disk reads to occur) or multithreading issues (e.g. your code will deadlock if it calls some methods in the wrong order). |
| EV-135 | [Google Testing Blog: Testing on the Toilet: Testing State vs. Testing Interactions](https://testing.googleblog.com/2013/03/testing-on-toilet-testing-state-vs.html) 第5段落 | In general, interactions should be tested when correctness doesn't just depend on what the code's output is, but also how the output is determined. In the above example, you would only want to test interactions in addition to testing state if it's important that quicksort is used (e.g. the method would run too slowly with a different sorting algorithm), otherwise the test using interactions is unnecessary. |
| EV-136 | [Google Testing Blog: Testing on the Toilet: Testing State vs. Testing Interactions](https://testing.googleblog.com/2013/03/testing-on-toilet-testing-state-vs.html) What are some other examples of cases where you want to test interactions? | You're testing a UI where the rendering details of the UI are abstracted away from the UI logic (e.g. using MVC or MVP). In tests for your controller/presenter, you only care that a certain method of the view was called, not what was actually rendered, so you can test interactions with the view. |
| EV-137 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch13.html) Prefer to perform interaction testing only for state-changing functions | State-changing Functions that have side effects on the world outside the system under test.／In general, you should perform interaction testing only for functions that are state-changing. |
| EV-138 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch13.html) Prefer to perform interaction testing only for state-changing functions | Performing interaction testing for non-state-changing functions is usually redundant given that the system under test will use the return value of the function to do other work that you can assert. |
| EV-139 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch13.html) Avoid overspecification | When performing interaction testing, we should aim to apply the same principle by avoiding overspecifying which functions and arguments are validated. |
| EV-140 | [ISTQB Glossary](https://glossary.istqb.org/ja_JP/search?term=%E3%83%90%E3%83%83%E3%82%AF%E3%83%84%E3%83%BC%E3%83%90%E3%83%83%E3%82%AF%E3%83%86%E3%82%B9%E3%83%88&exact_matches_first=true) “バックツーバックテスト” | バックツーバックテスト：疑似オラクルを使用するテストアプローチ。 |
| EV-141 | [ISTQB Glossary](https://glossary.istqb.org/ja_JP/search?term=%E7%96%91%E4%BC%BC%E3%82%AA%E3%83%A9%E3%82%AF%E3%83%AB&exact_matches_first=true) “疑似オラクル” | 疑似オラクル（pseudo-oracle）：同じテスト入力を与えて、元のテストアイテムの結果と比較するために使う、独立に派生させたテストアイテムのバリアント |
| EV-142 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch12.html) Test via Public APIs | As a result, the test is brittle, and almost any refactoring of the system under test (such as renaming its methods, factoring them out into a helper class, or changing the serialization format) would cause the test to break, even if such a change would be invisible to the class’s real users. |
| EV-143 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch12.html) Strive for Unchanging Tests | When an engineer refactors the internals of a system without modifying its interface, whether for performance, clarity, or any other reason, the system’s tests shouldn’t need to change. |
| EV-144 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch12.html) Test via Public APIs | If a method or class exists only to support one or two other classes (i.e., it is a "helper class"), it probably shouldn’t be considered its own unit, and its functionality should be tested through those classes instead of directly. |
| EV-145 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch12.html) Test State, Not Interactions | Interaction tests tend to be more brittle than state tests for the same reason that it’s more brittle to test a private method than to test a public method: interaction tests check how a system arrived at its result, whereas usually you should care only what the result is. |
| EV-146 | [Test Double](https://martinfowler.com/bliki/TestDouble.html) 箇条書きの第1項目 | Dummy objects are passed around but never actually used. Usually they are just used to fill parameter lists. |
| EV-147 | [Test Double](https://martinfowler.com/bliki/TestDouble.html) 箇条書きの第2項目 | Fake objects actually have working implementations, but usually take some shortcut which makes them not suitable for production (an InMemoryTestDatabase is a good example). |
| EV-148 | [Test Double](https://martinfowler.com/bliki/TestDouble.html) 箇条書きの第3項目 | Stubs provide canned answers to calls made during the test, usually not responding at all to anything outside what's programmed in for the test. |
| EV-149 | [Test Double](https://martinfowler.com/bliki/TestDouble.html) 箇条書きの第4項目 | Spies are stubs that also record some information based on how they were called. |
| EV-150 | [Test Double](https://martinfowler.com/bliki/TestDouble.html) 箇条書きの第5項目 | Mocks are pre-programmed with expectations which form a specification of the calls they are expected to receive. |
| EV-151 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch13.html) TL;DRs | A real implementation should be preferred over a test double. |
| EV-152 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch13.html) Prefer Realism Over Isolation | Using real implementations for dependencies makes the system under test more realistic given that all code in these real implementations will be executed in the test. |
| EV-153 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch13.html) Prefer Realism Over Isolation | We prefer realistic tests because they give more confidence that the system under test is working properly. |
| EV-154 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch13.html) Faking | If using a real implementation is not feasible within a test, the best option is often to use a fake in its place. |
| EV-155 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch13.html) When Is Stubbing Appropriate? | Rather than a catch-all replacement for a real implementation, stubbing is appropriate when you need a function to return a specific value to get the system under test into a certain state |
| EV-156 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch13.html) When Is Stubbing Appropriate? | Because a function’s behavior is defined inline in the test, stubbing can simulate a wide variety of return values or errors that might not be possible to trigger from a real implementation or a fake. |
| EV-157 | [ISTQB Glossary](https://glossary.istqb.org/ja_JP/search?term=%E5%A5%91%E7%B4%84&exact_matches_first=true) “契約” | 契約テスト（contract testing）：統合テストの一種。インターフェースが契約における定義どおりに使用されることを検証する。 |
| EV-158 | [Contract Test](https://martinfowler.com/bliki/ContractTest.html) 第2段落 | These check that all the calls against your test doubles return the same results as a call to the external service would. |
| EV-159 | [Contract Test](https://martinfowler.com/bliki/ContractTest.html) 第2段落 | A good way to deal with this is to continue to run your own tests against the double, but in addition to periodically run a separate set of contract tests. |
| EV-160 | [rust/src/tools/tidy/Readme.md at main · rust-lang/rust · GitHub](https://github.com/rust-lang/rust/blob/main/src/tools/tidy/Readme.md) Tidy | Tidy is the Rust project's custom internal linter and a crucial part of our testing and continuous integration (CI) infrastructure. It is designed to enforce a consistent style and formatting across the entire codebase, but its role extends beyond simple linting. Tidy also helps with infrastructure, policy, and documentation, ensuring the project remains organized, functional, and... tidy. |
| EV-161 | [rust/src/tools/tidy/Readme.md at main · rust-lang/rust · GitHub](https://github.com/rust-lang/rust/blob/main/src/tools/tidy/Readme.md) Tidy Checks | `style`: Check to enforce various stylistic guidelines on the Rust codebase.／`filenames`: Check to prevent invalid characters in file names.／`bins`: Prevent stray binaries from being checked into the source tree.／`deps` / `extdeps`: Check for valid licenses and sources for external dependencies.／`error_codes`: Check to ensure error codes are properly documented and tested. |
| EV-162 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch11.html) Test Size | in brief, small tests run in a single process, medium tests run on a single machine, and large tests run wherever they want |
| EV-163 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch11.html) Test Size | the most important qualities we want from our test suite are speed and determinism, regardless of the scope of the test |
| EV-164 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch11.html) Small tests | The other important constraints on small tests are that they aren’t allowed to sleep, perform I/O operations, or make any other blocking calls. |
| EV-165 | [Test encyclopedia - Bazel Documentation](https://bazel.build/reference/test-encyclopedia) Role of the test runner（表の行は列の値を空白で区切って示す。） | The whole test target (not individual methods or tests) is given a limited amount of time to run to completion.／short 60／moderate 300／long 900／Tests which do not explicitly specify a timeout have one implied based on the test’s size as follows:／small short／medium moderate／large long |
| EV-166 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch11.html) Medium tests | Medium tests can span multiple processes, use threads, and can make blocking calls, including network calls, to localhost. |
| EV-167 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch11.html) Large tests | Large tests remove the localhost restriction imposed on medium tests, allowing the test and the system being tested to span across multiple machines. |
| EV-168 | [Shift testing left with unit tests - Azure DevOps \| Microsoft Learn](https://learn.microsoft.com/en-us/devops/develop/shift-left-make-testing-fast-reliable) Unit test guidelines | Set strict guidelines for L0 and L1 unit tests. These tests need to be very fast and reliable. |
| EV-169 | [Shift testing left with unit tests - Azure DevOps \| Microsoft Learn](https://learn.microsoft.com/en-us/devops/develop/shift-left-make-testing-fast-reliable) Unit test guidelines | For example, average execution time per L0 test in an assembly should be less than 60 milliseconds.／The average execution time per L1 test in an assembly should be less than 400 milliseconds.／No test at this level should exceed 2 seconds. |
| EV-170 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch23.html) Presubmit versus post-submit | Our general rule of thumb is: only fast, reliable ones. |
| EV-171 | [Continuous Integration](https://martinfowler.com/articles/continuousIntegration.html) Keep the Build Fast | For most projects, however, the XP guideline of a ten minute build is perfectly within reason. |
| EV-172 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch23.html) Presubmit versus post-submit | On post-submit, you can accept longer times and some instability, as long as you have proper mechanisms to deal with it. |
| EV-173 | [Continuous Integration](https://martinfowler.com/articles/continuousIntegration.html) Keep the Build Fast | Since the secondary build may be much slower, it may not run after every commit. |
| EV-174 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch23.html) Presubmit versus post-submit | we don’t want to run unreliable tests on presubmit |
| EV-175 | [Controlling How Tests Are Run - The Rust Programming Language](https://doc.rust-lang.org/book/ch11-02-running-tests.html) Ignoring Tests Unless Specifically Requested | Sometimes a few specific tests can be very time-consuming to execute, so you might want to exclude them during most runs of `cargo test`. |
| EV-176 | [Tags \| Pester](https://pester.dev/docs/usage/tags) Tags | You can then use `-TagFilter` and `-ExcludeTagFilter` to run just the tests that you want.／Some of the tests are slow, some are flaky, and some only work on Linux. |
| EV-177 | [Controlling How Tests Are Run - The Rust Programming Language](https://doc.rust-lang.org/book/ch11-02-running-tests.html) Ignoring Tests Unless Specifically Requested | When you’re at a point where it makes sense to check the results of the `ignored` tests and you have time to wait for the results, you can run `cargo test -- --ignored` instead. |
| EV-178 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch23.html) Why presubmit isn’t enough | The main reason is that it’s too expensive.／selected based on a model that predicts their likelihood of detecting a failure |
| EV-179 | [TestDesiderata \| Optimize the value of your tests by choosing how to tradeoff among various valuable properties.](https://testdesiderata.com/) Test Desiderata | Some properties interfere with each other. Making tests more predictive of production behavior makes them slower. |
| EV-180 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch11.html) Test Scope | Larger tests act as sanity checks as the product develops; they should not be viewed as a primary method for catching bugs. |
| EV-181 | [Code Coverage Best Practices](https://testing.googleblog.com/2020/08/code-coverage-best-practices.html) 箇条書きの第3項目 | Focusing on getting the number as close as possible to 100% leads to a false sense of security. It could also be wasteful, burning machine cycles and creating technical debt from low-value tests that now need to be maintained. |
| EV-182 | [Code Coverage Best Practices](https://testing.googleblog.com/2020/08/code-coverage-best-practices.html) 箇条書きの第10項目 | While project wide goals above 90% are most likely not worth it, per-commit coverage goals of 99% are reasonable, and 90% is a good lower threshold. |
| EV-183 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch11.html) Case Study: Flaky Tests Are Expensive | Each investigation takes time away from something more productive that your team could be doing.／Our experience suggests that as you approach 1% flakiness, the tests begin to lose value. |
| EV-184 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch13.html) Determinism | But if flakiness happens often, it might be time to replace a real implementation with a test double |
| EV-185 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch13.html) How to Decide When to Use a Real Implementation | A real implementation is preferred if it is fast, deterministic, and has simple dependencies. |
| EV-186 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch13.html) Execution time | As a result, a test double can be very useful when the real implementation is slow. |
| EV-188 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch13.html) Dependency construction | When using a real implementation, you need to construct all of its dependencies. |
| EV-189 | [Shift testing left with unit tests - Azure DevOps \| Microsoft Learn](https://learn.microsoft.com/en-us/devops/develop/shift-left-make-testing-fast-reliable) Aim for test reliability | An unreliable test is organizationally expensive to maintain. |
| EV-190 | [5.7. A Glossary of DOE Terminology](https://www.itl.nist.gov/div898/handbook/pri/section7/pri7.htm) | Factors: Process inputs an investigator manipulates to cause a change in the output.／Treatment: A treatment is a specific combination of factor levels whose effect is to be compared with other treatments.／Treatment Combination: The combination of the settings of several factors in a given experimental trial. |
| EV-191 | [JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01.pdf) 3.1.2 | カバレッジアイテムを生成するためにツールが利用できるが、ペアワイズカバレッジを達成する最小のテストケース集合を見つけることは、一般に困難である。 |
| EV-192 | [NIST Special Publication 800-142, Practical Combinatorial Testing](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-142.pdf) 3.3.1 | One way around this problem is to delete tests and supplement the test suite with manually constructed test configurations to cover the deleted combinations, but covering array tools offer a better solution.／With ACTS we can specify constraints, which tell the tool not to include specified combinations in the generated test configurations. |
| EV-193 | [NPR 7150.2D - AppendixA](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=AppendixA) “Safety Critical” | A term describing any condition, event, operation, process, equipment, or system that could cause or lead to severe injury, major damage, or mission failure if performed or built improperly, or allowed to remain uncorrected. |
| EV-194 | [NPR 7150.2D - AppendixA](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=AppendixA) “Mission Critical Software” | Software that can cause, contribute to, or mitigate the loss of capabilities that are essential to the primary mission objectives. |
| EV-195 | [NPR 7150.2D - Chapter3](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter3) 3.7.4 | If a project has safety-critical software, the project manager shall ensure that there is 100 percent code test coverage using the Modified Condition/Decision Coverage (MC/DC) criterion for all identified safety-critical software components. |
| EV-196 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch11.html) Test Size | At Google, we classify every one of our tests into a size and encourage engineers to always write the smallest possible test for a given piece of functionality. |
| EV-197 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch11.html) Testing for failure | Instead of waiting for a failure, write automated tests that simulate common kinds of failures. This includes simulating exceptions or errors in unit tests and injecting Remote Procedure Call (RPC) errors or latency in integration and end-to-end tests. |
| EV-198 | [NIST Special Publication 800-142, Practical Combinatorial Testing](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-142.pdf) 2 | Testing all 4-way to 6-way combinations may therefore provide reasonably high assurance. |
| EV-199 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch13.html) Determinism | A test is deterministic if, for a given version of the system under test, running the test always results in the same outcome; that is, the test either always passes or always fails. |
| EV-200 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch13.html) When Should Fakes Be Written? | To reduce the number of fakes that need to be maintained, a fake should typically be created only at the root of the code that isn’t feasible for use in tests. For example, if a database can’t be used in tests, a fake should exist for the database API itself rather than for each class that calls the database API. |
| EV-201 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch13.html) Fakes Should Be Tested | A fake without tests might initially provide realistic behavior, but without tests, this behavior can diverge over time as the real implementation evolves. One approach to writing tests for fakes involves writing tests against the API’s public interface and running those tests against both the real implementation and the fake (these are known as contract tests). |
| EV-202 | [Contract Test](https://martinfowler.com/bliki/ContractTest.html) 第3段落 | Your regular pipeline is based on the rhythm of changes to your code, but these tests need to be based on the rhythm of changes to the external service. Often running just once a day is plenty. |
| EV-203 | [Contract Test](https://martinfowler.com/bliki/ContractTest.html) 第4段落 | A failure in a contract test shouldn't necessarily break the build in the same way that a normal test failure would. It should, however, trigger a task to get things consistent again. This may involve updating the tests and code to bring them back into consistency with the external service. |
| EV-204 | [Shift testing left with unit tests - Azure DevOps \| Microsoft Learn](https://learn.microsoft.com/en-us/devops/develop/shift-left-make-testing-fast-reliable) DevOps test taxonomy | L0 and L1 tests are unit tests, or tests that depend on code in the assembly under test and nothing else. L0 is a broad class of fast, in-memory unit tests. |
| EV-205 | [JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01.pdf) 3.5.2 | テスト設計を自動化する場合、TAはテストモデルを作成し、そのモデルからテストウェアを自動生成する。 |
| EV-206 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.1 | また、テスト技法は、テスト担当者がテスト分析やテスト設計の際に、テスト条件を定義し、カバレッジアイテムを識別し、テストデータを識別するのに役立つ。 |
| EV-207 | [JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/JSTQB-Syllabus.Advanced_TA_VersionV4.0.J01.pdf) 1.3.4 | 疑似オラクルとは、テスト対象と同じ仕様を満たす、独自に開発されたシステムのことである（例：レガシーシステム、テスト対象の簡易版）。 |
-->
