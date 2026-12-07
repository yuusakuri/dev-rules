# Rust実装ガイドライン

## 1 はじめに

### 1.1 目的

本書は、Rustを使用した開発における作業効率の向上及び品質の安定化を目的とする。

### 1.2 適用範囲

本書は、Rustによる実装について規定する。本書は、[ソフトウェア設計ガイドライン](../software/software-design-guidelines.md)、[アプリケーション設計ガイドライン](../software/application-design-guidelines.md)を前提とする。

記述方法は、“参考文献”のThe Rust Style GuideとRust API Guidelinesに従う。

## 2 フォルダー構成

`<crate>`は`Cargo.toml`を置くcrateのルートを表す。Cargoの標準配置ではソースルートを`src/`とし、`Cargo.toml`でtargetのパスを指定した場合はその設定に従う。

[アプリケーション設計ガイドライン](../software/application-design-guidelines.md)のソース構成をソースルート内のモジュールとして表す。次の表では、RustとCargoに固有の配置だけを示す。

crateは、コンパイル単位又は依存境界を独立して保証する必要がある場合に分ける。`no_std`環境や別の実行環境への対応、独立した公開と再利用、依存できるライブラリの制限、複数の実行単位からの共有がこれに当たる。標準ライブラリがcoreクレートとstdクレートに分かれているのも、標準ライブラリなしで使える範囲を依存境界として固定するためである。

フォルダー構成は、[表1](#table-1)による。

<a id="table-1"></a>表1−フォルダー構成

| パス | 例 | 説明 |
| --- | --- | --- |
| `<crate>/src/lib.rs` | [Tokioの`tokio/src/lib.rs`](https://github.com/tokio-rs/tokio/blob/master/tokio/src/lib.rs) | ライブラリcrateのルート。公開するモジュールと再公開するAPIを定義する。 |
| `<crate>/src/main.rs`、`<crate>/src/bin/<binary>.rs`、`<crate>/src/bin/<binary>/main.rs` | [Helixの`helix-term/src/main.rs`](https://github.com/helix-editor/helix/blob/master/helix-term/src/main.rs)、[rust-analyzerの`src/bin/rustc_wrapper.rs`](https://github.com/rust-lang/rust-analyzer/blob/master/crates/rust-analyzer/src/bin/rustc_wrapper.rs)、[Cargoの`src/bin/cargo/main.rs`](https://github.com/rust-lang/cargo/blob/master/src/bin/cargo/main.rs) | 実行可能crateのエントリーポイント。既定のバイナリは`main.rs`を使用し、複数のバイナリ又は名前付きバイナリは`src/bin/`へ分ける。 |
| `<crate>/src/<module>.rs`、`<crate>/src/<module>/mod.rs`、`<crate>/src/<module>/` | [rust-analyzerの`global_state.rs`](https://github.com/rust-lang/rust-analyzer/blob/master/crates/rust-analyzer/src/global_state.rs)、[Tokioの`runtime/mod.rs`](https://github.com/tokio-rs/tokio/blob/master/tokio/src/runtime/mod.rs)、[rust-analyzerの`handlers/`](https://github.com/rust-lang/rust-analyzer/tree/master/crates/rust-analyzer/src/handlers) | モジュールを定義し、必要に応じて複数ファイルへ分ける。親モジュールは`<module>.rs`、`<module>/mod.rs`、又はcrate root内のインラインモジュールで宣言し、同じcrate内では既存の方式に合わせる。 |
| `<crate>/src/<module>.rs`内の`#[cfg(test)] mod tests` | [ripgrepの`flags/config.rs`](https://github.com/BurntSushi/ripgrep/blob/3fce3b5bb0236da2df6d99672afb8a719642eca7/crates/core/flags/config.rs#L110-L173) | 非公開の実装を含むユニットテストを対象モジュールと同じファイルへ配置する。 |
| `<crate>/tests/integration/main.rs`、`<crate>/tests/integration/<feature>.rs` | [Vectorの`tests/integration/`](https://github.com/vectordotdev/vector/tree/master/tests/integration)、[Cargoの`tests/testsuite/main.rs`](https://github.com/rust-lang/cargo/blob/master/tests/testsuite/main.rs) | Feature間又はFeatureと外部I/Oとの相互作用を、crateの公開APIを通して検証する統合テストを配置する。`main.rs`で、Featureごとのモジュールを宣言する。 |
| `<crate>/tests/e2e/main.rs`、`<crate>/tests/e2e/<flow>.rs` | [Vectorの`tests/e2e/`](https://github.com/vectordotdev/vector/tree/master/tests/e2e)、[Ruffの`ruff_server/tests/e2e/main.rs`](https://github.com/astral-sh/ruff/blob/main/crates/ruff_server/tests/e2e/main.rs) | 利用者の主要な操作を、実行可能crate全体で検証するシステムテストを配置する。`main.rs`で、フローごとのモジュールを宣言する。 |
| `<crate>/examples/`、`<crate>/benches/` | [axumの`examples/`](https://github.com/tokio-rs/axum/tree/main/examples)、[Hyperの`benches/`](https://github.com/hyperium/hyper/tree/master/benches) | 実行可能な使用例とベンチマークを、それぞれ必要な場合だけ配置する。 |

## 3 ディスパッチ

- 実行時に実装を選ぶ場合、異なる実装を同じ型として一つのコレクションへ入れる場合、又は具体型を利用側の定義へ波及させたくない場合は、trait objectで受け取る。
- いずれにも当てはまらない場合は、ジェネリクスで受け取る。

次は、共有状態が実装型を型パラメーターとして保持する例である。状態を受け取るハンドラーとルートの登録まで同じ型パラメーターが必要になるため、この波及を避ける場合は`Arc<dyn UserRepo>`で受け取る。

```rust
#[derive(Clone)]
struct AppState<T> {
    user_repo: T,
}

async fn handle_get_user<T>(
    State(state): State<AppState<T>>,
    Path(id): Path<Uuid>,
) -> Result<Json<User>, StatusCode>
where
    T: UserRepo,
{
    // ...
}

let using_generic = Router::new()
    .route("/users/{id}", get(handle_get_user::<InMemoryUserRepo>))
    .with_state(AppState { user_repo });
```

## 4 検証

テストは“フォルダー構成”に従って配置する。

検証は、[表2](#table-2)による。

<a id="table-2"></a>表2−検証

| 検証 | 目的 | 対象 | ツール |
| --- | --- | --- | --- |
| 静的解析 | インデントなどの書式に関するコーディング標準への準拠を検証し、可読性を上げる。 | 全てのcrateのRustソースコード。 | `cargo fmt --all -- --check`<!-- EV-001、EV-002 --> |
| 静的解析 | コードの実際の又は潜在的な欠陥を検出し、コーディング標準への準拠を検証する。 | 全てのworkspace、target及びfeatureのソースコード及びテストコード。 | `cargo clippy --workspace --all-targets --all-features -- -D warnings`<!-- EV-003、EV-001 --> |
| ユニットテスト | 変更によって悪影響が生じないことを確認する。また、コードカバレッジを客観的に測定し、テストを追加してカバレッジを向上させるための情報を得る。 | 全てのcrateのライブラリ及び実行可能ファイルに含まれるユニットテスト、並びにそのコードカバレッジ。 | `cargo llvm-cov --workspace --lib --bins`<!-- EV-004、EV-005、EV-006 --> |
| 統合テスト | 変更によって悪影響が生じないことを確認する。 | `tests/integration/`に配置したテスト。 | `cargo test --workspace --test integration`<!-- EV-004、EV-005 --> |
| システムテスト | 変更によって悪影響が生じないことを確認する。 | `tests/e2e/`に配置したテスト。 | `cargo test --workspace --test e2e`<!-- EV-004、EV-005 --> |
| 脆弱性スキャン | セキュリティポリシーに違反する、又は違反する可能性のある脆弱性を特定する。 | リポジトリ内の全ての`Cargo.lock`。 | `osv-scanner scan source -r .`<!-- EV-007 --> |

## 参考文献

| 本書の章 | 参考文献 | 概要 |
| --- | --- | --- |
| 1章 | [The Rust Style Guide](https://doc.rust-lang.org/style-guide/) | Rustコードの書式を示す。 |
| 1章 | [Rust API Guidelines](https://rust-lang.github.io/api-guidelines/checklist.html) | 公開APIの設計基準を示す。 |
| 2章 | [Cargo Guide: Package Layout](https://doc.rust-lang.org/cargo/guide/project-layout.html) | Cargoパッケージの標準的な配置を示す。 |
| 2章 | [core - Rust](https://doc.rust-lang.org/core/) | coreクレートが実行環境に依存しない基盤であることを示す。 |
| 2章 | [rust/library/std/src at master · rust-lang/rust](https://github.com/rust-lang/rust/tree/master/library/std/src) | 機能名をモジュール名とする配置を示す。 |
| 3章 | [axum `examples/dependency-injection`](https://github.com/tokio-rs/axum/blob/3d78036dcac289d6c1d54934708acb6a5bd73686/examples/dependency-injection/src/main.rs#L23-L149) | 実装型を保持する構成の選び方を示す。 |
| 4章 | [Clippy Documentation](https://doc.rust-lang.org/clippy/) | Clippyの使い方を示す。 |
| 4章 | [cargo-llvm-cov](https://github.com/taiki-e/cargo-llvm-cov) | コードカバレッジの測定方法を示す。 |

<!--
根拠表

根拠IDは、本文の文末及び表の行末に記載したIDに対応する。

| 根拠ID | 資料 | 引用 |
| --- | --- | --- |
| EV-001 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 3.2.3 | 静的解析は、コーディング標準やガイドラインへの準拠を検証するために使用する。非準拠のコードが特定された場合、保守性を向上するためにコードを更新することができる。これらの標準やガイドラインは、命名規則、コメント、インデント、モジュール化など、必要なコーディングや設計のプラクティスを記述している。 |
| EV-002 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 3.1 | 静的解析は、主にコードの特定の欠陥を検出するために使用するが、保守性やセキュリティを評価するためにも使用する。スペルチェッカーや可読性を上げるツールも、静的解析ツールの一例である。 |
| EV-003 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 3.2 | 静的解析の目的は、コードやシステムアーキテクチャの実際の、または潜在的な欠陥を検出することと、それらの保守性を向上させることである。 |
| EV-004 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 2.2.3 | リグレッションテストでは、すでに確認テスト済みの修正を含め、変更によって悪影響が生じないことを確認する。 |
| EV-005 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 2.2.3 | あるテストレベルで欠陥の修正および/または変更が行われた場合、テスト対象の確認テストおよび/またはリグレッションテストはすべてのテストレベルで必要となる。 |
| EV-006 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 4.3.3 | ブラックボックステストだけを実施しても、実際のコードカバレッジを測定することはできない。ホワイトボックステストは、カバレッジを客観的に測定し、テストを追加で作りカバレッジを向上させ、コードの信頼性を高めるために必要な情報を提供するものである。 |
| EV-007 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 4.3 | 広く利用可能なツールを使用して、脆弱性スキャンを実施する。このようなツールは、システムを侵害するために直接使用するのではなく、セキュリティポリシーに違反する、または違反する可能性のある脆弱性を特定するために使用する。 |
-->
