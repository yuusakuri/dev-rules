# UI仕様書及び画面設計書作成ガイドライン

## 1 はじめに

### 1.1 目的

本書は、UI仕様書及び画面設計書の作成方法を示し、画面の見た目だけでは表せない利用者の操作とシステムの応答とを、発注者と開発者とが合意できるようにすることを目的とする。<!-- EV-001 -->

### 1.2 範囲

本書は、利用者が操作する画面をもつソフトウェアの、UI仕様書及び画面設計書の作成方法について規定する。

注記 色、寸法、部品などの画面のデザインの規則は、[Web UIガイドライン](../ui/web-ui-guidelines.md)及び[デザインシステムガイドライン](../ui/design-system.md)による。本書は、その規則に従って決めた内容を文書に記載する方法を扱う。

## 2 文書の構成

### 2.1 文書の体系

画面の設計では、[表1](#table-1)の文書を作成する。

<a id="table-1"></a>表1−画面の設計で作成する文書

| 文書 | 記載する内容 | 作成する単位 |
| --- | --- | --- |
| [UI仕様書](../../templates/documentation/ui-specification.md) | 画面一覧、画面遷移、及び画面レイアウトと画面遷移とに共通するルール | 製品<!-- EV-002、EV-003、EV-004 --> |
| [画面設計書](../../templates/documentation/screen-design-document.md) | 画面レイアウト、画面に入力する項目及び画面から出力する項目、並びに画面上の動作 | 1画面<!-- EV-005、EV-006、EV-007 --> |

モーダルダイアログも、1画面として扱う。

### 2.2 ソフトウェア設計記述書との分担

[ソフトウェア設計記述書](../../templates/documentation/software-design-description.md)のインターフェースの設計要素では、ユーザーインターフェースを扱わない。画面の形式、有効な入力及びその結果の出力は、画面設計書に記載する。<!-- EV-008、EV-009 -->

### 2.3 識別子

画面及び画面部品の識別子は、[表2](#table-2)による。識別子は、画面遷移、画面レイアウト、入出力項目及び画面上の動作の間で、同じ画面部品を指すために使う。<!-- EV-010、EV-011 -->

<a id="table-2"></a>表2−識別子

| 対象 | 形式 |
| --- | --- |
| 画面 | `SCR-<機能ドメインの略称>-<連番>` |
| 表示項目 | `DSP-<画面>-<連番>` |
| 入力項目 | `FLD-<画面>-<連番>` |
| 項目間のチェック | `CHK-<画面>-<連番>` |
| 操作 | `ACT-<画面>-<連番>` |

`<画面>`は、画面IDから`SCR-`を除いた部分を表す。

機能ドメインの略称には、文書番号に用いる略称と同じ略称を用いるのがよい。

### 2.4 文書番号及びファイル名

UI仕様書及び画面設計書の文書番号及びファイル名は、[リファレンス文書作成ガイドライン](reference-guidelines.md)の[8 文書番号及びファイル名](reference-guidelines.md#8-文書番号及びファイル名)による。

画面設計書の文書番号には、対象の画面の画面IDと同じ機能ドメインの略称及び連番を用いることが望ましい。文書種別の略称には`SCR`と異なる略称を用い、文書番号と画面IDとを区別する。

## 3 UI仕様書

### 3.1 役割

UI仕様書は、製品全体に共通するユーザーインターフェースの仕様を記載する。複数の画面が準じる典型的なレイアウト及び遷移のパターンは、UI仕様書に記載し、各画面設計書では繰り返さない。<!-- EV-012 -->

### 3.2 記載する項目

UI仕様書には、[表3](#table-3)の項目を記載する。記載先には、[UI仕様書のテンプレート](../../templates/documentation/ui-specification.md)の章番号及び見出しを示す。

<a id="table-3"></a>表3−UI仕様書に記載する項目

| 項目 | 内容 | 記載先 |
| --- | --- | --- |
| アクセシビリティの適合基準 | 規格、適合レベル、対応度、対象範囲、除外する範囲及び除外の理由。適合レベルは、[Web UIガイドライン](../ui/web-ui-guidelines.md)の[21章 アクセシビリティ](../ui/web-ui-guidelines.md#21-アクセシビリティ)による。JIS X 8341-3への適合を表明する場合は、対応度を準拠、一部準拠又は配慮のいずれかで示す。 | [2.1 アクセシビリティ](../../templates/documentation/ui-specification.md#21-アクセシビリティ)<!-- EV-013、EV-014 --> |
| 対応環境 | ブラウザー、OS、画面幅、ブレークポイント、入力手段、表示設定及び支援技術 | [2.2 対応環境](../../templates/documentation/ui-specification.md#22-対応環境) |
| 性能の目標 | 指標、目標及び測定の方法。Webアプリケーションでは、Core Web VitalsのLCP、INP及びCLSを、モバイル端末とデスクトップ端末とに分けて、ページ読み込みの75パーセンタイルで測定する。 | [3 性能の目標](../../templates/documentation/ui-specification.md#3-性能の目標)<!-- EV-015、EV-016、EV-017 --> |
| インタラクションの振る舞い | [Web UIガイドライン](../ui/web-ui-guidelines.md)の[表1](../ui/web-ui-guidelines.md#table-1)のインタラクションの原則ごとの、製品に共通する振る舞い | [4 インタラクションの振る舞い](../../templates/documentation/ui-specification.md#4-インタラクションの振る舞い)<!-- EV-018 --> |
| 画面一覧 | 画面ID、画面名、説明、要求ID、URI、利用者、必要な権限及び画面設計書へのリンク。URIには、WebのURL、モバイルアプリのディープリンクなどの、画面を直接開くURIを記載し、URIで直接開けない画面では“−”を記載する。画面一覧は、画面設計書の目次として使う。 | [5 画面一覧](../../templates/documentation/ui-specification.md#5-画面一覧)<!-- EV-002、EV-019、EV-020 --> |
| 画面遷移 | 表示される画面とその順序、遷移を起こすイベント、及び条件分岐がある場合はその条件 | [6 画面遷移](../../templates/documentation/ui-specification.md#6-画面遷移)<!-- EV-003、EV-021 --> |
| デザインシステム | 使用するデザインシステム | [7.1 デザインシステム](../../templates/documentation/ui-specification.md#71-デザインシステム) |
| 画面遷移のパターン | 複数の画面が準じる遷移のパターン。エラー、セッション切れ、ブラウザーの戻る操作、再読み込み、未保存の入力がある画面からの離脱及び複数の画面にまたがる手続きでの扱いを含める。 | [7.2 画面遷移のパターン](../../templates/documentation/ui-specification.md#72-画面遷移のパターン)<!-- EV-012、EV-022 --> |
| 共通のレイアウト | ヘッダー、ナビゲーションなどの、複数の画面が準じる配置。固定表示の要素がフォーカスを受け取った部品を隠さない配置、及び各画面で同じ順序に置くヘルプの配置を含める。 | [7.3 共通のレイアウト](../../templates/documentation/ui-specification.md#73-共通のレイアウト)<!-- EV-004、EV-012、EV-023、EV-024 --> |
| 共通の振る舞い | 入力チェックの分担及び実行時点、二重送信の防止、権限による表示の制御、セッションの時間制限、認証などの方針 | [7.4 共通の振る舞い](../../templates/documentation/ui-specification.md#74-共通の振る舞い)<!-- EV-025、EV-026 --> |
| 文言 | ボタン、日時、数値、通貨、値がない場合などの表記の規則。日時には、タイムゾーンの表示を含める。 | [7.5 文言](../../templates/documentation/ui-specification.md#75-文言) |
| メッセージ | メッセージID、種類、表示方法、文言及び埋め込む値 | [7.6 メッセージ](../../templates/documentation/ui-specification.md#76-メッセージ)<!-- EV-027 --> |

## 4 画面設計書

### 4.1 役割

画面設計書は、画面ごとのレイアウト、入出力項目及び画面上の動作を記載する。製品全体に共通する事項は、UI仕様書を参照し、画面設計書では繰り返さない。<!-- EV-005、EV-006、EV-007 -->

### 4.2 記載する項目

画面設計書には、[表4](#table-4)の項目を記載する。記載先には、[画面設計書のテンプレート](../../templates/documentation/screen-design-document.md)の章番号及び見出しを示す。

<a id="table-4"></a>表4−画面設計書に記載する項目

| 項目 | 内容 | 記載先 |
| --- | --- | --- |
| 画面の概要 | 画面ID、画面名、ページタイトル、要求ID、URI、利用者、必要な権限、目的、遷移元及び遷移先。目的には、何のための画面なのかを記載する。 | [2 画面の概要](../../templates/documentation/screen-design-document.md#2-画面の概要)<!-- EV-010、EV-028 --> |
| レイアウト | ワイヤーフレーム又はモックアップ、入力項目、ボタンなどの位置及び大きさ、並びにUI仕様書のブレークポイントごとの配置の変更 | [3 レイアウト](../../templates/documentation/screen-design-document.md#3-レイアウト)<!-- EV-005、EV-029 --> |
| 表示項目 | 名前、領域、部品、取得元、表示条件、表示形式及び代替テキスト | [4 表示項目](../../templates/documentation/screen-design-document.md#4-表示項目)<!-- EV-006、EV-030、EV-031、EV-032 --> |
| 一覧表示 | 一覧の領域ごとのページ分割、1ページの件数、初期の並び順、並べ替えできる項目、件数の上限及び上限を超えた場合の表示 | [4.1 一覧表示](../../templates/documentation/screen-design-document.md#41-一覧表示) |
| 入力項目 | ラベル、サポートテキスト、部品、型、必須、有効、入力の制約、選択肢、初期値、入力の目的及びメッセージID | [5 入力項目](../../templates/documentation/screen-design-document.md#5-入力項目)<!-- EV-006、EV-033、EV-034、EV-035、EV-036、EV-037、EV-038 --> |
| 項目間のチェック | 複数の入力項目の関係に対するチェックの内容及びメッセージID | [5.1 項目間のチェック](../../templates/documentation/screen-design-document.md#51-項目間のチェック) |
| 操作 | 初期表示を含むイベント、実行条件、処理、呼び出すAPI、成功時の表示又は遷移先、失敗時の表示及び誤操作の防止 | [6 操作](../../templates/documentation/screen-design-document.md#6-操作)<!-- EV-007、EV-039、EV-040 --> |
| 状態 | 読み込み中、データなし、検索結果なし、エラー、権限なしなどの状態ごとの条件、表示及びステータスメッセージ | [7 状態](../../templates/documentation/screen-design-document.md#7-状態)<!-- EV-041 --> |
| キーボード操作 | 画面の表示順と異なる場合のフォーカスの移動順、及びキーボードショートカット | [8 キーボード操作](../../templates/documentation/screen-design-document.md#8-キーボード操作)<!-- EV-042、EV-043 --> |
| 性能の目標 | UI仕様書と異なる、対象の画面に固有の性能の目標 | [9 性能の目標](../../templates/documentation/screen-design-document.md#9-性能の目標) |

### 4.3 表示項目

画像及びアイコンには、代替テキスト又はアクセシブルな名前を記載する。装飾だけの画像は、“装飾”と記載する。<!-- EV-031、EV-032 -->

権限、状態などによって表示を切り替える項目には、表示条件を記載する。<!-- EV-030 -->

### 4.4 入力項目

入力項目には、利用者の操作から見た単一項目の外部仕様を記載し、データ構造との関連は記載しない。<!-- EV-044 -->

全ての入力項目にラベルを付ける。入力形式の条件又は例は、サポートテキストとして記載し、プレースホルダーで代用しない。<!-- EV-034、EV-035 -->

入力エラーのメッセージは、誤りのある項目、誤りの内容及び修正の方法を示す文言とし、UI仕様書のメッセージに登録して、画面設計書からはメッセージIDで参照する。<!-- EV-037、EV-038 -->

利用者の情報を入力する項目には、入力の目的として、HTMLの`autocomplete`属性の値を記載する。<!-- EV-036 -->

権限、他の項目の値などによって入力できるかどうかが変わる項目には、有効の条件を記載する。<!-- EV-045 -->

複数の入力項目の関係に対するチェックは、項目間のチェックに記載する。

### 4.5 操作

操作には、画面の初期表示及びボタンを押すなどのイベントごとに、発生する処理、呼び出すAPI及び遷移先を記載する。呼び出すAPIは、[API仕様書作成ガイドライン](api-specification-guidelines.md)に従って作成したAPI仕様書の、操作の識別子で示す。単一項目の入力の制約は、入力項目に記載し、操作には記載しない。<!-- EV-046、EV-039 -->

ドラッグで行う操作には、ドラッグしない代わりの操作も記載する。<!-- EV-047 -->

法律行為若しくは金融取引が生じる操作、又は利用者が制御できるデータを変更若しくは削除する操作には、取り消し、入力チェック又は送信前の確認の方法を記載する。<!-- EV-040 -->

### 4.6 状態及びキーボード操作

画面を遷移せずに状態の変化を利用者へ知らせるメッセージは、ステータスメッセージとして、その条件及びメッセージIDを記載する。ステータスメッセージは、フォーカスを移さずに支援技術が利用者へ伝えられるようにする。<!-- EV-041 -->

全ての操作をキーボードで行えるようにし、キーボードだけでフォーカスを外せるようにする。<!-- EV-042、EV-048 -->

フォーカスの移動順は、意味及び操作に合った順序とする。画面の表示順と異なる場合、及びモーダルダイアログなどでフォーカスを制御する場合は、フォーカスの移動順を記載する。<!-- EV-043 -->

文字、数字又は記号だけのキーにショートカットを割り当てる場合は、解除する手段、割り当て直す手段、又はフォーカスがあるときだけ有効にする手段を記載する。<!-- EV-049 -->

## 参考文献

| 本書の章 | 参考文献 | 概要 |
| --- | --- | --- |
| 1章<br>2章<br>3章<br>4章 | [機能要件の合意形成ガイド 分冊３ 画面編](https://www.ipa.go.jp/archive/files/000004521.pdf) | 画面一覧、画面遷移、画面レイアウト、画面入出力項目一覧、画面アクション明細及び画面遷移・レイアウト共通ルールの定義及び構成要素を示す、IPAのガイド。 |
| 2章 | [IEEE 1016-2009 - Systems Design](https://standards.ieee.org/ieee/1016/4502/) | ソフトウェア設計記述の情報内容及び構成を定めるIEEEの規格。 |
| 3章<br>4章 | [Web Content Accessibility Guidelines (WCAG) 2.2 (日本語訳)](https://waic.jp/translations/WCAG22/) | WCAG 2.2をウェブアクセシビリティ基盤委員会が日本語に翻訳したもの。 |
| 3章 | [ウェブコンテンツの JIS X 8341-3:2016 対応度表記ガイドライン](https://waic.jp/docs/jis2016/compliance-guidelines/202104/) | JIS X 8341-3:2016への対応の度合いの表記方法を定めた、ウェブアクセシビリティ基盤委員会のガイドライン。 |
| 3章 | [JIS Z 8520:2022 人間工学―人とシステムとのインタラクション―インタラクションの原則 \| 日本規格協会](https://webdesk.jsa.or.jp/books/W11M0090/index/?bunsyo_id=JIS%20Z%208520%3A2022) | ISO 9241-110:2020を基に、ユーザーとシステムとのインタラクションの原則を定めた日本産業規格。 |
| 3章 | [人間工学ISO/JIS規格便覧2023](https://www.ergonomics.jp/official/page-docs/iso_jis/2023_Ergo_ISO_Binran_Oct-3.pdf) | 日本人間工学会が、人間工学のISO規格及びJISの内容の概要をまとめた便覧。 |
| 3章 | [Web Vitals \| Articles \| web.dev](https://web.dev/articles/vitals?hl=ja) | Core Web Vitalsの指標及び測定のしきい値を示す、web.devの記事。 |
| 3章 | [ディープリンクについて \| App architecture \| Android Developers](https://developer.android.com/training/app-links?hl=ja) | Androidアプリのディープリンクの仕組み及び種類を示す、Android Developersの記事。 |
| 4章 | [インプットテキスト（使い方）｜デジタル庁デザインシステムβ版](https://design.digital.go.jp/dads/components/input-text/usage/) | 入力欄の構成要素及び記述の方法を示す、デジタル庁のデザインシステム。 |

<!--
根拠表

根拠IDは、本文の文末及び表の行末に記載したIDに対応する。箇条書きの項目は“／”で区切って示す。

| 根拠ID | 資料 | 引用 |
| --- | --- | --- |
| EV-001 | [機能要件の合意形成ガイド 分冊３ 画面編](https://www.ipa.go.jp/archive/files/000004521.pdf) 第１部 2.1 | 発注者と開発者は、画面レイアウトの視覚的表現だけでは記述できないユーザの操作とその操作に対するシステムの応答情報を合意できる。 |
| EV-002 | [機能要件の合意形成ガイド 分冊３ 画面編](https://www.ipa.go.jp/archive/files/000004521.pdf) 第２部 1.1 | システムで使用する画面の一覧である |
| EV-003 | [機能要件の合意形成ガイド 分冊３ 画面編](https://www.ipa.go.jp/archive/files/000004521.pdf) 第２部 2.1 | アプリケーションを実現する画面の流れを表す図表である |
| EV-004 | [機能要件の合意形成ガイド 分冊３ 画面編](https://www.ipa.go.jp/archive/files/000004521.pdf) 第２部 6.1 | 画面レイアウトと画面遷移について共通ルールを規定する |
| EV-005 | [機能要件の合意形成ガイド 分冊３ 画面編](https://www.ipa.go.jp/archive/files/000004521.pdf) 第２部 3.1 | アプリケーションを構成する画面イメージを表す図表である。 |
| EV-006 | [機能要件の合意形成ガイド 分冊３ 画面編](https://www.ipa.go.jp/archive/files/000004521.pdf) 第２部 4.1 | 画面にて入力／画面から出力する項目の外部仕様を定義したもの。 |
| EV-007 | [機能要件の合意形成ガイド 分冊３ 画面編](https://www.ipa.go.jp/archive/files/000004521.pdf) 第２部 5.1 | 画面上の動作に関する外部仕様を定義したもの。 |
| EV-008 | [IEEE 1016-2009 - Systems Design](https://standards.ieee.org/ieee/1016/4502/) 5.8 | NOTE—User interfaces are addressed separately. |
| EV-009 | [IEEE 1016-2009 - Systems Design](https://standards.ieee.org/ieee/1016/4502/) 5.8.3 | In case of user interfaces the Interface view should include screen formats, valid inputs, and resulting outputs. |
| EV-010 | [機能要件の合意形成ガイド 分冊３ 画面編](https://www.ipa.go.jp/archive/files/000004521.pdf) 第２部 3.2 | 画面を区別するための番号。 |
| EV-011 | [機能要件の合意形成ガイド 分冊３ 画面編](https://www.ipa.go.jp/archive/files/000004521.pdf) 第２部 3.2 | 図表内で識別するため、画面部品ごとにIDを振る。画面遷移や画面入出力項目一覧、画面アクション明細などと連携して用いる。 |
| EV-012 | [機能要件の合意形成ガイド 分冊３ 画面編](https://www.ipa.go.jp/archive/files/000004521.pdf) 第２部 6.1 | 諸々の画面（群）が準じる典型的なレイアウトや遷移のパターンを整理する |
| EV-013 | [Web Content Accessibility Guidelines (WCAG) 2.2 (日本語訳)](https://waic.jp/translations/WCAG22/) 5.2.1 | レベル AA 適合の場合、ウェブページはレベル A 及びレベル AA の達成基準の全てを満たす、又はレベル AA に適合している代替版が提供されている。 |
| EV-014 | [ウェブコンテンツの JIS X 8341-3:2016 対応度表記ガイドライン](https://waic.jp/docs/jis2016/compliance-guidelines/202104/) 2. | 「準拠」「一部準拠」は、ウェブコンテンツを『JIS X 8341-3:2016』の要件に従って制作・開発したうえで、『附属書JB（参考） 試験方法』に示されている方法や手順などを参考に試験を実施し、試験結果に基づいて対応の度合いを示す際に用いる表記である。／「配慮」は、「準拠」「一部準拠」に至らない場合の対応度を示す際に用いる表記である。 |
| EV-015 | [Web Vitals \| Articles \| web.dev](https://web.dev/articles/vitals?hl=ja) Core Web Vitals | Core Web Vitals は、すべてのウェブページに適用されるウェブに関する指標のサブセットです。 |
| EV-016 | [Web Vitals \| Articles \| web.dev](https://web.dev/articles/vitals?hl=ja) Core Web Vitals | Largest Contentful Paint（LCP）: 読み込みパフォーマンスの尺度。／Interaction to Next Paint（INP）: インタラクティブ性の尺度。／Cumulative Layout Shift（CLS）: 視覚的な安定性を測定します。 |
| EV-017 | [Web Vitals \| Articles \| web.dev](https://web.dev/articles/vitals?hl=ja) Core Web Vitals | ほとんどのユーザーに対してこれらの指標の推奨される目標値を確実に達成するには、モバイル デバイスとデスクトップ デバイスに分割されたページ読み込みの 75 パーセンタイル を測定するのが適切なしきい値です。 |
| EV-018 | [人間工学ISO/JIS規格便覧2023](https://www.ergonomics.jp/official/page-docs/iso_jis/2023_Ergo_ISO_Binran_Oct-3.pdf) ISO 9241-110:2020 | 人とシステムとのインタラクションを設計・評価する際に、人間工学的見地から望ましいインタラクションとは如何なるものかを考える基本的視座を 7 原則という形で与えている。 |
| EV-019 | [機能要件の合意形成ガイド 分冊３ 画面編](https://www.ipa.go.jp/archive/files/000004521.pdf) 第２部 1.1 | 画面レイアウトや入出力項目の目次の役割を持つ。 |
| EV-020 | [ディープリンクについて \| App architecture \| Android Developers](https://developer.android.com/training/app-links?hl=ja) ディープリンクについて | Android ディープリンクを使用すると、ユーザーがタップしたリンク（ウェブ ブラウジング、検索、通知など）から、アプリのコンテンツに直接誘導できます。／インテントを使用すると、カスタム URI から標準のウェブスキームやドメインまで、複数のタイプのディープリンクを処理するように登録できます。 |
| EV-021 | [機能要件の合意形成ガイド 分冊３ 画面編](https://www.ipa.go.jp/archive/files/000004521.pdf) 第２部 2.1 | 表示される画面と、その画面の順序関係。／画面から画面への遷移を起こすきっかけとなるイベント。／条件分岐がある場合は、その条件と条件に対応する分岐遷移。 |
| EV-022 | [Web Content Accessibility Guidelines (WCAG) 2.2 (日本語訳)](https://waic.jp/translations/WCAG22/) 3.3.7 | 以前に利用者によって入力された、又は利用者に対して提供された情報であって、同一のプロセスにおいて再入力する必要がある情報は、次のいずれかである:／自動入力される。又は、／利用者が選択可能である。 |
| EV-023 | [Web Content Accessibility Guidelines (WCAG) 2.2 (日本語訳)](https://waic.jp/translations/WCAG22/) 2.4.11 | ユーザインタフェース コンポーネントがキーボードフォーカスを受け取るとき、コンテンツ制作者が作成したコンテンツによって、そのコンポーネントの全体が隠されるようなことがない。 |
| EV-024 | [Web Content Accessibility Guidelines (WCAG) 2.2 (日本語訳)](https://waic.jp/translations/WCAG22/) 3.2.6 | ウェブページが次のヘルプのメカニズムのいずれかを含み、かつ、それらのメカニズムがウェブページ一式の中にある複数のウェブページで繰り返されている場合、他のページコンテンツに対して相対的に同じ順序で出現する。 |
| EV-025 | [Web Content Accessibility Guidelines (WCAG) 2.2 (日本語訳)](https://waic.jp/translations/WCAG22/) 2.2.1 | コンテンツによって設定される各時間制限について、次に挙げる事項のうち、少なくとも一つを満たしている |
| EV-026 | [Web Content Accessibility Guidelines (WCAG) 2.2 (日本語訳)](https://waic.jp/translations/WCAG22/) 3.3.8 | 認知機能のテスト (パスワードを記憶する、パズルを解くなど) は、認証プロセスのどのステップにおいても要求されない。ただし、そのステップが次の少なくとも一つを提供する場合は除く |
| EV-027 | [機能要件の合意形成ガイド 分冊３ 画面編](https://www.ipa.go.jp/archive/files/000004521.pdf) 第２部 6.2 | 画面内のエラーメッセージ表示、エラーメッセージダイアログの要否、エラー画面レイアウト、エラーメッセージへのアクセントカラー使用、エラー固有の書式、メッセージの可変部と固定部の配置 |
| EV-028 | [機能要件の合意形成ガイド 分冊３ 画面編](https://www.ipa.go.jp/archive/files/000004521.pdf) 第２部 3.2 | 何のための画面なのかを説明する。 |
| EV-029 | [機能要件の合意形成ガイド 分冊３ 画面編](https://www.ipa.go.jp/archive/files/000004521.pdf) 第２部 3.1 | 画面に配置される入力項目、ボタンなどの位置や大きさなどを明確化する。 |
| EV-030 | [機能要件の合意形成ガイド 分冊３ 画面編](https://www.ipa.go.jp/archive/files/000004521.pdf) 第２部 4.2 | 初期表示の有無を記述／○：常に記述した初期表示を表示／△：条件により初期表示の有無や内容が異なる |
| EV-031 | [Web Content Accessibility Guidelines (WCAG) 2.2 (日本語訳)](https://waic.jp/translations/WCAG22/) 1.1.1 | 利用者に提示される全ての非テキストコンテンツには、同等の目的を果たすテキストによる代替が提供されている。 |
| EV-032 | [Web Content Accessibility Guidelines (WCAG) 2.2 (日本語訳)](https://waic.jp/translations/WCAG22/) 4.1.2 | 全てのユーザインタフェース コンポーネント (フォームの要素、リンク、スクリプトによって生成されるコンポーネントを含むがこれらに限定されない) では、名前 (name) 及び役割 (role) は、プログラムによる解釈が可能である。 |
| EV-033 | [機能要件の合意形成ガイド 分冊３ 画面編](https://www.ipa.go.jp/archive/files/000004521.pdf) 第２部 4.2 | 識別ID／表示用のラベル／部品の種類／有効／入力／表示桁数／入力桁数／データ型／文字種／入力制約／初期表示有無／初期表示内容／出力仕様／必須／補足 |
| EV-034 | [Web Content Accessibility Guidelines (WCAG) 2.2 (日本語訳)](https://waic.jp/translations/WCAG22/) 3.3.2 | コンテンツが利用者の入力を要求する場合、ラベル又は指示が提供されている。 |
| EV-035 | [インプットテキスト（使い方）｜デジタル庁デザインシステムβ版](https://design.digital.go.jp/dads/components/input-text/usage/) サポートテキスト | 入力形式の条件や例を簡潔かつ具体的に記述します。／サポートテキストを企図して、プレースホルダーテキストを使用してはなりません。 |
| EV-036 | [Web Content Accessibility Guidelines (WCAG) 2.2 (日本語訳)](https://waic.jp/translations/WCAG22/) 1.3.5 | 利用者の情報を集めるそれぞれの入力フィールドの目的は、次の場合にプログラムによる解釈が可能である |
| EV-037 | [Web Content Accessibility Guidelines (WCAG) 2.2 (日本語訳)](https://waic.jp/translations/WCAG22/) 3.3.1 | 入力エラーが自動的に検出された場合、エラーのある項目が特定され、そのエラーがテキストで利用者に説明される。 |
| EV-038 | [Web Content Accessibility Guidelines (WCAG) 2.2 (日本語訳)](https://waic.jp/translations/WCAG22/) 3.3.3 | 入力エラーが自動的に検出され、かつ修正の提案が分かっている場合、その提案が利用者に提供される。 |
| EV-039 | [機能要件の合意形成ガイド 分冊３ 画面編](https://www.ipa.go.jp/archive/files/000004521.pdf) 第２部 5.2 | アクション名／イベント名／アクションの処理概要／入力／アクションの処理詳細／遷移先画面名称(ID)／出力 |
| EV-040 | [Web Content Accessibility Guidelines (WCAG) 2.2 (日本語訳)](https://waic.jp/translations/WCAG22/) 3.3.4 | 利用者にとって法律行為もしくは金融取引が生じる、データストレージシステム上の利用者が制御可能なデータを変更もしくは削除する、又は利用者がテストの解答を送信するウェブページでは、次に挙げる事項のうち、少なくとも一つを満たしている |
| EV-041 | [Web Content Accessibility Guidelines (WCAG) 2.2 (日本語訳)](https://waic.jp/translations/WCAG22/) 4.1.3 | ステータスメッセージは、役割 (role) 又はプロパティを通してプログラムによる解釈が可能であり、フォーカスを受け取らなくとも支援技術によって利用者に提示することが可能である。 |
| EV-042 | [Web Content Accessibility Guidelines (WCAG) 2.2 (日本語訳)](https://waic.jp/translations/WCAG22/) 2.1.1 | コンテンツの全ての機能は、個々のキーストロークに特定のタイミングを要することなく、キーボードインタフェースを通じて操作可能である。 |
| EV-043 | [Web Content Accessibility Guidelines (WCAG) 2.2 (日本語訳)](https://waic.jp/translations/WCAG22/) 2.4.3 | フォーカス可能なコンポーネントは、意味及び操作性を保持する順序でフォーカスを受け取る。 |
| EV-044 | [機能要件の合意形成ガイド 分冊３ 画面編](https://www.ipa.go.jp/archive/files/000004521.pdf) 第２部 4.1 | 入力制約は、単一項目の外部仕様までを記述範囲とする。／データ構造との関連など、ユーザ操作の観点からみた外部仕様以外の内容は記述範囲外とする。 |
| EV-045 | [機能要件の合意形成ガイド 分冊３ 画面編](https://www.ipa.go.jp/archive/files/000004521.pdf) 第２部 4.2 | 部品を有効とするかどうかを記述／○：常に有効／△：条件つきで入力可／×：常に無効 |
| EV-046 | [機能要件の合意形成ガイド 分冊３ 画面編](https://www.ipa.go.jp/archive/files/000004521.pdf) 第２部 5.1 | 画面単位にボタンを押すなどのそれぞれのイベントに対して発生するアクションの動作を説明する。／入力制約について単一項目の外部仕様は対象外とする |
| EV-047 | [Web Content Accessibility Guidelines (WCAG) 2.2 (日本語訳)](https://waic.jp/translations/WCAG22/) 2.5.7 | 操作にドラッグ動作を用いる全ての機能は、ドラッグなしのシングルポインタで完遂できる。ただし、ドラッグが必要不可欠である、又はその機能がユーザエージェントによって決定され、かつコンテンツ制作者によって変更されていない場合は除く。 |
| EV-048 | [Web Content Accessibility Guidelines (WCAG) 2.2 (日本語訳)](https://waic.jp/translations/WCAG22/) 2.1.2 | キーボードインタフェースを用いてキーボードフォーカスをそのページのあるコンポーネントに移動できる場合、キーボードインタフェースだけを用いてそのコンポーネントからフォーカスを外すことが可能である。 |
| EV-049 | [Web Content Accessibility Guidelines (WCAG) 2.2 (日本語訳)](https://waic.jp/translations/WCAG22/) 2.1.4 | 文字 (大文字及び小文字を含む)、句読点、数字、又は記号だけを使用したキーボードショートカットがコンテンツに実装されている場合、少なくとも次のいずれかを満たしている |
-->
