# PlantUML作成ガイドライン

## 1 はじめに

本書は、PlantUMLで読みやすく保守しやすい設計図を作成するための考え方と記述方法を説明します。

## 2 一つの図で説明する内容を絞る

### 2.1 読者が確認する内容から図を選ぶ

最初に、その図を読んで何を確認してほしいかを一文で表します。
説明する内容を絞ると、必要な要素と関係を選別できます。<!-- EV-002、EV-003 -->

例えば、注文処理の順序を確認する場合は、注文の受付から応答までをシーケンス図で示します。
システムの構成を確認する場合は、処理の順序を示す図とは別に、構成図を用意します。<!-- EV-001、EV-004 -->

図の種類と記載する範囲を[表1](#table-1)に示します。

<a id="table-1"></a>表1−図の種類と記載する範囲

| 図の種類 | 読者が確認する内容 | 記載する範囲 |
| --- | --- | --- |
| シーケンス図 | 誰が誰へ、どの順序で要求や応答を送るか。 | 一つの処理場面に関わる参加者とメッセージ。<!-- EV-001、EV-002 --> |
| クラス図 | クラスがどのような責務をもち、どのように関係するか。 | 説明する機能に必要なクラス、属性、操作及び関係。<!-- EV-003 --> |
| C4のシステムコンテキスト図 | 対象システムを誰が利用し、どの外部システムと関わるか。 | 対象システム、利用者及び外部システム。<!-- EV-024 --> |
| C4のコンテナ図 | システムを構成するアプリケーションやデータ保存先がどう連携するか。 | 対象システム内のアプリケーションやデータ保存先と、その外部との関係。<!-- EV-025 --> |
| C4のコンポーネント図 | 一つのアプリケーションなどの内部で、役割をどう分担するか。 | 対象とする一つのコンテナ内の構成要素と、その外部との関係。<!-- EV-026 --> |

C4は、ソフトウェアの構造を詳しさの異なる図に分けて表す方法です。
C4でいうコンテナは、アプリケーションやデータ保存先を表し、Dockerのコンテナーに限りません。<!-- EV-004、EV-005 -->

ソフトウェアの構成図は、C4モデルを基に、C4-PlantUMLで記述します。
システム全体と外部との関係にはシステムコンテキスト図、アプリケーションやデータ保存先の構成にはコンテナ図を使用し、内部の責務まで説明する場合にコンポーネント図を用意します。<!-- EV-004、EV-023、EV-024、EV-025、EV-026 -->

C4の全ての段階の図を一律に作成せず、読者の確認に必要な段階を選びます。
クラスや操作の詳細は、構成を示す図から分け、コードレベルの図として必要な範囲を示します。<!-- EV-003、EV-004 -->

### 2.2 正常系、異常系及び内部の詳細を分ける

シーケンス図は、一つの処理場面を中心に記述します。
正常時の流れが分岐に埋もれる場合は、異常時の流れや認証などの繰り返し現れる処理を別図に分けます。<!-- EV-002 -->

同じ図で直接比較する必要がある短い分岐は、`alt`と`else`で示します。
分岐ごとに参加者や処理が大きく異なる場合は、図を分け、それぞれの開始条件と結果を明記します。<!-- EV-002、EV-006 -->

別図の処理を示す場合は、`ref over`の枠に処理名と参照先のファイル名を記載します。
この枠は別図への参照を表示するもので、参照先のファイルを読み込んで処理を展開するものではありません。<!-- EV-006 -->

長い一連の処理を画像ごとに区切る場合には、`newpage`が利用できます。
ただし、本リポジトリの画像変換では1ファイルに1図を配置するため、独立して説明できる処理は別ファイルにします。<!-- EV-006 -->

C4の構成図は、同じ図で説明する要素の詳しさをそろえます。
対象システムの全体像と、一つのアプリケーション内のクラスの詳細は、それぞれ別図で示します。<!-- EV-004 -->

クラス図では、説明に必要な責務と関係を選びます。
関係を整理しても複雑さが残る場合は、対象クラスの責務や依存先が過剰になっていないかを設計の観点から確認します。<!-- EV-003 -->

要素数だけを図の分割基準にはしません。
参加者や構成要素が10個以上になる場合は、読者が一つの説明を追えるかを見直す目安とします。<!-- EV-002、EV-007 -->

## 3 要素と関係の意味を明確にする

### 3.1 表示名と識別名を分ける

要素は、関係線を記述する前に定義します。
表示名には読者が理解できる名称を付け、結線には`as`で指定した短い識別名を使用すると、表示名を修正しても関係を追跡できます。<!-- EV-006 -->

識別名は、役割を表す英数字とアンダースコアで記述します。
C4-PlantUMLのマクロでは、第1引数に同じ役割の識別名を指定します。<!-- EV-008 -->

C4の要素には、名称、要素の種類及び主要な責務の短い説明を記載します。
コンテナとコンポーネントには使用する技術も記載し、説明文を短くする際も、要素の役割を判断するための情報を残します。<!-- EV-028 -->

次の抜粋は、サインインの受付を担当する要素を、コンポーネント図で定義しています。<!-- EV-008 -->

```plantuml
Component(sign, "Sign In Controller", "MVC Rest Controller", "Allows users to sign in to the internet banking system")
```

### 3.2 矢印とラベルを一致させる

C4の構成図では、関係線を単方向で記述します。
双方向の通信を説明する必要がある場合は、送信方向ごとの関係線に分け、それぞれに送信内容を記載します。<!-- EV-009 -->

ラベルには、何をどうするかを記載します。
例えば、“連携”だけで済ませず、“注文データを送信する”と記述し、別プロセス間の通信では“HTTPS/JSON”などの通信方式も添えます。<!-- EV-009 -->

この単方向の扱いは、クラス図の全ての線には適用しません。
継承、集約、合成及び関連は、クラス間の意味に合う記法で表現します。<!-- EV-010 -->

シーケンス図では、要求と応答をそれぞれの送信方向に描きます。
同期呼び出し、非同期の送信及び応答には、図の中で統一した記法を使用します。<!-- EV-006、EV-011 -->

非同期の送信を開いた矢印で表す場合は、`->>`を使用します。
“非同期”というラベルだけを付けて同期呼び出しと同じ矢印にすると、呼び出し元が処理の完了を待つかどうかが伝わりません。<!-- EV-006、EV-011 -->

### 3.3 題名と凡例で単独でも理解できるようにする

題名には、図の種類と対象範囲を記載します。
図だけを参照した場合も、何を説明しているかを判断できるようにします。<!-- EV-009 -->

C4の構成図には、形、色、線及び略語の意味を説明する凡例を付けます。
`SHOW_LEGEND()`は、全ての要素と関係の定義後、`@enduml`の直前に記述します。<!-- EV-009、EV-029 -->

`SHOW_LEGEND()`は、それまでに図で使用された要素や関係の種類と設定から凡例を生成します。
先頭で呼び出すと、後から定義する内容が凡例に反映されません。<!-- EV-029 -->

シーケンス図などでは、色、線又は略語の意味に補足が必要な場合に、`legend`と`endlegend`で凡例を付けます。
標準記法だけを使用した単純な図で読み方が明らかな場合は、凡例を省略できます。<!-- EV-006、EV-012 -->

対象範囲や別図への参照は、題名、注記又は参照枠に記載します。
凡例では、読み方に必要な記号の説明を優先します。<!-- EV-006、EV-009 -->

## 4 自動配置と処理の意味に合わせて記法を選ぶ

### 4.1 全体の方向をそろえ、個別の配置指定を抑える

構成図では、最初に全体の進行方向をそろえ、自動配置で描画します。
通常のPlantUMLでは`top to bottom direction`又は`left to right direction`、C4-PlantUMLでは`LAYOUT_TOP_DOWN()`又は`LAYOUT_LEFT_RIGHT()`を使用します。<!-- EV-010、EV-013 -->

線の交差や読み順に問題が残る場合は、要素の分割やラベルの長さを先に見直します。
その後、必要な箇所だけに方向指定を加え、配置を改善しない指定は取り除きます。<!-- EV-002、EV-013 -->

個別の方向指定は、まず1〜2箇所を目安に調整します。
`-left-`や`-up-`、C4-PlantUMLの方向付き`Rel_`や`Lay_`を各要素へ一律に指定すると、配置の制約が増え、他の要素を修正した際の調整も増えます。<!-- EV-013 -->

シーケンス図では、参加者の宣言順で左右の並びを整えます。
構成図の進行方向の設定を流用せず、処理を開始する参加者からメッセージを追える並びにします。<!-- EV-006 -->

### 4.2 活性化や線の装飾は説明に必要な範囲で使用する

シーケンス図の活性化を表す細長い枠は、実行中の区間を説明する場合に使用します。
メッセージの順序だけを説明する図では、全ての参加者に`activate`と`deactivate`を記載する必要はありません。<!-- EV-006、EV-014 -->

オブジェクトの生成や破棄が説明に必要な場合は、`create`又は`destroy`を使用します。
活性化の終了とオブジェクトの破棄は意味が異なるため、区別して記述します。<!-- EV-006 -->

並行処理は`par`、対象の参加者について他の処理が割り込めない区間は`critical`で示します。
活性化の枠だけでは、並行処理や排他制御を表したことにはなりません。<!-- EV-006、EV-027 -->

色や矢印の形は、設計上の意味を伝える場合に使用します。
図の読み取りに影響する線種の区別は維持し、意味のない装飾の使い分けは増やしません。<!-- EV-009、EV-014 -->

## 5 図の内容と見た目を別々に管理する

### 5.1 図と共有する定義をファイルに分ける

図の定義は、文書から独立した`.puml`ファイルで管理します。
複雑な図の修正箇所を特定でき、複数の文書から同じ図を参照できます。<!-- EV-015 -->

ファイルの配置と画像の名前は、[PlantUML図の画像変換ガイドラインの4章 ファイルの配置](plantuml-image-guidelines.md#4-ファイルの配置)に従います。
共有する要素の定義は、図の定義ファイルと分け、内容が分かる名前のファイルに配置します。<!-- EV-016 -->

共有ファイルは、`!include`で読み込みます。
一つのファイルの一部分だけを再利用する場合は、`!startsub`と`!endsub`で範囲に名前を付け、`!includesub`でその部分を読み込みます。<!-- EV-016 -->

次の抜粋は、`BASIC`という同じ名前の二つの部分を、一つのファイル内に定義しています。<!-- EV-017 -->

```plantuml
!startsub BASIC
B -> B : stuff2
!endsub
C -> C : stuff3
!startsub BASIC
D -> D : stuff4
!endsub
```

このファイルを`file1.puml`として保存した場合、`!includesub file1.puml!BASIC`は`B`と`D`の行を読み込み、`C`の行は読み込みません。
処理の全体を別図として示す`ref over`と、ソースの一部を取り込む`!includesub`は、用途に応じて選びます。<!-- EV-006、EV-016 -->

文書表示環境が独自にもつファイル埋込み構文は、PlantUMLの`!include`と区別します。
例えば、GitLabのMarkdownでは`::include{file=diagram.puml}`を使用して、図のファイルを文書へ埋め込みます。<!-- EV-015、EV-016 -->

### 5.2 既定の見た目を使用する

スタイルは原則指定せず、PlantUML又はC4-PlantUMLの既定の見た目を使用します。
C4-PlantUMLの既定の配色もそのまま使用します。<!-- EV-029 -->

文字や線を読み取れない場合、又は文書で書式が指定されている場合に限り、必要な設定を調整します。
PlantUMLでは`<style>`による記法、C4-PlantUMLでは専用の設定マクロを使用し、複数の図に適用する設定は共有ファイルへまとめます。<!-- EV-016、EV-018、EV-030 -->

色で意味を区別する場合は、図の中と図の間で同じ意味に同じ色を使用します。
名称や形も併用すると、色の違いを判別しにくい場合も意味を読み取れます。<!-- EV-009 -->

### 5.3 図中の文字列を短く明確にする

図中の文字列は、名称、責務及び関係を理解できる短い表現にします。
同じ内容の繰り返しや本文と同じ長い説明を整理し、詳細な手順や補足は本文又は別図に記載します。<!-- EV-002、EV-028 -->

C4の要素の種類、主要な責務、使用する技術や、コンテナ間の通信方式は、図の意味を判断するために残します。
ラベルの短縮に説明のない略語を使用せず、何をどうするかが分かる表現にします。<!-- EV-009、EV-028 -->

長い表示名は、意味のまとまりで改行します。
文字列を整理しても図が広がる場合は、図の分割を見直します。<!-- EV-002、EV-006 -->

### 5.4 フォントを描画環境の既定に任せる

`FontName`は原則指定せず、描画環境の既定に任せます。
同じ描画環境を使用すると、図ごとにフォントを設定せずに文字の表示をそろえられます。<!-- EV-019、EV-020 -->

既定のフォントで必要な文字を表示できない場合、又は文書でフォントが指定されている場合に限り、`FontName`を指定します。
その場合は、指定するフォントを描画環境に用意します。<!-- EV-019、EV-020 -->

## 6 外部ライブラリと描画環境の版を固定する

外部ライブラリをURLで読み込む場合は、リリースタグ又はコミットを固定します。
`main`や`master`など継続して更新される参照先を使用すると、図の定義を修正していなくても表示が変化することがあります。<!-- EV-021 -->

AWS Icons for PlantUMLなどのアイコンは、図で使用するサービスの定義だけを読み込みます。
特定の製品を識別する必要がある場合に使用し、役割だけを説明する図では、通常の要素やライブラリの簡略表示を選びます。<!-- EV-021、EV-022 -->

C4-PlantUMLの組込みライブラリを使用する場合は、PlantUMLの版と組み合わせて管理します。
PlantUML、配置を計算するエンジン及びフォントを含む描画環境をそろえると、作成者ごとの表示の差を抑えられます。<!-- EV-013、EV-019、EV-023 -->

図の内容を修正する場合は、`.puml`ファイルを修正して画像を再生成します。
共有スタイルやライブラリの版を修正した場合も、それらを読み込む図を再生成して確認します。<!-- EV-016 -->

## 7 図と定義ファイルを確認する

構文検査に成功した後、図を実際の掲載サイズで確認します。
構文が正しくても、文字の欠落や関係の読み違いを招く配置が残ることがあるためです。<!-- EV-007、EV-013 -->

読みにくい箇所がある場合は、文字列、図の分割及び配置を見直し、定義ファイルを修正して再生成します。
構文検査と画像の確認を繰り返し、文字と関係線を無理なく読めることを確認します。<!-- EV-002、EV-007、EV-013、EV-016 -->

確認する項目を[表2](#table-2)に示します。

<a id="table-2"></a>表2−確認項目

| 項目 | 確認する内容 |
| --- | --- |
| 説明する範囲 | 題名と内容が一致し、一つの処理場面又は構成の詳しさに焦点が合っています。<!-- EV-002、EV-004、EV-009 --> |
| 図の分割 | 異常系や内部の詳細を分離し、中心となる説明を追えます。<!-- EV-002、EV-003 --> |
| 要素 | 表示名と役割が分かり、他の図と同じ対象に同じ表示名を使用しています。<!-- EV-007、EV-009 --> |
| C4の記載内容 | 図の段階と対象範囲が合い、要素の種類、主要な責務及び必要な技術を示しています。<!-- EV-004、EV-028 --> |
| 文字列 | 名称、説明及びラベルの重複や長い記述を整理し、必要な意味を短い表現で示しています。<!-- EV-002、EV-009、EV-028 --> |
| 関係線 | 矢印の方向とラベルが一致し、必要な通信方式を示しています。<!-- EV-009、EV-011 --> |
| 記法 | 活性化、生成、破棄、分岐及び並行処理を、意図に合う記法で表しています。<!-- EV-006、EV-011 --> |
| 凡例 | 必要な凡例から記号の意味を読み取れ、C4の構成図では全ての要素と関係の定義後に`SHOW_LEGEND()`を記述しています。<!-- EV-009、EV-029 --> |
| 配置 | 必要な箇所だけに方向指定を加え、関係線と文字を掲載サイズで追えます。<!-- EV-007、EV-013 --> |
| 見た目 | 原則として、PlantUML又はC4-PlantUMLの既定のスタイルと、描画環境の既定のフォントを使用しています。<!-- EV-019、EV-020、EV-029 --> |
| ファイル | 図と再利用する定義の修正箇所が分かり、参照先が存在します。<!-- EV-015、EV-016 --> |
| 描画環境 | 外部参照と描画環境の版を固定し、日本語が正しく表示されています。<!-- EV-019、EV-020、EV-021、EV-023 --> |

## 参考文献

| 本書の章 | 参考文献 | 概要 |
| --- | --- | --- |
| 2章<br>3章<br>4章<br>5章<br>7章 | [シーケンス図の構文と機能](https://plantuml.com/ja/sequence-diagram) | 参加者、メッセージ、参照、分岐及び活性化などの記法を説明します。 |
| 2章<br>4章<br>5章<br>7章 | [Sequence Diagrams - Engineering Fundamentals Playbook](https://microsoft.github.io/code-with-engineering-playbook/design/diagram-types/sequence-diagrams/) | 処理場面の分割によってシーケンス図の複雑さを抑える考え方を説明します。 |
| 2章<br>7章 | [Class Diagrams - Engineering Fundamentals Playbook](https://microsoft.github.io/code-with-engineering-playbook/design/diagram-types/class-diagrams/) | クラス図の責務、関係及び設計の見直しについて説明します。 |
| 2章<br>7章 | [Diagrams \| C4 model](https://c4model.com/diagrams) | C4の構成図を詳しさによって分ける考え方を説明します。 |
| 2章 | [Container \| C4 model](https://c4model.com/abstractions/container) | C4でいうコンテナの意味を説明します。 |
| 2章 | [System context diagram \| C4 model](https://c4model.com/diagrams/system-context) | 対象システムと利用者及び外部システムを示す図の範囲を説明します。 |
| 2章 | [Container diagram \| C4 model](https://c4model.com/diagrams/container) | アプリケーションやデータ保存先の構成を示す図の範囲を説明します。 |
| 2章 | [Component diagram \| C4 model](https://c4model.com/diagrams/component) | コンテナ内部の構成要素を示す図の範囲を説明します。 |
| 2章<br>7章 | [Review checklist \| C4 model](https://c4model.com/diagrams/checklist) | ソフトウェアの構成図をレビューする観点を示します。 |
| 3章<br>4章<br>5章<br>7章 | [Notation \| C4 model](https://c4model.com/diagrams/notation) | 題名、要素、関係線及び凡例の記載方法を示します。 |
| 3章<br>4章 | [クラス図の構文と機能](https://plantuml.com/ja/class-diagram) | クラス間の関係及び配置方向の記法を説明します。 |
| 3章<br>7章 | [Messages in UML diagrams](https://www.ibm.com/docs/en/dma?topic=diagrams-messages-in-uml) | UMLの同期呼び出し、非同期送信及び応答の意味と表記を説明します。 |
| 4章 | [Interaction Operators \| Enterprise Architect User Guide](https://sparxsystems.com/enterprise_architect_user_guide/17.0/modeling_languages/interactionoperators.html) | 並行処理や割込みを許さない区間を表す記法を説明します。 |
| 3章 | [General and common command to handle graphic layout in diagrams.](https://plantuml.com/commons) | 題名や凡例などの図に付ける情報の記法を説明します。 |
| 3章<br>4章<br>5章<br>6章<br>7章 | [C4-PlantUML/LayoutOptions.md at f998c46833daac592f3283ff08d7b8cd7e1558fb · plantuml-stdlib/C4-PlantUML · GitHub](https://github.com/plantuml-stdlib/C4-PlantUML/blob/f998c46833daac592f3283ff08d7b8cd7e1558fb/LayoutOptions.md) | C4-PlantUMLの配置、凡例及び方向指定の考え方を説明します。 |
| 3章 | [C4-PlantUML/samples/C4_Component Diagram Sample - bigbankplc.puml at f998c46833daac592f3283ff08d7b8cd7e1558fb · plantuml-stdlib/C4-PlantUML · GitHub](https://github.com/plantuml-stdlib/C4-PlantUML/blob/f998c46833daac592f3283ff08d7b8cd7e1558fb/samples/C4_Component%20Diagram%20Sample%20-%20bigbankplc.puml) | コンポーネント図の要素と識別名の記述例を示します。 |
| 4章 | [チームで機能設計するためのPlantUML標準化 \| フューチャー技術ブログ](https://future-architect.github.io/articles/20200203/) | チームで必要な記法を選び、図を簡潔にする運用を説明します。 |
| 5章<br>6章<br>7章 | [Use the preprocessor](https://plantuml.com/ja/preprocessing) | ファイル及び一部分の読み込みによる定義の再利用方法を説明します。 |
| 5章<br>7章 | [PlantUML \| GitLab Docs](https://docs.gitlab.com/administration/integration/plantuml/) | 図を独立したファイルで管理し、GitLabの文書へ埋め込む方法を説明します。 |
| 5章 | [C4-PlantUML/README.md at f998c46833daac592f3283ff08d7b8cd7e1558fb · plantuml-stdlib/C4-PlantUML · GitHub](https://github.com/plantuml-stdlib/C4-PlantUML/blob/f998c46833daac592f3283ff08d7b8cd7e1558fb/README.md) | C4-PlantUMLの要素や関係の見た目を調整するマクロを説明します。 |
| 5章 | [PlantUML Styles: Modern CSS-like Styling for Diagrams](https://plantuml.com/style) | CSSに似たスタイル記法で図の外観を指定する方法を説明します。 |
| 5章<br>6章<br>7章 | [Changing colors and fonts](https://plantuml.com/ja/skinparam) | フォントの環境依存性を説明します。 |
| 5章<br>7章 | [Which fonts are available ?](https://plantuml.com/ja/font) | 利用できるフォントと文字の表示を確認する方法を説明します。 |
| 5章 | [plantuml/src/test/resources/vega/sub/T01.02-includesub-basic.puml at b7d26801a82c37c0f4a22c3055d464d94e4b3ca5 · plantuml/plantuml · GitHub](https://github.com/plantuml/plantuml/blob/b7d26801a82c37c0f4a22c3055d464d94e4b3ca5/src/test/resources/vega/sub/T01.02-includesub-basic.puml) | 一部分に名前を付けて読み込む機能のテスト用定義を示します。 |
| 6章<br>7章 | [GitHub - awslabs/aws-icons-for-plantuml: PlantUML sprites, macros, and other includes for Amazon Web Services services and resources · GitHub](https://github.com/awslabs/aws-icons-for-plantuml) | AWSアイコンの版固定、個別読み込み及び簡略表示を説明します。 |
| 2章<br>6章<br>7章 | [PlantUML Standard Library](https://plantuml.com/stdlib) | PlantUMLに含まれるライブラリと、その版の確認方法を説明します。 |

<!--
根拠表

根拠IDは、本文の文末及び表の行末に記載したIDに対応します。
図の分割を見直す要素数、方向指定の箇所数、識別名、共有ファイルの命名、既定のスタイルとフォントの使用及び単純な図の凡例の省略は、本書の指針です。
引用元がこれらを一律に定めていることは意味しません。

| 根拠ID | 資料 | 引用 |
| --- | --- | --- |
| EV-001 | [Sequence Diagram syntax and features](https://plantuml.com/sequence-diagram) Sequence diagram | You write the participants and the messages they exchange; |
| EV-002 | [Sequence Diagrams - Engineering Fundamentals Playbook](https://microsoft.github.io/code-with-engineering-playbook/design/diagram-types/sequence-diagrams/) Essential Takeaways | Large number of objects / components involved in a particular scenario／Capturing all the possible "failure" situations that a scenario may encounter |
| EV-003 | [Class Diagrams - Engineering Fundamentals Playbook](https://microsoft.github.io/code-with-engineering-playbook/design/diagram-types/class-diagrams/) Essential Takeaways、When to Create? | The responsibility / operations of each class.／a particular class might be doing too much, have too many dependencies, |
| EV-004 | [Diagrams \| C4 model](https://c4model.com/diagrams) Static structure diagrams | context, containers, components, and code.／you don’t need to use all 4 levels of diagram／different stories to different audiences. |
| EV-005 | [Container \| C4 model](https://c4model.com/abstractions/container) Container | something in which components live.／many software developers now associate the term “container” with Docker. |
| EV-006 | [シーケンス図の構文と機能](https://plantuml.com/ja/sequence-diagram) 参加者の宣言、メッセージ、参照、ページ分割、ライフラインの活性化と破棄 | `as`／`->>`／`newpage`／`alt/else`／`par`／`critical`／`ref over`／`activate`／`deactivate`／`create`／`destroy` |
| EV-007 | [Review checklist \| C4 model](https://c4model.com/diagrams/checklist) General、Elements | Do you understand what the diagram scope is?／Does every element have a name? |
| EV-008 | [C4-PlantUML/samples/C4_Component Diagram Sample - bigbankplc.puml at f998c46833daac592f3283ff08d7b8cd7e1558fb · plantuml-stdlib/C4-PlantUML · GitHub](https://github.com/plantuml-stdlib/C4-PlantUML/blob/f998c46833daac592f3283ff08d7b8cd7e1558fb/samples/C4_Component%20Diagram%20Sample%20-%20bigbankplc.puml) 要素定義 | `sign`／`Sign In Controller` |
| EV-009 | [Notation \| C4 model](https://c4model.com/diagrams/notation) Diagrams、Relationships、Colours | diagram type and scope／key/legend／unidirectional relationship／technology/protocol explicitly labelled／Uses／colour coding |
| EV-010 | [クラス図の構文と機能](https://plantuml.com/ja/class-diagram) クラス間の関係、図の向き | 階層内のクラスの特殊化／全体なくして部分は存在しない／部分は全体から独立して存在できる／`left to right direction` |
| EV-011 | [Messages in UML diagrams](https://www.ibm.com/docs/en/dma?topic=diagrams-messages-in-uml) Message type | A line with an open arrowhead／the source object sends the message and immediately continues with the next step. |
| EV-012 | [General and common command to handle graphic layout in diagrams.](https://plantuml.com/commons) Legend the diagram | `legend right`／`endlegend` |
| EV-013 | [C4-PlantUML/LayoutOptions.md at f998c46833daac592f3283ff08d7b8cd7e1558fb · plantuml-stdlib/C4-PlantUML · GitHub](https://github.com/plantuml-stdlib/C4-PlantUML/blob/f998c46833daac592f3283ff08d7b8cd7e1558fb/LayoutOptions.md) Overall Guidance、Layout options | fewest possible directed／Graphviz／`LAYOUT_TOP_DOWN()`／`LAYOUT_LEFT_RIGHT()` |
| EV-014 | [チームで機能設計するためのPlantUML標準化 \| フューチャー技術ブログ](https://future-architect.github.io/articles/20200203/) あえてルール化しなかったもの | ライフラインの活性化と破壊はシンプル化のため、あえて使いません。／こちらも必要に応じてやりましょう。 |
| EV-015 | [PlantUML \| GitLab Docs](https://docs.gitlab.com/administration/integration/plantuml/) Include diagram files | maintain complex diagrams in dedicated files, or to reuse diagrams.／`::include{file=diagram.puml}` |
| EV-016 | [Use the preprocessor](https://plantuml.com/ja/preprocessing) ファイルやURLのインクルード、部分的なインポート | このファイルに変更があった場合、インクルード先のすべてのダイアグラムに変更が及びます。／`!startsub NAME`／`!endsub`／`!includesub file1.puml!BASIC` |
| EV-017 | [plantuml/src/test/resources/vega/sub/T01.02-includesub-basic.puml at b7d26801a82c37c0f4a22c3055d464d94e4b3ca5 · plantuml/plantuml · GitHub](https://github.com/plantuml/plantuml/blob/b7d26801a82c37c0f4a22c3055d464d94e4b3ca5/src/test/resources/vega/sub/T01.02-includesub-basic.puml) BASICの定義 | `!startsub BASIC` |
| EV-018 | [PlantUML Styles: Modern CSS-like Styling for Diagrams](https://plantuml.com/style) CSS Styles in PlantUML、Detailed property reference | changes can be made centrally and propagated throughout all diagrams.／`<style>` |
| EV-019 | [Changing colors and fonts](https://plantuml.com/ja/skinparam) フォント名 | フォント名はシステムに大きく依存していることにご注意ください。 |
| EV-020 | [Which fonts are available ?](https://plantuml.com/ja/font) フォント | 次の特別な構文を使って、システムで利用可能なフォントを知ることができます：／表示する文章を指定することもできます： |
| EV-021 | [GitHub - awslabs/aws-icons-for-plantuml: PlantUML sprites, macros, and other includes for Amazon Web Services services and resources · GitHub](https://github.com/awslabs/aws-icons-for-plantuml) Getting Started | a specific release version／Use one file per service or setting. |
| EV-022 | [GitHub - awslabs/aws-icons-for-plantuml: PlantUML sprites, macros, and other includes for Amazon Web Services services and resources · GitHub](https://github.com/awslabs/aws-icons-for-plantuml) Simplified View | filters out a lot of the technical details, while keeping the interactions between entities. |
| EV-023 | [PlantUML Standard Library](https://plantuml.com/stdlib) Standard Library、C4 Library | included in all official releases of PlantUML／`version`／`<C4/C4_Container>` |
| EV-024 | [System context diagram \| C4 model](https://c4model.com/diagrams/system-context) System context diagram | Draw a diagram showing your system as a box in the centre, surrounded by its users and the other systems that it interacts with. |
| EV-025 | [Container diagram \| C4 model](https://c4model.com/diagrams/container) Primary elements、Supporting elements | Containers within the software system in scope.／People and software systems directly connected to the containers. |
| EV-026 | [Component diagram \| C4 model](https://c4model.com/diagrams/component) Scope、Primary elements、Supporting elements | A single container.／Components within the container in scope.／Containers (within the software system in scope) plus people and software systems |
| EV-027 | [Interaction Operators \| Enterprise Architect User Guide](https://sparxsystems.com/enterprise_architect_user_guide/17.0/modeling_languages/interactionoperators.html) Interaction Operator | Indicate that operands operate in parallel.／Indicate a sequence that cannot be interrupted by other processing. |
| EV-028 | [Notation \| C4 model](https://c4model.com/diagrams/notation) Elements | type of every element／short description／key responsibilities／technology explicitly specified |
| EV-029 | [C4-PlantUML/LayoutOptions.md at f998c46833daac592f3283ff08d7b8cd7e1558fb · plantuml-stdlib/C4-PlantUML · GitHub](https://github.com/plantuml-stdlib/C4-PlantUML/blob/f998c46833daac592f3283ff08d7b8cd7e1558fb/LayoutOptions.md) LAYOUT_WITH_LEGEND() or SHOW_LEGEND | `SHOW_LEGEND()` has to be last call in the diagram／only relevant elements are listed／C4-PlantUML uses colors |
| EV-030 | [C4-PlantUML/README.md at f998c46833daac592f3283ff08d7b8cd7e1558fb · plantuml-stdlib/C4-PlantUML · GitHub](https://github.com/plantuml-stdlib/C4-PlantUML/blob/f998c46833daac592f3283ff08d7b8cd7e1558fb/README.md) Custom schema definitions | `UpdateElementStyle`／This call updates the default style of the elements (component, ...) and creates no additional legend entry. |
-->
