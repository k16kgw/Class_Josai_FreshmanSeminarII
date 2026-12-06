# 第11回　UNIX系のOS，エディタの使い方

### 到達目標

- **ターミナルの操作**：現在の作業場所とファイルを確認し，目的のフォルダへ移動できる．
- **テキストファイルの編集**：VimとVS Codeでファイルを開き，編集して保存できる．
- **Pythonの実行**：作成したPythonファイルをターミナルから実行し，出力を確認できる．
- **作業の記録**：編集前後の違いを確認し，実行方法と結果をMarkdownに記録できる．

### 前回の復習

第10回の中間試験では第1回から第9回までの内容を確認した．今回は第7回の区分求積法と第9回のグラフ描画を組み合わせる．Notebookのセルで行ってきた処理をPythonファイルにまとめ，ターミナルから実行する．

### 既習事項と今回の作業

**学習の順序**

1. **コンピュータの階層と操作方法**：OSの役割とGUI・CLIの違いを整理する．
2. **作業場所の確認**：ターミナルで現在のフォルダを調べ，目的のフォルダへ移動する．
3. **編集と実行**：Pythonファイルをエディタで作成・保存し，ターミナルから実行する．
4. **結果と変更点の記録**：出力と編集前後の差分を確認し，実行手順や確認結果をMarkdownにまとめる．

| 既習事項 | 今回の使い方 |
| --- | --- |
| [第4回：ファイル操作](./4_file.md) | 相対パスの基準を `pwd` で確かめてからファイルを読み書きする |
| [第7回：数値積分](./7_numerical2.md) | 区分求積法の関数を `.py` ファイルへ移して再利用する |
| [第9回：可視化](./9_visualization.md) | Matplotlibの図を画像ファイルとして保存する |

## コンピュータの階層とインターフェース

### インターフェース

**インターフェース** (Interface)：二つのものの間で情報や指示をやり取りするための接点と，そのやり取りの方法．利用者とソフトウェアの間のものを**ユーザーインターフェース**という．

例）同じフォルダを対象にする場合

- **Finder**：フォルダのアイコンをダブルクリックして開く．
- **ターミナル**：コマンドを入力して同じフォルダに移動する．

| 操作方法 | 入力 | 結果の確認 |
| --- | --- | --- |
| **GUI** (Graphical User Interface) | ウィンドウ内のボタンやアイコンを操作する | ウィンドウやアイコンの変化を見る |
| **CLI** (Command Line Interface) | コマンドと必要な引数を文字で入力する | 実行結果やエラーメッセージを文字で読む |

**GUIとCLIで異なるのは操作方法であり，操作の対象となるファイルやフォルダは同じ**である．

### ハードウェア・OS・アプリケーション

- **ハードウェア**：コンピュータを構成する物理的な装置．
- **OS** (Operating System)：ハードウェアやファイルへのアクセスを管理し，アプリケーションの実行を支える基本ソフトウェア．macOSやLinuxはUNIX系OSに含まれる．
- **アプリケーション**：文書の編集やファイルの閲覧など，利用者の目的に応じた処理を行うソフトウェア．Finder，VS Code，ターミナルなどが該当する．

ハードウェアのうち，次の三つは役割が異なる．

- **CPU**：プログラムの命令を実行する．
- **メモリ**：プログラムの実行中に必要なデータを一時的に保持する．
- **ストレージ**：ファイルやプログラムを長期的に保存する．

図の三つの枠はコンピュータの階層を表す．VS Codeでファイルを保存するときの操作と処理を，利用者から下へたどる．

![アプリケーション・OS・ハードウェアの3層。利用者がVS Codeで保存を選ぶと、VS CodeがOSに保存を依頼し、OSがストレージへの書き込みを制御する。](./figs/11/computer_layers.svg)

図では，次の二つの接点を区別する．

- **利用者とアプリケーションの間**：利用者はGUIで操作を指示する．
- **アプリケーションとOSの間**：アプリケーションはOSが提供するインターフェースを使って処理を依頼する．OSはハードウェアを管理して処理を支える．

### ターミナルとシェル

- **ターミナル**：コマンドを入力し，実行結果を表示するためのアプリケーション．
- **シェル**：入力されたコマンドを解釈し，処理を実行するプログラム．
- **プロンプト**：シェルが入力を受け付けるときに表示する目印．

Spotlightで「ターミナル」を開く．この講義ノートのコマンド例には，プロンプトを除いた入力内容を示す．1行を入力したらReturnキーを押す．

### コマンドの構成

次の行は `sample.py` ファイルの詳細を表示するコマンドの例である．ここでは行の構成を確認し，実行はファイルを作成した後に行う．

```sh
ls -l sample.py
```

| 入力 | 役割 | この例での意味 |
| --- | --- | --- |
| `ls` | コマンド名 | ファイルやフォルダを一覧表示する |
| `-l` | オプション | サイズなどの詳細も表示する |
| `sample.py` | 引数 | 操作の対象となるファイルを指定する |

半角スペースはコマンド名や引数などを区切る．ここでは**行全体を入力してからReturnキーを押す**．ファイル名やフォルダ名は引数として指定するため，名前だけを入力するのとは操作が異なる．

## ファイルの位置とターミナルでの移動

### ディレクトリとパス

- **ディレクトリ**：ファイルやほかのディレクトリをまとめる単位．Finderなどでは通常**フォルダ**と呼ぶ．
- **ホームディレクトリ**：利用者ごとのフォルダ．シェルでは `~` で表し，全体のルートディレクトリ `/` とは区別する．
- **カレントディレクトリ**：シェルが現在作業しているフォルダ．
- **絶対パス**：ルートディレクトリ `/` を起点として位置を示すパス．
- **相対パス**：カレントディレクトリを基準に位置を示すパス．`.` は現在のフォルダ，`..` は一つ上のフォルダを表す．

macOSでのホームディレクトリの典型例は `/Users/<ユーザー名>` である．山括弧で囲んだ部分は実際のアカウント名が入る箇所を示す．

`Fresh2` フォルダは各自のホームディレクトリ直下にある．今回はその中に `11` フォルダを作り，作業ファイルをまとめる．

```text
~/
└── Fresh2/
    └── 11/
        ├── sample.py
        ├── plot_example.py
        └── README.md
```

例えば `sample.py` ファイルは，同じ場所にあっても，実行する場所によって相対パスが変わる．

| パスの種類 | 基準となる場所 | `sample.py` ファイルの指定 |
| --- | --- | --- |
| 絶対パス | ルートディレクトリ | `/Users/<ユーザー名>/Fresh2/11/sample.py` |
| シェルでの略記 | ホームディレクトリ | `~/Fresh2/11/sample.py` |
| 相対パス | `11` フォルダ | `./sample.py` |
| 相対パス | `Fresh2` フォルダ | `11/sample.py` |

### 基本コマンド：場所の確認・移動・作成

ターミナルでは**現在地と対象を確認してから操作する**．まず，ファイルやフォルダを変更しない二つのコマンドを実行する．

```sh
pwd
ls
```

| コマンド | 何を確認できるか |
| --- | --- |
| `pwd`（print working directory） | カレントディレクトリの絶対パス．引数を指定せずに実行する |
| `ls`（list） | ファイルやフォルダの一覧．引数なしなら現在のフォルダ，フォルダのパスを指定すればそのフォルダの中身を表示する |

ホームディレクトリで `pwd` を実行すると，`~/` という略記ではなく，各自の実際の絶対パスが表示される．次はmacOSでの出力例である．

```text
/Users/<ユーザー名>
```

次に，移動と作成のコマンドを区別する．`cd` で移動するのは**作業場所**であり，ファイルやフォルダ自体は移動しない．

| コマンド | 引数 | 何が変わるか |
| --- | --- | --- |
| `cd`（change directory） | 移動先のフォルダのパス | カレントディレクトリが変わる．`cd ..` なら一つ上へ移動する |
| `mkdir`（make directory） | 作成するフォルダのパス | 指定した位置にフォルダができる．カレントディレクトリは変わらない |

### 基本コマンドの組み合わせ

ターミナルで次を上から順に実行する．

```sh
mkdir -p ~/Fresh2/11
cd ~/Fresh2/11
pwd
ls -l
```

````{dropdown} コードの補足
- `-p` を指定すると必要な親フォルダも作成する．作成先が既にフォルダとして存在する場合はそのまま使う．
- コマンドでは `~/` を引用符で囲まずに書く．シェルが先頭の `~` をホームディレクトリのパスに置き換える．二重引用符で囲んで書く場合は `"$HOME/Fresh2/11"` も同じ場所を指す．
- `pwd` で出力の末尾が `/Fresh2/11` であることを確認し，`ls -l` でそのフォルダの中身を確認する．新規作成した空のフォルダには，この時点ではファイル名は表示されない．
````

```{tip} 操作：補完と履歴
- **Tabキー**：ファイル名やフォルダ名の先頭を入力して押すと，候補を補完できる．
- **上矢印キー**：入力履歴を呼び出せる．1回押すと直前のコマンドが表示される．

補完や履歴を使った後は，引数を確認してから実行する．
```

```{note} 演習1
`11` フォルダから一つ上の `Fresh2` フォルダへ移動し，`pwd` で現在位置を確認せよ．`ls` で `11` フォルダが一覧にあることを確認し，そこへ戻れ．最後に `pwd` を実行し，移動前と同じパスになることを確かめよ．
```

````{hidden-answer} 演習1の解答例
```sh
pwd
cd ..
pwd
ls
cd ./11
pwd
```

**出力例：`pwd` の結果のみ**

```text
/Users/<ユーザー名>/Fresh2/11
/Users/<ユーザー名>/Fresh2
/Users/<ユーザー名>/Fresh2/11
```

2回目の `pwd` の後の `ls` には，`Fresh2` フォルダの中身が表示される．一覧にある `11` はフォルダ名なので，移動するときは `cd` の引数として指定する．
````

## エディタによるファイル編集

**テキストエディタ**：文字だけで構成されるテキストファイルを編集するソフトウェア．

### 扱うファイルの種類

- **Pythonファイル**（`.py`）：Pythonのソースコードを保存する．Pythonで実行すると，保存されたコードを先頭から処理する．
- **Markdownファイル**（`.md`）：説明文や作業の記録をMarkdownの記法で保存する．コードを掲載することもできるが，Markdownプレビューはコードの実行ではなく文書の表示である．
- **Jupyter Notebookファイル**（`.ipynb`）：コードと説明をセルに分けて保存し，コードをセルごとに実行できる．今回はNotebookで学んだ処理を `.py` ファイルへ移し，説明を `.md` ファイルに分ける．

### エディタとターミナルの役割

- **Vim**：ターミナルで起動できるテキストエディタ．キーで移動や編集を行うモードと文字を入力するモードを切り替えて使う．
- **VS Code**：ファイルの一覧や編集中のコードを同じウィンドウで確認できるテキストエディタ．

| 操作 | 使用するツール | 確認すること |
| --- | --- | --- |
| 短いファイルをその場で編集する | Vim | 挿入モードと保存・終了の手順 |
| 複数のファイルを見ながら編集する | VS Code | 開いているフォルダとファイル名 |
| 保存したコードを実行する | ターミナル | 現在位置，実行コマンド，出力 |

```{tip} 注意：編集と実行の違い
エディタ上の文字を変更しただけでは，ディスク上のファイルは更新されない．ターミナルから実行する前に保存し，実行コマンドがそのファイルを指しているか確認する．
```

### Vimによる基本操作

```sh
vim sample.py
```

| 状態・キー | 操作 |
| --- | --- |
| ノーマルモード | 起動時の状態．矢印キーなどで移動する |
| `i` | 挿入モードへ移り，文字を入力する |
| `Esc` | 挿入モードからノーマルモードに戻る |
| `:w` → Return | 保存する |
| `:q` → Return | 未保存の変更がなければ終了する |
| `:wq` → Return | 保存して終了する |
| `:q!` → Return | 未保存の変更を破棄して終了する |

保存後は，`ls` でファイルがあることを確認し，`cat` で内容を確認できる．**`cat`** (concatenate) は指定したファイルの内容を順に表示するコマンドである．ファイルを一つ指定すれば，そのファイルの内容を編集せずに読める．

```{note} 演習2
1. `vim sample.py` でファイルを開き，`i` を押して `print("こんにちは")` と入力せよ．
2. Escキーを押し，`:wq` で保存して終了せよ．
3. ターミナルに戻り，`ls -l sample.py` でファイルの存在を確認せよ．次に `cat sample.py` で保存した内容を確認せよ．
```

````{hidden-answer} 演習2の解答例
Vimを開いた状態で，`i` → 次のコードを入力 → Escキー → `:wq` → Returnキーの順に操作する．

```python
print("こんにちは")
```

ターミナルへ戻った後に次を実行する．

```sh
ls -l sample.py
cat sample.py
```

**出力例：`cat` の結果のみ**

```text
print("こんにちは")
```
````

### VS Codeのフォルダ表示と統合ターミナル

1. VS Codeを起動する．「ファイル」→「フォルダーを開く」で，ホームディレクトリ直下の `Fresh2` フォルダにある `11` フォルダを選ぶ．
2. エクスプローラーから `sample.py` を開く．ファイルの内容を確認し，編集したら `⌘S` で保存する．
3. 「ターミナル」→「新しいターミナル」で統合ターミナルを開く．`pwd` と `ls` を実行し，編集しているファイルがある場所と一致しているか確認する．

VS Codeでは画面の領域ごとに役割が異なる．

- **エクスプローラー**：VS Codeで開いたフォルダのファイルを一覧表示する．
- **エディタ**：選んだファイルの内容を編集する．
- **統合ターミナル**：シェルのコマンドを実行する．`cd` で移動するのはシェルの作業場所であり，エクスプローラーが表示するフォルダは変わらない．

`code` コマンドを設定すると，ターミナルからVS Codeでフォルダを開ける．

**PATH**：シェルが名前から実行ファイルを探すときに参照するディレクトリの一覧．

````{dropdown} 操作：macOSでcodeコマンドを設定
1. VS Codeを起動し，`⇧⌘P`（Shift＋Command＋P）で**コマンドパレット**を開く．コマンドパレットはVS Codeの操作を名前で探すための入力欄である．
2. `shell command` と入力し，`Shell Command: Install 'code' command in PATH` に相当する項目を選ぶ．バージョンや設定によっては `Shell Command: Install 'code' and optionally 'copilot' commands in PATH` と表示される．Copilotの追加を尋ねられたら，今回は `code` だけを設定するため「いいえ」を選ぶ．
3. ターミナルを開き直し，次のコマンドを実行する．パスが表示されればシェルから `code` を見つけられる．

   ```sh
   command -v code
   ```

4. `11` フォルダへ移動し，VS Codeで開く．`code .` の `.` は現在のフォルダを表す引数である．

   ```sh
   cd ~/Fresh2/11
   pwd
   code .
   ```

設定できない場合は，VS Codeの「ファイル」→「フォルダーを開く」で同じフォルダを開く．

参考：[VS Code公式ドキュメント：macOSでのコマンドライン起動](https://code.visualstudio.com/docs/setup/mac#_launch-vs-code-from-the-command-line)
````

## ターミナルからのPythonの実行

### Pythonコマンドの確認とファイルの実行

作業ディレクトリを確認したうえで，次のコマンドを順番に実行する．

```sh
command -v python3
python3 --version
python3 sample.py
```

````{dropdown} コードの補足
- **実行ファイルの場所**：`command -v python3` でシェルが見つけたPythonのパスを表示する．
- **バージョン**：`python3 --version` でそのPythonのバージョンを表示する．以前のNotebookと異なるPythonを使うと，利用できるライブラリも異なることがある．
- **スクリプトの実行**：`python3 sample.py` でPythonにファイル名を渡す．`sample.py` はカレントディレクトリを基準に探される．
````

```text
こんにちは
```

`python3 --help` を実行すると，Pythonコマンドで指定できる引数やオプションを確認できる．

```{tip} 基本：コマンド名とファイル名
シェルは `python3` の実行ファイルを `PATH` を使って探す．一方，`python3 sample.py` の `sample.py` はPythonに渡すファイル名なので，カレントディレクトリを基準に探される．`command not found` と `can't open file` では確認する場所が異なる．
```

```{note} 演習3
1. VS Codeで `sample.py` の表示文を「保存を確認しました」に変更し，保存せよ．
2. ターミナルで上矢印キーを使って `python3 sample.py` を呼び出し，再実行せよ．
3. 新しい文が表示されることを確認せよ．
```

````{hidden-answer} 演習3の解答例
```python
print("保存を確認しました")
```

`⌘S` で保存してから `python3 sample.py` を実行する．

```text
保存を確認しました
```
````

### 実行場所と相対パス

````{note} 演習4
1. `11` フォルダから一つ上の `Fresh2` フォルダへ移動せよ．
2. `python3 sample.py` を実行し，今回作成した `sample.py` が現在の指定では見つからないことを確認せよ．
3. `____` に相対パスを入れ，ファイルを移動せずに実行せよ．確認後は `11` フォルダへ戻ること．

```sh
cd ..
pwd
python3 sample.py
python3 ____
cd ./11
```

**出力例**

```text
保存を確認しました
```
````

````{hidden-answer} 演習4の解答例
```sh
python3 11/sample.py
```

`Fresh2` フォルダにいるとき `sample.py` はそのフォルダ直下のファイルを指す．`11/sample.py` と指定すれば，`11` フォルダにある今回のファイルが見つかる．
````

### エラーの切り分け

| 表示・状況 | 確認すること |
| --- | --- |
| `command not found` | コマンド名を確認する．`python3` が見つからない場合は `python --version` を試し，Python 3なら以降のコマンドでも `python` を使う |
| `can't open file` | `pwd` と `ls` で場所とファイル名を確認する．拡張子 `.py` も確認する |
| `ModuleNotFoundError` | `command -v python3` で実行に使っているPythonを確認する．Notebookで `import sys` と `print(sys.executable)` を実行し，そちらのPythonの場所も確認する |
| `SyntaxError`・`IndentationError` | エラーに示されたファイル・行番号を手掛かりに引用符やインデントを確認する．修正後は保存して再実行する |

**エラーメッセージの例**

```text
  File ".../sample.py", line 1
    print("こんにちは)
          ^
SyntaxError: unterminated string literal (detected at line 1)
```

エラーの場所と原因は，次の行から読み取る．

- **発生場所**：`File` の行にファイル名と行番号がある．この例では `sample.py` の1行目をVS Codeで確認する．
- **種類と原因**：最後の行にエラーの種類と理由がある．この例は `SyntaxError` で，**文字列を閉じる引用符がない**ことを示す．

表示されるパスや文言は実行環境によって異なる．

```{note} 演習5
例のエラーからファイル名，行番号，エラーの種類を読み取れ．原因を取り除いた1行を書き，どの部分を修正したか説明せよ．
```

````{hidden-answer} 演習5の解答例
`sample.py` の1行目に `SyntaxError` が出ている．文字列の末尾に二重引用符を加える．

```python
print("こんにちは")
```
````

```{tip} 操作：実行の中断とエラーの記録
- **実行の中断**：プログラムが終了しないときは，実行中のターミナルで `Control+C` を押して中断を試みる．
- **エラーの記録**：再現手順とエラーメッセージを記録する．氏名・学籍番号・認証情報などは含めない．
```

## Pythonファイルによるグラフの保存

VS Codeで `11` フォルダに `plot_example.py` ファイルを作成する．次の二つのコードブロックを上から順に**同じファイル**に記入して保存する．

**データの作成**

```python
x_values = [1, 2, 3, 4, 5]
y_values = []

for x in x_values:
    y_values.append(x ** 2)
```

**描画と保存**

```python
import matplotlib.pyplot as plt
import matplotlib_fontja

fig, ax = plt.subplots()
ax.plot(x_values, y_values, marker="o")
ax.set_xlabel("入力の値")
ax.set_ylabel("入力の2乗")
ax.set_title("入力とその2乗")
ax.grid()
fig.savefig("square.png")
```

````{dropdown} コードの補足
- `fig` は図全体，`ax` はその中の描画領域を表す．`ax`に点や軸ラベルを設定した後，図全体を `fig.savefig` で保存する．
- `fig.savefig("square.png")` の引数は保存先である．この相対パスは実行時のカレントディレクトリを基準に解釈される．
- 同じ保存先を指定して再実行すると画像は上書きされる．保存後に画像を開き，タイトルや軸ラベルが編集内容と一致するか確認する．
````

```sh
python3 plot_example.py
ls -l square.png
```

**出力例**

![入力とその2乗を表す折れ線グラフ](./figs/11/square.png)

```{note} 演習6
上のコードを実行し，エクスプローラーから `square.png` を開け．横軸・縦軸のラベルと，入力が `5` のときの縦軸の値を確認せよ．
```

```{hidden-answer} 演習6の解答例
横軸は「入力の値」，縦軸は「入力の2乗」である．横軸の5に対応する点の縦軸の値は25である．
```

## 編集前後の比較

変更前のファイルを別名で残してから編集すると，どの行が変わったかを確認できる．

```sh
cp plot_example.py plot_before.py
```

`cp`（copy）はファイルを複製する．第1引数にコピー元，第2引数にコピー先を指定する．同名のコピー先があると上書きされるため，最初の状態を残すコピーは編集前に一度だけ行う．

VS Codeで `plot_example.py` のタイトルを「2乗の計算結果」に変更して保存する．次のコマンドで2ファイルを比較する．

```sh
diff -u plot_before.py plot_example.py
```

`diff` は第1引数と第2引数のファイルを比較する．`-u` を付けると，変更した行を前後の行とともに表示する．`---` と `+++` のファイル名の行に続いて，第1引数側の変更行に `-`，第2引数側の変更行に `+` が付く．比較するだけなので，ファイルの内容は変わらない．

```diff
-ax.set_title("入力とその2乗")
+ax.set_title("2乗の計算結果")
```

```{note} 演習7
1. **差分の確認**：タイトルを指定する行だけが変更されたことを確かめよ．
2. **出力の確認**：`python3 plot_example.py` を再実行し，`square.png` に新しいタイトルが表示されたことを確かめよ．
3. 二つの確認でそれぞれ何が分かったかを説明せよ．
```

```{hidden-answer} 演習7の解答例
- **差分**：保存したコードのうち，タイトルを設定する1行だけが変わった．
- **再実行後の画像**：タイトルが変わり，軸ラベルとデータ点は元のままだった．
```

## Markdownによる作業の記録

### Markdownの原文と表示

**Markdown**：見出しや箇条書きなどの文書構造を，プレーンテキストに記号を加えて表す記法．Jupyter NotebookのMarkdownセルで使った記法は，`.md` ファイルにも書ける．

- **原文**：エディタで記号を含めて編集するテキスト．
- **プレビュー**：原文を読み取り，見出しや箇条書きとして整形した表示．

### 見出し・段落・リスト

1. **見出しの階層**：行頭に半角の `#` を1〜6個置き，半角スペースを挟んで見出しを書く．個数は文字の大きさではなく階層を表す．短いREADMEでは `#` を文書タイトル，`##` を節，`###` を節の中の小節として使う．
2. **段落の区切り**：話題が変わるところで空行を入れる．原文を1回改行しただけでは，表示上も改行されるとは限らない．
3. **リストの選択**：順序のない項目は行頭に `-` と半角スペースを書く．手順のように順序がある項目は `1.` のように数字・ピリオドを書き，その後に半角スペースを入れる．

```md
# 作業記録

入力の値とその2乗の関係をグラフで確認した．

## 作成したもの

- Pythonファイル
- グラフ画像

## 実行の手順

1. 作業フォルダへ移動する．
2. プログラムを実行する．
```

```{tip} 基本：半角記号と空行
Markdownの記号には半角文字を使う．見出しの `#` やリストの `-` の後には半角スペースを一つ入れる．この講義では段落とリスト・コードブロックの間に空行を入れ，原文でも区切りが分かるようにする．
```

### 強調・コード・リンク・画像

| 内容 | 記法の例 | 書き方 |
| --- | --- | --- |
| 強調 | `**25**` | 太字にする語句の前後を `**` で囲む |
| インラインコード | ``` `plot_example.py` ``` | ファイル名などをバッククォート1個ずつで囲む |
| リンク | `[スクリプト](./plot_example.py)` | 角括弧内に表示する文字，丸括弧内に参照先を書く |
| 画像 | `![2乗のグラフ](./square.png)` | リンクの先頭に `!` を付け，角括弧内に画像の内容を示す代替テキストを書く |

コマンドを**実行する行として独立させる**場合はコードブロックにする．開始行と終了行にバッククォートを3個並べる．開始行に `sh` や `python` を添えると，プレビューで言語に応じた表示ができる．

````md
```sh
cd ~/Fresh2/11
python3 plot_example.py
```
````

リンクや画像の相対パスは，**Markdownファイルが置かれているフォルダ**を基準に記す．例えば `README.md` と `square.png` が同じフォルダにある場合は `./square.png` と書く．これは，ターミナルのコマンドで相対パスを使う場合の基準とは異なる．

### READMEによる実行手順の記録

**README**：同じフォルダにあるファイルの目的，実行手順，確認方法などを記す文書．次の例を `README.md` ファイルへ保存する．VS CodeでMarkdownのプレビューを開き，見出し，リスト，コードブロック，画像がどのように表示されるかを原文と見比べる．

````md
# 2乗のグラフ

- 編集対象：`plot_example.py`
- 出力：`square.png`

## 実行方法

```sh
python3 plot_example.py
```

## 確認した結果

入力が5のときの値は **25** である．

![入力とその2乗の折れ線グラフ](./square.png)
````

### 変更内容と確認方法の記述

別の人が同じ変更を行えるように，作業の指示には次の四つを明記する．

- **対象ファイル**：どのファイルを編集するか．
- **変更する内容**：何をどのように変えるか．
- **維持する条件**：どの処理や表示をそのまま残すか．
- **確認の手順**：どのコマンドを実行し，どの結果を確認するか．

````md
## 変更の依頼

- 対象：`plot_example.py`
- 変更：タイトルを「2乗の計算結果」にする．
- 維持：軸ラベルと描画する点はそのままにする．
- 確認：`python3 plot_example.py` を実行し，`square.png` を開く．
````

```{note} 演習8
演習7で編集した `plot_example.py` について，今度は横軸のラベルだけを「入力値」に変更するための手順をREADMEに書け．対象ファイル，変更する内容，維持する条件，確認の手順を記した後，その手順どおりに編集・実行せよ．
```

````{hidden-answer} 演習8の解答例
```md
## 横軸ラベルの変更

- 対象：`plot_example.py`
- 変更：横軸ラベルを「入力値」にする．
- 維持：縦軸ラベル，タイトル，描画する点，出力ファイル名は変更しない．
- 確認：`python3 plot_example.py` を実行し，`square.png` の横軸を確認する．
```
````

## 課題

````{warning} 課題1：数値積分の結果の可視化
区分求積法で $\displaystyle\int_0^1 (4x^3-x)\,dx$ を近似し，分割数に対する絶対誤差を可視化せよ．正確な値は $1/2$ とする．

1. **計算**：`main.py` を作成し，[第7回「区分求積法」](./7_numerical2.md)の `riemann_sum` を使って分割数 `1000`，`3000`，`10000`，`30000` の絶対誤差を求めよ．
2. **描画と保存**：横軸を分割数，縦軸を絶対誤差とする折れ線グラフを作成せよ．軸ラベルとタイトルを付け，`graph.png` に保存せよ．
3. **実行と確認**：ターミナルで `python3 main.py` を実行し，画像を開いて結果を確認せよ．

次のテンプレートを使い，計算と描画のコードを順に `main.py` へ記入せよ．`【　】` は説明に対応する処理を記述する箇所を表す．

**絶対誤差の計算**

```python
【区分求積法の関数 riemann_sum の定義を記入】

def f(x):
    【被積分関数の値を返す処理を記入】

n_values = [1000, 3000, 10000, 30000]
exact = 1 / 2
errors = []

【各分割数で絶対誤差を求めて errors に追加する処理を記入】
```

**グラフの描画と保存**

```python
import matplotlib.pyplot as plt
import matplotlib_fontja

fig, ax = plt.subplots()
【折れ線，軸ラベル，タイトル，グリッドを設定する処理を記入】
fig.savefig("graph.png")
```

**出力例**

![分割数と区分求積法の絶対誤差の関係を表す折れ線グラフ](./figs/11/integration_error.png)
````

(assignment-11-answer)=
````{hidden-answer} 課題1の解答例
**絶対誤差の計算**

```python
def riemann_sum(f, a, b, n):
    width = (b - a) / n
    area = 0

    for i in range(n):
        x = a + i * width
        area = area + f(x) * width

    return area

def f(x):
    return 4 * x ** 3 - x

n_values = [1000, 3000, 10000, 30000]
exact = 1 / 2
errors = []

for n in n_values:
    approximation = riemann_sum(f, 0, 1, n)
    errors.append(abs(approximation - exact))
```

`errors`には `n_values` と同じ順番で絶対誤差が入る．同じ位置にある分割数と絶対誤差が，次のグラフの1点に対応する．

**グラフの描画と保存**

```python
import matplotlib.pyplot as plt
import matplotlib_fontja

fig, ax = plt.subplots()
ax.plot(n_values, errors, marker="o")
ax.set_xlabel("分割数")
ax.set_ylabel("絶対誤差")
ax.set_title("区分求積法の絶対誤差")
ax.grid()
fig.savefig("graph.png")
```
````

````{warning} 課題2：実行手順と結果の記録
課題1を別の人が再現できるようにする．`main.py` と同じ `11` フォルダに `README.md` ファイルを作成せよ．

1. 作業フォルダへ移動するコマンドと，`main.py` を実行するコマンドをコードブロックに記せ．ユーザー名を固定せず，各自のホームディレクトリから実行できる手順にすること．
2. `graph.png` を相対パスで埋め込み，図から読み取った誤差の変化を1〜2文で記せ．分割数と絶対誤差の具体的な値を含めること．
3. 新しいターミナルでREADMEのコマンドを順に実行し，VS Codeのプレビューで画像が表示されることを確認せよ．
````

```{tip} 案内：発展的課題の掲載場所
[発展的課題2問](#advanced-assignments-11)は，この講義ノートの「まとめ」の後に掲載している．取り組みと提出は任意で，提出した場合は追加点の対象となる．
```

(assignment-11-2-answer)=
`````{hidden-answer} 課題2の解答例
````md
# 数値積分の誤差

## 実行手順

```sh
cd ~/Fresh2/11
python3 main.py
```

## 実行結果

![分割数と区分求積法の絶対誤差の関係](./graph.png)

分割数を1000から10000に増やすと，絶対誤差は約0.0015から約0.00015へ減少した．
````
`````

### 提出方法

WebClassの「第11回課題」から次の3ファイルを提出する．

| ファイル | 内容 |
| --- | --- |
| `main.py` | 課題1：絶対誤差を計算してグラフを保存するPythonファイル |
| `graph.png` | 課題1：`main.py` を実行して作成したグラフ |
| `README.md` | 課題2：実行手順，グラフ，読み取った内容 |

提出前に，次の3点を確認する．

- `11` フォルダで `python3 main.py` を実行できる．
- `graph.png` を開くと4点が表示され，軸ラベルとタイトルが読める．
- VS Codeで `README.md` をプレビューすると画像が表示される．

### 提出期限

<span style="color: red; ">12月11日(金)23:59まで</span>

質問等がある場合にはメール `kkagawa@josai.ac.jp`，Teamsのチャット，WebClassのメッセージなどで連絡してください．

## まとめ

- **階層と操作方法**：OSはハードウェアとアプリケーションの間の処理を支える．GUIとCLIは利用者が操作する方法の違いである．
- **確認と移動**：`pwd` は現在地，`ls` は一覧を表示する．`cd` は作業場所を変え，`mkdir` はフォルダを作る．
- **編集と実行**：エディタで `.py` ファイルを保存し，ターミナルから実行する．
- **変更と結果の確認**：差分と実行後の出力を確認し，別の人が同じ操作を再現できるようにREADMEへ残す．

次回はこの作業手順を使ってPythonでゲームを作成する．

(advanced-assignments-11)=
## 発展的課題（追加点対象，必ずしも取り組まなくて良い）

発展的課題は**提出不要**である．取り組んだ問題を提出した場合は，内容に応じて追加点の対象とする．2問は独立しており，片方だけ提出してもよい．

### パスの組み立て：`pathlib`

`pathlib` はPythonの標準ライブラリで，`Path` はファイルやフォルダのパスを表す．例えば `Path("reports") / "result.txt"` は二つの名前をつないでパスを作る．この式だけではファイルやフォルダは作成されない．

次のコードを `show_paths.py` に保存し，ターミナルから実行する．

```python
from pathlib import Path

print("現在の作業場所:", Path.cwd())
print("スクリプトの場所:", Path(__file__).resolve().parent)
```

````{dropdown} コードの補足
- `Path.cwd()` はカレントディレクトリを返す．ターミナルで `pwd` を実行したときに確認する場所である．
- `__file__` は実行したスクリプトのパスを示す．この例はNotebookのセルではなく `.py` ファイルとして実行する．
- `resolve()` でパスを絶対パスにし，`parent` でそのファイルを含むフォルダを得る．`11` フォルダと一つ上の `Fresh2` フォルダから同じスクリプトを実行し，二つの表示のうちどちらが変わるかを確かめる．
````

````{note} 発展的課題1：実行する場所に依存しない保存
課題1の `main.py` を複製し，`main_portable.py` を作成せよ．**どのフォルダから実行しても，スクリプトと同じフォルダ**に `graph_portable.png` を保存するようにせよ．手作業でカレントディレクトリを変えてから保存するのではなく，プログラム内で保存先のパスを組み立てること．

1. `pathlib` モジュールの `Path` を使用せよ．`Path(__file__).resolve()` は実行中のファイルの絶対パスを表し，その `parent` はファイルを置いたフォルダを表す．
2. `11` フォルダとその一つ上の `Fresh2` フォルダから，それぞれ実行せよ．どちらでも同じ場所に画像が保存されることを確かめよ．
3. 二つの実行コマンドと保存先を `README.md` に記録し，課題1の `graph.png` の保存先がどのように決まるかと比較せよ．
````

````{hidden-answer} 発展的課題1の解答例
`main_portable.py` の先頭に `from pathlib import Path` を追加し，画像を保存する行を次のように置き換える．

```python
output_path = Path(__file__).resolve().parent / "graph_portable.png"
fig.savefig(output_path)
```

`Path` に対する `/` は，フォルダのパスとファイル名をつなぐ．次のどちらの場合も，保存先は `11` フォルダである．

```sh
cd ~/Fresh2/11
python3 main_portable.py
cd ..
python3 11/main_portable.py
ls -l 11/graph_portable.png
```

課題1では相対パス `graph.png` がカレントディレクトリを基準に解釈される．この解答ではスクリプトの場所を基準にした絶対パスを渡すため，実行する場所が変わっても保存先は変わらない．
````

### コマンドライン引数の受け取り：`argparse`

ターミナルから渡す値で動作を変えたいときは，Pythonの標準ライブラリ `argparse` を使える．次の確認用プログラムは，受け取った整数を表示する．`show_sizes.py` として保存する．

```python
import argparse

parser = argparse.ArgumentParser(description="受け取った整数を表示する")
parser.add_argument("--sizes", nargs="+", type=int, required=True)
args = parser.parse_args()

if len(args.sizes) < 2:
    parser.error("整数を2個以上指定してください")

print(args.sizes)
```

````{dropdown} コードの補足
`add_argument` は受け付けるオプションを定義する．

| 指定 | `--sizes` に求める条件 |
| --- | --- |
| `nargs="+"` | 値を1個以上渡す． |
| `type=int` | それぞれの値が整数に変換できる． |
| `required=True` | `--sizes` を省略しない． |

`parse_args()` の戻り値の `args.sizes` に整数のリストが入る．「2個以上」や「昇順」などの追加条件は自分で確かめる．条件に合わないときは `parser.error(...)` で理由を表示して処理を終える．これらの確認を保存前に済ませると，無効な入力でファイルが作られることを防げる．
````

```sh
python3 show_sizes.py --help
python3 show_sizes.py --sizes 4 8
python3 show_sizes.py --sizes 4
```

- **ヘルプ**：1行目は使い方を表示する．
- **正しい入力**：2行目は整数のリスト `[4, 8]` を表示する．
- **誤った入力**：3行目は値が1個なので，個数に関するエラーを表示する．

ファイルのパスを受け取る場合は，`type=Path` で引数の文字列から `Path` を作れる．

### Pythonからコマンドを実行する方法：`subprocess.run`

**`subprocess.run`**：Pythonの標準ライブラリ `subprocess` にある関数．Pythonから別のプログラムを起動し，そのプログラムが終了するまで待って結果を返す．ターミナルにコマンドを入力する代わりに，テスト用のPythonファイルから同じコマンドを実行できる．

次を `show_sizes.py` と同じフォルダに `check_sizes.py` として保存し，`python3 check_sizes.py` を実行する．

```python
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

script = Path(__file__).resolve().with_name("show_sizes.py")
command = [sys.executable, str(script), "--sizes", "4", "8"]

with TemporaryDirectory() as folder:
    result = subprocess.run(command, cwd=folder, capture_output=True, text=True, timeout=30)
    print(result.returncode)
    print(result.stdout.strip())
    assert result.returncode == 0, result.stderr
    assert result.stdout.strip() == "[4, 8]"
```

````{dropdown} コードの補足
- **実行するコマンド**：第1引数に実行ファイルと引数を並べたリストを渡す．`sys.executable` はテストを実行しているPythonのパス，`with_name(...)` はパスの末尾のファイル名を置き換えるメソッドである．
- **一時フォルダ**：`TemporaryDirectory()` でテスト専用のフォルダを作る．`with` ブロックを抜けると片付けられる．
- **実行場所**：`cwd=folder` で起動した側のカレントディレクトリを指定する．テスト本体の作業場所は変わらない．
- **出力と待ち時間**：`capture_output=True` で出力を回収する．`text=True` で文字列として受け取り，`timeout=30` で待ち時間の上限を30秒にする．
- **結果の確認**：`assert 条件` は条件が偽なら `AssertionError` を発生させる．正常終了の確認では，失敗時に表示するメッセージとして `result.stderr` を指定している．

| 結果の属性 | 内容 |
| --- | --- |
| `returncode` | プログラムの終了コード．0は正常終了を表す |
| `stdout` | 通常の出力 |
| `stderr` | エラー出力 |
````

```text
0
[4, 8]
```

最後の引数 `"8"` を取り除くと，起動したプログラムは0以外の終了コードを返し，理由は `result.stderr` に入る．異常系を試すときは，二つの `assert` 文を `assert result.returncode != 0` と `assert "2個以上" in result.stderr` に置き換える．

発展的課題2では，出力先の操作に次の `Path` のメソッドを使える．

- **作成**：`mkdir(parents=True, exist_ok=True)` で必要な親フォルダと出力先を作る．出力先が既にフォルダならそのまま使う．
- **存在の確認**：`is_file()` はファイルかどうかを，`exists()` はファイルやフォルダが存在するかを調べる．
- **内容の比較**：`read_text(encoding="utf-8")` でCSVを文字列として読み込み，比較する．

````{note} 発展的課題2：数値積分を比較するCLIツールの作成と自動テスト
課題1と同じ定積分を区分求積法と台形公式で近似し，分割数に対する絶対誤差の減り方を比較するCLIツール `integration_cli.py` を作成せよ．**計算，描画，ファイル保存，入力の検証を関数に分け**，実際にコマンドを起動するテストも作成すること．

**コマンドの仕様**

```sh
python3 integration_cli.py --sizes 20 40 80 160 --out-dir ./results
```

- **分割数**（`--sizes`）：2以上100000以下の整数を2個以上，重複なしの昇順で受け取る．
- **出力先**（`--out-dir`）：出力先のフォルダを受け取る．相対パスの基準はカレントディレクトリとする．
- **入力エラー**：理由を表示して**0以外の終了コード**で終了し，出力先やファイルを作成しない．
- **CSV**（`errors.csv`）：分割数ごとに，分割数・両手法の絶対誤差・両手法の推定収束次数を同じ行に出力する．
- **グラフ**（`errors.png`）：両手法を両対数目盛の1枚のグラフに描き，凡例を付ける．

**推定収束次数**

誤差が $E(n)\approx Cn^{-p}$ に従うとすると，隣り合う二つの分割数 $n_1<n_2$ から次数 $p$ を次の式で推定できる．

$$
p\approx\frac{\log(E(n_1)/E(n_2))}{\log(n_2/n_1)}.
$$

`math.log` で自然対数を計算できる．分割数を2倍にしたとき誤差が約半分なら推定次数は約1，約4分の1なら約2である．CSVの最初のデータ行は比較する前の値がないため，次数の欄を空欄にせよ．READMEには両手法の推定次数を，分割数と具体的な数値を挙げて比較すること．

**自動テスト**

上の `check_sizes.py` を参考に，`subprocess.run` で `integration_cli.py` を起動する `test_integration_cli.py` を作成せよ．`returncode` と出力ファイルの有無を `assert` で確認する．一時フォルダを使い，次の3点を確かめよ．

1. 正常なコマンドで終了コードが0になり，2ファイルが生成される．CSVには指定した分割数が順に記録される．
2. 分割数が1個だけの場合，値が重複する場合，整数でない場合は失敗する．出力用フォルダが作られないことも確認する．
3. 別々のカレントディレクトリから**同じスクリプト**を実行する．同じ相対パス `./results` を出力先として指定しても，それぞれのカレントディレクトリの下に出力され，同じ分割数ならCSVの内容が一致する．

確認に使ったコマンドと結果を `README.md` に記録せよ．この問題は発展的課題1を提出していなくても取り組める．
````

````{hidden-answer} 発展的課題2の解答例
**`integration_cli.py` の引数と計算**

```python
import argparse
import csv
import math
from pathlib import Path


def parse_args():
    parser = argparse.ArgumentParser(description="二つの数値積分法の誤差を比較する")
    parser.add_argument("--sizes", nargs="+", type=int, required=True)
    parser.add_argument("--out-dir", type=Path, required=True)
    args = parser.parse_args()
    sizes = args.sizes

    if len(sizes) < 2:
        parser.error("--sizes には分割数を2個以上指定してください")
    for i in range(len(sizes)):
        if not 2 <= sizes[i] <= 100000:
            parser.error("分割数は2以上100000以下にしてください")
        if i > 0 and sizes[i - 1] >= sizes[i]:
            parser.error("分割数は重複なしの昇順にしてください")
    return args


def f(x):
    return 4 * x ** 3 - x


def riemann_sum(f, a, b, n):
    width = (b - a) / n
    area = 0
    for i in range(n):
        area = area + f(a + i * width) * width
    return area


def trapezoidal(f, a, b, n):
    width = (b - a) / n
    total = (f(a) + f(b)) / 2
    for i in range(1, n):
        total = total + f(a + i * width)
    return width * total


def estimate_order(previous_n, n, previous_error, error):
    return math.log(previous_error / error) / math.log(n / previous_n)


def calculate_rows(sizes):
    rows = []
    for n in sizes:
        left = abs(riemann_sum(f, 0, 1, n) - 0.5)
        trap = abs(trapezoidal(f, 0, 1, n) - 0.5)
        left_order, trap_order = "", ""
        if len(rows) > 0:
            previous = rows[-1]
            left_order = estimate_order(previous[0], n, previous[1], left)
            trap_order = estimate_order(previous[0], n, previous[2], trap)
        rows.append([n, left, trap, left_order, trap_order])
    return rows
```

個数・範囲・順序の確認は `parse_args` にまとめる．`calculate_rows` では `rows[-1]` で直前の分割数の結果を取り出す．前の結果がないときは次数を空欄にする．

**`integration_cli.py` の描画・保存・実行部分**

```python
def save_csv(rows, path):
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["n", "riemann_error", "trapezoidal_error", "riemann_order", "trapezoidal_order"])
        writer.writerows(rows)


def save_plot(rows, path):
    import matplotlib.pyplot as plt
    import matplotlib_fontja

    sizes, left, trap = [], [], []
    for row in rows:
        sizes.append(row[0])
        left.append(row[1])
        trap.append(row[2])
    fig, ax = plt.subplots()
    ax.plot(sizes, left, marker="o", label="区分求積法")
    ax.plot(sizes, trap, marker="s", label="台形公式")
    ax.set_xlabel("分割数")
    ax.set_ylabel("絶対誤差")
    ax.set_title("数値積分法の比較")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.grid()
    ax.legend()
    fig.savefig(path)


def main():
    args = parse_args()
    rows = calculate_rows(args.sizes)
    args.out_dir.mkdir(parents=True, exist_ok=True)
    save_csv(rows, args.out_dir / "errors.csv")
    save_plot(rows, args.out_dir / "errors.png")


main()
```

`parse_args()` に失敗すると `mkdir` へ進まない．出力先にはコマンドで受け取ったパスを使うため，相対パスの場合はカレントディレクトリが基準になる．

**`test_integration_cli.py`**

```python
import csv
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory


script = Path(__file__).resolve().with_name("integration_cli.py")


def run_cli(folder, sizes, out_dir):
    command = [sys.executable, str(script), "--sizes"] + sizes + ["--out-dir", out_dir]
    return subprocess.run(
        command,
        cwd=folder, capture_output=True, text=True, timeout=30,
    )


with TemporaryDirectory() as tmp:
    root = Path(tmp)
    for name in ("first", "second"):
        folder = root / name
        folder.mkdir()
        result = run_cli(folder, ["20", "40", "80", "160"], "./results")
        assert result.returncode == 0, result.stderr
        report = folder / "results" / "errors.csv"
        with report.open(encoding="utf-8", newline="") as file:
            rows = list(csv.reader(file))
        sizes = []
        for i in range(1, len(rows)):
            sizes.append(int(rows[i][0]))
        assert sizes == [20, 40, 80, 160]
        assert rows[1][3] == rows[1][4] == ""
        assert (folder / "results" / "errors.png").is_file()

    for sizes in (["20"], ["20", "20"], ["20", "x"]):
        result = run_cli(root, sizes, "./invalid")
        assert result.returncode != 0 and result.stderr
        assert not (root / "invalid").exists()

    first = root / "first" / "results" / "errors.csv"
    second = root / "second" / "results" / "errors.csv"
    assert first.read_text(encoding="utf-8") == second.read_text(encoding="utf-8")

print("すべてのテストに合格しました．")
```

`csv.reader` で各行を読み，見出し行を除いた先頭列を整数へ変換して指定値と照合する．分割数を80から160へ増やした場合，推定次数は区分求積法で約0.994，台形公式で約2.000となる．
````

### 発展的課題の提出方法

発展的課題を提出する場合は，同じ「第11回課題」に次のファイルを追加し，READMEに取り組んだ問題番号と確認結果を記す．

| 取り組んだ問題 | 追加で提出するファイル |
| --- | --- |
| 発展的課題1 | `main_portable.py`，`graph_portable.png` |
| 発展的課題2 | `integration_cli.py`，`test_integration_cli.py`，`errors.csv`，`errors.png` |
