# JavaScript実装ガイドライン

## 1 はじめに

### 1.1 目的

本書は、JavaScriptを使用した開発における作業効率の向上及び品質の安定化を目的とする。

### 1.2 適用範囲

本書は、Node.js及びブラウザーで実行するJavaScriptの実装について規定する。本書は、[ソフトウェア設計ガイドライン](../software/software-design-guidelines.md)、[アプリケーション設計ガイドライン](../software/application-design-guidelines.md)、[Google TypeScript Style Guide](https://google.github.io/styleguide/tsguide.html)を前提とする。

## 2 言語及びパッケージマネージャー

### 2.1 言語

実装は、TypeScriptで記述する。型エラーを実行前に検出するためである。

### 2.2 パッケージマネージャー

依存関係は、pnpmで管理する。パッケージマネージャーを統一し、ロックファイルを`pnpm-lock.yaml`の一つに保つためである。npm及びYarnは、依存関係の操作に使用しない。

pnpmのバージョンは、`package.json`の`devEngines.packageManager`で指定し、pnpm 11以降を使用する。pnpmは、実行中のバージョンが指定と異なる場合に、指定のバージョンをダウンロードして実行する。npmは、`name`が`npm`以外の場合に、`npm install`などをエラーで終了する。

次の例は、pnpm 11の範囲を指定する（出典：[package.json \| pnpm](https://pnpm.io/ja/package_json)）。

```json
{
  "devEngines": {
    "packageManager": {
      "name": "pnpm",
      "version": ">=11.0.0 <12.0.0",
      "onFail": "download"
    }
  }
}
```

`pnpm-lock.yaml`は、リポジトリにコミットする。

モノレポでは、ルートに`pnpm-workspace.yaml`を置き、workspace間の依存関係を`workspace:`プロトコルで指定する。

パッケージの操作には、[表1](#table-1)のコマンドを使用する。

<a id="table-1"></a>表1−パッケージの操作に使用するコマンド

| 操作 | コマンド |
| --- | --- |
| 依存関係をインストールする。 | `pnpm install` |
| CIで依存関係をインストールする。 | `pnpm install --frozen-lockfile` |
| 依存関係を追加する。 | `pnpm add <package>` |
| 開発用の依存関係を追加する。 | `pnpm add -D <package>` |
| 依存関係を削除する。 | `pnpm remove <package>` |
| `package.json`のスクリプトを実行する。 | `pnpm run <script>` |
| 依存関係に追加せずにパッケージを実行する。 | `pnpm dlx <package>` |

## 3 フォルダ構成

フォルダ構成は、[表2](#table-2)による。

<a id="table-2"></a>表2−フォルダ構成

| パス | 例 | 説明 |
| --- | --- | --- |
| `apps/<app-name>/src/<feature>/index.ts` | [Blueskyの`src/state/session/index.tsx`](https://github.com/bluesky-social/social-app/blob/main/src/state/session/index.tsx) | Featureの公開境界。Feature外へ公開する型、関数、Component、Handler、契約、各実装の生成関数だけをexportする。 |
| `apps/<app-name>/src/<feature>/presentation/screens/` | [Blueskyの`src/screens/Login`](https://github.com/bluesky-social/social-app/tree/main/src/screens/Login) | ルーティングの遷移先となるScreen Componentを配置する。 |
| `apps/<app-name>/src/<feature>/presentation/components/` | [Blueskyの`src/screens/Login/components`](https://github.com/bluesky-social/social-app/tree/main/src/screens/Login/components) | Featureが所有する表示で再利用するComponentを配置する。別Featureでも再利用するComponentは、`index.ts`から明示的にexportする。 |
| `apps/<app-name>/src/<feature>/presentation/state/` | [Blueskyの`src/state/session`](https://github.com/bluesky-social/social-app/tree/main/src/state/session) | Signal、Store、Contextと表示状態の操作を配置する。 |
| `<file>.test.ts`、`<component>.test.tsx` | [Blueskyの`bskylink/src/index.test.ts`](https://github.com/bluesky-social/social-app/blob/main/bskylink/src/index.test.ts) | ユニットテストを、実装ファイルと同じフォルダへ配置する。 |
| `apps/<app-name>/tests/integration/<feature>.test.ts` | [VS Codeの`test/integration/browser/src`](https://github.com/microsoft/vscode/tree/main/test/integration/browser/src) | Feature間又はFeatureと外部I/Oとの相互作用を検証する統合テストを配置する。 |
| `apps/<app-name>/tests/e2e/<flow>.test.ts` | [Cal.comの`login.e2e.ts`](https://github.com/calcom/cal.com/blob/main/apps/web/playwright/login.e2e.ts) | システムテスト。 |

## 4 型

公開する関数、コンポーネント、コールバックの引数と戻り値の型を明示する。

## 5 検証

ESLintは`eslint . --max-warnings 0`で実行し、警告を残さない。

モノレポでは、ルートの`package.json`に`verify`スクリプトを定義し、表の検証を対象となるすべてのworkspaceで実行する。

検証は、[表3](#table-3)による。

<a id="table-3"></a>表3−検証

| 検証 | 目的 | 対象 | ツール |
| --- | --- | --- | --- |
| 静的解析 | インデントなどの書式に関するコーディング標準への準拠を検証し、可読性を上げる。 | TypeScript、JavaScript、JSONなど、自動フォーマットの対象としたファイル。 | `prettier . --check`<!-- EV-001、EV-002 --> |
| 静的解析 | コードの実際の又は潜在的な欠陥を検出する。 | TypeScriptのソースコード、テストコード及び型定義の型エラー。 | `tsc --noEmit`<!-- EV-003 --> |
| 静的解析 | 構造的に複雑度が高い部分を検出し、保守性を向上させる。 | 3段を超えてネストしたコードブロック。 | ESLintの`max-depth`ルールで3段までを許可し、違反を`error`にする。<!-- EV-004、EV-005 --> |
| 静的解析 | コードの実際の又は潜在的な欠陥を検出し、コーディング標準への準拠を検証する。 | 危険な型操作、未処理のPromise、複雑な条件式及び追跡しにくいロジック。 | typescript-eslint strict-type-checked、SonarJS<!-- EV-003、EV-001 --> |
| 静的解析 | モジュール間の結合度を下げ、保守性を向上させる。 | TypeScript及びJavaScriptのimportの循環依存。 | eslint-plugin-importの`import/no-cycle`ルールを`error`として設定する。<!-- EV-006 --> |
| 静的解析 | 呼び出されていない関数などの不正を検出する。 | 未使用のexport、ファイル及び依存パッケージ、並びに孤立したエントリーポイント。 | Knip<!-- EV-007 --> |
| ユニットテスト及び統合テスト | 変更によって悪影響が生じないことを確認する。また、コードカバレッジを客観的に測定し、テストを追加してカバレッジを向上させるための情報を得る。 | `<file>.test.ts`、`<component>.test.tsx`及び`tests/integration/`に配置したテスト、並びにそれらのコードカバレッジ。 | `vitest run --coverage`<!-- EV-008、EV-009、EV-010 --> |
| システムテスト | 変更によって悪影響が生じないことを確認する。 | `tests/e2e/`に配置したテスト。 | `package.json`の`test:e2e`スクリプト<!-- EV-008、EV-009 --> |
| 脆弱性スキャン | セキュリティポリシーに違反する、又は違反する可能性のある脆弱性を特定する。 | リポジトリ内の全てのJavaScript向けロックファイル。 | `osv-scanner scan source -r .`<!-- EV-011 --> |

## 参考文献

| 本書の章 | 参考文献 | 概要 |
| --- | --- | --- |
| 1章<br>5章 | [Google TypeScript Style Guide](https://google.github.io/styleguide/tsguide.html) | TypeScriptのスタイルガイドを示す。 |
| 5章 | [strict](https://www.typescriptlang.org/tsconfig/strict.html) | `strict`が有効にする型検査を示す。 |
| 5章 | [Linting with Type Information](https://typescript-eslint.io/getting-started/typed-linting/) | 型情報を使用するlintの設定方法を示す。 |
| 5章 | [max-depth](https://eslint.org/docs/latest/rules/max-depth) | ESLintが数えるブロックのネスト深度を示す。 |
| 2章 | [package.json \| pnpm](https://pnpm.io/ja/package_json) | `devEngines.packageManager`の形式及び動作を定義する。 |
| 2章 | [CLI & Node.js Settings \| pnpm](https://pnpm.io/ja/settings/cli) | 指定と異なるバージョンのpnpmを実行した場合の動作を定義する。 |
| 2章 | [package.json \| npm Docs](https://docs.npmjs.com/cli/v11/configuring-npm/package-json) | npmが`devEngines`を確認するコマンド及び動作を定義する。 |
| 2章 | [Git との連携 \| pnpm](https://pnpm.io/ja/git) | `pnpm-lock.yaml`のコミットを推奨する。 |
| 2章 | [pnpm install \| pnpm](https://pnpm.io/ja/cli/install) | `pnpm install`及び`--frozen-lockfile`を定義する。 |
| 2章 | [pnpm add <pkg> \| pnpm](https://pnpm.io/ja/cli/add) | `pnpm add`を定義する。 |
| 2章 | [pnpm remove \| pnpm](https://pnpm.io/ja/cli/remove) | `pnpm remove`を定義する。 |
| 2章 | [pnpm run \| pnpm](https://pnpm.io/ja/cli/run) | `pnpm run`を定義する。 |
| 2章 | [pnx \| pnpm](https://pnpm.io/cli/dlx) | `pnpm dlx`を定義する。 |
| 2章 | [ワークスペース \| pnpm](https://pnpm.io/ja/workspaces) | `pnpm-workspace.yaml`及び`workspace:`プロトコルを定義する。 |
| 5章 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) | 静的解析、リグレッションテスト及びホワイトボックステストを説明したJSTQBのシラバス。 |
| 5章 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) | 静的解析及びセキュリティテストを説明したJSTQBのシラバス。 |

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
