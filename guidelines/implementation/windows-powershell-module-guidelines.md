# Windows PowerShellモジュール実装ガイドライン

## 1 はじめに

### 1.1 目的

本書は、Windows PowerShellモジュールの開発における作業効率の向上及び品質の安定化を目的とする。

### 1.2 範囲

本書は、Windows PowerShell 5.1向けモジュールの実装について規定する。本書は、[ソフトウェア設計ガイドライン](../software/software-design-guidelines.md)と[リポジトリガイドライン](../development/repository-guidelines.md)を前提とする。

## 2 環境

### 2.1 環境の要点

環境の要点は、[表1](#table-1)による。

<a id="table-1"></a>表1−環境の要点

| 項目 | 規則 |
| --- | --- |
| PowerShell | Windows PowerShell 5.1 |
| PowerShellエディション | `Desktop` |
| 実行ファイル | `powershell.exe` |
| ビルド | ModuleBuilder |
| フォーマット、静的解析 | PSScriptAnalyzer |
| テスト | Pester |
| パッケージ管理 | Microsoft.PowerShell.PSResourceGet |

### 2.2 実行ポリシー

開発、検証用スクリプトを実行ポリシーによって停止させずに実行するため、次のいずれかを満たす。

実行ポリシーは、[表2](#table-2)による。

<a id="table-2"></a>表2−実行ポリシー

| 設定 | 説明 |
| --- | --- |
| `Bypass` | すべてのスクリプトを警告や確認なしで実行可能。 |
| `RemoteSigned` | ローカルで作成したスクリプトは実行可能。インターネットから取得したスクリプトは、信頼された発行元によって署名されている場合に実行可能。 |

実行ポリシーは、[表3](#table-3)による。

<a id="table-3"></a>表3−実行ポリシー

| 設定方法 | 実行例 |
| --- | --- |
| ユーザースコープ | `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy Bypass -Force` |
| プロセススコープ | `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass -Force` |
| `powershell.exe`の起動引数 | `powershell.exe -ExecutionPolicy Bypass` |

### 2.3 パッケージ管理

Windows PowerShell 5.1へ`Microsoft.PowerShell.PSResourceGet`を導入し、開発ツールと配布モジュールを管理する。

```powershell
[Net.ServicePointManager]::SecurityProtocol = [Net.ServicePointManager]::SecurityProtocol -bor [Net.SecurityProtocolType]::Tls12

Install-PackageProvider -Name NuGet -Scope CurrentUser -Force
Install-Module -Name PowerShellGet -Scope CurrentUser -Repository PSGallery -Force -AllowClobber
Install-Module -Name Microsoft.PowerShell.PSResourceGet -Scope CurrentUser -Repository PSGallery
Import-Module -Name Microsoft.PowerShell.PSResourceGet
Set-PSResourceRepository -Name PSGallery -Trusted
```

### 2.4 開発ツール

ModuleBuilder、PSScriptAnalyzer、Pester、Microsoft.PowerShell.PlatyPS（複数の言語でヘルプを提供する場合）は開発時とCIで使用するモジュールとし、`required-modules.psd1`へ必要なバージョンと取得先を記載する。

```powershell
@{
    ModuleBuilder = @{
        version = '<version>'
        repository = 'PSGallery'
    }

    PSScriptAnalyzer = @{
        version = '<version>'
        repository = 'PSGallery'
    }

    Pester = @{
        version = '<version>'
        repository = 'PSGallery'
    }

    'Microsoft.PowerShell.PlatyPS' = @{
        version = '<version>'
        repository = 'PSGallery'
    }
}
```

開発ツールは、`required-modules.psd1`をもとに、`Install-PSResource -RequiredResourceFile`を使用して現在の利用者のモジュールディレクトリへ導入する。

```powershell
Install-PSResource -RequiredResourceFile './required-modules.psd1' -Scope CurrentUser
```

### 2.5 C#プロジェクトのビルド環境

C#プロジェクトを含むリポジトリでは、ビルド時に.NET SDKを使用する。利用する.NET SDKのバージョンは`global.json`などリポジトリ内の設定で固定し、ローカル開発とCIで同じSDKを使用する。

モジュールが実行時に使用するC#アセンブリは、ビルド済みDLLとして配布する。モジュール利用者の実行環境ではC#をコンパイルせず、.NET SDKを要求しない。

## 3 リポジトリ構成

### 3.1 リポジトリ構成の要点

本章は、リポジトリガイドラインに加えて必要となる、Windows PowerShellモジュール固有の配置を定義する。

### 3.2 製品コード

製品コードは、[表4](#table-4)による。

<a id="table-4"></a>表4−製品コード

| パス | 用途 |
| --- | --- |
| `src/<ModuleName>/<ModuleName>.psd1` | モジュールマニフェスト。ModuleBuilderによって配布用ディレクトリへコピーされ、必要な項目が更新される。 |
| `src/<ModuleName>/build.psd1` | ModuleBuilderのビルド設定。 |
| `src/<ModuleName>/Public/` | 公開関数。 |
| `src/<ModuleName>/Private/` | 内部関数。 |
| `src/<ModuleName>/data/` | 実行時に使用するデータファイル。使用する場合だけ配置する。 |
| `src/<ModuleName>/formats/` | `.format.ps1xml`。使用する場合だけ配置する。 |
| `src/<ModuleName>/types/` | `.types.ps1xml`。使用する場合だけ配置する。 |
| `src/<ModuleName>.<Component>/` | モジュールが実行時に使用するC#プロジェクト。C#アセンブリを使用する場合だけ配置する。 |
| `src/<ModuleName>.<Component>/<ModuleName>.<Component>.csproj` | 実行時に使用するC#プロジェクト。 |
| `src/<ModuleName>.<Component>/*.cs` | C#ソースコード。 |

公開関数と内部関数は1関数1ファイルとし、ファイル名を関数名と一致させる。

C#アセンブリの名前にはモジュール名と責務を含め、他のモジュールや同一プロセス内のアセンブリと識別できる名前にする。ネイティブAPIとの相互運用を担当する場合は、`<ModuleName>.Native.dll`のような名前を使用する。

### 3.3 テストコード

テストコードは、[表5](#table-5)による。

<a id="table-5"></a>表5−テストコード

| パス | 用途 |
| --- | --- |
| `tests/unit/` | ユニットテスト。 |
| `tests/integration/` | OSや外部コンポーネントとの統合テスト。 |
| `tests/tidy/` | ビルド済みマニフェスト、公開関数のHelp及び配布モジュールの構成を検査するtidy。 |
| `tests/<ModuleName>.<Purpose>/` | Pesterテストから読み込むテスト専用C#プロジェクト。Pesterの`Mock`やPowerShellコードだけでは適切に表現できないテスト用実装がある場合だけ配置する。 |

### 3.4 開発と検証の設定

開発と検証の設定は、[表6](#table-6)による。

<a id="table-6"></a>表6−開発と検証の設定

| パス | 用途 |
| --- | --- |
| `.gitattributes` | ソースファイルの改行コードをLFへ統一し、DLLをバイナリとして扱うGit属性。 |
| `.gitignore` | `output/`、`artifacts/`、`bin/`、`obj/`などの生成物をGitの管理対象から除外する。 |
| `required-modules.psd1` | ModuleBuilder、PSScriptAnalyzer、Pester、Microsoft.PowerShell.PlatyPSのバージョンと取得先。 |
| `PSScriptFormatterSettings.psd1` | `Invoke-Formatter`の設定。 |
| `PSScriptAnalyzerSettings.psd1` | `Invoke-ScriptAnalyzer`の設定。 |
| `global.json` | C#プロジェクトをビルドする.NET SDKのバージョン。C#プロジェクトを使用する場合だけ配置する。 |
| `.github/workflows/ci.yml` | GitHub Actionsを使用する場合のCIワークフロー。 |
| `run.ps1` | 開発、検証処理をサブコマンド単位で実行するスクリプト。 |

### 3.5 生成物

生成物は、[表7](#table-7)による。

<a id="table-7"></a>表7−生成物

| パス | 用途 |
| --- | --- |
| `output/<ModuleName>/` | `.psm1`、`.psd1`などの配布用成果物。モジュールの実行に必要なファイルのみを配置する。 |
| `output/<ModuleName>/<カルチャー名>/<ModuleName>-help.xml` | 複数の言語でヘルプを提供する場合に、Markdownのヘルプから生成する、言語ごとのXMLのヘルプファイル。 |
| `output/<ModuleName>/lib/` | モジュールとともに配布するDLLと、その実行時依存ファイル。 |
| `artifacts/bin/<ProjectName>/<TargetFramework>/` | C#プロジェクトのビルド成果物。配布用DLLのコピー元とテスト専用DLLの読み込み元として使用し、ディレクトリ自体は配布しない。 |

## 4 ソースファイル形式

### 4.1 PowerShellソース

PowerShellソースは、[表8](#table-8)による。

<a id="table-8"></a>表8−PowerShellソース

| 項目 | 規則 |
| --- | --- |
| エンコーディング | UTF-8（BOMなし） |
| 改行コード | LF |
| 文字 | ASCII-only |
| 対象拡張子 | `.ps1`、`.psd1`、`.ps1xml` |
| LF検査 | `[System.IO.File]::ReadAllBytes()`で読み込み、`0x0D`を含まないことを確認する。 |

`.gitattributes`には、対象拡張子の改行コードをLFへ統一するGit属性を記載する。

```gitattributes
*.ps1 text eol=lf
*.psd1 text eol=lf
*.ps1xml text eol=lf
```

### 4.2 C#ソース

C#ソースは、[表9](#table-9)による。

<a id="table-9"></a>表9−C#ソース

| 項目 | 規則 |
| --- | --- |
| エンコーディング | UTF-8（BOMなし） |
| 改行コード | LF |
| 対象拡張子 | `.cs`、`.csproj` |
| LF検査 | `[System.IO.File]::ReadAllBytes()`で読み込み、`0x0D`を含まないことを確認する。 |

`.gitattributes`には、対象拡張子の改行コードをLFへ統一するGit属性を記載する。DLLにはバイナリ属性を記載する。

```gitattributes
*.cs text eol=lf
*.csproj text eol=lf
*.dll binary
```

## 5 モジュールマニフェスト

### 5.1 記載項目

モジュールマニフェストには主に以下の内容を記載する。

記載項目は、[表10](#table-10)による。

<a id="table-10"></a>表10−記載項目

| 項目 | 規則 |
| --- | --- |
| `RootModule` | ModuleBuilderが生成するスクリプトモジュールのファイル名を指定する。 |
| `ModuleVersion` | 配布バージョンを指定する。 |
| `Author` | モジュールの作成者を指定する。 |
| `Description` | モジュールの用途を説明する。 |
| `PrivateData.PSData.LicenseUri` | PowerShell Galleryへ公開するモジュールではライセンスのURLを指定する。 |
| `PowerShellVersion` | `5.1`を指定する。 |
| `CompatiblePSEditions` | `Desktop`を指定する。 |
| `FunctionsToExport` | ソースでは`@()`とし、ビルド時にModuleBuilderが`Public/*.ps1`から明示的な関数名を反映する。 |
| `TypesToProcess` | `.types.ps1xml`を使用する場合だけ指定する。 |
| `FormatsToProcess` | `.format.ps1xml`を使用する場合だけ指定する。 |
| `RequiredAssemblies` | C#アセンブリを使用する場合に、モジュールルートからの相対パスで指定する。 |

### 5.2 生成

ASCII-only UTF-8でマニフェストを作成するには、以下を実行する。`New-ModuleManifest`は実行時のUIカルチャーに応じたコメントをファイルへ書き込むため、一時的に`CurrentUICulture`を`en-US`に切り替えてASCII-onlyで生成する。`<ModuleName>`は作成するモジュールの名前に変更する。

```powershell
$manifestPath = Join-Path $PWD '<ModuleName>.psd1'
$previousUICulture = [System.Threading.Thread]::CurrentThread.CurrentUICulture
[System.Threading.Thread]::CurrentThread.CurrentUICulture = [System.Globalization.CultureInfo]::GetCultureInfo('en-US')

New-ModuleManifest -Path $manifestPath

[System.Threading.Thread]::CurrentThread.CurrentUICulture = $previousUICulture
$content = [System.IO.File]::ReadAllText($manifestPath)
[System.IO.File]::WriteAllText($manifestPath, $content, [System.Text.UTF8Encoding]::new($false))
```

### 5.3 実行時アセンブリ

C#アセンブリを使用する場合は、モジュールの読み込み時から必要となるDLLを`RequiredAssemblies`へ指定する。

```powershell
RequiredAssemblies = @(
    'lib/<ModuleName>.<Component>.dll'
)
```

`RequiredAssemblies`へ指定したDLLは`RootModule`の読み込みより前に利用可能になるため、PowerShellコードから同じDLLを`Add-Type -Path`で重ねて読み込まない。DLLが別のDLLへ実行時依存する場合は、その依存ファイルも配布成果物へ含め、モジュールを新しいPowerShellプロセスで読み込んだ場合にも依存関係を解決できる構成にする。

## 6 ビルド

### 6.1 ビルドの責務

`run.ps1 build`は、配布用PowerShellモジュールと、その実行に必要なC#アセンブリだけを生成する。

ビルド前に既存の`output/<ModuleName>/`と、ビルド対象となる各製品C#プロジェクトの`artifacts/bin/<ProjectName>/`を削除する。以前の成果物が残らない状態で生成する。

### 6.2 PowerShellモジュールの生成

ModuleBuilderによるビルドでは、以下の処理が行われる。

PowerShellモジュールの生成は、[表11](#table-11)による。

<a id="table-11"></a>表11−PowerShellモジュールの生成

| 項目 | ModuleBuilderの動作 |
| --- | --- |
| スクリプトモジュール | `Public`と`Private`のソースを統合し、単一の`output/<ModuleName>/<ModuleName>.psm1`を生成する。 |
| 配布マニフェスト | `src/<ModuleName>/<ModuleName>.psd1`を`output/<ModuleName>/<ModuleName>.psd1`へコピーし、必要な項目を更新する。 |
| 公開関数 | `Public/*.ps1`のファイル名から`FunctionsToExport`を生成する。 |

`src/<ModuleName>/build.psd1`では、ソースマニフェスト、出力先、エンコーディング、配布成果物へコピーするディレクトリを指定する。

```powershell
@{
    Path = '<ModuleName>.psd1'
    OutputDirectory = '../../output'
    UnversionedOutputDirectory = $true
    Encoding = 'ASCII'
    CopyPaths = @()
}
```

`CopyPaths`には、`data/`、`formats/`、`types/`など、配布対象として実際に必要なディレクトリだけを追加する。

ModuleBuilderによるビルド後に、配布対象の`.ps1`、`.psm1`、`.psd1`、`.ps1xml`をUTF-8（BOMなし）かつLFへ変換する。

```powershell
$utf8NoBom = [System.Text.UTF8Encoding]::new($false)
$outputFiles = Get-ChildItem -LiteralPath './output/<ModuleName>' -Recurse -File |
    Where-Object { $_.Extension -in @('.ps1', '.psm1', '.psd1', '.ps1xml') }

foreach ($outputFile in $outputFiles) {
    $content = [System.IO.File]::ReadAllText($outputFile.FullName)
    $content = $content.Replace("`r`n", "`n").Replace("`r", "`n")
    [System.IO.File]::WriteAllText($outputFile.FullName, $content, $utf8NoBom)
}
```

### 6.3 実行時C#アセンブリの生成

C#アセンブリを使用する場合も、PowerShellモジュールと実行時DLLを同じ`run.ps1 build`から生成する。ModuleBuilderによるビルドに続けて、次の順序で処理する。

1. `dotnet build`でC#プロジェクトをRelease構成として`artifacts/bin/<ProjectName>/<TargetFramework>/`へ生成する。
2. `dotnet build`の終了コードが0であることを確認する。
3. 期待するDLLが生成されたことを確認する。
4. 実行時に必要なDLLだけを`output/<ModuleName>/lib/`へ配置する。

C#のビルド出力をそのまま配布ディレクトリとして使用せず、中間出力から必要な実行時ファイルだけをモジュールの配布構成へ配置する。`bin/`、`obj/`、`.cs`、`.csproj`など、モジュールの実行に必要ない開発用ファイルは配布成果物へ含めない。

C#プロジェクトのビルドに必要な`dotnet`コマンドが存在しない場合は、ビルドを終了エラーにする。

## 7 命名

命名は、[表12](#table-12)による。

<a id="table-12"></a>表12−命名

| 項目 | 規則 | 例 |
| --- | --- | --- |
| 関数 | `<Verb>-<Noun>`の形式にする。`<Verb>`には`Get-Verb`で確認できる承認済みの動詞を使う。`<Noun>`は複数の値を表す場合も単数形にする。 | `Get-ComputerState` |
| 公開関数 | `<Noun>`の先頭にモジュール固有の`<Prefix>`を付ける。 | `Get-MyModuleComputer` |
| パラメーター | PascalCaseにする。複数の値を表す場合も単数形にする。 | `$ComputerName` |
| 出力プロパティ | PascalCaseにする。 | `ComputerName` |
| 型 | PascalCaseにする。 | `MyModule.Computer` |
| ローカル変数 | camelCaseにする。複数の値を表す場合は複数形にする。 | `$computerNames` |
| スクリプトスコープ変数 | PascalCaseにする。複数の値を表す場合は複数形にする。 | `$script:ComputerNames` |

## 8 関数

### 8.1 関数種別

公開関数は`[CmdletBinding()]`を使用した高度な関数とする。`[CmdletBinding()]`を使用すると共通パラメーターと`$PSCmdlet`が利用可能になる。

```powershell
function Get-MyModuleMonitor {
    [CmdletBinding()]
    param(
        [Parameter(Mandatory = $true)]
        [string]$Name
    )

    # Processing
}
```

名前付きブロックを使用しない関数では、関数本体のコードは`end`相当として1回実行される。`begin`、`process`、`end`のいずれかの名前付きブロックを使用する場合は、関数本体の実行コードを名前付きブロックの外へ置かない。

### 8.2 出力型

公開関数が安定した型のオブジェクトを返す場合は`[OutputType()]`を宣言する。

```powershell
[OutputType('MyModule.Monitor')]
```

### 8.3 パラメーター名

PowerShellで一般的な概念には、一般的なパラメーター名を使用する。

パラメーター名は、[表13](#table-13)による。

<a id="table-13"></a>表13−パラメーター名

| パラメーター名 | 用途 |
| --- | --- |
| `Name` | 名前で対象を指定する。 |
| `Path` | ワイルドカードを解釈するパスを指定する。 |
| `LiteralPath` | ワイルドカードを解釈しないパスを指定する。 |
| `Credential` | 認証に使用する資格情報を指定する。 |
| `InputObject` | 処理対象のオブジェクトを直接指定する。 |
| `Force` | 上書き防止、保護状態など、モジュール独自の保護を明示的に越える。 |
| `PassThru` | 通常は出力しないコマンドから処理結果を返す。 |
| `Recurse` | 子要素を再帰的に処理する。 |

パラメーターエイリアスは、PowerShellで広く使われる互換名が必要な場合だけ使用する。

### 8.4 型と必須指定

意図的に任意の型を受け取る場合を除き、パラメーターには型を指定する。必須パラメーターには`Mandatory = $true`を指定する。

### 8.5 位置パラメーター

位置指定での利用が自然なパラメーターには`Position`を指定してよい。`Position`を指定する場合は、利用者が理解しやすい順序を明示する。

### 8.6 真偽オプション

真偽だけを指定する利用者向けオプションには`[bool]`ではなく`[switch]`を使用する。デフォルト値は指定せず、スイッチを指定しない状態を最も単純で一般的な動作にする。

スイッチの値そのものを評価する。`-Force:$false`のように明示的な偽を渡せるため、パラメーターが指定されたかどうかだけで動作を決めない。

### 8.7 資格情報

ユーザー名とパスワードを組として受け取る認証情報には`[PSCredential]`を使用し、原則として`Credential`というパラメーター名にする。

### 8.8 秘密値

ユーザー名を伴わない秘密値を対象APIが`SecureString`として要求する場合は`[SecureString]`を使用する。認証情報を表す場合は`[PSCredential]`を優先する。

### 8.9 検証

入力値の制約の判定は、パラメーターの検証属性を積極的に使用する。

検証は、[表14](#table-14)による。

<a id="table-14"></a>表14−検証

| 検証内容 | 属性 | 例 |
| --- | --- | --- |
| `null`を許可しない | `[ValidateNotNull()]` | `[ValidateNotNull()] [object]$InputObject` |
| `null`、空文字列、空コレクションを許可しない | `[ValidateNotNullOrEmpty()]` | `[ValidateNotNullOrEmpty()] [string]$Name` |
| 数値を指定した範囲に制限する | `[ValidateRange()]` | `[ValidateRange(1, 65535)] [int]$Port` |
| 指定できる値を列挙する | `[ValidateSet()]` | `[ValidateSet('Low', 'High')] [string]$Level` |
| 文字列の形式を正規表現で制限する | `[ValidatePattern()]` | `[ValidatePattern('^[A-Z]{3}$')] [string]$Code` |
| 他の検証属性で表現できない条件を検証する | `[ValidateScript()]` | `[ValidateScript({ Test-Path -LiteralPath $_ -PathType Leaf })] [string]$Path` |

### 8.10 パラメーターセット

異なる入力方法又は処理方式を分離する場合はパラメーターセットを使用する。最も一般的な入力方法を`DefaultParameterSetName`に指定する。

パラメーターセットによる分岐には`$PSCmdlet.ParameterSetName`を、パラメーターが明示的に指定されたかの判定には`$PSBoundParameters`を使用する。

```powershell
[CmdletBinding(DefaultParameterSetName = 'ByName')]
param(
    [Parameter(Mandatory = $true, ParameterSetName = 'ByName')]
    [string]$Name,

    [Parameter(Mandatory = $true, ParameterSetName = 'ById')]
    [int]$Id,

    [int]$Limit = 100
)

switch ($PSCmdlet.ParameterSetName) {
    'ByName' { $selectedValue = $Name }
    'ById'   { $selectedValue = $Id }
}

if ($PSBoundParameters.ContainsKey('Limit')) {
    $selectedLimit = $Limit
}
```

### 8.11 組み込みコマンドと同じ名前の関数

モジュールの要件として組み込みCmdletの既定動作を変更する場合は、同じ名前の公開関数を使用する。公開関数は`[System.Management.Automation.ProxyCommand]::Create()`を使用して、元のCmdletと同じパラメーターセットと動的パラメーターを持つひな形を生成する。変更対象以外の処理は、モジュール修飾名付きの元のCmdletへ委譲する。

追加した同名関数は通常のコマンド解決で隠す。元のCmdletを実行できるモジュール修飾名をHelpに記載する。

統合テストでは、追加した同名関数が優先されること、元のCmdletがモジュール修飾名で呼び出せること、元のCmdletとパラメーター名が一致することを確認する。

### 8.12 スクリプトブロック

`ScriptBlock`を変数へ代入して関数として利用することは避け、名前付き関数を定義して利用することを優先する。ただし、`Where-Object`、`ForEach-Object`、`ValidateScript()`など、コマンドが引数として`ScriptBlock`を要求する場合は`ScriptBlock`を使用する。

## 9 パイプライン

### 9.1 パイプライン入力

公開関数が複数の対象を1件ずつ同じ方法で処理でき、他のPowerShellコマンドの出力をそのまま入力として利用できる場合は、パイプライン入力を受け取れるようにする。

パイプライン入力は、[表15](#table-15)による。

<a id="table-15"></a>表15−パイプライン入力

| 属性 | 用途 |
| --- | --- |
| `ValueFromPipeline` | パイプラインから渡された値又はオブジェクト全体をバインドする。 |
| `ValueFromPipelineByPropertyName` | 入力オブジェクトの同名プロパティ又はパラメーターエイリアスの値をバインドする。 |

### 9.2 パイプライン処理

パイプライン処理は、[表16](#table-16)による。

<a id="table-16"></a>表16−パイプライン処理

| ブロック | 実行タイミング | 用途 |
| --- | --- | --- |
| `begin` | 関数呼び出し全体で1回 | 全入力で共有する事前検証、コマンド解決、初期化。 |
| `process` | パイプライン内では入力オブジェクトごと。通常の関数呼び出しでは1回 | 入力1件単位の処理。 |
| `end` | 入力処理終了後に1回 | 集計結果の出力、入力全体を処理した後の後処理。 |

パイプライン入力を受け取る関数では`process`を定義し、バインド先のパラメーター変数を使用して入力1件単位で処理する。

`$_`又は`$PSItem`は、`Where-Object`、`ForEach-Object`、`catch`など、PowerShellが現在のオブジェクトを提供するコンテキストで使用する。高度な関数自身のパイプライン入力を参照する場合は、バインド先のパラメーター変数を使用する。`$input`も通常のパイプライン入力処理には使用しない。

同じパラメーターで、直接指定された複数値とパイプライン入力の両方を受け付ける場合は配列型にし、`process`内でその配列を`foreach`する。

```powershell
function Get-MyModuleMonitor {
    [CmdletBinding()]
    param(
        [Parameter(
            Mandatory = $true,
            ValueFromPipeline = $true,
            ValueFromPipelineByPropertyName = $true
        )]
        [ValidateNotNullOrEmpty()]
        [string[]]$Name
    )

    process {
        foreach ($currentName in $Name) {
            Get-MyModuleMonitorInternal -Name $currentName
        }
    }
}
```

確実な解放が必要なリソースは、可能な限り同じ`process`反復又は内部関数の`try/finally`内で取得から解放まで完結させる。パイプライン全体にまたがるリソースを`begin`で取得して`end`だけで解放する設計は避ける。

### 9.3 逐次出力と集計

各入力の結果を独立して確定できる場合は、結果を配列へためず`process`から逐次出力する。

入力全体を使った集計が必要な場合は、`begin`で集計用状態を初期化し、`process`で更新し、`end`で最終結果を出力する。

```powershell
function Measure-MyModuleValue {
    [CmdletBinding()]
    param(
        [Parameter(Mandatory = $true, ValueFromPipeline = $true)]
        [int[]]$Value
    )

    begin {
        $total = 0
    }

    process {
        foreach ($currentValue in $Value) {
            $total += $currentValue
        }
    }

    end {
        $total
    }
}
```

### 9.4 コマンド出力の取り出し

コマンドの出力から一部だけを取り出す場合は、出力を変数へ受けてから配列化やインデックス参照、ドット参照で取り出さず、パイプラインの中で`Select-Object`を使って取り出す。

コマンド出力の取り出しは、[表17](#table-17)による。

<a id="table-17"></a>表17−コマンド出力の取り出し

| 取り出す対象 | 使用するもの |
| --- | --- |
| 先頭の1件 | `Select-Object -First 1` |
| 特定のプロパティ値 | `Select-Object -ExpandProperty <PropertyName>` |

`@(...)[0]`は出力が0件のときに`$null`を返し、変数へのドット参照は出力が複数件のときに値の配列を返す。いずれも取り出しに失敗したことがその場では分からず、後続の処理が誤った値のまま進む。`Select-Object`を使う場合、取り出す対象が0件であればパイプラインには何も流れず、後続のコマンドも実行されない。

すでに単一のオブジェクトとして保持している値のプロパティ参照と、バイト配列のように位置に意味がある配列の要素参照は、ドット参照とインデックス参照を使用する。

## 10 出力

### 10.1 データ出力

公開コマンドは、後続のPowerShellコマンドやスクリプトで再利用できるオブジェクトを返す。

通常のオブジェクト出力は式として記述する。複数の名前付きプロパティを持つ構造化データを返す場合は`[PSCustomObject]`を使用する。公開関数がモジュール固有の構造化データを返す場合は、`PSTypeName`にモジュール固有の型名を設定する。

```powershell
[PSCustomObject]@{
    PSTypeName = 'MyModule.Monitor'
    Name = $monitor.Name
    Status = $monitor.Status
}
```

`return`は値を返すための必須構文として使用せず、現在の関数又はスクリプトブロックからその時点で抜ける必要がある場合に使用する。

### 10.2 メッセージ出力

メッセージ出力は、[表18](#table-18)による。

<a id="table-18"></a>表18−メッセージ出力

| 内容 | 使用するもの |
| --- | --- |
| 詳細情報 | `Write-Verbose` |
| デバッグ情報 | `Write-Debug` |
| 注意 | `Write-Warning` |
| 情報 | `Write-Information` |

`Write-Host`は使用しない。

メッセージを表示するかどうかは呼び出し元の設定に従い、`-InformationAction Continue`や`-Verbose`を指定して、利用者が非表示にしたメッセージを強制表示しない。

### 10.3 表示形式

公開関数では、通常の戻り値を`Format-Table`、`Format-List`などの`Format-*`で加工しない。表示形式を定義する必要がある場合は`.format.ps1xml`を使用し、関数自体は元のオブジェクトを返す。

### 10.4 JSON

`ConvertTo-Json`を使用する場合は、必要なオブジェクト階層を含む`-Depth`を明示する。Windows PowerShell 5.1の既定値は`2`であり、深いオブジェクトを既定値のまま変換しない。

```powershell
$json = $value | ConvertTo-Json -Depth 10
```

## 11 エラー処理

### 11.1 エラーの種類

終了エラーと非終了エラーは、現在の入力だけを処理できないのか、後続の入力も含めて関数を継続できないのかで使い分ける。

エラーの種類は、[表19](#table-19)による。

<a id="table-19"></a>表19−エラーの種類

| 状況 | 規則 |
| --- | --- |
| 現在の入力だけを処理できない | `Write-Error`で非終了エラーを通知し、後続の入力を処理する。呼び出し側は、必要に応じて`-ErrorAction Stop`で終了エラーとして扱える。 |
| 後続の入力も含めて関数を正常に継続できない | 終了エラーとする。 |

公開APIとしてエラー識別子、カテゴリ、関連オブジェクトを明示する必要がある場合は`ErrorRecord`を作成し、終了エラーには`$PSCmdlet.ThrowTerminatingError()`、非終了エラーには`$PSCmdlet.WriteError()`を使用する。それ以外の終了エラーには`throw`を使用する。

### 11.2 エラーの捕捉と伝播

下位コマンドレットの非終了エラーを捕捉する場合は、対象呼び出しに`-ErrorAction Stop`を指定して`try/catch`を使用する。終了エラーをそのまま上位へ伝える場合は捕捉せず、捕捉後に元の終了エラーを再送出する場合は`catch`内で引数のない`throw`を使用する。捕捉した`ErrorRecord`を非終了エラーとして伝える場合は`Write-Error -ErrorRecord $_`を使用する。

```powershell
try {
    Get-Content -LiteralPath $Path -ErrorAction Stop
} catch {
    Write-Error -ErrorRecord $_
}
```

### 11.3 原因を保持したエラーへの変換

捕捉したエラーに処理の文脈を加えて新しい終了エラーを作る場合は、元の例外`$_.Exception`を新しい例外の`InnerException`に渡し、原因をたどれるようにする。

```powershell
try {
    Get-Content -LiteralPath $Path -ErrorAction Stop
} catch {
    throw [System.InvalidOperationException]::new("Failed to read the configuration file: $Path", $_.Exception)
}
```

## 12 状態変更

### 12.1 実行確認

ファイル、レジストリ、サービス、設定、外部システムなどの状態を変更する公開関数では、`SupportsShouldProcess = $true`を指定する。この指定によって、公開関数の呼び出し元は`-WhatIf`と`-Confirm`を使用できる。

`ShouldProcess()`の評価は、公開関数自身で行う場合と、別の関数に委譲して行う場合がある。同じ状態変更に対する評価は1回だけとし、評価を行う関数では`SupportsShouldProcess = $true`を指定したうえで、利用者が指定した操作の対象と内容を`Target`と`Action`に渡す。内部関数へ委譲する場合も公開関数自身の`SupportsShouldProcess = $true`は保持し、公開関数の呼び出し元が指定した`-WhatIf`と`-Confirm`を委譲先の内部関数へ引き継ぐ。

追加確認が必要な操作では、`ShouldProcess()`を評価する関数で`$PSCmdlet.ShouldContinue()`を使用する。

公開関数から委譲された内部関数で`ShouldProcess()`を評価する場合の例を次に示す。

```powershell
function Set-MyModuleMonitor {
    [CmdletBinding(SupportsShouldProcess = $true)]
    param(
        [Parameter(Mandatory = $true)]
        [string]$Name,

        [Parameter(Mandatory = $true)]
        [string]$Value
    )

    Set-MyModuleMonitorInternal -Name $Name -Value $Value
}

function Set-MyModuleMonitorInternal {
    [CmdletBinding(SupportsShouldProcess = $true)]
    param(
        [Parameter(Mandatory = $true)]
        [string]$Name,

        [Parameter(Mandatory = $true)]
        [string]$Value
    )

    if ($PSCmdlet.ShouldProcess($Name, 'Update')) {
        # Apply the change.
    }
}
```

### 12.2 保護と結果出力

保護と結果出力は、[表20](#table-20)による。

<a id="table-20"></a>表20−保護と結果出力

| パラメーター | 規則 |
| --- | --- |
| `Force` | 上書き防止、保護状態など、モジュール独自の保護を明示的に越える場合に使用する。`ShouldProcess()`は越えない。 |
| `PassThru` | 通常は出力しない変更コマンドから、変更後の結果を返す場合に使用する。 |

## 13 外部呼び出し

### 13.1 実行方法の選択

外部実行ファイルの存在確認には`Get-Command`を使用し、`-CommandType Application`と`-ErrorAction Ignore`を指定する。出力が`$null`の場合は、コマンドが利用できない。

外部実行ファイルの実行方法は、以下の表のように用途別で選ぶ。

実行方法の選択は、[表21](#table-21)による。

<a id="table-21"></a>表21−実行方法の選択

| 実行方法 | 用途 | 出力先 | 作業ディレクトリ | プロセス制御 |
| --- | --- | --- | --- | --- |
| 呼び出し演算子`&`でコマンド名を直接指定する。 | 出力を解析して戻り値や判定に使う。 | PowerShellのストリーム。標準出力を変数へ受けられる。 | PowerShellのファイルシステム上の現在の場所。 | 指定できない。 |
| `System.Diagnostics.Process`に`ProcessStartInfo`を指定する。 | 引数の境界、標準出力と標準エラーの区別、終了コードを正確に扱う。 | 標準出力と標準エラーをリダイレクトした場合は`StandardOutput`と`StandardError`。リダイレクトしない場合はコンソール。 | 既定はPowerShellプロセスのカレントディレクトリで、PowerShellの現在の場所と一致するとは限らない。作業ディレクトリに依存する外部実行ファイルには`WorkingDirectory`を明示する。 | 環境変数、ウィンドウ、資格情報などを`ProcessStartInfo`で指定できる。 |
| `Start-Process` | 出力を処理せず、コンソールに表示する。昇格や関連付けられたプログラムでの起動が必要な場合にも使う。 | `-NoNewWindow`を指定した場合は現在のコンソール、指定しない場合は新しいウィンドウ。`-RedirectStandardOutput`と`-RedirectStandardError`を指定した場合はファイル。PowerShellのストリームを経由しないため、関数の戻り値へ混入しない。 | 既定は起動する実行ファイルの場所。作業ディレクトリに依存する外部実行ファイルには`-WorkingDirectory`を明示する。 | `-Wait`で子孫プロセスを含む終了を待機し、`-PassThru`でプロセスオブジェクトを取得する。資格情報、`-Verb`による昇格などを指定できる。 |

### 13.2 呼び出し演算子`&`

#### 13.2.1 引数

コマンドと引数は分離し、引数は値ごとの配列で管理する。

```powershell
$arguments = @(
    '--name'
    $Name
)

& example.exe $arguments
```

Windows PowerShell 5.1は、解析した引数を空白区切りの一つの文字列へ結合して`ProcessStartInfo.Arguments`へ設定する。値に含まれる二重引用符は自動的にエスケープされないため、二重引用符を含む値は`\"`のように対象プログラムの解析規則に従ってエスケープする。値の境界を正確に保証する必要がある場合は、`System.Diagnostics.Process`を使用する。

停止解析トークン`--%`以降では`%変数%`形式の環境変数以外を展開できないため、PowerShellの変数から引数を組み立てる用途には使用しない。

#### 13.2.2 終了コード

終了コードは`$LASTEXITCODE`を参照する。実行から参照までの間に、他の外部実行ファイルを呼び出さない。

```powershell
$output = & example.exe $arguments
if ($LASTEXITCODE -ne 0) {
    throw "example.exe failed with exit code $LASTEXITCODE."
}
```

#### 13.2.3 標準出力と標準エラー

標準出力は成功ストリームへ、標準エラーはエラーストリームへ流れる。標準出力を公開APIの出力として扱う場合は、必要に応じて解析し、構造化オブジェクトへ変換する。

標準出力と標準エラーは、[表22](#table-22)による。

<a id="table-22"></a>表22−標準出力と標準エラー

| 記述 | 用途 | 説明 |
| --- | --- | --- |
| `2>$null` | 標準エラーの内容が不要な場合。 | 標準エラーを破棄する。 |
| `2>&1` | 標準エラーの内容を利用したい場合。 | 標準出力と標準エラーをまとめて受け取る。 |

`2>&1`で受け取った結果は、標準出力の行が`String`、標準エラーの行が`ErrorRecord`となる配列であるため、文字列として利用する場合は`ToString()`で文字列に変換する。

### 13.3 `System.Diagnostics.Process`

#### 13.3.1 引数

`ProcessStartInfo.Arguments`は一つの文字列であるため、値ごとの配列から対象プログラムの引数解析規則に従って引用した文字列を組み立てる。`CommandLineToArgvW`の規則で解析する実行ファイルには、次のように引用する。

引数は、[表23](#table-23)による。

<a id="table-23"></a>表23−引数

| 対象 | 引用方法 |
| --- | --- |
| 空白やタブを含む値、空文字列 | 値全体を二重引用符で囲む。 |
| 値に含まれる二重引用符 | `\"`とする。直前にバックスラッシュが連続する場合は、その数を2倍にしてから`\"`を付ける。 |
| 二重引用符で囲んだ値の末尾のバックスラッシュ | 数を2倍にする。 |

`UseShellExecute`は.NET Frameworkでは既定で`$true`であるため、`$false`を指定する。`$false`の場合、`WorkingDirectory`は実行ファイルの検索に使用されず、起動したプロセスの作業ディレクトリとなる。`WorkingDirectory`を指定しない場合はPowerShellの現在の場所ではなくPowerShellプロセスのカレントディレクトリが使用されるため、作業ディレクトリに依存する外部実行ファイルには明示する。

#### 13.3.2 終了コード

終了コードは`WaitForExit()`の後に`ExitCode`を参照する。

#### 13.3.3 標準出力と標準エラー

出力を捕捉する場合は、`RedirectStandardOutput`と`RedirectStandardError`をそれぞれ指定し、実行結果では両者を区別する。リダイレクトしない場合、出力はコンソールへ表示される。

標準出力と標準エラーの両方をリダイレクトして同期的に順番に読み取ると、子プロセスが一方のストリームのバッファーを満たして待機し、デッドロックする。少なくとも一方のストリームを非同期で読み取り、読み取りを開始してから`WaitForExit()`を呼び出す。

```powershell
$startInfo = [System.Diagnostics.ProcessStartInfo]::new()
$startInfo.FileName = $executablePath
$startInfo.Arguments = $argumentLine
$startInfo.WorkingDirectory = $workingDirectory
$startInfo.UseShellExecute = $false
$startInfo.RedirectStandardOutput = $true
$startInfo.RedirectStandardError = $true

$process = [System.Diagnostics.Process]::Start($startInfo)
try {
    $standardOutputTask = $process.StandardOutput.ReadToEndAsync()
    $standardErrorTask = $process.StandardError.ReadToEndAsync()
    $process.WaitForExit()

    $standardOutput = $standardOutputTask.Result
    $standardError = $standardErrorTask.Result
    if ($process.ExitCode -ne 0) {
        throw "example.exe failed with exit code $($process.ExitCode). $standardError"
    }
}
finally {
    $process.Dispose()
}
```

### 13.4 `Start-Process`

#### 13.4.1 引数

`-ArgumentList`に配列を指定すると、各要素は空白一つで連結された一つの文字列となり、要素ごとには引用されない。空白や二重引用符を含む値は、エスケープした二重引用符で囲む。引数の境界が重要な場合は、必要な引用符を含めた一つの文字列を`-ArgumentList`に指定する。

```powershell
$argumentLine = "--name `"$Name`""
```

#### 13.4.2 終了コード

終了コードは`-Wait`と`-PassThru`を指定し、戻り値の`ExitCode`を参照する。`-Wait`は起動したプロセスとその子孫プロセスがすべて終了するまで待機する。`-Wait`を指定しない場合、`Start-Process`は非同期で起動し、すぐに制御を返す。

```powershell
$process = Start-Process -FilePath 'example.exe' -ArgumentList $argumentLine -NoNewWindow -Wait -PassThru
if ($process.ExitCode -ne 0) {
    throw "example.exe failed with exit code $($process.ExitCode)."
}
```

#### 13.4.3 標準出力と標準エラー

出力は既定でコンソールへ表示される。`-NoNewWindow`を指定しない場合は新しいウィンドウで起動する。出力を保存する場合は、`-RedirectStandardOutput`と`-RedirectStandardError`にファイルを指定する。

### 13.5 バッチファイルの引数

`.cmd` / `.bat`への引数は、実行方法にかかわらず生のコマンドライン文字列として`cmd.exe`の解析を通る。通常の実行ファイル向けの引数引用をそのまま適用せず、値が正確かつ安全に渡せることを確認する。

バッチファイルの引数は、[表24](#table-24)による。

<a id="table-24"></a>表24−バッチファイルの引数

| `cmd.exe`の解析規則 | 影響 |
| --- | --- |
| `&`、`<`、`>`、`[`、`]`、`\|`、`{`、`}`、`^`、`=`、`;`、`!`、`'`、`+`、`,`、`` ` ``、`~`、空白は引用符で囲む必要がある。 | 引用しない場合、コマンドの区切りやリダイレクトとして解釈される。 |
| `%変数%`は環境変数の値に置換される。 | 値に含まれる`%`が展開される。 |
| 遅延展開が有効な場合、`!変数!`は実行時に環境変数の値に置換される。 | 値に含まれる`!`が展開される。 |

`cmd.exe`に対して安全に表現できない値は明示的に拒否する。信頼できない入力は、バッチファイルの引数として渡さない。

### 13.6 標準入出力の文字コード

Windows PowerShell 5.1では、PowerShellと外部実行ファイルの間で使用される文字コードがUTF-8に統一されていない。

外部実行ファイルの標準入力、標準出力をUTF-8とする必要がある場合は、`[Console]::OutputEncoding`と`$OutputEncoding`をUTF-8に設定する。

```powershell
$utf8 = [System.Text.UTF8Encoding]::new($false)
[Console]::OutputEncoding = $utf8
$OutputEncoding = $utf8

$output = & example.exe $arguments
```

### 13.7 C#アセンブリによるWindows API呼び出し

#### 13.7.1 C#アセンブリによるWindows API呼び出しの要点

PowerShellや.NET Frameworkが必要なWindows APIを直接公開していない場合は、P/InvokeをC#プロジェクトへ実装し、ビルド済みDLLをPowerShellモジュールから使用する。保守対象となるC#コードは`.ps1`内の`Add-Type -TypeDefinition`へ埋め込まず、`.csproj`に属する`.cs`ファイルとして管理する。

#### 13.7.2 C#プロジェクト

C#プロジェクトには少なくとも次の設定を行う。

```xml
<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup>
    <TargetFramework>...</TargetFramework>
    <AssemblyName>...</AssemblyName>
    <RootNamespace>...</RootNamespace>
    <Deterministic>true</Deterministic>
    <TreatWarningsAsErrors>true</TreatWarningsAsErrors>
    <IsPackable>false</IsPackable>
  </PropertyGroup>
</Project>
```

`TargetFramework`は、モジュールが対象とするWindows PowerShell 5.1が読み込めるフレームワークに合わせて決定する。

#### 13.7.3 Windows API呼び出し

P/Invokeの型はモジュール固有の名前空間へ配置する。`StructLayout`、`DllImport`、引数型、戻り値型を明示し、戻り値のステータスを適切な終了エラーへ変換する。

Windows APIが`GetLastError`による詳細エラーを提供する場合は`DllImport`に`SetLastError = true`を指定し、API呼び出しの結果を判定した直後に`Marshal.GetLastWin32Error()`でエラーコードを取得する。呼び出しからエラーコード取得までの間に他のコードを実行すると、意図しないエラーコードを取得するため、両者の間に処理を挟まない。

```powershell
if (-not [MyModule.NativeMethods]::CloseHandle($Handle)) {
    $win32Exception = [System.ComponentModel.Win32Exception]::new([System.Runtime.InteropServices.Marshal]::GetLastWin32Error())
    $PSCmdlet.ThrowTerminatingError(
        [System.Management.Automation.ErrorRecord]::new(
            $win32Exception,
            'CloseHandleFailed',
            [System.Management.Automation.ErrorCategory]::OperationStopped,
            $Handle
        )
    )
}
```

ハンドルとアンマネージドメモリは`try/finally`で解放し、秘密値を含むメモリはゼロクリアしてから解放する。PowerShell側はC#アセンブリが公開する型を呼び出し、メモリ確保、ポインター操作、構造体変換などの低レベル処理は可能な限りC#側へ閉じ込める。

状態変更関数では`ShouldProcess()`の承認後にWindows API呼び出しを行う。ユニットテストでは呼び出し境界を`Mock`し、`-WhatIf`を指定した呼び出しでWindows APIが呼び出されていないことを確認する。

### 13.8 関数の責務

外部実行ファイルの呼び出しをそのまま包むだけの関数は定義せず、機能の責務ごとに関数を定義する。

## 14 ファイル

### 14.1 パス

パスは、[表25](#table-25)による。

<a id="table-25"></a>表25−パス

| 項目 | 規則 |
| --- | --- |
| リテラルパス | ワイルドカードを入力仕様としない場合は`-LiteralPath`を使用する。 |
| ワイルドカードパス | ワイルドカードを入力仕様とする場合だけ`-Path`を使用する。 |
| パス結合 | `Join-Path`を使用する。 |

### 14.2 エンコーディング

ファイルを読み書きする場合はエンコーディングを明示する。

Windows PowerShell 5.1の`-Encoding UTF8`はUTF-8（BOMあり）であり、`UTF8NoBom`は使用できない。ASCII-onlyのファイルを生成する場合は、`Set-Content`、`Add-Content`、`Out-File`、`Export-Csv`などで`-Encoding Ascii`を明示する。

`$PSDefaultParameterValues['*:Encoding'] = 'utf8'`はWindows PowerShell 5.1ではBOMありUTF-8を指定するため、BOMなしUTF-8の回避策として使用しない。

非ASCII文字を含むUTF-8（BOMなし）が必要な場合は、用途に応じて.NET FrameworkのAPIを使用し、`[System.Text.UTF8Encoding]::new($false)`を明示する。

エンコーディングは、[表26](#table-26)による。

<a id="table-26"></a>表26−エンコーディング

| 用途 | API | 例 |
| --- | --- | --- |
| 文字列で全体を読み込む | `[System.IO.File]::ReadAllText` | `[System.IO.File]::ReadAllText($Path, [System.Text.UTF8Encoding]::new($false))` |
| 行の配列で全体を読み込む | `[System.IO.File]::ReadAllLines` | `[System.IO.File]::ReadAllLines($Path, [System.Text.UTF8Encoding]::new($false))` |
| 行を遅延列挙して読み込む | `[System.IO.File]::ReadLines` | `[System.IO.File]::ReadLines($Path, [System.Text.UTF8Encoding]::new($false))` |
| 内容を逐次読み込む | `[System.IO.StreamReader]` | `[System.IO.StreamReader]::new($Path, [System.Text.UTF8Encoding]::new($false))` |
| 文字列で全体を書き込む | `[System.IO.File]::WriteAllText` | `[System.IO.File]::WriteAllText($Path, $content, [System.Text.UTF8Encoding]::new($false))` |
| 行の配列で全体を書き込む | `[System.IO.File]::WriteAllLines` | `[System.IO.File]::WriteAllLines($Path, $lines, [System.Text.UTF8Encoding]::new($false))` |
| 文字列を追記する | `[System.IO.File]::AppendAllText` | `[System.IO.File]::AppendAllText($Path, $content, [System.Text.UTF8Encoding]::new($false))` |
| 行を追記する | `[System.IO.File]::AppendAllLines` | `[System.IO.File]::AppendAllLines($Path, $lines, [System.Text.UTF8Encoding]::new($false))` |
| 内容を逐次書き込む | `[System.IO.StreamWriter]` | `[System.IO.StreamWriter]::new($Path, $false, [System.Text.UTF8Encoding]::new($false))` |

### 14.3 PowerShellデータファイル

`.psd1`は`Import-PowerShellDataFile`で読み込む。読み込んだ結果に対して、`Hashtable`など想定する型であること、必要なキーがすべて存在すること、各値が想定する形式であることを検証し、すべての検証が成功してから状態を変更する。

### 14.4 アーカイブの展開

ZIPアーカイブの展開には`Expand-Archive`を使用せず、`[System.IO.Compression.ZipFile]`を使用する。

アーカイブの展開は、[表27](#table-27)による。

<a id="table-27"></a>表27−アーカイブの展開

| 問題 | 内容 |
| --- | --- |
| 処理速度 | 内部オーバーヘッドや進捗表示の影響で、ファイルサイズの大きいZIPの解凍に時間がかかる。 |
| 非ASCIIファイル名の文字化け | 文字コードを指定するパラメーターがないため、解凍すると非ASCIIファイル名が文字化けする可能性がある。 |

```powershell
Add-Type -AssemblyName System.IO.Compression.FileSystem

[System.IO.Compression.ZipFile]::ExtractToDirectory($ZipPath, $DestinationPath)
```

## 15 通信

### 15.1 Web要求

#### 15.1.1 Web要求の要点

Windows PowerShell 5.1のWeb処理は、用途によって使用するコマンド又はライブラリを分ける。

Web要求の要点は、[表28](#table-28)による。

<a id="table-28"></a>表28−Web要求の要点

| 用途 | 使用するもの |
| --- | --- |
| HTTPのステータス、ヘッダー、本文を扱う | `System.Net.Http.HttpClient` |
| ファイルをダウンロードする | `System.Net.Http.HttpClient` |
| 追加ライブラリなしでHTMLを解析する | `Invoke-WebRequest` |

#### 15.1.2 Invoke-RestMethod

REST APIへ要求を送り、構造化された応答をPowerShellオブジェクトとして扱う場合に使用する。

HTTPステータス、ヘッダー、本文そのものを扱う場合や、ファイルをダウンロードする場合は`HttpClient`を使用する。

#### 15.1.3 Invoke-WebRequest

追加ライブラリを使用せずにHTML要素を解析する場合は、`Invoke-WebRequest`を使用する。

Windows PowerShell 5.1では、既定のDOM解析がInternet Explorerのコンポーネントに依存する。

Internet Explorerを利用できない環境では、`-UseBasicParsing`を指定する。`-UseBasicParsing`を指定した場合はDOM解析を行わないため、HTML要素を解析できない。

Windows PowerShell 5.1では、`Invoke-WebRequest`によるファイルのダウンロードが進捗表示によって大幅に遅くなる場合があるため、プロセス全体の進捗表示設定を変更するより、コマンド個別に制御する。PowerShell 7.4以降では`ProgressAction`が共通パラメーターとして利用可能であるため、影響範囲を正確に限定できる。

```powershell
Invoke-WebRequest `
    -UseBasicParsing `
    -Uri $Uri `
    -OutFile $Path `
    -ProgressAction SilentlyContinue
```

Windows PowerShell 5.1では`ProgressAction`が利用できないため、プロセスの進捗表示設定を一時的に変更する場合は、狭い範囲に限定する。

```powershell
$previousProgressPreference = $ProgressPreference
$ProgressPreference = 'SilentlyContinue'
try {
    Invoke-WebRequest -UseBasicParsing -Uri $Uri -OutFile $Path
}
finally {
    $ProgressPreference = $previousProgressPreference
}
```

#### 15.1.4 System.Net.Http.HttpClient

HTTPステータス、ヘッダー、本文、バイナリデータ、ストリームを扱う場合に使用する。Web要求の第一選択とし、使用前に`System.Net.Http`を明示的に読み込む。JSONは`ConvertFrom-Json`、XMLは`[xml]`でPowerShellオブジェクトへ変換する。HTML本文はサードパーティーライブラリ`AngleSharp`で解析する。

要求ごとに`HttpClient`を生成して破棄すると、高頻度の要求では接続の生成と破棄が繰り返され、利用可能なソケットが不足して`SocketException`が発生する場合がある。`HttpClient`は要求ごとに生成せず、モジュール内で再利用する。

```powershell
Add-Type -AssemblyName System.Net.Http

if ($null -eq $script:HttpClient) {
    $script:HttpClient = [System.Net.Http.HttpClient]::new()
}

$content = $script:HttpClient.GetByteArrayAsync($Uri).GetAwaiter().GetResult()
[System.IO.File]::WriteAllBytes($Path, $content)
```

大きなファイルをダウンロードする場合は、`HttpCompletionOption.ResponseHeadersRead`とストリームを使用し、レスポンス全体をメモリへ読み込まない。

### 15.2 TLS

Windows PowerShell 5.1では、TLS 1.2が既定で使用されず、TLS 1.2以上を要求するHTTPS接続で失敗する場合がある。

恒久対応では、管理者権限で.NET Framework 4.xの`SystemDefaultTlsVersions`と`SchUseStrongCrypto`を有効にし、OSがTLSバージョンを選択できるようにする。設定後は、対象のPowerShellプロセスを再起動する。

```powershell
$paths = @(
    'HKLM:\SOFTWARE\Microsoft\.NETFramework\v4.0.30319'
    'HKLM:\SOFTWARE\WOW6432Node\Microsoft\.NETFramework\v4.0.30319'
)

foreach ($path in $paths) {
    New-ItemProperty -Path $path -Name 'SystemDefaultTlsVersions' -Value 1 -PropertyType DWord -Force | Out-Null
    New-ItemProperty -Path $path -Name 'SchUseStrongCrypto' -Value 1 -PropertyType DWord -Force | Out-Null
}
```

恒久設定を変更できない場合は、現在のPowerShellプロセスでTLS 1.2を一時的に有効にする。

```powershell
[System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor [System.Net.SecurityProtocolType]::Tls12
```

## 16 コードスタイル

### 16.1 変数スコープ

変数スコープは、[表29](#table-29)による。

<a id="table-29"></a>表29−変数スコープ

| 状態 | スコープ |
| --- | --- |
| モジュール内部で共有 | `$script:` |
| 利用者のセッション全体 | モジュール内部状態として保持しない。 |

### 16.2 レイアウト

レイアウトは、[表30](#table-30)による。

<a id="table-30"></a>表30−レイアウト

| 項目 | 規則 |
| --- | --- |
| インデント | 半角スペース4文字とする。 |
| 波括弧 | 開始波括弧は宣言、制御文と同じ行に置く。 |
| キーワードと演算子 | `if`、`foreach`、`function`などのキーワードと、`-eq`、`-and`などの演算子は小文字で記述する。 |

### 16.3 改行

1行で読みやすいコードは1行で記述する。複数行のパイプラインはパイプ演算子の後で改行し、後続のコマンドをインデントする。

```powershell
Get-Process |
    Where-Object { $_.CPU -gt 100 } |
    Sort-Object -Property CPU -Descending |
    Select-Object -First 10
```

行継続のためにバッククォートを使用しない。

パイプ(`|`)や二項演算子(`+`、`-eq`など)の後、配列のコンマ(`,`)の後、又は`[`、`{`、`(`の開始文字の後で改行する。

### 16.4 コマンド名

PowerShellのコマンド名は、定義された大文字・小文字に合わせて完全な名前で記述する。エイリアスは使用しない。

### 16.5 動的コード実行

`Invoke-Expression`を使用せず、外部から取得した値をコードとして実行しない。

### 16.6 .NETオブジェクト生成

.NET型のインスタンスを直接生成できる場合は`[Type]::new(...)`を使用し、`New-Object`は使用しない。

### 16.7 引数指定

PowerShellのコマンド呼び出しでは位置引数に依存せず、パラメーター名を明示する。

複数のパラメーターをまとめることでコマンド呼び出しが読みやすくなる場合はスプラッティングを使用する。

```powershell
$params = @{
    LiteralPath = $Path
    ErrorAction = 'Stop'
}

Get-Content @params
```

### 16.8 比較

`$null`を比較する場合は`$null`を左辺に置く。

### 16.9 出力の破棄

コマンドの出力を意図的に破棄する場合は、`$null`への代入ではなく`Out-Null`を使用する。

```powershell
Get-ChildItem -Path $Path | Out-Null
```

## 17 ヘルプ

### 17.1 共通の規則

公開関数のヘルプは、`Get-Help`で表示できるようにする。

ヘルプを一つの言語だけで提供する場合は、コメントベースのヘルプで記述する（[17.2](#172-一つの言語で提供する場合)参照）。複数の言語で提供する場合は、PlatyPSのMarkdownで記述する（[17.3](#173-複数の言語で提供する場合)参照）。複数の言語でヘルプを提供するには、XMLのヘルプファイルが必要である。

コピーして実行するコード例には、プロンプト文字列を含めない。

Markdownでは、実行するコードと実行結果を別々のコードブロックに記載する。

ヘルプは、[表31](#table-31)による。コメントベースのヘルプではキーワード（例：`.SYNOPSIS`）で、Markdownのヘルプでは見出し（例：`## SYNOPSIS`）で、各セクションを記述する。

<a id="table-31"></a>表31−ヘルプ

| セクション | 規則 |
| --- | --- |
| `SYNOPSIS` | 必須。コマンドの目的を記述する。 |
| `DESCRIPTION` | 必須。動作、重要な条件、状態変更などを記述する。 |
| `PARAMETER` | 全ての公開パラメーターについて、その意味を記述する。 |
| `EXAMPLE` | 一つ以上記述する。各例には、コードを一つだけ含め、その後に説明を記述する。Markdownのヘルプでは、コードをコードブロックに記載する。 |
| `INPUTS` | パイプライン入力がある場合に、受け取る型を記述する。 |
| `OUTPUTS` | 出力がある場合に、出力する型を記述する。 |

### 17.2 一つの言語で提供する場合

公開関数には、コメントベースのヘルプを記述する。

### 17.3 複数の言語で提供する場合

公開関数のヘルプは、PlatyPSのMarkdownで記述し、ビルドでXMLのヘルプファイルに変換して配布する。コメントベースのヘルプはXMLのヘルプファイルより優先されるため、公開関数には、コメントベースのヘルプを記述しない。一つの言語で提供していたヘルプを複数の言語にする場合は、コメントベースのヘルプを削除し、Markdownに移す。

英語のヘルプは必須とする。ほかの言語のヘルプは、言語ごとにファイルを追加する。

Markdownのヘルプは、`docs/reference/commands/`に1コマンド1ファイルで配置する。英語のファイル名は`<CommandName>.md`とし、ほかの言語のファイル名は`<CommandName>.<言語コード>.md`（例：`<CommandName>.ja.md`）とする。言語コードは、カルチャー名の言語の部分（例：`ja-JP`の`ja`）とする。同じ言語の複数のカルチャーでヘルプを提供する場合は、言語コードの代わりにカルチャー名を使う（例：`<CommandName>.pt-BR.md`）。ファイルの先頭のメタデータの`Locale`には、そのファイルのカルチャー名（例：`en-US`、`ja-JP`）を記載する。

構文とパラメーターの属性は、ビルドしたモジュールから生成し、手で編集しない。公開関数を追加した場合は、`New-MarkdownCommandHelp`で英語のファイルを作成する。ほかの言語のファイルは、英語のファイルを複製し、`Locale`と説明の文章を書き換えて作成する。公開関数のパラメーターを追加、変更又は削除した場合は、全ての言語のファイルを`Update-MarkdownCommandHelp`で更新する。`Update-MarkdownCommandHelp`は、記述した説明を残して、構文とパラメーターを更新する。

言語ごとに異なるのは、説明の文章及び例の見出しだけとする。例のコード、入力と出力の型及び関連リンクは、全ての言語で一致させる。

ビルドでは、言語ごとに`Import-MarkdownCommandHelp`でMarkdownを読み込み、`Export-MamlCommandHelp`で`output/<ModuleName>/<カルチャー名>/<ModuleName>-help.xml`を生成する。`Get-Help`は、モジュールディレクトリの言語別のサブディレクトリからヘルプファイルを探すため、利用者のUIカルチャーに応じた言語のヘルプを表示する。

Microsoft.PowerShell.PlatyPS 1.0.4の`Export-MamlCommandHelp`は、コードブロックを含む例の全体を、XMLのヘルプファイルの例の説明（`maml:introduction`）に書き出す。`Get-Help`は、例のコードを`dev:code`から、コードの後の説明を`dev:remarks`から表示し、一つの例に一つのコードだけを持つ。そのため、XMLのヘルプファイルを生成した後、各例のコードブロックの内容を`dev:code`に、その後の説明を`dev:remarks`に移す。

また、`Export-MamlCommandHelp`は、`HelpUri`が空の場合も、URIのない“Online Version”の関連リンクを書き出す。このリンクは、XMLのヘルプファイルから削除する。

## 18 自動フォーマット

コードフォーマットには`Invoke-Formatter`を使用し、リポジトリ直下の`PSScriptFormatterSettings.psd1`を使用する。

```powershell
@{
    IncludeRules = @(
        'PSPlaceOpenBrace'
        'PSPlaceCloseBrace'
        'PSUseConsistentWhitespace'
        'PSUseConsistentIndentation'
    )

    Rules = @{
        PSPlaceOpenBrace = @{
            Enable = $true
            OnSameLine = $true
            NewLineAfter = $true
            IgnoreOneLineBlock = $true
        }

        PSPlaceCloseBrace = @{
            Enable = $true
            NewLineAfter = $false
            IgnoreOneLineBlock = $true
            NoEmptyLineBefore = $true
        }

        PSUseConsistentIndentation = @{
            Enable = $true
            Kind = 'space'
            IndentationSize = 4
            PipelineIndentation = 'IncreaseIndentationForFirstPipeline'
        }

        PSUseConsistentWhitespace = @{
            Enable = $true
            CheckInnerBrace = $true
            CheckOpenBrace = $true
            CheckOpenParen = $true
            CheckOperator = $true
            CheckPipe = $true
            CheckPipeForRedundantWhitespace = $false
            CheckSeparator = $true
            CheckParameter = $false
            IgnoreAssignmentOperatorInsideHashTable = $true
        }
    }
}
```

## 19 構文チェック

PowerShellコードの構文チェックには`System.Management.Automation.Language.Parser`を使用し、各メソッドの解析エラー件数が0件であることを確認する。

構文チェックは、[表32](#table-32)による。

<a id="table-32"></a>表32−構文チェック

| 対象 | メソッド |
| --- | --- |
| ファイル | `[System.Management.Automation.Language.Parser]::ParseFile()` |
| 文字列 | `[System.Management.Automation.Language.Parser]::ParseInput()` |

## 20 静的解析

PowerShellコードの静的解析で使用するツールと検査対象を次の表に示す。

静的解析は、[表33](#table-33)による。

<a id="table-33"></a>表33−静的解析

| 目的 | 対象 | ツール |
| --- | --- | --- |
| 構文エラーを含む、コードの実際の又は潜在的な欠陥を検出する。 | 製品コード、テストコード及び設定スクリプト。 | `System.Management.Automation.Language.Parser`の`ParseFile()`又は`ParseInput()`<!-- EV-001 --> |
| コードの実際の又は潜在的な欠陥を検出し、コーディング標準への準拠を検証する。 | 製品コード及びテストコードの、承認されていない動詞、エイリアス、危険な構文、未使用要素など。 | PSScriptAnalyzerの`Invoke-ScriptAnalyzer`と`PSScriptAnalyzerSettings.psd1`<!-- EV-001、EV-002 --> |
| 構造的に複雑度が高い部分を検出し、保守性を向上させる。 | PowerShellの関数の複雑度及びネストの深さ。 | PSCodeHealthの`Invoke-PSCodeHealth`と`Test-PSCodeHealthCompliance`<!-- EV-003、EV-004 --> |
| インデントなどの書式に関するコーディング標準への準拠を検証し、可読性を上げる。 | フォーマット対象のPowerShellファイル。 | PSScriptAnalyzerの`Invoke-Formatter`<!-- EV-002、EV-005 --> |

次の設定例は、PSScriptAnalyzerで検査する重大度と除外ルールを指定する。

```powershell
@{
    Severity = @(
        'Error'
        'Warning'
    )

    IncludeDefaultRules = $true

    ExcludeRules = @(
        'PSUseBOMForUnicodeEncodedFile'
    )

}
```

## 21 テスト

### 21.1 テストの要点

テストにはPesterを使用する。ユニットテスト、統合テスト及びtidyは、ビルド済みの`output/<ModuleName>/<ModuleName>.psd1`をインポートして実施する。

状態変更を行う公開関数では、ユニットテスト又は統合テストの該当箇所で`-WhatIf`によって状態変更が実行されないことを確認する。

### 21.2 テスト専用C#プロジェクト

PowerShellコマンドの振る舞いを置き換える場合は、Pesterの`Mock`を使用する。.NETの基底クラスやインターフェースを実装するテスト用代替実装（Test Double）、又は外部プロセスとして実行するテスト用プログラムが必要な場合だけ、テスト専用C#プロジェクトを作成する。

`run.ps1 test <TestType>`は、対象テストが必要とするC#プロジェクトをテスト実行前にビルドする。テストを実行する各PowerShellプロセスが読み込めるターゲットフレームワークを指定し、DLLを`artifacts/bin/<ProjectName>/<TargetFramework>/`から読み込む。

### 21.3 ユニットテスト

入力、出力、分岐、検証、パラメーターセット、パイプライン、エラー経路、内部ロジックを検証する。外部依存のうち、実行が遅い依存先、結果が安定しない依存先、及び構築が難しい依存先は、[テストガイドライン](../software/testing-guidelines.md)の[7.2](../software/testing-guidelines.md#72-実物を優先し代わりはテストの目的で選ぶ)により、`Mock`などで置き換える。

内部関数は、[テストガイドライン](../software/testing-guidelines.md)の[6.2](../software/testing-guidelines.md#62-private関数は公開されたapiを通して検証する)により、公開関数を通して検証する。公開関数を通すと準備が過大になる場合に限り、`InModuleScope`などを使用してビルド済みモジュールのスコープ内から内部関数を検証してもよい。

### 21.4 統合テスト

ファイルシステム、レジストリ、サービス、Windows API、外部実行ファイル、外部モジュールとの連携を検証する。Windows API呼び出しが実際に成功することは、統合テストで検証する。

### 21.5 tidy

tidyの役割は、[テストガイドライン](../software/testing-guidelines.md)の[8章 tidy](../software/testing-guidelines.md#8-tidy)による。

tidyでは、ビルド済みマニフェスト、公開関数のHelp及び配布モジュールの構成を検査する。

tidyは、[表34](#table-34)による。

<a id="table-34"></a>表34−tidy

| 項目 | 検証 |
| --- | --- |
| マニフェスト | ビルド済みの`output/<ModuleName>/<ModuleName>.psd1`に対して`Test-ModuleManifest`を実行し、成功することを確認する。 |
| Help | 全ての公開関数について、提供する全ての言語で、必要なHelpが`Get-Help`で表示される。例のコードが`Get-Help`の例のコードとして表示される。複数の言語でヘルプを提供する場合は、URIのない“Online Version”の関連リンクがなく、Markdownのヘルプの構文とパラメーターが、ビルドしたモジュールと一致する。 |

C#アセンブリを配布するモジュールのtidyは、[表35](#table-35)による。

<a id="table-35"></a>表35−C#アセンブリを配布するモジュールのtidy

| 項目 | 検証 |
| --- | --- |
| DLL配置 | `RequiredAssemblies`が参照するDLLが配布モジュール内に存在する。 |
| モジュール読み込み | ビルド済みマニフェストをインポートできる。 |
| 型の読み込み | モジュールのインポート後に、DLLが公開する代表的な型を解決できる。 |
| DLLの読み込み元 | 読み込まれたアセンブリの実体が配布モジュール内のDLLである。 |
| 実行時依存関係 | DLLが必要とする依存アセンブリを解決できる。 |
| テスト成果物 | テスト専用DLLが配布モジュールへ混入していない。 |

### 21.6 変更ごとのCIから除くテスト

変更ごとのCIで実行するテストの選び方は、[テストガイドライン](../software/testing-guidelines.md)の[9章](../software/testing-guidelines.md#9-テストの実行時間及び実行頻度)による。

外部のネットワーク又はサービスに接続するテスト、実行時間の長いテスト、結果が安定しないテスト、及び管理者権限などの特定の環境を必要とするテストには、Pesterのタグを付ける。`run.ps1 test <TestType>`は、これらのタグを付けたテストを既定ではPesterの`Filter.ExcludeTag`で除外し、タグを指定した場合だけ実行する。

除外したテストは、GitHub Actionsの`schedule`又は`workflow_dispatch`で実行するワークフロー、リリース前の手順などで実行し、どこからも実行されないテストを残さない。

## 22 CI

GitHub Actionsを使用する場合は、Windowsランナーで`powershell.exe -ExecutionPolicy Bypass -File .\run.ps1 ci`を実行する。

C#プロジェクトを含む場合は、`run.ps1 ci`の前にWindowsランナーへ.NET SDKを導入し、`global.json`などで固定したバージョンをローカル開発と共通で使用する。CI本体へ個別のビルド手順を重複して記述しない。

`run.ps1`は処理をサブコマンド単位で実行できるようにする。引数を指定しない場合は、利用可能なサブコマンドと使用方法を表示する。

CIは、[表36](#table-36)による。

<a id="table-36"></a>表36−CI

| サブコマンド | 処理 |
| --- | --- |
| `.\run.ps1 format` | `Invoke-Formatter`と`PSScriptFormatterSettings.psd1`を使用してソースを整形する。 |
| `.\run.ps1 analyze` | `Invoke-ScriptAnalyzer`と`PSScriptAnalyzerSettings.psd1`を使用して静的解析する。 |
| `.\run.ps1 build` | `src/<ModuleName>/build.psd1`を使用してModuleBuilderの`Build-Module`を実行し、配布モジュールと実行時C#アセンブリを生成する。 |
| `.\run.ps1 test unit` | ユニットテストを実行する。必要な配布成果物とテスト専用C#アセンブリは、テスト実行前に生成する。 |
| `.\run.ps1 test integration` | 統合テストを実行する。必要な配布成果物とテスト専用C#アセンブリは、テスト実行前に生成する。 |
| `.\run.ps1 test tidy` | tidyを実行する。必要な配布成果物とテスト専用C#アセンブリは、テスト実行前に生成する。 |
| `.\run.ps1 test all` | ユニットテスト、統合テスト及びtidyを実行する。必要な配布成果物とテスト専用C#アセンブリは、テスト実行前に生成する。 |
| `.\run.ps1 ci` | CIの一連の検証を実行する。 |

`.\run.ps1 ci`では次の順に検証する。

CIは、[表37](#table-37)による。

<a id="table-37"></a>表37−CI

| 順序 | 処理 |
| --- | --- |
| 1 | ソースのファイル構成と、拡張子ごとのエンコーディング、BOM、改行コード、ASCII-only規則を検査する。PowerShellソースに対して、Windows PowerShell 5.1パーサー、フォーマット、静的解析を検査する。 |
| 2 | `.\run.ps1 build`と同じ処理でモジュールと実行時C#アセンブリを生成する。配布する`.ps1`、`.psm1`、`.psd1`、`.ps1xml`をUTF-8（BOMなし）かつLFへ変換する。 |
| 3 | 生成物をWindows PowerShell 5.1のパーサーで検査し、エンコーディング、BOM、改行コード、ASCII-only、マニフェストを検査する。マニフェストが参照するファイルがすべて存在することを確認し、新しいWindows PowerShell 5.1プロセスで`output/<ModuleName>/<ModuleName>.psd1`をインポートする。 |
| 4 | 必要なテスト専用C#アセンブリを生成し、`.\run.ps1 test all`と同じテストを実行する。[21.6](#216-変更ごとのciから除くテスト)で既定の実行から除外したテストは実行しない。 |
| 5 | `output/<ModuleName>/<ModuleName>.psd1`と`output/<ModuleName>/<ModuleName>.psm1`の存在を確認する。検査対象は実際の配布構成から取得し、`data/`、`formats/`、`types/`の実行時ファイルを含める。 |

## 23 PowerShell Gallery

### 23.1 PowerShell Galleryの要点

PowerShell Galleryは、モジュールを検索、取得、公開するリポジトリとして使用する。各操作には`Microsoft.PowerShell.PSResourceGet`を使用する。

### 23.2 検索

モジュールを検索する場合は`Find-PSResource`を使用する。

```powershell
Find-PSResource -Name 'ModuleName' -Repository PSGallery
```

### 23.3 インストール

モジュールをインストールする場合は`Install-PSResource`を使用する。

```powershell
Install-PSResource -Name 'ModuleName' -Scope CurrentUser -Repository PSGallery
```

### 23.4 公開

ビルド済みの`output/<ModuleName>/`を公開対象にする。

```powershell
$apiKey = '<ApiKey>'

Publish-PSResource -Path './output/<ModuleName>' -ApiKey $apiKey -Repository PSGallery
```

## 参考文献

| 本書の章 | 参考文献 | 概要 |
| --- | --- | --- |
| 2章<br>5章 | [about_PowerShell_Editions - PowerShell \| Microsoft Learn](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_powershell_editions?view=powershell-5.1) | PowerShellのエディションの違いを示す。 |
| 2章<br>18章<br>20章<br>22章 | [PSScriptAnalyzer module - PowerShell \| Microsoft Learn](https://learn.microsoft.com/en-us/powershell/utility-modules/psscriptanalyzer/overview?view=ps-modules) | コードを検査するモジュールの使い方を示す。 |
| 2章<br>21章<br>22章 | [Quick Start \| Pester](https://pester.dev/docs/v5/quick-start) | テストフレームワークの使い方を示す。 |
| 2章<br>3章<br>6章 | [ModuleBuilder](https://github.com/PoshCode/ModuleBuilder) | ソースを単一のスクリプトモジュールへ統合するビルドの方法を示す。 |
| 2章<br>3章<br>6章<br>13章 | [.NET SDK overview - .NET \| Microsoft Learn](https://learn.microsoft.com/en-us/dotnet/core/sdk) | C#プロジェクトのビルドに使用するSDKの構成を示す。 |
| 3章<br>5章 | [Understanding a Windows PowerShell Module - PowerShell \| Microsoft Learn](https://learn.microsoft.com/en-us/powershell/scripting/developer/module/understanding-a-windows-powershell-module?view=powershell-5.1) | モジュールの仕組みを示す。 |
| 3章<br>13章 | [MSBuild project file schema reference - Visual Studio (Windows) \| Microsoft Learn](https://learn.microsoft.com/en-us/visualstudio/msbuild/msbuild-project-file-schema-reference?view=vs-2022) | `.csproj`の記述形式を定義する。 |
| 3章<br>6章 | [Artifacts output layout - .NET \| Microsoft Learn](https://learn.microsoft.com/en-us/dotnet/core/sdk/artifacts-output) | ビルド成果物を`artifacts/`へ出力するレイアウトを示す。 |
| 6章<br>21章 | [PSReadLine.build.ps1 - PowerShell/PSReadLine](https://github.com/PowerShell/PSReadLine/blob/master/PSReadLine.build.ps1) | ビルドスクリプトの実装例を示す。 |
| 22章 | [setup-dotnet - GitHub Actions](https://github.com/actions/setup-dotnet) | GitHub Actionsのランナーへ.NET SDKを導入する方法を示す。 |
| 4章<br>13章<br>14章 | [about_Character_Encoding - PowerShell \| Microsoft Learn](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_character_encoding?view=powershell-5.1) | PowerShellが使用する文字コードを示す。 |
| 14章 | [Import-PowerShellDataFile (Microsoft.PowerShell.Utility) - PowerShell \| Microsoft Learn](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/import-powershelldatafile?view=powershell-5.1) | `.psd1`をハッシュテーブルとして読み込む方法を示す。 |
| 5章<br>23章 | [about_Module_Manifests - PowerShell \| Microsoft Learn](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_module_manifests?view=powershell-5.1) | マニフェストの項目を定義する。 |
| 5章 | [New-ModuleManifest (Microsoft.PowerShell.Core) - PowerShell \| Microsoft Learn](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/new-modulemanifest?view=powershell-5.1) | マニフェストを生成するコマンドのパラメーターを示す。 |
| 7章 | [Get-Verb (Microsoft.PowerShell.Core) - PowerShell \| Microsoft Learn](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/get-verb?view=powershell-5.1) | 承認済みの動詞を示す。 |
| 7章 | [Strongly Encouraged Development Guidelines - PowerShell \| Microsoft Learn](https://learn.microsoft.com/en-us/powershell/scripting/developer/cmdlet/strongly-encouraged-development-guidelines?view=powershell-5.1) | コマンドの設計で推奨される事項を示す。 |
| 8章<br>9章 | [about_Functions_Advanced_Parameters - PowerShell \| Microsoft Learn](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_functions_advanced_parameters?view=powershell-5.1) | パラメーターの宣言方法を示す。 |
| 8章 | [about_Functions_Advanced - PowerShell \| Microsoft Learn](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_functions_advanced?view=powershell-5.1) | `[CmdletBinding()]`を使用した高度な関数の仕組みを示す。 |
| 8章 | [about_Functions_OutputTypeAttribute - PowerShell \| Microsoft Learn](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_functions_outputtypeattribute?view=powershell-5.1) | `[OutputType()]`の使い方を示す。 |
| 8章<br>10章 | [Everything you wanted to know about PSCustomObject - PowerShell \| Microsoft Learn](https://learn.microsoft.com/en-us/powershell/scripting/learn/deep-dives/everything-about-pscustomobject?view=powershell-5.1) | `[PSCustomObject]`の使い方を示す。 |
| 8章 | [ProxyCommand.Create Method (System.Management.Automation) \| Microsoft Learn](https://learn.microsoft.com/en-us/dotnet/api/system.management.automation.proxycommand.create?view=powershellsdk-7.4.0) | 既存のコマンドと同じパラメーターを持つ関数のひな形を生成する方法を示す。 |
| 9章<br>10章 | [about_Pipelines - PowerShell \| Microsoft Learn](https://learn.microsoft.com/en-gb/powershell/module/microsoft.powershell.core/about/about_pipelines?view=powershell-5.1) | パイプラインの処理順序を示す。 |
| 10章<br>11章 | [about_Output_Streams - PowerShell \| Microsoft Learn](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_output_streams?view=powershell-5.1) | PowerShellの出力ストリームを定義する。 |
| 10章 | [about_Return - PowerShell \| Microsoft Learn](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_return?view=powershell-5.1) | `return`の動作を示す。 |
| 10章 | [about_Format.ps1xml - PowerShell \| Microsoft Learn](https://learn.microsoft.com/en-sg/powershell/module/microsoft.powershell.core/about/about_format.ps1xml?view=powershell-5.1) | 表示形式を定義するファイルの記述方法を示す。 |
| 11章 | [about_Error_Handling - PowerShell \| Microsoft Learn](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_error_handling?view=powershell-5.1) | PowerShellのエラー処理を示す。 |
| 11章 | [about_Throw - PowerShell \| Microsoft Learn](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_throw?view=powershell-5.1) | `catch`内の引数のない`throw`が現在のエラーを再送出することを示す。 |
| 11章 | [Exception.InnerException Property (System) \| Microsoft Learn](https://learn.microsoft.com/en-us/dotnet/api/system.exception.innerexception?view=netframework-4.8.1) | 新しい例外に元の例外を原因として保持する方法を示す。 |
| 12章 | [Everything you wanted to know about ShouldProcess - PowerShell \| Microsoft Learn](https://learn.microsoft.com/en-us/powershell/scripting/learn/deep-dives/everything-about-shouldprocess?view=powershell-5.1) | `SupportsShouldProcess`の動作を示す。 |
| 13章 | [about_Automatic_Variables - PowerShell \| Microsoft Learn](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_automatic_variables?view=powershell-5.1) | 自動変数を定義する。 |
| 13章 | [Start-Process (Microsoft.PowerShell.Management) - PowerShell \| Microsoft Learn](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/start-process?view=powershell-5.1) | `Start-Process`の動作を示す。 |
| 13章 | [about_Parsing - PowerShell \| Microsoft Learn](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_parsing?view=powershell-5.1) | ネイティブコマンドへの引数の渡し方を示す。 |
| 13章 | [about_Redirection - PowerShell \| Microsoft Learn](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_redirection?view=powershell-5.1) | ストリームのリダイレクトを定義する。 |
| 13章 | [CommandLineToArgvW function (shellapi.h) - Win32 apps \| Microsoft Learn](https://learn.microsoft.com/en-us/windows/win32/api/shellapi/nf-shellapi-commandlinetoargvw) | Windowsで広く使われるコマンドライン引数の解析規則を示す。 |
| 13章 | [cmd \| Microsoft Learn](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/cmd) | `cmd.exe`の構文規則を示す。 |
| 13章 | [ProcessStartInfo.UseShellExecute Property (System.Diagnostics) \| Microsoft Learn](https://learn.microsoft.com/en-us/dotnet/api/system.diagnostics.processstartinfo.useshellexecute?view=netframework-4.8.1) | `UseShellExecute`プロパティの既定値及び用途を示す。 |
| 13章 | [ProcessStartInfo.WorkingDirectory Property (System.Diagnostics) \| Microsoft Learn](https://learn.microsoft.com/en-us/dotnet/api/system.diagnostics.processstartinfo.workingdirectory?view=netframework-4.8.1) | `UseShellExecute`の値による作業ディレクトリの意味の違いを示す。 |
| 13章 | [ProcessStartInfo.RedirectStandardOutput Property (System.Diagnostics) \| Microsoft Learn](https://learn.microsoft.com/en-us/dotnet/api/system.diagnostics.processstartinfo.redirectstandardoutput?view=netframework-4.8.1) | 標準出力と標準エラーを同時に読み取る際のデッドロックを説明する。 |
| 13章 | [about_Preference_Variables - PowerShell \| Microsoft Learn](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_preference_variables?view=powershell-5.1) | プリファレンス変数を定義する。 |
| 13章 | [Add-Type (Microsoft.PowerShell.Utility) - PowerShell \| Microsoft Learn](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/add-type?view=powershell-5.1) | アセンブリを読み込む方法を示す。 |
| 14章 | [about_Path_Syntax - PowerShell \| Microsoft Learn](https://learn.microsoft.com/en-gb/powershell/module/microsoft.powershell.core/about/about_path_syntax?view=powershell-5.1) | `-Path`と`-LiteralPath`が解釈するパスの違いを示す。 |
| 15章 | [Invoke-RestMethod (Microsoft.PowerShell.Utility) - PowerShell \| Microsoft Learn](https://learn.microsoft.com/en-us/powershell/module/Microsoft.PowerShell.Utility/invoke-restmethod?view=powershell-5.1) | REST APIの応答をオブジェクトへ変換するコマンドのパラメーターを示す。 |
| 15章 | [Invoke-WebRequest (Microsoft.PowerShell.Utility) - PowerShell \| Microsoft Learn](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/invoke-webrequest?view=powershell-5.1) | `Invoke-WebRequest`の動作を示す。 |
| 15章 | [HttpClient Class (System.Net.Http) \| Microsoft Learn](https://learn.microsoft.com/en-us/dotnet/api/system.net.http.httpclient?view=netframework-4.8.1) | HTTP要求を送るクラスの使用方法を示す。 |
| 15章 | [HttpCompletionOption Enum (System.Net.Http) \| Microsoft Learn](https://learn.microsoft.com/en-us/dotnet/api/system.net.http.httpcompletionoption?view=netframework-4.8.1) | 応答ヘッダーだけを先に読み込む指定を定義する。 |
| 15章 | [Transport Layer Security (TLS) best practices with .NET Framework \| Microsoft Learn](https://learn.microsoft.com/en-us/dotnet/framework/network-programming/tls) | .NET FrameworkでTLSのバージョンを選択させる設定を示す。 |
| 15章 | [AngleSharp](https://github.com/AngleSharp/AngleSharp) | HTMLを解析するライブラリの使用方法を示す。 |
| 16章 | [about_Scopes - PowerShell \| Microsoft Learn](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_scopes?view=powershell-5.1) | 変数のスコープを定義する。 |
| 16章 | [about_Parsing - PowerShell \| Microsoft Learn](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.powershell.core/about/about_parsing?view=powershell-5.1) | バッククォートによる行継続を避ける理由を示す。 |
| 16章<br>17章 | [PowerShell ドキュメントのスタイル ガイド - PowerShell \| Microsoft Learn](https://learn.microsoft.com/ja-jp/powershell/scripting/community/contributing/powershell-style-guide?view=powershell-7.6) | PowerShellドキュメントに載せるコード例の書き方を定める。 |
| 16章 | [about_Splatting - PowerShell \| Microsoft Learn](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_splatting?view=powershell-5.1) | ハッシュテーブルでパラメーターをまとめて渡す方法を示す。 |
| 16章 | [about_Comparison_Operators - PowerShell \| Microsoft Learn](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_comparison_operators?view=powershell-5.1) | 比較演算子の動作を示す。 |
| 17章 | [about_Comment_Based_Help - PowerShell \| Microsoft Learn](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_comment_based_help?view=powershell-5.1) | コメントベースのヘルプの書き方、複数の言語でヘルプを提供するにはXMLのヘルプファイルが必要であること、及びモジュールの関数のXMLのヘルプファイルの名前と探索場所を示す。 |
| 17章 | [Writing Help for PowerShell Modules - PowerShell \| Microsoft Learn](https://learn.microsoft.com/en-us/powershell/scripting/developer/help/writing-help-for-windows-powershell-modules?view=powershell-7.6) | `Get-Help`がモジュールディレクトリの言語別のサブディレクトリからヘルプを探し、利用者の言語で表示することを示す。 |
| 2章<br>17章 | [PlatyPS overview - PowerShell \| Microsoft Learn](https://learn.microsoft.com/en-us/powershell/utility-modules/platyps/overview?view=ps-modules) | Markdownでヘルプを記述してXMLのヘルプファイルに変換する手順を示す。 |
| 17章 | [Microsoft.PowerShell.PlatyPS Module - PowerShell \| Microsoft Learn](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.platyps/?view=ps-modules) | `New-MarkdownCommandHelp`、`Update-MarkdownCommandHelp`、`Import-MarkdownCommandHelp`、`Export-MamlCommandHelp`などのコマンドを示す。 |
| 17章 | [Export-MamlCommandHelp doesn't handle fenced code blocks in examples · Issue #799 · PowerShell/platyPS](https://github.com/PowerShell/platyPS/issues/799) | `Export-MamlCommandHelp`が例の全体を`introduction`に書き出すこと、及び`Get-Help`の例が一つのコードしか持てないことを示す。 |
| 17章 | [Export-MamlCommandHelp omits the related link to the online content · Issue #788 · PowerShell/platyPS](https://github.com/PowerShell/platyPS/issues/788) | `HelpUri`が空の場合は、オンライン版の関連リンクを追加しないことを示す。 |
| 18章 | [Invoke-Formatter (PSScriptAnalyzer) - PowerShell \| Microsoft Learn](https://learn.microsoft.com/en-us/powershell/module/psscriptanalyzer/invoke-formatter?view=ps-modules) | 設定に従ってコードを整形するコマンドの使用方法を示す。 |
| 19章 | [Parser Class (System.Management.Automation.Language) \| Microsoft Learn](https://learn.microsoft.com/en-us/dotnet/api/system.management.automation.language.parser?view=powershellsdk-7.4.0) | PowerShellコードの構文を解析する方法を示す。 |
| 20章 | [Invoke-ScriptAnalyzer (PSScriptAnalyzer) - PowerShell \| Microsoft Learn](https://learn.microsoft.com/en-us/powershell/module/psscriptanalyzer/invoke-scriptanalyzer?view=ps-modules) | 静的解析を実行するコマンドの使い方を示す。 |
| 5章<br>20章 | [PSScriptAnalyzer rules and recommendations - PowerShell \| Microsoft Learn](https://learn.microsoft.com/en-us/powershell/utility-modules/psscriptanalyzer/rules-recommendations?view=ps-modules) | 静的解析の既定のルールを示す。 |
| 20章 | [PSCodeHealth](https://pscodehealth.readthedocs.io/en/latest/) | コードの品質指標を計測するモジュールの使用方法を示す。 |
| 21章 | [Unit Testing within Modules \| Pester](https://pester.dev/docs/usage/modules/) | `InModuleScope`でモジュール内部の関数を検証する方法を示す。 |
| 21章 | [Mocking with Pester \| Pester](https://pester.dev/docs/usage/mocking) | `Mock`の使い方を示す。 |
| 21章 | [Tags \| Pester](https://pester.dev/docs/usage/tags) | タグを使ってテストを実行から除外する方法を示す。 |
| 21章 | [Best practices for writing unit tests - .NET \| Microsoft Learn](https://learn.microsoft.com/en-us/dotnet/core/testing/unit-testing-best-practices) | Unit Testの設計で推奨される事項を示す。 |
| 21章 | [Test Double - Martin Fowler](https://martinfowler.com/bliki/TestDouble.html) | Test Doubleの種類を説明する。 |
| 22章 | [Workflow syntax for GitHub Actions - GitHub Docs](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax) | ワークフローファイルへ記述できる要素を定義する。 |
| 2章 | [Install a package manager for PowerShell - PowerShell \| Microsoft Learn](https://learn.microsoft.com/powershell/gallery/powershellget/update-powershell-51) | Windows PowerShell 5.1へPSResourceGetを導入する手順を示す。 |
| 2章<br>23章 | [Microsoft.PowerShell.PSResourceGet Module - PowerShell \| Microsoft Learn](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.psresourceget/?view=powershellget-3.x) | モジュールを管理するコマンドを示す。 |

<!--
根拠表

根拠IDは、本文の文末及び表の行末に記載したIDに対応する。

| 根拠ID | 資料 | 引用 |
| --- | --- | --- |
| EV-001 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 3.2 | 静的解析の目的は、コードやシステムアーキテクチャの実際の、または潜在的な欠陥を検出することと、それらの保守性を向上させることである。 |
| EV-002 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 3.2.3 | 静的解析は、コーディング標準やガイドラインへの準拠を検証するために使用する。非準拠のコードが特定された場合、保守性を向上するためにコードを更新することができる。これらの標準やガイドラインは、命名規則、コメント、インデント、モジュール化など、必要なコーディングや設計のプラクティスを記述している。 |
| EV-003 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 3.2.3 | コードやアーキテクチャの中で、構造的に複雑度が高い部分をハイライトする。 |
| EV-004 | [JSTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02](https://www.jstqb.jp/wordpress/wp-content/uploads/2026/06/ISTQB_CTAL-TTA_Syllabus_version2024.v4.0.J02.pdf) 3.2.1 | Thomas McCabe の理論[McCabe76]では，システムが複雑になればなるほど，保守が困難になり，欠陥が多く含まれるようになる。 |
| EV-005 | [JSTQB-SyllabusFoundation_VersionV40.J02](https://jstqb.jp/dl/JSTQB-SyllabusFoundation_VersionV40.J02.pdf) 3.1 | 静的解析は、主にコードの特定の欠陥を検出するために使用するが、保守性やセキュリティを評価するためにも使用する。スペルチェッカーや可読性を上げるツールも、静的解析ツールの一例である。 |
-->
