# CI/CDガイドライン

## 1 はじめに

### 1.1 目的

本書は、変更の問題を早く見つけ、検査した成果物を同じ手順で確実に配布することを目的とする。

### 1.2 範囲

本書は、自動検査及び配布の仕組みの設計について規定する。製品の種類、開発環境及びCI/CDのサービスによらず適用する。<!-- EV-001 -->

次の事項は、それぞれの文書による。

- テストの作成方法、変更ごとに実行するテストの選び方及び実行時間は、[テストガイドライン](../software/testing-guidelines.md)による。
- ブランチの運用及びマージの条件は、[Git規則](git-guidelines.md)による。
- バージョン番号の決め方は、[バージョニング規則](versioning-guidelines.md)による。

### 1.3 用語及び定義

本書で用いる主な用語及び定義は、[表1](#table-1)による。

<a id="table-1"></a>表1−用語及び定義

| 用語 | 定義 |
| --- | --- |
| CI | 変更のたびに、ビルド及び検査を自動で実行すること。<!-- EV-002 --> |
| 成果物 | ビルドで作成し、配布するもの。 |
| 配布 | 成果物を実行環境又は利用者へ届けること。 |

## 2 自動検査

### 2.1 検査の実行

PRを作成又は更新したとき、及び`main`へマージしたときに、ビルド、静的解析及びテストを自動で実行する。<!-- EV-003、EV-004、EV-005 -->

検査は、リポジトリに置いたスクリプト又はタスクランナーのコマンドとして作成し、CIの設定からはそのコマンドを呼び出す。開発者の環境でも、同じコマンドで同じ検査を実行できるようにする。<!-- EV-006、EV-007 -->

問題を検出した検査は、0以外の終了コードを返すようにする。既定では問題を検出しても0を返すツールがあるため、意図的に問題を起こして、CIが失敗することを確認する。<!-- EV-008 -->

`main`の検査が失敗した場合は、他の作業より優先して修正する。すぐに修正できない場合は、原因の変更を取り消す。<!-- EV-009、EV-010 -->

### 2.2 検査の環境

ビルドに使うツール及び依存関係のバージョンは、リポジトリ内のファイルで固定する。<!-- EV-011、EV-012 -->

検査は、製品が動作する環境に近い環境で実行する。対応する環境が複数ある場合は、それぞれで実行する。<!-- EV-013 -->

同時に使用できない機器又は環境を使う処理は、一度に一つだけ実行する。<!-- EV-014 -->

## 3 成果物

成果物は、対象の環境ごとに一度だけビルドし、検査したものを配布する。環境による違いは設定で与える。<!-- EV-015、EV-016 -->

成果物には、一意のバージョンを付け、作成元のコミットを確認できるようにする。公開した成果物を修正する場合は、新しいバージョンを公開する。<!-- EV-017、EV-018 -->

配布先が署名の検証に対応している場合は、成果物に署名する。<!-- EV-019、EV-020 -->

## 4 配布

### 4.1 配布の方法

配布は、コマンド又はボタンの一度の操作で完了するように自動化し、検証環境と本番環境とで同じ手順を使う。<!-- EV-021、EV-022 -->

配布の時期、段階的な配布の方法及び問題が起きた場合の戻し方は、[表2](#table-2)によって選ぶ。

<a id="table-2"></a>表2−配布の方法の選び方

| 配布先 | 配布の時期 | 段階的な配布 | 問題が起きた場合 |
| --- | --- | --- | --- |
| 開発者が更新する環境 | `main`の検査に成功するたびに、自動で配布してよい。 | 一部の環境又は利用者から始める。 | 前の成果物を配布する。<!-- EV-023、EV-024、EV-025 --> |
| 利用者が更新する環境 | リリースを決めたとき | プレリリース版を先に公開する。 | 問題のあるバージョンの公開を取り下げ、修正した新しいバージョンを公開する。<!-- EV-023、EV-026、EV-027 --> |
| 更新に失敗すると、遠隔から復旧できない環境 | リリースを決めたとき | 一部の環境から始める。 | 起動できない場合に、前の成果物へ自動で戻す。<!-- EV-023、EV-028、EV-029 --> |

### 4.2 配布後の確認

配布した後に、製品が動作することを自動で確認する。<!-- EV-030 -->

段階的に配布する場合は、次の段階へ進む条件と中止する条件を、配布の前に決める。<!-- EV-024、EV-031 -->

### 4.3 前のバージョンへ戻せる変更

保存するデータ又は通信の形式を変更する場合は、新旧の両方の形式を読めるバージョンを先に配布し、その後に、新しい形式で書き込むバージョンを配布する。保存するデータの構造は、新しい構造を追加して移行し、使われなくなってから古い構造を削除する。<!-- EV-032、EV-033、EV-034 -->

## 5 秘密情報及び権限

- 秘密情報には、CI/CDのサービスの秘密情報を保存する機能又は一時的な認証情報を使用する。<!-- EV-035、EV-036 -->
- ジョブには、必要な権限だけを与える。配布用の認証情報は、配布するジョブだけに渡す。<!-- EV-037 -->
- リポジトリの外部の者が作成したPRの検査には、秘密情報を渡さない。<!-- EV-038 -->
- 外部が提供するCIの部品は、コミットのハッシュなどの、内容が変わらない指定で固定する。<!-- EV-039 -->

## 6 確認

CI/CDの仕組みを作成又は変更した後に、次の事項を確認する。

- 問題のある変更でCIが失敗する。<!-- EV-008 -->
- 開発者の環境で、CIと同じ検査を実行できる。<!-- EV-006 -->
- 配布する成果物が、検査したものと同一である。<!-- EV-015 -->
- [表2](#table-2)の方法で、問題が起きた場合に戻せることを、実際に試している。<!-- EV-029、EV-025 -->

## 参考文献

| 本書の章 | 参考文献 | 概要 |
| --- | --- | --- |
| 1章<br>2章<br>3章 | [Continuous integration - DORA](https://dora.dev/capabilities/continuous-integration/) | 継続的インテグレーションの実践と、よくある失敗を示す。 |
| 1章<br>4章 | [Continuous delivery - DORA](https://dora.dev/capabilities/continuous-delivery/) | 継続的デリバリーと継続的デプロイとの違い、及びファームウェアなどへの適用を示す。 |
| 2章 | [Continuous integration - GitHub Docs](https://docs.github.com/en/actions/get-started/continuous-integration) | 継続的インテグレーションで実行する検査の種類を示す。 |
| 2章 | [Continuous Integration - Martin Fowler](https://martinfowler.com/articles/continuousIntegration.html) | 継続的インテグレーションの実践を示す。 |
| 2章 | [Release Engineering - Google SRE Book](https://sre.google/sre-book/release-engineering/) | ビルド環境に依存しないビルドなど、リリースの方法を示す。 |
| 2章 | [Lockable Resources - Jenkins plugin](https://plugins.jenkins.io/lockable-resources/) | Jenkinsで、同時に使用できない資源を一つのビルドに割り当てる方法を示す。 |
| 2章<br>6章 | [Test automation - DORA](https://dora.dev/capabilities/test-automation/) | 自動テストの実行の時点と時間の目安を示す。 |
| 2章<br>6章 | [Invoke-ScriptAnalyzer - Microsoft Learn](https://learn.microsoft.com/en-us/powershell/module/psscriptanalyzer/invoke-scriptanalyzer) | PowerShellの静的解析の実行方法と、CIでの終了コードの設定を示す。 |
| 3章 | [Build, release, run - The Twelve-Factor App](https://12factor.net/build-release-run) | ビルド、リリース及び実行の分離を示す。 |
| 3章<br>4章<br>6章 | [Deployment automation - DORA](https://dora.dev/capabilities/deployment-automation/) | デプロイの自動化の要素と実践を示す。 |
| 3章<br>4章<br>6章 | [RFC 9019: A Firmware Update Architecture for Internet of Things](https://www.rfc-editor.org/rfc/rfc9019.html) | 機器のファームウェアを更新する構成と要件を示す。 |
| 3章<br>5章 | [CI CD Security - OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/cheatsheets/CI_CD_Security_Cheat_Sheet.html) | CI/CDの秘密情報、権限及び依存関係の保護を示す。 |
| 4章 | [Semantic Versioning 2.0.0](https://semver.org/) | プレリリース版を含む、バージョン番号の意味を定める。 |
| 4章 | [Unlisting packages - Microsoft Learn](https://learn.microsoft.com/en-us/powershell/gallery/how-to/publishing-packages/unlisting-packages) | 公開したPowerShellパッケージを一覧から外す方法と、削除できない理由を示す。 |
| 4章 | [How job configurations work - AWS IoT Core](https://docs.aws.amazon.com/iot/latest/developerguide/jobs-configurations-details.html) | 機器への更新を段階的に展開し、失敗した場合に中止する設定を示す。 |
| 4章 | [Ensuring rollback safety during deployments - Amazon Builders’ Library](https://aws.amazon.com/builders-library/ensuring-rollback-safety-during-deployments/) | 前のバージョンへ戻せるように、形式の変更を二段階で配布する方法を示す。 |
| 4章 | [Database change management - DORA](https://dora.dev/capabilities/database-change-management/) | データベースの変更の管理と、アプリケーションの変更からの分離を示す。 |
| 4章<br>6章 | [Canarying Releases - Google SRE Workbook](https://sre.google/workbook/canarying-releases/) | 変更を一部に先に配布して評価する方法を示す。 |

<!--
根拠表

根拠IDは、本文の文末及び表の行末に記載したIDに対応する。

| 根拠ID | 資料 | 引用 |
| --- | --- | --- |
| EV-001 | [Continuous delivery - DORA](https://dora.dev/capabilities/continuous-delivery/) | Continuous delivery is applied to all kinds of software including firmware and mainframe systems, and in highly regulated environments. |
| EV-002 | [Continuous integration - DORA](https://dora.dev/capabilities/continuous-integration/) | A CI system that runs the build and automated tests on every check-in. |
| EV-003 | [Continuous integration - DORA](https://dora.dev/capabilities/continuous-integration/) | Each commit should trigger a series of automated tests that provide feedback in a few minutes. |
| EV-004 | [Continuous integration - DORA](https://dora.dev/capabilities/continuous-integration/) | A set of automated tests is run both before and after the merge |
| EV-005 | [Continuous integration - GitHub Docs](https://docs.github.com/en/actions/get-started/continuous-integration) | code linters (which check style formatting), security checks, code coverage, functional tests, and other custom checks |
| EV-006 | [Test automation - DORA](https://dora.dev/capabilities/test-automation/) | Developers should be able to get feedback from automated tests in less than ten minutes both on local workstations and from the continuous integration system. |
| EV-007 | [Continuous Integration - Martin Fowler](https://martinfowler.com/articles/continuousIntegration.html) Automate the Build | anyone should be able to bring in a clean machine, check the sources out of the repository, issue a single command, and have a running system on their own environment. |
| EV-008 | [Invoke-ScriptAnalyzer - Microsoft Learn](https://learn.microsoft.com/en-us/powershell/module/psscriptanalyzer/invoke-scriptanalyzer) | For usage in CI systems, the EnableExit exits the shell with an exit code equal to the number of error records. |
| EV-009 | [Continuous integration - DORA](https://dora.dev/capabilities/continuous-integration/) | An agreement that when the build breaks, fixing it should take priority over any other work. |
| EV-010 | [Continuous integration - DORA](https://dora.dev/capabilities/continuous-integration/) | If the build can’t be fixed in a few minutes, the change that caused the build to break should be identified and reverted. |
| EV-011 | [Release Engineering - Google SRE Book](https://sre.google/sre-book/release-engineering/) Hermetic Builds | builds depend on known versions of build tools, such as compilers, and dependencies, such as libraries. |
| EV-012 | [Continuous integration - DORA](https://dora.dev/capabilities/continuous-integration/) | Everything that’s needed to build and configure the application and the system should be in your repository. |
| EV-013 | [Continuous Integration - Martin Fowler](https://martinfowler.com/articles/continuousIntegration.html) Test in a Clone of the Production Environment | we want to set up our test environment to be as exact a mimic of our production environment as possible. |
| EV-014 | [Lockable Resources - Jenkins plugin](https://plugins.jenkins.io/lockable-resources/) | This plugin allows defining lockable resources (such as printers, phones, computers, etc.) that can be used by builds. If a build requires a resource which is already locked, it will wait for the resource to be free. |
| EV-015 | [Deployment automation - DORA](https://dora.dev/capabilities/deployment-automation/) | Use the same packages for every environment. This rule means that you should keep environment-specific configuration separate from packages. That way, you know that the packages you are deploying to production are the same ones that you tested. |
| EV-016 | [Continuous integration - DORA](https://dora.dev/capabilities/continuous-integration/) | The packages created by the CI build should be authoritative and used by all downstream processes. |
| EV-017 | [Build, release, run - The Twelve-Factor App](https://12factor.net/build-release-run) | Every release should always have a unique release ID |
| EV-018 | [Build, release, run - The Twelve-Factor App](https://12factor.net/build-release-run) | a release cannot be mutated once it is created. Any change must create a new release. |
| EV-019 | [RFC 9019: A Firmware Update Architecture for Internet of Things](https://www.rfc-editor.org/rfc/rfc9019.html) 3 | The firmware image is authenticated and integrity protected. |
| EV-020 | [CI CD Security - OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/cheatsheets/CI_CD_Security_Cheat_Sheet.html) Integrity Assurance | Code signing should also be employed |
| EV-021 | [Deployment automation - DORA](https://dora.dev/capabilities/deployment-automation/) | Use the same deployment process for every environment, including production. |
| EV-022 | [Deployment automation - DORA](https://dora.dev/capabilities/deployment-automation/) | Allow anyone with the necessary credentials to deploy any version of the artifact to any environment on demand in a fully automated fashion. |
| EV-023 | [Continuous delivery - DORA](https://dora.dev/capabilities/continuous-delivery/) | Continuous deployment works well for web services, but can’t be applied to software such as firmware or mobile apps. |
| EV-024 | [Canarying Releases - Google SRE Workbook](https://sre.google/workbook/canarying-releases/) | We define canarying as a partial and time-limited deployment of a change in a service and its evaluation. |
| EV-025 | [Canarying Releases - Google SRE Workbook](https://sre.google/workbook/canarying-releases/) | In response, we should pause and roll back the deployment |
| EV-026 | [Semantic Versioning 2.0.0](https://semver.org/) 9 | A pre-release version indicates that the version is unstable and might not satisfy the intended compatibility requirements |
| EV-027 | [Unlisting packages - Microsoft Learn](https://learn.microsoft.com/en-us/powershell/gallery/how-to/publishing-packages/unlisting-packages) | Instead of removing a package you can unlist it. |
| EV-028 | [How job configurations work - AWS IoT Core](https://docs.aws.amazon.com/iot/latest/developerguide/jobs-configurations-details.html) | You can also create a staged rollout to manage updates, reboots, and other operations. |
| EV-029 | [RFC 9019: A Firmware Update Architecture for Internet of Things](https://www.rfc-editor.org/rfc/rfc9019.html) | An IoT device needs a recovery strategy in case the firmware update/invocation process fails. |
| EV-030 | [Deployment automation - DORA](https://dora.dev/capabilities/deployment-automation/) | Perform a deployment test to make sure that any necessary external services are reachable, and that the system is functioning. |
| EV-031 | [How job configurations work - AWS IoT Core](https://docs.aws.amazon.com/iot/latest/developerguide/jobs-configurations-details.html) | If the number of failed jobs matches a set of criteria that you specify, then you can cancel the job rollout. |
| EV-032 | [Ensuring rollback safety during deployments - Amazon Builders’ Library](https://aws.amazon.com/builders-library/ensuring-rollback-safety-during-deployments/) | We found that the most common reason for not being able to roll back is a change of protocol. |
| EV-033 | [Ensuring rollback safety during deployments - Amazon Builders’ Library](https://aws.amazon.com/builders-library/ensuring-rollback-safety-during-deployments/) Two-phase deployment technique | we divide such a change into two parts and perform a two-phase deployment. |
| EV-034 | [Database change management - DORA](https://dora.dev/capabilities/database-change-management/) | you add new structures alongside old ones. |
| EV-035 | [CI CD Security - OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/cheatsheets/CI_CD_Security_Cheat_Sheet.html) Secrets Management | Secrets should never be hardcoded in code repositories or CI/CD configuration files. |
| EV-036 | [CI CD Security - OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/cheatsheets/CI_CD_Security_Cheat_Sheet.html) Secrets Management | Using temporary credentials or OTPs is one method for reducing impact. |
| EV-037 | [CI CD Security - OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/cheatsheets/CI_CD_Security_Cheat_Sheet.html) | Scope CI/CD service accounts strictly to the required secrets or deployment targets, as described in Least Privilege. |
| EV-038 | [CI CD Security - OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/cheatsheets/CI_CD_Security_Cheat_Sheet.html) | Prevent fork leakage: Validate that a repository fork or copied job definition does not expose or copy stored secrets. |
| EV-039 | [CI CD Security - OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/cheatsheets/CI_CD_Security_Cheat_Sheet.html) Dependency Management | ensure dependency references are immutable |
-->
