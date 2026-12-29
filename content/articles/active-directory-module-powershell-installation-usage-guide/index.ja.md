---
title: "PowerShellによるActive Directory管理"
date: 2023-07-25
toc: true
draft: false
description: "RSAT の導入と確認、Active Directory コマンドやドメイン接続の問題の切り分け、PowerShell の読み取り専用クエリによるアクセス確認の手順です。"
genre:
- テクノロジー
- Windows
- PowerShell
- Active Directory
- 管理
- スクリプティング
- IT
- 自動化
- Windows Server
- Microsoft
tags:
- PowerShell用Active Directoryモジュール
- PowerShellでActive Directoryモジュールをインポート
- Windows PowerShell用Active Directoryモジュール
- Active Directory PowerShellインストール
- Active Directory PowerShellをインストール
- Windows 10でPowerShellにActive Directoryモジュールをインストール
- Windows 10でActive Directory PowerShellモジュールをインストール
- Active Directory PowerShellモジュールを取得
- AD管理
- Windows Active Directory
- PowerShellコマンドレット
- AD情報を取得
- ADオブジェクトを作成
- ADオブジェクトを変更
- ADセキュリティを管理
- ADユーザー管理
- ADグループ管理
- AD OU管理
- PowerShellスクリプティング
- Windows Server管理
- Microsoft PowerShell
- ADタスクを自動化
- PowerShellモジュールのインストール
- AD管理ガイド
- Active Directory管理
- ADセキュリティ管理
- PowerShell自動化
- Active Directory PowerShellコマンド
- PowerShellコマンドレットリファレンス
cover: /img/cover/active-directory-module-powershell-installation-usage-guide.webp
coverAlt: カラフルなコマンドレットが表示されたPowerShellコンソールのコンピュータ画面のイラスト。ユーザーアカウントやグループを抽象的に表現したものに囲まれ、暗い背景に配置されています。
coverCaption: PowerShellでActive Directory管理の力を解き放つ。
lastmod: 2026-12-29
---

```console
Get-ADUser : The term 'Get-ADUser' is not recognized ...
Import-Module : The specified module 'ActiveDirectory' was not loaded because no valid module file was found ...
```

最初のエラー は、PowerShellがコマンドを見つけられないというエラーです。モジュール、シェル、ドメイン接続の順に確認します。 インポートのエラーは、現在のシェルで有効なモジュールファイルが見つからなかったことを示します。

## PowerShell用Active Directoryモジュールのインストール

コマンドレットを使う端末で、まず Windows PowerShell 5.1（`powershell.exe`）を開きます。モジュール一覧が空なら、RSATのコンポーネントが未導入か、このシェルのモジュール検索パスにありません。

```powershell
Get-Module -ListAvailable -Name ActiveDirectory
```

### Windows 10およびWindows 11 - PowerShell

対応する Windows 10 または 11 の Pro・Enterprise では、管理者として起動した Windows PowerShell で機能の状態を調べます。`NotPresent` なら、[Microsoft の RSAT インストール手順](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools)に従って AD DS および AD LDS ツールを追加します。導入後は `Installed` と表示されます。

```powershell
Get-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

機能がない場合だけ次のコマンドを実行し、状態をもう一度確認します。

```powershell
Add-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

### Windows Server

Windows Server では、管理者として起動した Windows PowerShell で機能を確認します。必要に応じて、[Windows Server の RSAT 手順](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools)で AD PowerShell 機能を追加してください。

```powershell
Get-WindowsFeature -Name RSAT-AD-PowerShell
```

機能がない場合だけ次のコマンドを実行し、状態をもう一度確認します。

```powershell
Install-WindowsFeature -Name RSAT-AD-PowerShell
```

### オフラインシステム

オフライン端末では、Windows のリリースに合った承認済みのオンデマンド機能ソースを使います。Windows Server では承認済みの機能ソースを使います。

## PowerShellでのActive Directoryモジュールのインポート

同じシェルでモジュールを読み込み、コマンドを確認します。`ActiveDirectory` をソースとする `Get-ADDomain` が表示されます。読み込みにローカル管理者権限は不要です。

```powershell
Import-Module ActiveDirectory
Get-Command Get-ADDomain | Select-Object Name, Source
```

Windows PowerShell 5.1 では動作し、PowerShell 7（`pwsh.exe`）では失敗する場合は、Windows と RSAT のバージョンを [Microsoft のモジュール互換性一覧](https://learn.microsoft.com/en-us/powershell/windows/module-compatibility)で確認します。シェルやモジュール検索パスの違いを解消するまでは、動作する 5.1 セッションを使います。

## ドメインコントローラーへの接続を確認する

コマンドは存在するのに Active Directory Web Services（ADWS）が動く既定のサーバーが見つからない場合は、社内ネットワークまたは VPN、AD の DNS、既知のドメインコントローラーへの TCP 9389 を確認します。例のホスト名は管理対象のコントローラーに置き換えます。`TcpTestSucceeded : True` は TCP 接続の成功を示します。クエリには有効な資格情報と読み取り権限も必要です。

```powershell
Test-NetConnection -ComputerName dc01.example.com -Port 9389
```

## PowerShell用Active Directoryモジュールの使用

操作に必要な権限を持つドメイン資格情報を使います。オブジェクトの作成・変更やグループメンバーシップについては、末尾の Microsoft モジュールリファレンスを参照してください。

### Active Directory情報の取得

Active Directory（AD）環境を効果的に管理するには、ユーザー、グループ、組織単位（OU）などのADオブジェクトに関する情報を取得する必要があります。PowerShellは取得作業を簡素化する強力なコマンドレットを提供します。

- [**Get-ADUser**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-aduser?view=windowsserver2022-ps): このコマンドレットはADユーザーの詳細情報を取得できます。ユーザー名、表示名、メールアドレスなどの属性を取得可能です。例えば、ユーザー名が「johndoe」で始まるすべてのユーザーを取得するには、次のコマンドを実行します。

  ```powershell
  Get-ADUser -Filter 'SamAccountName -like "johndoe*"'
  ```

  このコマンドは指定したフィルターに一致するユーザーオブジェクトの一覧を返します。

- [**Get-ADGroup**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adgroup?view=windowsserver2022-ps): Get-ADGroupコマンドレットを使うと、ADグループの情報を取得できます。グループ名、メンバー、説明などの詳細にアクセス可能です。例えば、AD環境内のすべてのセキュリティグループを取得するには、次のコマンドを実行します。

  ```powershell
  Get-ADGroup -Filter 'GroupCategory -eq "Security"'
  ```

  これによりActive Directory内のセキュリティグループの一覧が表示されます。

- [**Get-ADOrganizationalUnit**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adorganizationalunit?view=windowsserver2022-ps): Get-ADOrganizationalUnitコマンドレットはADのOU情報を取得するために使用します。OU名、説明、親OUなどのプロパティにアクセス可能です。ドメイン内のすべてのOUを取得するには、次のコマンドを使用します。

  ```powershell
  Get-ADOrganizationalUnit -Filter *
  ```

  このコマンドを実行するとActive Directory内のすべてのOUの一覧が表示されます。

これらの強力なコマンドレットを使うことで、ADユーザー、グループ、OUに関する特定の情報を簡単に取得でき、Active Directory環境の効率的な管理が可能になります。


これらのコマンドレットは特定の属性を取得したり、結果をフィルターしたり、高度なクエリを実行して必要な情報を取得できます。

## 参考文献

- [ActiveDirectory](https://learn.microsoft.com/en-us/powershell/module/activedirectory/)

## 読み取り専用クエリで接続を確認する

ドメインの読み取りが許可されたアカウントで [Get-ADDomain](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-addomain) を実行します。`example.com` はドメインの DNS 名に、`dc01.example.com` はドメインコントローラーの名前に置き換えてください。出力例の二つの値は実際のドメインに応じて変わります。 ドメイン自体を照会してディレクトリへのアクセスを確認します。

```powershell
Get-ADDomain -Identity 'example.com' -Server 'dc01.example.com' | Select-Object DNSRoot, NetBIOSName
```

```text
DNSRoot      NetBIOSName
-------      -----------
example.com  EXAMPLE
```
