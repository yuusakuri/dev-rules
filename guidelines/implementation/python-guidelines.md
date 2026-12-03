# Python実装ガイドライン

## 1 はじめに

### 1.1 目的

本書は、Pythonを使用した開発における作業効率の向上及び品質の安定化を目的とする。

### 1.2 適用範囲

本書は、Pythonによる実装について規定する。本書は、[ソフトウェア設計ガイドライン](../software/software-design-guidelines.md)、[PEP 8](https://peps.python.org/pep-0008/)を前提とする。

---

## 2. フォルダ構成

ソースルートは`src/`とし、「アプリケーション設計ガイドライン」のフォルダ構成を`src/<package>/`の下へ置く。テストは、インストールしたパッケージを検証するため、ソースルートの外へ配置する。`tests/`以下の各フォルダには`__init__.py`を置き、ユニットテストと統合テストで同じファイル名を使用できるようにする。Python固有の配置を次に示す。

| パス | 例 | 説明 |
| --- | --- | --- |
| `apps/<app-name>/pyproject.toml` | [Flaskの`pyproject.toml`](https://github.com/pallets/flask/blob/main/pyproject.toml) | パッケージの定義、依存関係、検証ツールの設定を記述する。 |
| `apps/<app-name>/src/<package>/__init__.py` | [Flaskの`src/flask/__init__.py`](https://github.com/pallets/flask/blob/main/src/flask/__init__.py) | パッケージの公開境界。パッケージ外へ公開する名前を、`from .app import Flask as Flask`の形式または`__all__`で明示する。 |
| `apps/<app-name>/src/<package>/__main__.py` | [Flaskの`src/flask/__main__.py`](https://github.com/pallets/flask/blob/main/src/flask/__main__.py) | `python -m <package>`で実行するエントリーポイント。 |
| `apps/<app-name>/src/<package>/<feature>/__init__.py` | [Home Assistantの`components/light/__init__.py`](https://github.com/home-assistant/core/blob/dev/homeassistant/components/light/__init__.py) | Featureの公開境界。Feature外へ公開する型、関数、クラス、各実装の生成関数だけを公開する。 |
| `apps/<app-name>/tests/conftest.py` | [Flaskの`tests/conftest.py`](https://github.com/pallets/flask/blob/main/tests/conftest.py) | 複数のテストで共有するfixtureを配置する。 |
| `apps/<app-name>/tests/unit/<feature>/test_<module>.py` | [Airflowの`airflow-core/tests/unit`](https://github.com/apache/airflow/tree/main/airflow-core/tests/unit) | ユニットテスト。 |
| `apps/<app-name>/tests/integration/<feature>/test_<module>.py` | [Airflowの`airflow-core/tests/integration`](https://github.com/apache/airflow/tree/main/airflow-core/tests/integration) | Feature間又はFeatureと外部I/Oとの相互作用を検証する統合テストを配置する。 |
| `apps/<app-name>/tests/e2e/<flow>/test_<flow>.py` | [Saleorの`saleor/tests/e2e/checkout`](https://github.com/saleor/saleor/tree/main/saleor/tests/e2e/checkout) | システムテスト。 |

---

## 3. 型

公開する関数、クラス、メソッドの引数と戻り値の型を明示する。

---

## 4. 検証

Ruffは、`pyproject.toml`の`[tool.ruff.lint]`の`select`に`ANN`、`B`、`C90`、`F`、`SIM`を指定して実行する。

Pylintは`pylint --disable=all --enable=too-many-nested-blocks,cyclic-import --max-nested-blocks=3 src/<package>`で実行し、表の2つのルールだけを検証する。

モノレポでは、ルートに`verify`コマンドを定義し、表の検証を対象となるすべてのパッケージで実行する。

| 検証 | 目的 | 対象 | ツール |
| --- | --- | --- | --- |
| 静的解析 | インデントなどの書式に関するコーディング標準への準拠を検証し、可読性を上げる。 | Pythonのソースコード及びテストコード。 | `ruff format --check .`<!-- EV-001、EV-002 --> |
| 静的解析 | コードの実際の又は潜在的な欠陥を検出する。 | Pythonのソースコード、テストコード及び型スタブの型エラー。 | Mypy（`mypy --strict src tests`）<!-- EV-003 --> |
| 静的解析 | 構造的に複雑度が高い部分を検出し、保守性を向上させる。 | 3段を超えてネストしたコードブロック。 | Pylintの`too-many-nested-blocks`ルール<!-- EV-004、EV-005 --> |
| 静的解析 | コードの実際の又は潜在的な欠陥を検出し、コーディング標準への準拠を検証する。 | 型注釈のない定義、誤りを招きやすい記述、複雑な条件式及び追跡しにくいロジック。 | `ruff check .`<!-- EV-003、EV-001 --> |
| 静的解析 | モジュール間の結合度を下げ、保守性を向上させる。 | Pythonのimportの循環依存。 | Pylintの`cyclic-import`ルール<!-- EV-006 --> |
| 静的解析 | 呼び出されていない関数などの不正を検出する。 | 未使用の関数、クラス、変数及び依存パッケージ。 | `vulture src tests`、`deptry src`<!-- EV-007 --> |
| ユニットテスト及び統合テスト | 変更によって悪影響が生じないことを確認する。また、コードカバレッジを客観的に測定し、テストを追加してカバレッジを向上させるための情報を得る。 | `tests/unit/`及び`tests/integration/`に配置したテスト、並びにそれらのブランチカバレッジ。 | `pytest --cov=<package> --cov-branch tests/unit tests/integration`<!-- EV-008、EV-009、EV-010 --> |
| システムテスト | 変更によって悪影響が生じないことを確認する。 | `tests/e2e/`に配置したテスト。 | `pytest tests/e2e`<!-- EV-008、EV-009 --> |
| 脆弱性スキャン | セキュリティポリシーに違反する、又は違反する可能性のある脆弱性を特定する。 | リポジトリ内の全てのPython向けロックファイル。 | `osv-scanner scan source -r .`<!-- EV-011 --> |

---

## 参考文献

| 本書の章 | 参考文献 | 概要 |
| --- | --- | --- |
| 1 はじめに | [PEP 8 – Style Guide for Python Code](https://peps.python.org/pep-0008/) | Pythonの記述方法を確認する。 |
| 2. フォルダ構成 | [Good Integration Practices](https://docs.pytest.org/en/stable/explanation/goodpractices.html) | `src/`配置と、テストをソースルートの外へ置く構成を確認する。 |
| 3. 型、4. 検証 | [The mypy command line](https://mypy.readthedocs.io/en/stable/command_line.html) | `--strict`が有効にする型検査を確認する。 |
| 4. 検証 | [Ruff Rules](https://docs.astral.sh/ruff/rules/) | Ruffのルールと、ルールが属するグループを確認する。 |
| 4. 検証 | [Pylint Messages](https://pylint.readthedocs.io/en/stable/user_guide/messages/messages_overview.html) | `too-many-nested-blocks`と`cyclic-import`の検出内容を確認する。 |
| 4. 検証 | [Supported Languages and Lockfiles](https://google.github.io/osv-scanner/supported-languages-and-lockfiles/) | OSV-Scannerが対応するPythonのロックファイルを確認する。 |
| 4. 検証 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) | 静的解析、リグレッションテスト及びホワイトボックステストを説明したJSTQBのシラバス。 |
| 4. 検証 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) | 静的解析及びセキュリティテストを説明したJSTQBのシラバス。 |

<!--
根拠表

根拠IDは、本文の文末及び表の行末に記載したIDに対応する。箇条書きの項目は“／”で区切って示す。

| 根拠ID | 資料 | 引用 |
| --- | --- | --- |
| EV-001 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 3.2.3 | 静的解析は、コーディング標準やガイドラインへの準拠を検証するために使用する。非準拠のコードが特定された場合、保守性を向上するためにコードを更新することができる。これらの標準やガイドラインは、命名規則、コメント、インデント、モジュール化など、必要なコーディングや設計のプラクティスを記述している。 |
| EV-002 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 3.1 | 静的解析は、主にコードの特定の欠陥を検出するために使用するが、保守性やセキュリティを評価するためにも使用する。スペルチェッカーや可読性を上げるツールも、静的解析ツールの一例である。 |
| EV-003 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 3.2 | 静的解析の目的は、コードやシステムアーキテクチャの実際の、または潜在的な欠陥を検出することと、それらの保守性を向上させることである。 |
| EV-004 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 3.2.3 | コードやアーキテクチャの中で、構造的に複雑度が高い部分をハイライトする。 |
| EV-005 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 3.2.1 | Thomas McCabe の理論[McCabe76]では，システムが複雑になればなるほど，保守が困難になり，欠陥が多く含まれるようになる。 |
| EV-006 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 3.2.3 | 一般的にモジュール化設計はコードの保守を容易にする。／保守しやすいシステムは、結合度（コンポーネントが実行時に互いに依存する度合い）が低く、凝集度（コンポーネントが自己完結し、単一のタスクに集中している度合い）が高い傾向がある。 |
| EV-007 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 3.2.1 | この技法を使用してシステムで検出できる不正は、適切な設計でないループ（例えば、複数の開始点を持つ、あるいは終了しないなど）、特定の言語における対象が曖昧な関数呼び出し、誤った処理順序、到達できないコード、呼び出されていない関数など多数存在する。 |
| EV-008 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 2.2.3 | リグレッションテストでは、すでに確認テスト済みの修正を含め、変更によって悪影響が生じないことを確認する。 |
| EV-009 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 2.2.3 | あるテストレベルで欠陥の修正および/または変更が行われた場合、テスト対象の確認テストおよび/またはリグレッションテストはすべてのテストレベルで必要となる。 |
| EV-010 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.3.3 | ブラックボックステストだけを実施しても、実際のコードカバレッジを測定することはできない。ホワイトボックステストは、カバレッジを客観的に測定し、テストを追加で作りカバレッジを向上させ、コードの信頼性を高めるために必要な情報を提供するものである。 |
| EV-011 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 4.3 | 広く利用可能なツールを使用して、脆弱性スキャンを実施する。このようなツールは、システムを侵害するために直接使用するのではなく、セキュリティポリシーに違反する、または違反する可能性のある脆弱性を特定するために使用する。 |
-->
