# ADR作成ガイドライン

## 1 はじめに

### 1.1 範囲

本書は、ソフトウェアの設計上の決定を記録するアーキテクチャ決定レコード（ADR）の作成方法について規定する。<!-- EV-001 -->

### 1.2 目的

本書は、ADRを構造化された一定の形式で記録し、決定及びその根拠を後から参照できるようにすることを目的とする。<!-- EV-001 -->

### 1.3 上位文書

次に掲げる上位文書は、本書に引用されることによって、その一部又は全部が本書の要求事項を構成している。本書と上位文書とが異なる場合は、上位文書を優先する。

- [Markdown Architectural Decision Records（MADR）](https://adr.github.io/madr/) 4.0.0<!-- EV-001、EV-002 -->

### 1.4 用語及び定義

本書で用いる主な用語及び定義は、[表1](#table-1)による。

<a id="table-1"></a>表1−用語及び定義

| 用語 | 定義 |
| --- | --- |
| アーキテクチャ決定（AD） | 機能要件又は非機能要件のうち、アーキテクチャ上重要なものに対処する、正当な理由のあるソフトウェアの設計上の選択。<!-- EV-001 --> |
| アーキテクチャ決定レコード（ADR） | 一つのアーキテクチャ決定と、その根拠とを記録した文書。<!-- EV-001、EV-003 --> |
| 決定の推進要因 | 選択肢の選び方を左右する、望ましい品質特性、直面している関心事、制約などの要因。<!-- EV-004、EV-005 --> |
| 意思決定者 | 決定に関わった人。<!-- EV-004、EV-006 --> |
| 相談先 | 意見を求める人。通常は対象分野の専門家であり、双方向のコミュニケーションをとる。<!-- EV-004、EV-006 --> |
| 報告先 | 進捗を常に知らせる人。一方向のコミュニケーションをとる。<!-- EV-004、EV-006 --> |

## 2 ADRの作成

### 2.1 記録する決定

アーキテクチャ決定には、技術の選択（例えば、JavaとJavaScriptとの選択）、IDEの選択、ライブラリの選択、機能に関する決定（例えば、無制限の取り消しと回数を制限した取り消しとの選択）などがある。“アーキテクチャ”という語を厳密に解釈せず、何らかの形でアーキテクチャに影響を与えうる決定は、全てアーキテクチャ決定として扱う。<!-- EV-007 -->

重要な決定は、アーキテクチャ上重要かどうかにかかわらず、構造化された形式でADRに記録する。ADRは、決定の書き留めやすさ及びバージョン管理のしやすさを重視して記録する。<!-- EV-007 -->

### 2.2 テンプレート

ADRは、[ADRのテンプレート](../../templates/documentation/architecture-decision-record.md)を用いて作成する。このテンプレートは、MADR 4.0.0の全ての要素及び説明を含むテンプレートを日本語に訳したものである。<!-- EV-002、EV-008 -->

任意の要素は、不要であれば削除する。必須の要素だけを残したADRは、MADRの最小のテンプレートに相当する。最小のテンプレートには、任意の要素である影響も含まれる。<!-- EV-008 -->

### 2.3 配置及びファイル名

プロジェクトに既存のADRがある場合は、そのADRの配置、ファイル名及び形式に合わせる。既存のADRがない場合は、次の規則による。<!-- EV-024 -->

ADRは、プロジェクトの`docs/decisions`ディレクトリに置く。ADRを他の文書の近くに置きつつ、他の文書と分けるためである。<!-- EV-009 -->

ADRのファイル名は、`NNNN-title-with-dashes.md`の形式とし、次の規則による。<!-- EV-009、EV-010 -->

- `NNNN`は、次の連番とする。一つのリポジトリのADRは9,999件を超えないものとする。
- タイトルは、小文字とし、単語を“-”でつなぐ。
- 拡張子は、Markdownのファイルであることを示す`.md`とする。
- 本文でADRを参照する場合は、`ADR-0005`のように連番で示す。

新しいADRは、`docs/decisions`にテンプレートを`NNNN-title-with-dashes.md`としてコピーし、そのファイルを編集して作成する。<!-- EV-009 -->

ADRが多いプロジェクトでは、`docs/decisions`の下にカテゴリーごとのサブディレクトリを設け、ADRをそこに置いてもよい。この場合、ADRの連番はリポジトリ全体ではなく、カテゴリーの中だけで一意となる。カテゴリーは、システムの構造による分け方、機能による分け方などから、ソースコードなどの他の成果物と同じ方針で選び、プロジェクトの早い段階で決定する。<!-- EV-011、EV-012 -->

### 2.4 記載する要素

ADRには、[表2](#table-2)の要素をこの順に記載する。<!-- EV-004、EV-008、EV-013 -->

<a id="table-2"></a>表2−ADRの要素

| 要素 | 必須又は任意 | 内容 |
| --- | --- | --- |
| メタデータ | 任意 | ステータス、日付、意思決定者、相談先及び報告先。<!-- EV-004、EV-014 --> |
| タイトル | 必須 | 解決した問題及び見いだした解決策を表す短いタイトル。<!-- EV-004 --> |
| コンテキスト及び問題の記述 | 必須 | 決定が必要になったコンテキスト及び問題。問題を問いの形で表し、共同作業用のボード又は課題管理システムへのリンクを加えてもよい。<!-- EV-004 --> |
| 決定の推進要因 | 任意 | フォース、直面している関心事などの決定の推進要因。<!-- EV-004 --> |
| 検討した選択肢 | 必須 | 検討した選択肢のタイトル。<!-- EV-004 --> |
| 決定の結果 | 必須 | 選んだ選択肢及びそれを選んだ正当化の理由。<!-- EV-004、EV-013 --> |
| 影響 | 任意 | 決定によって生じる良い影響及び悪い影響。<!-- EV-004 --> |
| 確認 | 任意 | ADRの実装又はADRへの準拠を確認する方法。設計レビュー、コードレビュー、ArchUnitなどのライブラリを用いたテストなどがある。<!-- EV-004 --> |
| 選択肢の長所及び短所 | 任意 | 選択肢ごとの、例、説明又は詳細な情報へのリンク、並びに良い論拠、中立の論拠及び悪い論拠。<!-- EV-004、EV-015 --> |
| 詳細な情報 | 任意 | 決定の結果を裏付ける追加の証拠、決定についてのチームの合意、決定を実現する時期及び方法、決定を再検討する条件、並びに他の決定及び資料へのリンク。<!-- EV-004、EV-016 --> |

ステータスには、[表3](#table-3)のいずれかを記載する。<!-- EV-004、EV-017、EV-018、EV-019 -->

<a id="table-3"></a>表3−ステータス

| ステータス | MADRの値 |
| --- | --- |
| 提案済み | proposed |
| 拒否済み | rejected |
| 承諾済み | accepted |
| 非推奨 | deprecated |
| ADR-NNNNで置き換え済み | superseded by ADR-NNNN |

メタデータのキーは、テンプレートの`status`、`date`、`decision-makers`、`consulted`及び`informed`のまま変更しない。<!-- EV-004、EV-014 -->

### 2.5 記法

ADRは、MADRの次の記法によって記載する。これらの記法は、技術文書作成ガイドライン及びMarkdown記述ガイドラインの規則に優先する。

- 見出しには、番号を付けない。<!-- EV-020 -->
- 箇条書きの記号には、“*”を用いる。“-”は悪いものを示す記号と読まれるおそれがあるためである。<!-- EV-021 -->
- “選んだ選択肢：”のような行頭の見出しは、強調しない。<!-- EV-022 -->
- テンプレートのプレースホルダーは、波括弧“{}”で示す。<!-- EV-023 -->
- メタデータは、YAMLのフロントマターに記載する。<!-- EV-014 -->
- 良いとも悪いともいえない論拠は、“中立”として記載する。<!-- EV-015 -->
- 他のADRへのリンクは、詳細な情報に記載する。<!-- EV-016 -->

### 2.6 内容

コンテキスト及び問題の記述は、決定に関わっていない人が、当時の状況を知らなくても理解できるように記載する。<!-- EV-025 -->

選ばなかった選択肢には、選ばなかった理由を記載する。<!-- EV-030、EV-031 -->

影響には、良い影響だけでなく、受け入れた悪い影響も記載する。<!-- EV-026、EV-032 -->

決定を再検討する条件がある場合は、“1日当たりの注文が10万件を超えた場合”のように記載する。<!-- EV-033 -->

### 2.7 作成の時期及びステータスの変更

ADRは、決定を実装する前に、ステータスを提案済みとして作成し、承認を得る。<!-- EV-003、EV-017 -->

ステータスは、次によって変更する。

- 決定が承認された場合は、承諾済みとし、日付を更新する。<!-- EV-017、EV-034 -->
- 決定が拒否された場合は、拒否の理由を追加し、拒否済みとする。同じ議論を繰り返さないために、ファイルは削除しない。<!-- EV-017、EV-027、EV-035 -->

承諾済み又は拒否済みのADRは、ステータス及び他のADRへのリンクを除いて、変更しない。決定を変える場合は、新しいADRを作成する。新しいADRが承認されたら、古いADRのステータスを“ADR-NNNNで置き換え済み”とし、二つのADRに相互のリンクを記載する。<!-- EV-028、EV-029 -->

## 3 確認

ADRを作成した後に、次の事項を確認する。

- ADRには、一つのアーキテクチャ決定だけが記録されている。
- ファイルが`docs/decisions`にあり、ファイル名が`NNNN-title-with-dashes.md`の形式である。
- 必須の要素である、タイトル、コンテキスト及び問題の記述、検討した選択肢、並びに決定の結果が記載されている。
- 決定の結果に、選んだ選択肢と、それを選んだ正当化の理由とが記載されている。
- プレースホルダー及び不要な任意の要素が残っていない。
- ステータスが、[表3](#table-3)のいずれかであり、現在の決定の状態と一致している。<!-- EV-017、EV-018 -->
- 選ばなかった選択肢の理由と、受け入れた悪い影響とが記載されている。<!-- EV-026、EV-030、EV-031、EV-032 -->
- 決定に関わっていない人が、ADRだけを読んで決定の理由を理解できる。<!-- EV-025 -->
- 決定を変えた場合に、古いADRの内容を変更せず、新しいADRとの間に相互のリンクがある。<!-- EV-028、EV-029 -->

## 参考文献

| 本書の章 | 参考文献 | 概要 |
| --- | --- | --- |
| 1章、2章 | [About MADR \| MADR](https://adr.github.io/madr/) | MADRの概要、テンプレート、配置、ファイル名及びカテゴリーの説明。 |
| 2章 | [madr/template/adr-template.md at 4.0.0 · adr/madr](https://github.com/adr/madr/blob/4.0.0/template/adr-template.md) | MADR 4.0.0の全ての要素及び説明を含むテンプレート。 |
| 2章 | [madr/template/adr-template.md · adr/madr](https://github.com/adr/madr/blob/0aeec91ad7d208ecc1e8244b4d8b73ee11aeb26d/template/adr-template.md) | 選ばなかった選択肢の理由を記載する要素を含む、開発中のMADRのテンプレート。 |
| 2章 | [madr/template/README.md at 4.0.0 · adr/madr](https://github.com/adr/madr/blob/4.0.0/template/README.md) | MADR 4.0.0の4種類のテンプレートの違いの説明。 |
| 2章 | [Decisions \| MADR](https://adr.github.io/madr/decisions/) | MADRの記法などを決めた理由を記録したADR。 |
| 1章、2章 | [ADR プロセス - AWS 規範ガイダンス](https://docs.aws.amazon.com/ja_jp/prescriptive-guidance/latest/architectural-decision-records/adr-process.html) | ADRの作成及びレビューの手順と、ADRの状態の説明。 |
| 2章 | [アーキテクチャデシジョン レコード (ADR) を維持する - Microsoft Azure Well-Architected Framework \| Microsoft Learn](https://learn.microsoft.com/ja-jp/azure/well-architected/architect-role/architecture-decision-record) | ADRに記録する要素及び状態の説明。 |
| 1章、2章 | [アーキテクチャ決定レコードの概要 \| Cloud Architecture Center \| Google Cloud Documentation](https://cloud.google.com/architecture/architecture-decision-records?hl=ja) | ADRの用途、形式及び保存場所の説明。 |
| 1章 | [RACI チャート: その内容と使用方法 \| The Workstream](https://www.atlassian.com/ja/work-management/project-management/raci-chart) | RACIチャートの実行責任者、説明責任者、相談先及び報告先の説明。 |
| 2章 | [非推奨の機能、廃止された機能 - JavaScript \| MDN](https://developer.mozilla.org/ja/docs/Web/JavaScript/Reference/Deprecated_and_obsolete_features) | 非推奨の機能の説明。 |

<!--
根拠表

根拠IDは、本文の文末及び表の行末に記載したIDに対応する。箇条書きの項目は“／”で区切って示す。

| 根拠ID | 資料 | 引用 |
| --- | --- | --- |
| EV-001 | [About MADR \| MADR](https://adr.github.io/madr/) | An Architectural Decision (AD) is a justified software design choice that addresses a functional or non-functional requirement of architectural significance. This decision is documented in an Architectural Decision Record (ADR), which details a single AD and its underlying rationale. To capture these records in a lean way, the Markdown Architectural Decision Records (MADRs) have been invented: MADR is a streamlined template for recording architectural significant decisions in a structured manner. |
| EV-002 | [About MADR \| MADR](https://adr.github.io/madr/) News | 2024-09-17: Release of MADR 4.0.0. |
| EV-003 | [ADR プロセス - AWS 規範ガイダンス](https://docs.aws.amazon.com/ja_jp/prescriptive-guidance/latest/architectural-decision-records/adr-process.html) | アーキテクチャ決定レコード (ADR) は、構築計画中のソフトウェアアーキテクチャの重要な側面に関してチームが取った選択について説明する文書のことです。 |
| EV-004 | [madr/template/adr-template.md at 4.0.0 · adr/madr](https://github.com/adr/madr/blob/4.0.0/template/adr-template.md) | decision-makers: {list everyone involved in the decision}／consulted: {list everyone whose opinions are sought (typically subject-matter experts); and with whom there is a two-way communication}／informed: {list everyone who is kept up-to-date on progress; and with whom there is a one-way communication}／{decision driver 1, e.g., a force, facing concern, …} |
| EV-005 | [アーキテクチャ決定レコードの概要 \| Cloud Architecture Center \| Google Cloud Documentation](https://cloud.google.com/architecture/architecture-decision-records?hl=ja) | ADR は、使用可能な主要なオプション、決定を推進する主な要件、設計上の決定事項をキャプチャします。 |
| EV-006 | [RACI チャート: その内容と使用方法 \| The Workstream](https://www.atlassian.com/ja/work-management/project-management/raci-chart) | RACI チャートは、それぞれのプロジェクト タスクにおいて、誰が実行責任者、説明責任者、相談先、および報告先であるかを明らかにする責任割り当てマトリックスです。／意思決定者およびガイドを務められる 1 人の個人にタスクを割り当てることが最善です。 |
| EV-007 | [About MADR \| MADR](https://adr.github.io/madr/) Overview | This might, for instance, be a technology choice (e.g., Java vs. JavaScript), a choice of the IDE (e.g., IntelliJ vs. Eclipse IDE), a choice between a library (e.g., SLF4J vs java.util.logging), or a decision on features (e.g., infinite undo vs. limited undo). Do not take the term “architecture” too seriously or interpret it too strongly.／It should be as easy as possible to a) write down the decisions and b) to version the decisions.／Since we believe that any (important) decision should be captured in a structured way, we offer the MADR template to capture any decision. |
| EV-008 | [madr/template/README.md at 4.0.0 · adr/madr](https://github.com/adr/madr/blob/4.0.0/template/README.md) | adr-template.md has all sections, with explanations about them.／adr-template-minmal.md only contains mandatory sections, with explanations about them. |
| EV-009 | [About MADR \| MADR](https://adr.github.io/madr/) Applying MADR to your project | Copy docs/decisions/adr-template.md to docs/decisions/NNNN-title-with-dashes.md, where NNNN indicates the next number in sequence.／NNNN is a consecutive number and we assume that there won’t be more than 9,999 ADRs in one repository.／The title is stored using dashes and lowercase, because [adr-tools] also does that.／The suffix is .md, because it is a Markdown file.／Decisions are placed in the subfolder decisions/ to keep them close to the documentation but also separate the decisions from other documentation. |
| EV-010 | [Use Dashes in Filenames \| MADR](https://adr.github.io/madr/decisions/0005-use-dashes-in-filenames.html) | NNNN provides a unique number, which can be used for referencing in the forms／ADR-0001 in plain text |
| EV-011 | [About MADR \| MADR](https://adr.github.io/madr/) Using MADR in large projects and product developments | MADR logs may be categorized ADRs by defining subdirectories and put the ADRs into these folders.／As a consequence, numbers of ADRs are no longer unique throughout the repository, but locally within a category only. Ideally, the ADR categorization the same organizing principles as other artifacts such as the code; using architectural structure breakdown is just one option and functional decomposition would be an additional one. This comes down to a meta-decision to be made rather early on. |
| EV-012 | [Support Categories \| MADR](https://adr.github.io/madr/decisions/0010-support-categories.html) | Chosen option: "Use subfolders with local IDs", because comes out best (see below). |
| EV-013 | [Outcome before Detailed Pros and Cons \| MADR](https://adr.github.io/madr/decisions/0016-outcome-before-detailed-pros-cons.html) | Chosen option: "Section 'Pros and Cons of the Options' after 'Decision Outcome'", because this keeps the available options and the decision outcome close together. |
| EV-014 | [Use YAML front matter for metadata \| MADR](https://adr.github.io/madr/decisions/0013-use-yaml-front-matter-for-meta-data.html) | Chosen option: "Use YAML front matter", because comes out best (see below). |
| EV-015 | [Allow “neutral” arguments \| MADR](https://adr.github.io/madr/decisions/0014-allow-neutral-arguments.html) | Chosen option: "Neutral, because …", because／it is consistent to patterns: +/0/- |
| EV-016 | [Support Links To Other ADRs Inside an ADR \| MADR](https://adr.github.io/madr/decisions/0009-support-links-between-adrs-inside-an-adrs.html) | Chosen option: "Include in section 'More Information'", because comes out best (see below). |
| EV-017 | [ADR プロセス - AWS 規範ガイダンス](https://docs.aws.amazon.com/ja_jp/prescriptive-guidance/latest/architectural-decision-records/adr-process.html) | ADR 所有者はプロセス開始時に ADR を提案済みの状態にします。／所有者は ADR の状態を拒否済みに変更します。／その後、所有者は状態を承諾済みに更新します。／所有者は古い ADR の状態を置き換え済みに変更する必要があります。 |
| EV-018 | [アーキテクチャデシジョン レコード (ADR) を維持する - Microsoft Azure Well-Architected Framework \| Microsoft Learn](https://learn.microsoft.com/ja-jp/azure/well-architected/architect-role/architecture-decision-record) | [ 提案済み]、[ 承諾済み]、[ 置き換え済み] などの状態。 |
| EV-019 | [非推奨の機能、廃止された機能 - JavaScript \| MDN](https://developer.mozilla.org/ja/docs/Web/JavaScript/Reference/Deprecated_and_obsolete_features) | これらの非推奨の機能は現在でも使用することができますが、すべての JavaScript エンジンで実装されているとは限らないため、注意して使用する必要があります。 |
| EV-020 | [Do Not Use Numbers in Headings \| MADR](https://adr.github.io/madr/decisions/0002-do-not-use-numbers-in-headings.html) | Chosen option: "Use the title only", because |
| EV-021 | [Use Asterisk as List Marker \| MADR](https://adr.github.io/madr/decisions/0011-use-asterisk-as-list-marker.html) | Chosen option: "Use an asterisk", because an asterisk does not have a meaning of "good" or "bad", whereas a hyphen `-` could be read as indicator of something negative |
| EV-022 | [Do Not Emphasize Line Headings \| MADR](https://adr.github.io/madr/decisions/0007-do-not-emphasize-line-headings.html) | Chosen option: "Do not emphasize line headings", because 1) these headings always are put at the beginning of a line and followed by a colon. |
| EV-023 | [Use Curly Braces to Denote Placeholders \| MADR](https://adr.github.io/madr/decisions/0012-use-curly-braces-to-denote-placeholder.html) | Chosen option: "Use curly braces", because comes out best (see below). |
| EV-024 | [アーキテクチャデシジョン レコード (ADR) を維持する - Microsoft Azure Well-Architected Framework \| Microsoft Learn](https://learn.microsoft.com/ja-jp/azure/well-architected/architect-role/architecture-decision-record) | すべてのレコードの構造に一貫性を保つ。 |
| EV-025 | [アーキテクチャデシジョン レコード (ADR) を維持する - Microsoft Azure Well-Architected Framework \| Microsoft Learn](https://learn.microsoft.com/ja-jp/azure/well-architected/architect-role/architecture-decision-record) | そのような資料がなくても、決定が明瞭で、単独で成立するものである必要があります。 |
| EV-026 | [アーキテクチャデシジョン レコード (ADR) を維持する - Microsoft Azure Well-Architected Framework \| Microsoft Learn](https://learn.microsoft.com/ja-jp/azure/well-architected/architect-role/architecture-decision-record) | 故意であれ偶然であれ、決定の結果を隠すことは避けます。 |
| EV-027 | [ADR プロセス - AWS 規範ガイダンス](https://docs.aws.amazon.com/ja_jp/prescriptive-guidance/latest/architectural-decision-records/adr-process.html) | ADR 所有者は、将来同じトピックに関する議論が起こるのを防ぐため、拒否の理由を追加します。 |
| EV-028 | [ADR プロセス - AWS 規範ガイダンス](https://docs.aws.amazon.com/ja_jp/prescriptive-guidance/latest/architectural-decision-records/adr-process.html) | ADR をチームが承認または拒否した後は、ADR を変更不可能な文書として扱う必要があります。既存の ADR を変更する場合は、新しい ADR を作成し、新しい ADR のレビュープロセスを確立し、ADR を承認する必要があります。 |
| EV-029 | [アーキテクチャデシジョン レコード (ADR) を維持する - Microsoft Azure Well-Architected Framework \| Microsoft Learn](https://learn.microsoft.com/ja-jp/azure/well-architected/architect-role/architecture-decision-record) | 決定が変わる場合は、元のレコードに代わる新しいレコードを書き込み、2 つをリンクします。 |
| EV-030 | [アーキテクチャデシジョン レコード (ADR) を維持する - Microsoft Azure Well-Architected Framework \| Microsoft Learn](https://learn.microsoft.com/ja-jp/azure/well-architected/architect-role/architecture-decision-record) | ADR により、アーキテクチャに関する重要な要件について、除外した代替案を含むすべての重要な決定が文書化されます。 |
| EV-031 | [madr/template/adr-template.md · adr/madr](https://github.com/adr/madr/blob/0aeec91ad7d208ecc1e8244b4d8b73ee11aeb26d/template/adr-template.md) Decision Outcome | We rejected option "{title of option n}", because {justification. |
| EV-032 | [madr/template/adr-template.md at 4.0.0 · adr/madr](https://github.com/adr/madr/blob/4.0.0/template/adr-template.md) Consequences | Bad, because {negative consequence, e.g., compromising one or more desired qualities, …} |
| EV-033 | [madr/template/adr-template.md at 4.0.0 · adr/madr](https://github.com/adr/madr/blob/4.0.0/template/adr-template.md) More Information | define when/how this decision the decision should be realized and if/when it should be re-visited. |
| EV-034 | [ADR プロセス - AWS 規範ガイダンス](https://docs.aws.amazon.com/ja_jp/prescriptive-guidance/latest/architectural-decision-records/adr-process.html) | チームが ADR を承認すると、所有者はタイムスタンプ、バージョン、利害関係者のリストを追加します。その後、所有者は状態を承諾済みに更新します。 |
| EV-035 | [アーキテクチャデシジョン レコード (ADR) を維持する - Microsoft Azure Well-Architected Framework \| Microsoft Learn](https://learn.microsoft.com/ja-jp/azure/well-architected/architect-role/architecture-decision-record) | ADR は追加のみのログとして機能します。 |
-->
