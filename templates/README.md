# テンプレート

文書及びハーネスを作り始めるためのひな形である。`<>`又は`［］`で囲んだ箇所をプロジェクトの内容へ置き換えて使う。コメントで記載した執筆案内は、文書の完成時に取り除く。

## テンプレート一覧

| 区分 | テンプレート | 概要 |
| --- | --- | --- |
| 要件定義 | [製品要求仕様書](documentation/product-requirements-document.md) | 利害関係者要求事項を記載するテンプレート。<!-- EV-001 --> |
| 要件定義 | [システム要求仕様書](documentation/system-requirements-specification.md) | 人的要素を含むシステムの要件を記載するテンプレート。<!-- EV-002、EV-003 --> |
| 要件定義 | [ソフトウェア要求仕様書](documentation/software-requirements-specification.md) | ソフトウェアの要件を記載するテンプレート。<!-- EV-004 --> |
| 設計 | [ソフトウェアアーキテクチャ設計書](documentation/software-architecture-design.md) | 要件の実現方法を、ソフトウェア構成、API、処理、データ、設定、及びエラー処理、ログ、可用性などの方式として記載するテンプレート。<!-- EV-005 --> |
| 設計 | [ソフトウェア詳細設計書](documentation/software-detailed-design.md) | コンポーネントの構成要素、処理及び内部APIを、実装できる水準で記載するテンプレート。<!-- EV-006 --> |
| 設計 | [ADR](documentation/architecture-decision-record.md) | 一つのアーキテクチャ決定と、その根拠とを記録するテンプレート。MADR 4.0.0のテンプレートを日本語に訳したもの。 |
| 設計 | [ソフトウェア設計記述書](documentation/software-design-description.md) | ソフトウェア品目、ソフトウェア構成部品及びそれらのインターフェースの特性を示すテンプレート。<!-- EV-007、EV-008 --> |
| 設計 | [UI仕様書](documentation/ui-specification.md) | 製品全体に共通する画面一覧、画面遷移及び画面の共通ルールを記載するテンプレート。<!-- EV-009、EV-010、EV-011 --> |
| 設計 | [画面設計書](documentation/screen-design-document.md) | 画面ごとのレイアウト、入出力項目及び画面上の動作を記載するテンプレート。<!-- EV-012、EV-013、EV-014 --> |
| 設計 | [API仕様書](documentation/api-specification.md) | API共通定義、API一覧、処理説明、エラー一覧、及びAPIごとのリクエスト、レスポンスなどを記載し、契約ファイルを補足するテンプレート。<!-- EV-015 --> |
| 技術文書 | [技術文書](documentation/technical-document.md) | 技術文書のテンプレート。 |
| テスト | [テスト計画書](documentation/test-plan.md) | テスト目的を達成するための手段及びスケジュールを記載するテンプレート。<!-- EV-016、EV-017 --> |
| テスト | [テストモデル仕様書](documentation/test-model-specification.md) | どの部分をどのような内容でテストするかを示し、テストの指針及び骨格を定めるテンプレート。<!-- EV-018、EV-019 --> |
| テスト | [テストケース仕様書](documentation/test-case-specification.md) | カバレッジアイテム、テストケース及びテストプロシジャーを記載するテンプレート。<!-- EV-020、EV-021 --> |
| テスト | [テスト結果記録](documentation/test-log.md) | テスト実行の詳細を時系列で記録するテンプレート。<!-- EV-022 --> |
| テスト | [欠陥レポート](documentation/defect-report.md) | 欠陥の発生、特性及びステータスを報告するテンプレート。<!-- EV-023 --> |
| テスト | [テスト進捗レポート](documentation/test-status-report.md) | テストの継続的なコントロールを支援する情報を報告するテンプレート。<!-- EV-024 --> |
| テスト | [テスト完了レポート](documentation/test-completion-report.md) | テストの特定の段階を要約し、その後のテストのための情報を提供するテンプレート。<!-- EV-025 --> |
| テスト | [テストチャーター](documentation/test-charter.md) | テストセッションのゴール及び目的を記述するテンプレート。<!-- EV-026 --> |
| プロジェクト管理 | [プロジェクトマネジメント計画書](documentation/project-management-plan.md) | プロジェクトを実施し、監視し、管理する方法を、管理の対象ごとの役割、責任及び手順として記載するテンプレート。<!-- EV-027、EV-028 --> |
| プロジェクト管理 | [WBS](documentation/work-breakdown-structure.md) | プロジェクトの目標の達成に必要な作業を階層的に分割し、担当者、予定期間及び完了条件を記載するテンプレート。<!-- EV-029、EV-030 --> |
| プロジェクト管理 | [成果物一覧](documentation/deliverable-list.md) | 工程ごとの成果物と、そのレビュー及び承認の状況を記録するテンプレート。<!-- EV-031 --> |
| プロジェクト管理 | [プロジェクト進捗報告書](documentation/project-status-report.md) | 進捗、コスト、品質、課題及びリスクの状況を定期的に報告するテンプレート。<!-- EV-032 --> |
| プロジェクト管理 | [レビュー記録票](documentation/review-record.md) | レビューの実施内容、指摘及び指摘への対応を記録するテンプレート。<!-- EV-033 --> |
| プロジェクト管理 | [工程完了報告書](documentation/phase-completion-report.md) | 工程の終了基準の達成状況と、後続する工程に引き継ぐリスク及び課題を記録するテンプレート。<!-- EV-034、EV-035 --> |
| プロジェクト管理 | [課題管理表](documentation/issue-log.md) | 解決すべき事項を記録し、発見から完了まで対応状況を追跡するテンプレート。<!-- EV-036、EV-037 --> |
| プロジェクト管理 | [リスク管理表](documentation/risk-register.md) | リスクの優先度、対応策、ステータス及び状況を記録するテンプレート。<!-- EV-038、EV-039 --> |
| プロジェクト管理 | [変更要求書](documentation/change-request.md) | 変更内容、変更理由及び影響を記載し、変更の承認を申請するテンプレート。<!-- EV-040、EV-041 --> |
| プロジェクト管理 | [変更登録簿](documentation/change-log.md) | 変更要求と、その評価、決定及び反映状況を記録するテンプレート。<!-- EV-041、EV-042 --> |
| プロジェクト管理 | [議事録](documentation/meeting-minutes.md) | 会議の決定事項及び対応事項を記録するテンプレート。<!-- EV-043、EV-044 --> |
| ハーネス | [エージェントハーネス](agent-harness/README.md) | 評価コマンドで測れる目標に向けて、Claude Code又はCodexを終了時刻まで自律で改善させるハーネスのテンプレート。 |

<!--
根拠表

根拠IDは、本文の文末及び表の行末に記載したIDに対応する。箇条書きの項目は“／”で区切って示す。

| 根拠ID | 資料 | 引用 |
| --- | --- | --- |
| EV-001 | [JIS X 0166:2021 システム及びソフトウェア技術―ライフサイクルプロセス―要求エンジニアリング \| 日本規格協会](https://webdesk.jsa.or.jp/books/W11M0090/index/?bunsyo_id=JIS%20X%200166%3A2021) 9.3 | 9.3では，利害関係者要求仕様（StRS）書の規定事項を定義する。 |
| EV-002 | [JIS X 0166:2021 システム及びソフトウェア技術―ライフサイクルプロセス―要求エンジニアリング \| 日本規格協会](https://webdesk.jsa.or.jp/books/W11M0090/index/?bunsyo_id=JIS%20X%200166%3A2021) 9.4 | 9.4では，システム要求仕様（SyRS）の規定事項を定義する。 |
| EV-003 | [JIS X 0166:2021 システム及びソフトウェア技術―ライフサイクルプロセス―要求エンジニアリング \| 日本規格協会](https://webdesk.jsa.or.jp/books/W11M0090/index/?bunsyo_id=JIS%20X%200166%3A2021) 9.4.3.1 | システムの主要な要素を，人的要素を含めて記述し |
| EV-004 | [JIS X 0166:2021 システム及びソフトウェア技術―ライフサイクルプロセス―要求エンジニアリング \| 日本規格協会](https://webdesk.jsa.or.jp/books/W11M0090/index/?bunsyo_id=JIS%20X%200166%3A2021) 9.5 | 9.5では，ソフトウェア要求仕様（SRS）の規定事項を定義する。 |
| EV-005 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW205） | ソフトウェア・アーキテクチャ設計書には、ソフトウェア・アーキテクチャ設計の作業で検討した、要求事項の実現方法（ソフトウェア構成、制御方式など）を記載します。 |
| EV-006 | [ESPR Ver.2.0 組込みソフトウェア向け開発プロセスガイド](https://www.ipa.go.jp/archive/publish/qv6pgp0000000y6r-att/000005126.pdf) Part 2 2.3（SW305） | ソフトウェア詳細設計書には、ソフトウェア詳細設計の作業で検討した、プログラムユニットの構成、詳細処理およびプログラムユニット間のインタフェースなどを実装可能なレベルで記載します。 |
| EV-007 | [JIS X 0171:2020 システム及びソフトウェア技術―ライフサイクルにおける情報項目の内容（ドキュメンテーション） \| 日本規格協会](https://webdesk.jsa.or.jp/books/W11M0090/index/?bunsyo_id=JIS%20X%200171%3A2020) 10.76 | ソフトウェア設計記述は，一つ以上のシステム，サブシステム，ソフトウェア品目，又は他のシステム構成部品，及びそれらのインタフェースの特性を示す。／外部のインタフェース，ソフトウェア構成部品，ソフトウェアユニット，及び他のインタフェースの識別／詳細設計を促進するために，必要に応じて，更に洗練されたソフトウェア構成部品へのソフトウェア品目の要求事項の割付け／データ，指示又は情報を受け渡し，かつ，受け取るために，他の品目と通信する（システム，構成品目，利用者，ハードウェア，ソフトウェアなどの）品目の記述／データフロー及び制御フローを含めた実行の概念／セキュリティの考慮／再利用要素／エラー処理／方式上の構成要素及びソフトウェア両方の要求事項の追跡可能性情報／プロトコルの仕様 |
| EV-008 | [JIS X 0170:2025 システム及びソフトウェア技術－システムライフサイクルプロセス \| 日本規格協会](https://webdesk.jsa.or.jp/books/W11M0090/index/?bunsyo_id=JIS%20X%200170%3A2025) 6.4.4.2 | 識別された利害関係者の関心事がアーキテクチャで取り組まれている。／ビューポイントが作成されている。／システムが利用される状況，境界及び外部インタフェースが定義されている。／ビュー及びモデルが作成されている。／システム要素及びシステム要素間のインタフェースが識別されている。／アーキテクチャ要素と，利害関係者要求事項及びシステム要求事項との間のトレーサビリティが構築 |
| EV-009 | [機能要件の合意形成ガイド 分冊３ 画面編](https://www.ipa.go.jp/archive/files/000004521.pdf) 第２部 1.1 | システムで使用する画面の一覧である |
| EV-010 | [機能要件の合意形成ガイド 分冊３ 画面編](https://www.ipa.go.jp/archive/files/000004521.pdf) 第２部 2.1 | アプリケーションを実現する画面の流れを表す図表である |
| EV-011 | [機能要件の合意形成ガイド 分冊３ 画面編](https://www.ipa.go.jp/archive/files/000004521.pdf) 第２部 6.1 | 画面レイアウトと画面遷移について共通ルールを規定する |
| EV-012 | [機能要件の合意形成ガイド 分冊３ 画面編](https://www.ipa.go.jp/archive/files/000004521.pdf) 第２部 3.1 | アプリケーションを構成する画面イメージを表す図表である。 |
| EV-013 | [機能要件の合意形成ガイド 分冊３ 画面編](https://www.ipa.go.jp/archive/files/000004521.pdf) 第２部 4.1 | 画面にて入力／画面から出力する項目の外部仕様を定義したもの。 |
| EV-014 | [機能要件の合意形成ガイド 分冊３ 画面編](https://www.ipa.go.jp/archive/files/000004521.pdf) 第２部 5.1 | 画面上の動作に関する外部仕様を定義したもの。 |
| EV-015 | [機能要件の合意形成ガイド 分冊５ 外部インタフェース編](https://www.ipa.go.jp/archive/files/000004513.pdf) 第２部 4.1 | 外部システムとのデータのやりとりに必要な手順と内容を明確にする。／例外が発生した場合の対応を明確にする。 |
| EV-016 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 5.1.1 | テスト計画書は、テスト目的を達成するための手段やスケジュールを文書化する |
| EV-017 | [ISO/IEC/IEEE 29119-3:2021 - Software and systems engineering — Software testing — Part 3: Test documentation](https://www.iso.org/standard/79429.html) 目次 7.2 | 7.2 Test plan／7.2.2 Context of testing／7.2.3 Assumptions and constraints／7.2.4 Stakeholders／7.2.5 Testing communication／7.2.6 Risk register／7.2.7 Test strategy／7.2.8 Testing activities and estimates／7.2.9 Staffing／7.2.10 Schedule |
| EV-018 | [テスト設計仕様書とは？各項目と作成の流れ・注意点・使い方を解説\| Qbook](https://www.qbook.jp/column/1677.html) 冒頭 | そのテスト対象の全体を見据え、上記を明確化し、テストの指針や骨格を定めることにあります。 |
| EV-019 | [ISO/IEC/IEEE 29119-3:2021 - Software and systems engineering — Software testing — Part 3: Test documentation](https://www.iso.org/standard/79429.html) 目次 8.2 | 8.2 Test model specification／8.2.2 Unique identifier／8.2.3 Objective／8.2.4 Priority／8.2.5 Test strategy extract／8.2.6 Test model／8.2.7 Traceability |
| EV-020 | [ISO/IEC/IEEE 29119-3:2021 - Software and systems engineering — Software testing — Part 3: Test documentation](https://www.iso.org/standard/79429.html) 目次 8.3 | 8.3 Test case specification／8.3.2 Test coverage items／8.3.3 Test cases |
| EV-021 | [ISO/IEC/IEEE 29119-3:2021 - Software and systems engineering — Software testing — Part 3: Test documentation](https://www.iso.org/standard/79429.html) 目次 8.4 | 8.4 Test procedure specification／8.4.3 Objective／8.4.4 Priority／8.4.5 Start up／8.4.6 Ordered test cases／8.4.7 Relationship to other procedures／8.4.8 Stop and wrap up |
| EV-022 | [ISTQB Glossary](https://glossary.istqb.org/ja_JP/search?term=%E3%83%86%E3%82%B9%E3%83%88%E7%B5%90%E6%9E%9C%E8%A8%98%E9%8C%B2&exact_matches_first=true) “テスト結果記録” | テスト実行の詳細を時系列的に記録したもの。 |
| EV-023 | [ISTQB Glossary](https://glossary.istqb.org/ja_JP/search?term=%E6%AC%A0%E9%99%A5%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88&exact_matches_first=true) “欠陥レポート” | 欠陥の発生、特性、およびステータスを報告するドキュメント。 |
| EV-024 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 5.3.2 | テスト進捗レポートは、テストの継続的なコントロールを支援し、テスト計画書からの逸脱や状況の変化により、テストスケジュール、リソース、またはテスト計画の修正が必要な場合に、十分な情報を提供しなければならない。 |
| EV-025 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 5.3.2 | テスト完了レポートは、テストの特定の段階（テストレベル、テストサイクル、イテレーションなど）を要約し、その後のテストのための情報を提供することができる。 |
| EV-026 | [ISTQB Glossary](https://glossary.istqb.org/ja_JP/search?term=%E3%83%86%E3%82%B9%E3%83%88%E3%83%81%E3%83%A3%E3%83%BC%E3%82%BF%E3%83%BC&exact_matches_first=true) “テストチャーター” | テストセッションのゴールや目的を記述したドキュメント。 |
| EV-027 | [JIS Q 21500 : 2018 プロジェクトマネジメントの手引](https://kikakurui.com/q/Q21500-2018-01.html) 4.3.3 | プロジェクトマネジメント計画は，どのようにプロジェクトを実施し，監視し，管理するのかを定義した一つ又は複数の文書の集合である。 |
| EV-028 | [JIS Q 21500 : 2018 プロジェクトマネジメントの手引](https://kikakurui.com/q/Q21500-2018-01.html) 4.3.3 | 典型的には，プロジェクトマネジメント計画は，リスク，課題，変更管理，スケジュール，コスト，コミュニケーション，構成管理，品質，健康，環境，安全並びにその他の対象に関するマネジメントの役割，責任，組織及び手順を必要に応じて定義する。 |
| EV-029 | [JIS Q 21500 : 2018 プロジェクトマネジメントの手引](https://kikakurui.com/q/Q21500-2018-01.html) 4.3.12 | WBSの作成の目的は，プロジェクトの目標を達成するために完了する必要のある作業を表すための，階層的分割の枠組みを提供することである。／WBSは，例えば，プロジェクトフェーズ，主な成果物，対象及び機能別に体系化することができる。 |
| EV-030 | [JIS Q 21500 : 2018 プロジェクトマネジメントの手引](https://kikakurui.com/q/Q21500-2018-01.html) 4.3.17 | このプロセスには，プロジェクトの責任及び権限の割当てが含まれる。これらの責任及び権限は，WBSの適切なレベルで定義してもよい。 |
| EV-031 | [JIS Q 21500 : 2018 プロジェクトマネジメントの手引](https://kikakurui.com/q/Q21500-2018-01.html) 3.3 | プロジェクトライフサイクルの各フェーズは，既定の成果物をもつことが望ましい。これらの成果物は，スポンサ，顧客及びその他のステークホルダの要求事項を満たすように，プロジェクト期間を通して定期的にレビューすることが望ましい。 |
| EV-032 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 5.3.2 | テスト期間／テストの進捗状況（例：テストスケジュールの前倒し、遅れ）、顕著な逸脱を含む／テストに支障をきたすもの、およびその回避策／テストメトリクス（例については5.3.1項参照）／テスト期間中に新たに発生したリスクと変更されたリスク／次の期間で計画しているテスト |
| EV-033 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 3.2.2 | すべての不正について、そのステータス、オーナー、必要なアクションを決めるべきである。／終了基準に達すれば、作業成果物を受け入れることができる。レビュー結果はレポートする。 |
| EV-034 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 5.3.2 | テスト完了レポートは、テストの特定の段階（テストレベル、テストサイクル、イテレーションなど）を要約し、その後のテストのための情報を提供することができる。 |
| EV-035 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 5.1.3 | 開始基準では、ある活動を行うための事前条件を定義する。／終了基準では、活動の完了を宣言するために何を達成しなければならないかを定義する。 |
| EV-036 | [ITプロジェクトの「見える化」総集編](https://www.ipa.go.jp/files/000005136.pdf) 図表1-6 | 課題管理表／進捗報告書／スケジュール／バグ票 |
| EV-037 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 5.5 | 最低限、欠陥マネジメントプロセスには、個々の不正を発見から終結まで処理するためのワークフローと、その分類のためのルールが含まれる。 |
| EV-038 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 5.1.1 | 典型的なテスト計画書の内容は以下の通りである：／リスクレジスター（プロダクトリスク、プロジェクトリスクなど） |
| EV-039 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 5.2.3 | リスクアセスメントでは、識別したリスクを分類し、リスクの可能性、リスクの影響、レベルを決定し、優先順位を付け、対処法を提案する。 |
| EV-040 | [JIS Q 21500 : 2018 プロジェクトマネジメントの手引](https://kikakurui.com/q/Q21500-2018-01.html) 2.4 | プロジェクトに対して変更の提案を定義する文書。 |
| EV-041 | [JIS Q 21500 : 2018 プロジェクトマネジメントの手引](https://kikakurui.com/q/Q21500-2018-01.html) 4.3.6 | 変更の管理の目的は，プロジェクト及び成果物に加えられる変更を管理し，次の実施の前に，これらの変更の受け入れ又は棄却を公式にすることである。／プロジェクトを通じて，変更要求を変更登録簿に記録し，その変更による便益，スコープ，資源，時間，コスト，品質及びリスクの観点から評価し，影響を査定し，実施に先だって承認を得ることが必要である。 |
| EV-042 | [JIS Q 21500 : 2018 プロジェクトマネジメントの手引](https://kikakurui.com/q/Q21500-2018-01.html) 4.3.6 表6 | 主要なインプット／− プロジェクト計画／− 変更要求／主要なアウトプット／− 承認された変更／− 変更登録簿 |
| EV-043 | [アクション アイテム: ミーティングのタスクを追跡する方法](https://www.atlassian.com/ja/work-management/project-collaboration/team-meetings/action-items) アクション アイテムとは | アクション アイテムとは、ミーティングや議論、意志決定プロセスの最中やその後に担当者に割り当てられる、具体的なタスクや次のステップのことです。指名された担当者に明確な責任と完了期限を割り当てることで、その場の発言を、責任の所在がはっきりした実作業へと落とし込みます。 |
| EV-044 | [アクション アイテム: ミーティングのタスクを追跡する方法](https://www.atlassian.com/ja/work-management/project-collaboration/team-meetings/action-items) ミーティング後にアクション アイテムを管理するためのベスト プラクティス | アジェンダが送信される前に、前回のセッションのアクション アイテムのうち、未完了のものを確認します。未解決のアイテムは消されるのではなく、持ち越されるべきです。／時間が経つほど、要約の正確性は低下します。 |
-->
