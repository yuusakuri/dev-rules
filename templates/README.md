# テンプレート

文書及びハーネスを作り始めるためのひな形である。`<>`又は`［］`で囲んだ箇所をプロジェクトの内容へ置き換えて使う。コメントで記載した執筆案内は、文書の完成時に取り除く。

## テンプレート一覧

| 分類 | テンプレート | 概要 |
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
| プロジェクト管理 | [プロジェクト管理計画書](documentation/project-management-plan.md) | プロジェクトを実施し、監視し、管理する方法として、管理の対象ごとの手法、手順及び遵守事項を記載するテンプレート。<!-- EV-027、EV-028 --> |
| プロジェクト管理 | [WBS](documentation/work-breakdown-structure.md) | プロジェクトの目標の達成に必要な作業を階層的に分割し、担当、予定期間、完了基準及び出来高計画値を記載するテンプレート。<!-- EV-029、EV-030 --> |
| プロジェクト管理 | [成果物一覧](documentation/deliverable-list.md) | 工程ごとの成果物と、そのレビュー及び承認の状況を記録するテンプレート。<!-- EV-031 --> |
| プロジェクト管理 | [プロジェクト進捗報告書](documentation/project-status-report.md) | 進捗、コスト、品質、課題及びリスクの状況を定期的に報告するテンプレート。<!-- EV-032、EV-033 --> |
| プロジェクト管理 | [レビュー記録票](documentation/review-record.md) | レビューの実施内容、指摘及び指摘への対応を記録するテンプレート。<!-- EV-034 --> |
| プロジェクト管理 | [工程完了判定書](documentation/phase-completion-report.md) | 工程の終了条件の達成状況と、後続する工程に進むかの判定結果を記録するテンプレート。<!-- EV-035、EV-036 --> |
| プロジェクト管理 | [課題管理表](documentation/issue-log.md) | 解決すべき事項を一元的に記録し、対応状況を追跡するテンプレート。<!-- EV-037 --> |
| プロジェクト管理 | [リスク管理表](documentation/risk-register.md) | リスクの発生確率、影響度、対応策及び状況を記録するテンプレート。<!-- EV-038、EV-039 --> |
| プロジェクト管理 | [変更要求書](documentation/change-request.md) | 変更の内容、理由及び影響を記載し、変更の承認を申請するテンプレート。<!-- EV-040、EV-041 --> |
| プロジェクト管理 | [変更管理簿](documentation/change-log.md) | 変更要求と、その評価、決定及び反映の状況を記録するテンプレート。<!-- EV-041、EV-042 --> |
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
| EV-028 | [デジタル・ガバメント推進標準ガイドライン](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/54d8725e/20260715_resources_standard_guidelines_guideline_01.pdf) 第３編第２章２．2) | プロジェクト管理要領には、プロジェクトを遂行する際に、ＰＪＭＯがプロジェクトを管理する手法、手順、遵守事項等を明確に記載するものとし、少なくとも次のアからケまでに掲げる事項について記載するものとする。 |
| EV-029 | [JIS Q 21500 : 2018 プロジェクトマネジメントの手引](https://kikakurui.com/q/Q21500-2018-01.html) 4.3.12 | WBSの作成の目的は，プロジェクトの目標を達成するために完了する必要のある作業を表すための，階層的分割の枠組みを提供することである。／WBSは，例えば，プロジェクトフェーズ，主な成果物，対象及び機能別に体系化することができる。 |
| EV-030 | [デジタル・ガバメント推進標準ガイドライン 実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第３編第７章 Step.3 2 F 図7-7 | WBS番号／作業名／実施主体／開始日／完了日／完了基準 |
| EV-031 | [JIS Q 21500 : 2018 プロジェクトマネジメントの手引](https://kikakurui.com/q/Q21500-2018-01.html) 3.3 | プロジェクトライフサイクルの各フェーズは，既定の成果物をもつことが望ましい。これらの成果物は，スポンサ，顧客及びその他のステークホルダの要求事項を満たすように，プロジェクト期間を通して定期的にレビューすることが望ましい。 |
| EV-032 | [JIS Q 21500 : 2018 プロジェクトマネジメントの手引](https://kikakurui.com/q/Q21500-2018-01.html) 4.3.5 表5 | 主要なインプット／− プロジェクト計画／− 進捗データ／− 品質管理測定値／− リスク登録簿／− 懸案事項ログ／主要なアウトプット／− 変更要求／− 進捗報告書 |
| EV-033 | [デジタル・ガバメント推進標準ガイドライン 実践ガイドブック](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) 第３編第２章 Step.4 1 A | プロジェクトの目標の達成度合い／経費の計画と実績／作業進捗の計画と実績／品質の管理基準に対する実績 |
| EV-034 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 3.2.2 | すべての不正について、そのステータス、オーナー、必要なアクションを決めるべきである。／終了基準に達すれば、作業成果物を受け入れることができる。レビュー結果はレポートする。 |
| EV-035 | [デジタル・ガバメント推進標準ガイドライン](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/54d8725e/20260715_resources_standard_guidelines_guideline_01.pdf) 第３編第７章１．2) ウ | 設計・開発の作業、工程を定め、その管理手法や完了判定基準等について記載し、次工程に進むときには、工程ごとに完了判定を実施するものとする。 |
| EV-036 | [工程レビュー実施手順書等](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/3c0dd24c/20230331_resources_standard_guidelines_glossary_01.zip) 工程レビュー実施手順書 2.(2)ウ | 了承：後続する工程に進むことを了承する。／条件付き了承：不備やリスクがあり注意が必要であるものの、対応策を期限までに実施することを条件に、後続する工程に進むことを了承する。確認された不備やリスクについては、後続する工程において継続的に状況を確認する必要がある。／要改善：レビューを行った結果、プロジェクト計画の内容に大幅な見直し（サービスの延期や停止、スコープの変更、投資の追加等）が必要と判断された場合は、早急に府省内において改善計画を作成し、プロジェクト計画の改定を行う。 |
| EV-037 | [デジタル・ガバメント推進標準ガイドライン 各種テンプレート](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/9117f22a/20260715_resources_standard_guidelines_guideline_07.zip) プロジェクト管理要領テンプレート例 第６章 | 問題、課題、情報セキュリティインシデント、リスク顕在化時の対応等、解決すべき事項については一元的に管理することが望ましい。 |
| EV-038 | [JIS Q 21500 : 2018 プロジェクトマネジメントの手引](https://kikakurui.com/q/Q21500-2018-01.html) 4.3.28 表28 | 主要なアウトプット／− リスク登録簿 |
| EV-039 | [JIS Q 21500 : 2018 プロジェクトマネジメントの手引](https://kikakurui.com/q/Q21500-2018-01.html) 4.3.29 | このプロセスは，各リスクの発生確率及びそのリスクが発生した場合にプロジェクトの目標に及ぼす結果の推定を含む。 |
| EV-040 | [JIS Q 21500 : 2018 プロジェクトマネジメントの手引](https://kikakurui.com/q/Q21500-2018-01.html) 4.3.6 表6 | 主要なインプット／− プロジェクト計画／− 変更要求／主要なアウトプット／− 承認された変更／− 変更登録簿 |
| EV-041 | [JIS Q 21500 : 2018 プロジェクトマネジメントの手引](https://kikakurui.com/q/Q21500-2018-01.html) 4.3.6 | 変更の管理の目的は，プロジェクト及び成果物に加えられる変更を管理し，次の実施の前に，これらの変更の受け入れ又は棄却を公式にすることである。／プロジェクトを通じて，変更要求を変更登録簿に記録し，その変更による便益，スコープ，資源，時間，コスト，品質及びリスクの観点から評価し，影響を査定し，実施に先だって承認を得ることが必要である。 |
| EV-042 | [デジタル・ガバメント推進標準ガイドライン 各種テンプレート](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/9117f22a/20260715_resources_standard_guidelines_guideline_07.zip) プロジェクト管理要領テンプレート例 第７章３． | 変更管理の対象名／日付／緊急度／変更の原因／変更内容／責任者 |
| EV-043 | [デジタル・ガバメント推進標準ガイドライン](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/54d8725e/20260715_resources_standard_guidelines_guideline_01.pdf) 第３編第２章２．2) イ | ステークホルダーとの情報共有方法や合意形成方法等として、ステークホルダー間の連絡調整に関する方法、会議体の種類や開催頻度、合意形成手順、議事録管理等の具体的内容について記載する。 |
| EV-044 | [デジタル・ガバメント推進標準ガイドライン](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/54d8725e/20260715_resources_standard_guidelines_guideline_01.pdf) 第３編第７章１．2) ア | 特に、ＰＪＭＯと設計・開発事業者との仕様における認識の相違が生じないよう、ＰＪＭＯが議事録の正確性を確認し、修正する手順も併せて盛り込むものとする。 |
-->
