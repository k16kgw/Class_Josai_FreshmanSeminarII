# 第12回　生成AIとPythonでゲームを作ろうI

### 到達目標

- **ゲームの構造**：プレイヤーの入力，ゲームの状態，ルール，画面の関係を説明できる．
- **GUIと座標**：`tkinter` のウィンドウを開き，描画領域内のクリック位置を座標で確認できる．
- **コードの読解**：入力を受け取って状態を更新し，画面に反映する処理を特定できる．
- **生成AIの利用**：作りたいゲームの仕様を自分で決め，生成AIに指示してPythonプログラムを作成できる．
- **動作の検証**：作成したゲームを実行し，仕様と実際の動作が一致するかを確認できる．

### 前回の復習

第11回ではVS CodeでPythonファイルを編集してターミナルから実行した．変更前後の差分と実行結果を確認し，READMEに作業を記録した．今回は同じ手順でウィンドウ上で遊べるゲームを作る．

| 既習事項 | 今回の使い方 |
| --- | --- |
| [第2回：条件分岐と繰り返し](./2_control_flow.md) | 当たり判定，クリア条件，繰り返しの考え方 |
| [第3回：関数](./3_function.md) | 入力処理，判定，描画を分ける |
| [第8回：乱数](./8_numerical3_colab.md) | ターゲットの位置を決める |
| [第11回：エディタとターミナル](./11_unix_editor.md) | コードの保存・実行・差分確認・READMEの作成 |

## ゲームの構造

### 入力・状態・ルール・出力

ゲームではマウスやキーボードなどの**入力**が進行に関わる．時間経過やコンピュータ側の処理でも状態が変わる場合がある．プレイヤーは画面や音などの**出力**を受け取り，次の操作を決める．

![プレイヤーの入力や時間経過をルールで処理し，状態を更新して出力をプレイヤーへ返す図](./figs/12/game_structure.svg)

ゲームごとに入力と状態の更新を比べる．

| ゲーム | プレイヤーの入力 | ゲーム内部の状態 | ルールに基づく処理・表示 |
| --- | --- | --- | --- |
| じゃんけん | グー・チョキ・パーの選択 | 両者の手，得点 | 勝敗を判定し，得点を更新する |
| 迷路 | 上下左右の移動 | プレイヤーの位置 | 壁との衝突を判定し，位置を更新する |
| ブロック崩し | パドルの移動 | ボールの位置・速度，残りブロック | 衝突や時間経過に応じて状態を更新する |
| ターゲットクリックゲーム | マウスのクリック | 円の位置，得点 | 円をクリックしたか判定し，得点と円の位置を更新する |

**状態**：ゲームの進行中に保持する情報．Pythonでは変数やリストなどで表現できる．

**ルール**：入力や現在の状態に応じて，次の状態をどのように決めるかを定めたもの．Pythonでは条件分岐や計算などで表現できる．

**画面表示**：現在の状態をプレイヤーに伝える出力．円の位置を変数に保持し，その値を使って画面に円を描く．

ゲームを始めるときは得点や位置を初期化する．終了条件を満たすとゲームの進行は止まるが，ウィンドウを残して再挑戦を受け付けることもできる．

## 人間と生成AIの役割

### 仕様の決定と提案の確認

**プロンプト**：生成AIに入力する指示や質問．過去の会話を参照できるかどうかは機能や設定によるため，今回の目的と条件はプロンプトに明記する．

| 人間が中心となって決めること | 生成AIに依頼できること |
| --- | --- |
| 何を作りたいか | アイデアや候補の提案 |
| どのようなルールにするか | 仕様の整理，実現方法の提案 |
| 何を優先し，何を変更しないか | コードの作成・修正・説明 |
| どのように動けば完成とするか | テスト方法の提案 |
| 実際に仕様を満たすか，面白いか | 問題点の調査や改善案の提案 |

生成AIにアイデアを提案させてもよいが，提案を採用するかどうか，どのようなゲームにするかを決めるのは人間である．

### 目的と仕様

**目的**：ゲームで何を実現したいかを示したもの．

目的の例：

- マウス操作だけで遊べるゲームを作る．
- 反応の速さを競うゲームを作る．

**仕様**：プログラムが満たすべき具体的な条件．

仕様の例：

- 円をクリックすると得点に1点を加える．
- 得点が5点に達するとクリアになる．

次の二つの指示を比較する．

**指示A**

```text
Pythonで面白いゲームを作ってください．
```

**指示B**

```text
Python 3とtkinterを使って，円をクリックするゲームを作ってください．
描画領域は横400，縦300ピクセルにします．
円をクリックするたびに1点を加え，円を別の位置に描画します．
円の外側をクリックしても得点は変化しないようにします．
5点でクリアとし，その後は得点を増やさないようにします．
```

- **指示A**：「面白いゲーム」とだけ述べており，ゲームの種類・操作・クリア条件は決まっていない．
- **指示B**：クリックという入力，得点という状態，加点のルール，5点でクリアという終了条件を指定している．

**仕様書の項目を揃え，項目の中身をゲームに合わせて変える**．「ルール」に書く内容を比べる．

- **クリックゲーム**：円に当たったときの処理を書く．
- **迷路**：壁にぶつかったときの処理を書く．

再挑戦に対応しないゲームなら「再挑戦なし」と明記する．

| 項目 | 考えること |
| --- | --- |
| 目的 | どのような体験をしてほしいか |
| 入力 | マウス，キー，ボタンなど，何を操作するか |
| 状態 | 得点，位置，残り回数など，何を記録するか |
| ルール | 入力や時間経過によって何が変化するか |
| 初期状態 | ゲーム開始時に何を設定するか |
| 出力 | 何を画面に表示するか |
| 終了条件 | いつクリアやゲームオーバーになるか |
| 再挑戦 | 何を初期状態に戻すか |

## tkinterによるGUI

### ウィンドウと描画領域

まずNotebookのセルでGUIの基本を確認する．後半の演習では第11回と同じようにPythonファイルを作成し，ターミナルから実行する．

**tkinter**：[Pythonの標準ライブラリ](https://docs.python.org/ja/3/library/tkinter.html)にあるGUIを作成するためのモジュール．利用するPython環境にTkが組み込まれている必要がある．この講義ではTk 8.6以上を備えたPython 3環境で実行する．

プログラムを実行するとターミナルとは別にウィンドウが開く．

今回は主に次の部品を使う．

| 部品・処理 | 役割 |
| --- | --- |
| `tk.Tk()` | メインウィンドウを作る |
| `title()` | ウィンドウのタイトルを設定する |
| `tk.Canvas()` | 図形を描く領域を作る |
| `tk.Label()` | 文字を表示する |
| `tk.Button()` | クリック可能なボタンを作る |
| `pack()` | 部品をウィンドウなどの中に配置する |
| `mainloop()` | 入力イベントを受け付け，GUIの処理を続ける |

### 作業の準備

今回は `~/Fresh2/12` を作業フォルダとする．

```sh
mkdir -p ~/Fresh2/12
cd ~/Fresh2/12
pwd
```

後半のPythonファイルもTk 8.6以上を備えたPython環境で実行する．ターミナルとNotebookで別のPythonが選ばれることがあるため，両方を確認する．

### VS CodeでのNotebookの準備

1. VS Codeで `~/Fresh2/12` フォルダを開く．Notebookの編集にはVS CodeのJupyter拡張機能を使う．
2. `⇧⌘P` でコマンドパレットを開き，`Create: New Jupyter Notebook` を選ぶ．作成したNotebookを `12.ipynb` として `12` フォルダに保存する．
3. Notebookの右上からカーネルを選ぶ．まず第11回に使用したPython環境を選び，次の手順でTkの版を確認する．
4. Markdownセルに `# 第12回　生成AIとPythonでゲームを作ろうI` と記入する．次の節から実行するPythonコードはCodeセルに入力する．

カーネルの選択やNotebookの作成で迷った場合は[VS Code公式ガイド：Jupyter Notebook](https://code.visualstudio.com/docs/datascience/jupyter-notebooks)を参照する．

### Tkの版の確認

最初のCodeセルで次を実行する．

```python
import tkinter as tk
print("Tk:", tk.TkVersion)
```

ターミナルでも次を実行する．

```sh
python3 -c "import tkinter as tk; print('Tk:', tk.TkVersion)"
```

**両方とも `Tk: 8.6` 以上**と表示されたら次へ進む．版が8.5以下の場合やエラーが出た場合は，以下の「Tk 8.6以上の環境への切り替え・導入」の手順を実施すること．

````{dropdown} Tk 8.6以上の環境への切り替え・導入
Pythonのバージョン番号だけではTkの版は決まらない．macOSに付属するPython 3.9ではTk 8.5が使われる場合がある．[Python公式サイトのmacOS向け案内](https://www.python.org/download/mac/tcltk/)でも，macOS付属のTk 8.5を使う環境での不具合が案内されている．ターミナルで第11回から `python` を使用している場合は，上の `python3` を `python` に置き換えて確認する．

1. **既存の環境を探す**：Notebook右上のカーネル名をクリックし，`Select Another Kernel...` → `Python Environments` から別のPythonを選ぶ．上のCodeセルを実行し直してTkの版を確認する．条件を満たす環境があれば，新たにインストールする必要はない．
2. **利用できる環境がない場合**：自分のMacでは[Python公式サイトのmacOS用Python 3.14](https://www.python.org/downloads/release/python-3146/)からインストーラをダウンロードし，`.pkg` を開いて案内に従う．macOS付属のPythonを削除・変更しない．学内端末などインストールできない場合は教員に相談する．Tkだけを `pip` で更新する操作は行わない．
3. **Notebookで再確認**：VS Codeで `12.ipynb` を開き直し，右上から導入したPythonをカーネルに選ぶ．`ipykernel` のインストールを求められたらVS Codeの案内に従う．上のCodeセルを再実行し，Tkの版を確認する．
4. **ターミナルで再確認**：Python 3.14を導入した場合は，ターミナルで次を実行する．Tkが8.6以上と表示されたら，後半のPythonファイルも `python3.14 ファイル名.py` の形で実行する．導入後も古いPythonが選ばれることがあるため，`python3 --version` の表示だけで判断しない．

   ```sh
   python3.14 -c "import tkinter as tk; print('Tk:', tk.TkVersion)"
   ```

参考：[Python公式ドキュメント：macOSへのインストール](https://docs.python.org/3.14/using/mac.html)，[VS Code公式ドキュメント：Notebookのカーネル管理](https://code.visualstudio.com/docs/datascience/jupyter-kernel-management)．
````

### ウィンドウの表示

次のコードを1つのCodeセルで実行する．Notebookの出力欄とは別に「最初のウィンドウ」が開き，その中央に「こんにちは」と表示される．表示を確認したらウィンドウを閉じて次のセルへ進む．

```python
import tkinter as tk

root = tk.Tk()
root.title("最初のウィンドウ")
root.geometry("320x160")

label = tk.Label(root, text="こんにちは")
label.pack(expand=True)

root.mainloop()
```

```{dropdown} コードの補足
- **モジュールの読み込み**：`import tkinter as tk` で `tkinter` を `tk` という短い名前で使えるようにする．
- **ウィンドウの大きさ**：`root.geometry("320x160")` で表示領域の幅を320ピクセル，高さを160ピクセルにする．
- **文字の表示**：`tk.Label(root, text="こんにちは")` でラベルを作り，`label.pack(expand=True)` で中央に配置する．
- **操作の受付**：`root.mainloop()` が動いている間はウィンドウで操作を受け付ける．ウィンドウを閉じるとCodeセルの実行が終わる．
```

```{tip} 注意：ウィンドウが表示されない場合
- **白いウィンドウに文字が見えない場合**：Tkの版を確認する．8.5以下なら「Tk 8.6以上の環境への切り替え・導入」の手順に従い，環境を切り替えてからコード全体を実行し直す．
- **ウィンドウが見当たらない場合**：[Mission Control](https://support.apple.com/ja-jp/guide/mac-help/mh35798/26/mac/26) で開いているウィンドウを探す．VS Codeやターミナルの後ろに隠れていることもある．
- **実行環境**：`ModuleNotFoundError` などが表示された場合は，Tkを利用できる授業用Python環境で実行しているか確認する．
- **エラーの記録**：解決しない場合は表示を控えて教員に相談する．環境を変更する前に教員の案内を確認すること．
```

### 描画領域の座標

**ピクセル**：デジタル画像を構成する格子の1マスに当たる画素．各画素は色や明るさなどの値を持つ．画像の幅と高さは横と縦に並ぶ画素の数で表す．Canvasでは描画領域の大きさや位置を指定する単位として使う．表示の拡大率によってはCanvas上の1ピクセルとディスプレイの物理的な1画素は一致しない．

今回使用する `Canvas` の座標系では，左上が原点 $(0,0)$ である．横方向は右へ進むほど $x$ が大きくなり，縦方向は下へ進むほど $y$ が大きくなる．数学でよく使う直交座標系とは，$y$ 軸の正の向きが異なる．

![数学でよく使う座標はy軸が上向きで，Canvasは左上を原点としてy軸が下向きになる図](./figs/12/canvas_coordinates.svg)

横400・縦300ピクセルの描画領域の中心は $(200,150)$ である．$(400,300)$ は領域の右下の端を表す．枠やスクロールがないこの例で領域内をクリックすると，$x$ は0から399，$y$ は0から299の整数をとる．

### 図形の描画

次のコードを新しいCodeセルで実行する．長方形と円が表示されることを確認し，ウィンドウを閉じてから次へ進む．

```python
import tkinter as tk

root = tk.Tk()
root.title("図形の描画")
canvas = tk.Canvas(root, width=400, height=300, bg="white")
canvas.pack()

canvas.create_rectangle(20, 20, 100, 80, fill="skyblue")
canvas.create_oval(180, 130, 220, 170, fill="tomato", outline="")

root.mainloop()
```

```{dropdown} コードの補足
- **描画領域の準備**：`tk.Canvas(root, width=400, height=300, bg="white")` で白い描画領域を作り，`pack()` で配置する．
- **座標の指定**：最初の2引数は左上，次の2引数は右下の座標を表す．
- **長方形の描画**：`create_rectangle` は指定された2点を対角とする長方形を描く．
- **楕円と円の描画**：`create_oval` は指定した長方形に収まる楕円を描く．長方形の幅と高さが同じなら円になる．
```

中心 $(c_x,c_y)$，半径 $r$ の円を描くには，次の二つの座標を指定する．

$$
(c_x-r,c_y-r),\qquad (c_x+r,c_y+r).
$$

![円の中心と半径，外接長方形の両端，円の内側・境界・外側にあるクリック点](./figs/12/circle_geometry.svg)

### 入力イベントとイベントループ

- **イベント**：クリックやキー入力など，GUIが処理する出来事．
- **コールバック**：イベントが発生したときに呼び出される関数．次のコードでは `on_click` がこれに当たる．
- **イベントループ**：イベントを受け付け，対応する処理を実行して画面を更新する仕組み．`root.mainloop()` で開始する．

次のコードを新しいCodeセルで実行する．描画領域をクリックして座標がセルの出力欄に表示されることを確認し，ウィンドウを閉じる．

```python
import tkinter as tk


def on_click(event):
    print(f"x = {event.x}, y = {event.y}")


root = tk.Tk()
root.title("クリック位置の確認")
canvas = tk.Canvas(root, width=400, height=300, bg="white",
                   highlightthickness=0, borderwidth=0)
canvas.pack()

canvas.create_rectangle(20, 20, 100, 80, fill="skyblue")
canvas.create_oval(180, 130, 220, 170, fill="tomato", outline="")
canvas.bind("<Button-1>", on_click)

root.mainloop()
```

```{dropdown} コードの補足
- **クリックの登録**：`canvas.bind("<Button-1>", on_click)` はCanvas上で左ボタンが押されたときに `on_click` を呼び出す．`on_click` に `()` を付けず，関数そのものを登録する．
- **クリック位置**：呼び出された関数は `event` を受け取る．`event.x` と `event.y` はCanvas内の座標を表す．
- **出力先**：`print` はクリック座標をNotebookの出力欄へ表示する．
```

## 演習：ターゲットクリックゲーム

ここからはVS Codeで `.py` ファイルを作成する．講義ノートのコードをコピーして `~/Fresh2/12` に保存し，ターミナルから実行する．演習1〜4は授業中の確認用であり，**確認結果や演習で使ったファイルの提出は不要**である．

<!--
| 座標確認 | ゲーム操作 | 当たり判定 | 設定変更 |
| --- | --- | --- | --- |
| 8分 | 12分 | 8分 | 7分 |
-->

### 座標の確認

VS Codeで `coordinate_demo.py` を新規作成する．「座標デモの全コード」を開き，コードをコピーして貼り付けて保存する．

````{dropdown} 座標デモの全コード
```python
import tkinter as tk


def show_position(event):
    label.config(text=f"x = {event.x}, y = {event.y}")


root = tk.Tk()
root.title("座標の確認")
root.resizable(False, False)

label = tk.Label(root, text="描画領域をクリックしてください．")
label.pack()

canvas = tk.Canvas(root, width=400, height=300,
                   bg="white", highlightthickness=0, borderwidth=0)
canvas.pack()

canvas.create_rectangle(20, 20, 100, 80, fill="skyblue")
canvas.create_oval(180, 130, 220, 170, fill="tomato", outline="")
canvas.bind("<Button-1>", show_position)

root.mainloop()
```
````

```sh
python3 coordinate_demo.py
```

`show_position` は `event.x` と `event.y` を読み取り，`label.config(text=...)` でラベルの文字を更新する．

```{note} 演習1
1. 円の中心付近をクリックし，表示された座標を確認せよ．
2. 円の中心付近を基準に，右にずれた点と下にずれた点をクリックせよ．それぞれ $x$ 座標と $y$ 座標のどちらが大きくなるかを確認せよ．
3. 現在の円の中心と半径を求めよ．また，円を中心 $(100,80)$，半径30にするには `create_oval` の最初の4引数をどう変更すればよいか答えよ．
```

```{hidden-answer} 解答例
1. 円の中心付近では $(200,150)$ に近い座標が表示される．クリック位置によって値は多少異なる．
2. 右では $x$ が，下では $y$ が増加する．
3. 現在の中心は $(200,150)$，半径は20である．変更後の4引数は `70, 50, 130, 110` である．
```

確認後はウィンドウを閉じる．

(lesson12-target-spec)=
### ゲームの仕様とプロンプト

次に，赤い円をクリックして得点を増やすゲームを扱う．このゲームの目的は，プレイヤーが画面上のターゲットを見つけ，マウスで正確に操作することである．

| 項目 | 仕様 |
| --- | --- |
| 目的 | 円を見つけてクリックし，5点を取る |
| 入力 | Canvas上で左クリックする．再挑戦には「もう一度」ボタンを使う |
| 状態 | 得点と円の中心座標を保持する |
| 初期状態 | 得点は0，円の中心は $(200,150)$ とする |
| ルール | 円の内部または境界をクリックすると1点を加える．未クリアなら円全体が収まる範囲で中心を乱数で決め直す．はずれでは得点と中心は変わらない |
| 出力 | 横400・縦300ピクセルの白いCanvasに半径20の赤い円を描く．得点を表示し，クリア時には円に代えて「クリア！」と表示する |
| 終了条件 | 5点でクリアする．その後Canvasをクリックしても得点は変わらない．ウィンドウを閉じるとプログラムが終了する |
| 再挑戦 | 「もう一度」を押すと得点が0になり，円が中央に戻る |

生成AIに次のプロンプトを入力し，次の節に示すようなコードが得られたとする．

```text
Python 3とtkinterを使って，ターゲットクリックゲームを作成してください．
外部ライブラリや画像ファイルは使わず，target_game.pyの1ファイルで実行できるようにしてください．

・描画領域は横400，縦300とし，背景は白にする．
・半径20の赤系の円を最初は中央に表示する．
・得点は0から始め，円の内部または境界をクリックすると1点を加える．
・円の外側のクリックでは得点と円の位置を変えない．
・当たりの後，まだクリアしていなければ円がはみ出さない範囲で位置を乱数で決め直す．
・5点でクリアと表示して円を消し，それ以降は得点を増やさない．
・もう一度ボタンで得点と円の位置を初期状態に戻す．
・ウィンドウを閉じると終了する．

得点と円の中心座標を変数で保持し，描画，当たり判定，クリック時の処理，再挑戦を別の関数にしてください．
Python初学者向けに関数を使い，コード全体と実行方法を示してください．
```

### ゲームの実行

VS Codeで `target_game.py` を新規作成する．応答例の「ゲームの全コード」を開き，コードをコピーして貼り付けて保存する．

````{dropdown} ゲームの全コード
```python
import random
import tkinter as tk

WIDTH = 400
HEIGHT = 300
RADIUS = 20
GOAL = 5

score = 0
target_x = WIDTH // 2
target_y = HEIGHT // 2


def draw():
    canvas.delete("all")
    status.config(text=f"得点：{score} / {GOAL}")

    if score >= GOAL:
        canvas.create_text(WIDTH // 2, HEIGHT // 2,
                           text="クリア！", font=("TkDefaultFont", 24))
    else:
        canvas.create_oval(target_x - RADIUS, target_y - RADIUS,
                           target_x + RADIUS, target_y + RADIUS,
                           fill="tomato", outline="")


def is_hit(x, y, cx, cy, radius):
    return (x - cx) ** 2 + (y - cy) ** 2 <= radius ** 2


def on_click(event):
    global score, target_x, target_y

    if score >= GOAL:
        return

    if not is_hit(event.x, event.y, target_x, target_y, RADIUS):
        status.config(text=f"得点：{score} / {GOAL}（はずれ）")
        return

    score += 1
    if score < GOAL:
        target_x = random.randint(RADIUS, WIDTH - RADIUS)
        target_y = random.randint(RADIUS, HEIGHT - RADIUS)

    draw()


def restart():
    global score, target_x, target_y
    score = 0
    target_x = WIDTH // 2
    target_y = HEIGHT // 2
    draw()


root = tk.Tk()
root.title("ターゲットクリックゲーム")
root.resizable(False, False)

status = tk.Label(root)
status.pack()

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT,
                   bg="white", highlightthickness=0, borderwidth=0)
canvas.pack()

button = tk.Button(root, text="もう一度", command=restart)
button.pack()

canvas.bind("<Button-1>", on_click)

draw()
root.mainloop()
```
````

```sh
python3 target_game.py
```

![ターゲットクリックゲームの模式図。得点0、白い描画領域の中央に赤い円、「もう一度」ボタン](./figs/12/target_game_ui.svg)

```{note} 演習2
1. 起動直後に円の位置と得点を確認せよ．
2. 円の外側をクリックした後，円をクリックせよ．得点がどのように変わるかを確認せよ．
3. 5点まで進め，クリア後に描画領域をクリックしても得点が増えないことを確認せよ．
4. 「もう一度」を押し，得点と円の位置が初期状態に戻ることを確認せよ．
```

```{hidden-answer} 解答例
- 起動直後は中央に円があり，得点は0である．
- 円の外側をクリックしても得点と円の位置は変わらない．円をクリックすると得点が1になり，円の位置が乱数で決め直される．偶然同じ位置になることもある．
- 5点で円が消えて「クリア！」と表示され，その後の描画領域のクリックでは得点は5のままである．
- 「もう一度」を押すと得点は0に戻り，円が中央に表示される．
```

### ゲームの状態と処理の対応

このゲームでは主に三つの変数で状態を管理している．

| 変数 | 意味 | 初期値 |
| --- | --- | --- |
| `score` | 現在の得点 | 0 |
| `target_x` | 円の中心の $x$ 座標 | 200 |
| `target_y` | 円の中心の $y$ 座標 | 150 |

`WIDTH`，`HEIGHT`，`RADIUS`，`GOAL` はゲームの設定値である．大文字の変数名は，通常の実行中には変更しない設定値であることを示す慣習であり，Pythonが変更を禁止しているわけではない．

| 関数 | 役割 |
| --- | --- |
| `draw()` | 現在の状態に基づいて画面を描く |
| `is_hit(...)` | クリック位置が円の内部または境界にあるか判定する |
| `on_click(event)` | クリックを受け取り，必要なら状態を更新して描画する |
| `restart()` | ゲームを初期状態に戻す |

`global score, target_x, target_y` は，関数の中で関数の外に定義した三つの変数へ代入するための宣言である．今回は短いサンプルとしてこの方法で状態を保持する．大きなプログラムではクラスなどを使って状態をまとめる方法もある．

### 円の当たり判定

円の中心を $(c_x,c_y)$，クリック位置を $(x,y)$ とする．二点間の距離の2乗は

$$
(x-c_x)^2+(y-c_y)^2
$$

である．半径が $r$ の円の内部または境界にある条件は

$$
(x-c_x)^2+(y-c_y)^2\leq r^2
$$

である．平方根を計算しなくても判定できる．$y$ 軸の正の向きが下向きであっても，二点間の距離の計算方法は同じである．

```python
def is_hit(x, y, cx, cy, radius):
    return (x - cx) ** 2 + (y - cy) ** 2 <= radius ** 2
```

```{note} 演習3
初期状態の円の中心は $(200,150)$，半径は20である．次の各点を初期状態でクリックしたと仮定し，当たりかはずれか答えよ．また，はずれの後に当たりが1回あったとき，得点がいくつになるか答えよ．

- $(200,150)$
- $(220,150)$
- $(215,165)$
- $(221,150)$

実際のマウス操作では境界を正確にクリックすることが難しいため，この演習は数式とコードから判定する．
```

```{hidden-answer} 解答例
半径の2乗は $20^2=400$ である．

| クリック位置 | 距離の2乗 | 判定 |
| --- | ---: | --- |
| $(200,150)$ | 0 | 当たり |
| $(220,150)$ | 400 | 当たり |
| $(215,165)$ | 450 | はずれ |
| $(221,150)$ | 441 | はずれ |

境界は `<=` によって当たりに含まれる．はずれでは得点を増やさないため，その後の当たり1回で得点は1になる．
```

### 入力から画面更新まで

`on_click` の処理順序を確認する．

1. 既にクリアしていれば何も変更せずに関数を終了する．
2. `is_hit` で当たり判定を行う．はずれなら得点は変えず，案内を表示して関数を終了する．
3. 当たりなら得点を1増やす．
4. まだクリアしていなければ，円がはみ出さないように新しい中心座標を決める．
5. `draw()` を呼び出し，更新した状態を画面に反映する．

描画するときは，`canvas.delete("all")` で以前の図形を消してから，現在の状態に対応する図形や文字を表示している．これにより古い円が残らない．

### 設定値の変更

```{note} 演習4
ウィンドウを閉じ，`target_game.py` を保存済みであることを確認する．ターミナルで `cp target_game.py target_game_before.py` を実行して比較用のコピーを作成せよ．

1. クリアに必要な得点を3に変更し，円の半径を30に変更せよ．
2. 差分を `diff -u target_game_before.py target_game.py` で確認せよ．
3. 実行し直し，3点でクリアすること，円の直径が60になること，再挑戦すると得点0に戻ることを確認せよ．確認後は `RADIUS = 20` と `GOAL = 5` に戻して保存せよ．
```

````{hidden-answer} 解答例
設定値の二つを変更する．

```python
RADIUS = 30
GOAL = 3
```

差分の一部は次のようになる．

```diff
-RADIUS = 20
-GOAL = 5
+RADIUS = 30
+GOAL = 3
```

描画と当たり判定には共通の `RADIUS` を使い，円の位置を決める際にも `RADIUS` を使っている．そのため描画の大きさ，当たり判定，新しい位置の範囲が同時に変化する．クリア条件と得点表示には共通の `GOAL` を使っているため，3点でクリアする．

````

## 個人課題：生成AIを使ったゲームの改良

ここからは各自で生成AIを使う．共通ゲームを題材に自分で決めたルールを実装し，テストする．

### 作業の進め方

1. 作りたいゲームと追加・変更するルールを決める．
2. 仕様を整理して生成AIへ指示する．
3. コードを保存して実行し，問題があれば修正する．
4. 動作を確認し，結果を `README.md` に記録する．

### 生成AIの選択

[**ChatGPT**](https://chatgpt.com/) を使う場合は前期に作成したアカウントでログインする．必要に応じて[フレッシュマンセミナーI 第4回の講義ノート](https://seminar.k16kgw.com/Class_Josai_Archive/2026/FreshmanSeminarI/contents/word2/)のアカウント作成の節を参照する．普段使っている生成AIを使ってもよい．複数の生成AIに同じ仕様を伝えて提案を比較してもよい．

```{tip} 注意：生成AIへの入力と提案の確認
- **入力する情報**：学籍番号などの個人情報や認証情報を入力しない．
- **実行前の確認**：コードやコマンドを読み，ファイルの削除・外部との通信・追加ソフトウェアの導入など仕様にない処理を含む提案は採用しない．
- **生成AIを使えない場合**：教員に相談し，演習のコードを自分で改良する．仕様と検証の記録は同じ条件で提出する．
```

### 追加・変更するルール

基本版に対して，自分で決めたルールを少なくとも一つ加えるか変更する．色やタイトルの変更だけでなく，プレイヤーの操作や状態の変化，得点・クリアの条件などに関わる変更を選ぶ．

| 変更の候補 | 具体的な仕様の例 |
| --- | --- |
| はずれにペナルティを加える | はずれで1点減らす．得点は0未満にならない |
| ターゲットの大きさを変える | 当たるたびに半径を2小さくする．最小半径は10とする |
| 得点のルールを変える | 円の中心から距離10以内なら2点，それ以外の当たりは1点とする |
| 難易度を選択する | 難易度によって半径や目標得点を変える |
| ターゲットを複数にする | 当たりの円と得点が減る円を表示する |
| 制限時間を導入する | 30秒以内に目標得点に達するとクリアとなる（発展） |

1回で2点以上を加えるルールでは，目標得点を飛び越してもクリアできるように「目標得点以上」と定める．

### 個人課題のプロンプト

次のテンプレートに自分の仕様を記入して選んだ生成AIに入力する．演習の `target_game.py` を添えて改良を頼む方法と，仕様だけを伝えて新規作成を頼む方法がある．

```text
Python 3とtkinterを使って，ターゲットクリックゲームを作成してください．

【作りたいゲーム】
（自分が実現したいゲームの目的を記入）

【基本の仕様】
・入力：【マウスで何を操作するか】
・状態と初期状態：【記録する変数とそれぞれの初期値】
・得点とルール：【当たり・はずれに応じた更新】
・出力：【画面に表示するもの】
・終了条件：【いつクリアまたはゲームオーバーになるか】
・再挑戦：【どの操作で何を初期値に戻すか】

【追加・変更するルール】
（何を変更するか．得点の下限などの境界条件も記入）

【維持する条件】
（追加機能を入れても変更しない既存の動作を具体的に記入）

【実行環境と成果物】
・macOSの授業用Python 3環境で実行する．
・tkinterと標準ライブラリのみを利用する．
・外部の画像ファイルやネットワーク通信は使わない．
・my_click_game.pyの1ファイルで実行できるようにする．
・状態の管理，入力の処理，判定，描画の箇所を説明する．
・今回の仕様を確認するための操作と期待結果を提案する．

（改良を依頼する場合は共通コードをここに貼り付ける）
```

ゲームを生成した後に追加機能を依頼する場合は，変更前のファイルを `cp` で別名保存する．変更したい内容と維持する条件を指示し，変更後は `diff -u` で確認する．一度に多くの変更を求めず，動作を確認しながら進める．

### 実行と修正

生成されたコードを確認し，`my_click_game.py` として保存する．

```sh
python3 my_click_game.py
```

ウィンドウが表示されたら実際に操作する．エラーが発生した場合は，どのような操作をしたか，どのようなエラーが表示されたかを確認する．生成AIへ修正を依頼するときは，該当するコード，エラー，期待していた動作を伝える．

### 動作確認と記録

少なくとも三つのテストを行う．基本機能，自分が追加した機能，終了または再挑戦に関する確認を含める．各テストでは実行する前に期待結果を考え，実際の結果と比較する．生成AIの提案したテストも，自分で妥当性を判断する．

はずれで1点減るルールのテスト例を示す．追加したルールに合わせて操作と期待結果を決める．

| 初期条件 | 操作 | 期待結果 | 実際の結果 |
| --- | --- | --- | --- |
| 得点0 | 当たりを1回 | 得点1になる | 自分で記録 |
| 得点1 | はずれを1回 | 得点0になる | 自分で記録 |
| 得点0 | はずれを1回 | 得点0のままになる | 自分で記録 |
| クリア後 | Canvasをクリック | 得点は変化しない | 自分で記録 |
| クリア後 | 「もう一度」を押す | 初期状態に戻る | 自分で記録 |

動作が期待結果と一致しなかった場合は，何が異なるかを記録し，必要なら生成AIに修正を依頼する．修正後は追加機能だけでなく，元から存在する機能も確認する．

````{warning} 課題：自分のルールを持つクリックゲーム
1. [第%s節](#lesson12-target-spec)のターゲットクリックゲームを基に，ルールを少なくとも一つ変更または追加したGUIゲーム `my_click_game.py` を `tkinter` で作成せよ．
2. 自分で作成したプロンプトを生成AIに入力し，生成されたコードを確認して実行せよ．
3. 仕様に基づくテストを少なくとも三つ実施せよ．
4. 後掲の[READMEの記入例](#assignment-12-answer)を参考に，ゲームの仕様，実行方法，自分で考えた変更，生成AIへの指示と採否の理由，テストの結果を `README.md` に記録せよ．入力を処理する箇所と得点などの状態を更新する箇所も自分の言葉で説明せよ．

生成AIを使わずに取り組んだ場合は，その旨と自分で行った変更・確認を記録すること．
````

<!-- 生成AIの出力は学生によって異なるため，課題には単一の解答コードを設けない． -->

「まとめ」の後に[発展的課題2問](#advanced-assignments-12)を掲載している．

(assignment-12-answer)=
### READMEの記入例

````md
# ゲームの名称

## 目的と仕様

（ゲームの目的，操作，得点のルール，終了条件，再挑戦の条件）

## 実行方法

```sh
python3 my_click_game.py
```

## 自分で考えた変更

（変更した機能と，それを選んだ理由）

## 生成AIへの指示と判断

（実際に入力した主なプロンプト，提案の採否と理由．AIを使えなかった場合は代替作業を記入）

## コードの説明

（入力の処理と状態を更新する箇所について，自分の言葉で説明する）

## 動作確認

| 初期条件 | 操作 | 期待結果 | 実際の結果 |
| --- | --- | --- | --- |
| | | | |
| | | | |
| | | | |
````

### 提出方法

WebClassの「第12回課題」から次の2ファイルを提出する．

| 提出ファイル | 内容 |
| --- | --- |
| `my_click_game.py` | 自分で仕様を決めて作成・改良したゲーム |
| `README.md` | 仕様，実行方法，生成AIへの指示，コードの説明，動作確認の記録 |

ゲームの機能の多さやコードの長さではなく，自分で仕様を考えたこと，仕様に沿って動作すること，コードと実行結果を確認できていることを重視する．授業時間内に完成しない場合は提出期限までに仕上げる．

### 提出期限

<span style="color: red; ">12月18日(金)23:59まで</span>

質問等がある場合には

- メール kkagawa@josai.ac.jp
- Teamsのチャット
- WebClassのメッセージ

などで連絡してください．

## まとめ

- **ゲームの構造**：入力を受け取り，ルールに基づいて状態を更新し，画面に反映する．
- **仕様を決めること**：何を実現したいか，どのように動けばよいかを人間が決め，生成AIに伝える．
- **GUIと座標**：`tkinter` ではウィンドウを作り，Canvasに描画し，クリックなどのイベントに対応する処理を登録できる．
- **生成AIの出力の検証**：生成されたコードを実行して操作し，仕様と結果を比較する．問題があれば条件を明確にして修正する．

次回は今回の開発手順を活用し，自分で考えたゲームの企画・制作・改良に取り組む．

(advanced-assignments-12)=
## 発展的課題（追加点対象，必ずしも取り組まなくて良い）

発展的課題の提出は**任意**である．片方だけでも両方でも提出でき，内容に応じて追加点の対象とする．提出する場合は[発展的課題の提出方法](#advanced-submission-12)を確認すること．

### 得点に応じたターゲットの縮小

````{note} 発展的課題1：ターゲットの半径と当たり判定
当たるたびに円が小さくなる版を作成せよ．`target_game.py` を複製して `shrinking_target.py` として保存し，次の仕様に変更せよ．

- **クリア条件**：得点が8点に達するとクリアになる．
- **円の半径**：初期値は20とする．当たりごとに2ずつ小さくし，下限は10とする．

1. 描画と当たり判定には同じ半径を使え．当たりが出た後に円を再配置するときは，縮小後の半径で円全体がCanvasに収まる範囲を求めよ．
2. 最初の当たりで半径が18になることを確認せよ．その円の中心から横に19ピクセルずれた，Canvas内の点を選んでクリックし，はずれになることを確かめよ．5点で半径10になり，6点・7点でも半径10のままであることを確認せよ．
3. はずれでは半径が変わらず，8点でクリアし，「もう一度」で得点0・半径20・中央の円に戻ることを確認せよ．
4. 通常課題の `README.md` に「発展的課題1」の見出しを付け，得点0・1・5・6の半径とクリア・再挑戦の確認結果を追記せよ．

**ZIPに入れるファイル**：`shrinking_target.py`．
````

````{hidden-answer} 発展的課題1の解答例
変更箇所は次のとおりである．

```diff
--- target_game.py
+++ shrinking_target.py
@@ -4,13 +4,21 @@
 WIDTH = 400
 HEIGHT = 300
 RADIUS = 20
-GOAL = 5
+GOAL = 8
+MIN_RADIUS = 10

 score = 0
 target_x = WIDTH // 2
 target_y = HEIGHT // 2


+def current_radius():
+    radius = RADIUS - 2 * score
+    if radius < MIN_RADIUS:
+        return MIN_RADIUS
+    return radius
+
+
 def draw():
     canvas.delete("all")
     status.config(text=f"得点：{score} / {GOAL}")
@@ -19,8 +27,9 @@
         canvas.create_text(WIDTH // 2, HEIGHT // 2,
                            text="クリア！", font=("TkDefaultFont", 24))
     else:
-        canvas.create_oval(target_x - RADIUS, target_y - RADIUS,
-                           target_x + RADIUS, target_y + RADIUS,
+        radius = current_radius()
+        canvas.create_oval(target_x - radius, target_y - radius,
+                           target_x + radius, target_y + radius,
                            fill="tomato", outline="")


@@ -34,14 +43,15 @@
     if score >= GOAL:
         return

-    if not is_hit(event.x, event.y, target_x, target_y, RADIUS):
+    if not is_hit(event.x, event.y, target_x, target_y, current_radius()):
         status.config(text=f"得点：{score} / {GOAL}（はずれ）")
         return

     score += 1
     if score < GOAL:
-        target_x = random.randint(RADIUS, WIDTH - RADIUS)
-        target_y = random.randint(RADIUS, HEIGHT - RADIUS)
+        radius = current_radius()
+        target_x = random.randint(radius, WIDTH - radius)
+        target_y = random.randint(radius, HEIGHT - radius)

     draw()
```

**コードの補足**

- **半径の計算**：得点から半径を求める．得点が0から7まで増えるとき，半径は順に20，18，16，14，12，10，10，10になる．
- **半径を求める時点**：当たり判定には得点を増やす前の半径を使い，再配置には得点を増やした後の半径を使う．
- **再挑戦**：`restart()` が得点を0に戻すため，半径も20に戻る．
````

### 制限時間と再挑戦

クリックがなくても残り時間を更新するには，イベントループに処理を予約する．

- [`root.after(100, tick)`](https://www.tcl-lang.org/man/tcl8.6/TclCmd/after.htm)：100ミリ秒後を目安に `tick` 関数を1回呼び出すよう予約する．`tick` の末尾で次の呼び出しを予約すると，クリックを待たずに表示を更新できる．
- [`monotonic()`](https://docs.python.org/ja/3/library/time.html#time.monotonic)：時刻の手動変更などで逆戻りしない時計の値を秒で返す．開始時の値に30を加えて締切を記録し，そこから現在の値を引いて残り時間を求める．
- [`ceil()`](https://docs.python.org/ja/3/library/math.html#math.ceil)：値以上の最小の整数を返す．例えば残り0.2秒は1秒と表示する．時間切れの判定には丸める前の値を使う．

````{note} 発展的課題2：30秒の制限時間
制限時間を設けた版を作成せよ．`target_game.py` を複製して `timed_target.py` として保存し，次の仕様に変更せよ．起動時と再挑戦時に残り時間を30秒に設定し，得点と残り時間をそれぞれ画面に表示する．

1. クリックしなくても残り時間を更新せよ．30秒が経過する前に5点に達したら「クリア！」と表示し，残り時間の表示をその時点の値に止めよ．
2. 5点に達する前に残り時間が0以下になったら「時間切れ」と表示して円を消せ．クリア後と時間切れ後のクリックでは得点を変えないこと．
3. 「もう一度」を押すと得点0・残り30秒・中央の円に戻るようにせよ．プレイ中に「もう一度」を続けて押してもカウントダウンが重複しないことを確認せよ．
4. **時間切れ**と**時間内のクリア**の両方を試し，それぞれの終了後にクリックして得点が変わらないことと，再挑戦で初期状態に戻ることを確認せよ．
5. 通常課題の `README.md` に「発展的課題2」の見出しを付け，時間切れ・時間内クリア・再挑戦で行った操作と確認結果を追記せよ．

**ZIPに入れるファイル**：`timed_target.py`．
````

````{hidden-answer} 発展的課題2の解答例
変更箇所は次のとおりである．

```diff
--- target_game.py
+++ timed_target.py
@@ -1,22 +1,30 @@
 import random
 import tkinter as tk
+from math import ceil
+from time import monotonic

 WIDTH = 400
 HEIGHT = 300
 RADIUS = 20
 GOAL = 5
+TIME_LIMIT = 30

 score = 0
 target_x = WIDTH // 2
 target_y = HEIGHT // 2
+deadline = 0
+time_up = False


 def draw():
     canvas.delete("all")
     status.config(text=f"得点：{score} / {GOAL}")

-    if score >= GOAL:
+    if time_up:
         canvas.create_text(WIDTH // 2, HEIGHT // 2,
+                           text="時間切れ", font=("TkDefaultFont", 24))
+    elif score >= GOAL:
+        canvas.create_text(WIDTH // 2, HEIGHT // 2,
                            text="クリア！", font=("TkDefaultFont", 24))
     else:
         canvas.create_oval(target_x - RADIUS, target_y - RADIUS,
@@ -28,10 +36,33 @@
     return (x - cx) ** 2 + (y - cy) ** 2 <= radius ** 2


+def check_time():
+    global time_up
+
+    if time_up:
+        return True
+
+    seconds_left = deadline - monotonic()
+    if seconds_left <= 0:
+        time_up = True
+        clock.config(text="残り時間：0秒")
+        draw()
+        return True
+
+    clock.config(text=f"残り時間：{ceil(seconds_left)}秒")
+    return False
+
+
+def tick():
+    if score < GOAL:
+        check_time()
+    root.after(100, tick)
+
+
 def on_click(event):
     global score, target_x, target_y

-    if score >= GOAL:
+    if score >= GOAL or check_time():
         return

     if not is_hit(event.x, event.y, target_x, target_y, RADIUS):
@@ -47,10 +78,13 @@


 def restart():
-    global score, target_x, target_y
+    global score, target_x, target_y, deadline, time_up
     score = 0
     target_x = WIDTH // 2
     target_y = HEIGHT // 2
+    deadline = monotonic() + TIME_LIMIT
+    time_up = False
+    clock.config(text=f"残り時間：{TIME_LIMIT}秒")
     draw()


@@ -61,6 +95,9 @@
 status = tk.Label(root)
 status.pack()

+clock = tk.Label(root)
+clock.pack()
+
 canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT,
                    bg="white", highlightthickness=0, borderwidth=0)
 canvas.pack()
@@ -70,5 +107,6 @@

 canvas.bind("<Button-1>", on_click)

-draw()
+restart()
+tick()
 root.mainloop()
```

**コードの補足**

- **残り時間の更新**：`check_time()` で時間切れを判定し，残り時間を表示する．`tick()` は初回だけ直接呼び出し，以降は1回ずつ次の処理を予約する．
- **時間切れの判定**：クリック処理でも締切を調べるため，次の画面更新を待っている間に締切を過ぎても加点されない．
- **クリアと再挑戦**：クリア後は表示を更新しない．`restart()` は締切を更新するだけで `tick()` を呼び出さないため，再挑戦しても更新処理は増えない．
````

(advanced-submission-12)=
### 発展的課題の提出方法

発展的課題を提出する場合は，下の表にあるファイルを**1つのZIPファイルにまとめる**．ファイル名は `advanced12.zip` とし，WebClassの「第12回課題」に追加で提出する．片方だけ提出する場合は1ファイル，両方を提出する場合は2ファイルを同じZIPに入れる．

| 提出する課題 | ZIPに入れるファイル | `README.md` に追記する内容 |
| --- | --- | --- |
| 発展的課題1 | `shrinking_target.py` | 得点0・1・5・6の半径と，クリア・再挑戦の確認結果 |
| 発展的課題2 | `timed_target.py` | 時間切れ・時間内クリア・再挑戦で行った操作と確認結果 |

発展的課題の記録は通常課題の `README.md` に追記する．通常課題の `my_click_game.py` と `README.md` はZIPに入れず，個別に提出する．

**ターミナルでのZIPの作成**

まず `12` フォルダへ移動する．

```sh
cd ~/Fresh2/12
```

提出する課題に合わせて次のうち**1行だけ**を実行する．作り直すときは既存のZIPを別のフォルダに移しておく．

```sh
# 発展的課題1のみ
zip advanced12.zip shrinking_target.py

# 発展的課題2のみ
zip advanced12.zip timed_target.py

# 両方の発展的課題
zip advanced12.zip shrinking_target.py timed_target.py
```

提出前に `unzip -l` で中身を一覧表示し，選んだ課題のファイルだけが入っていることを確認する．

```sh
unzip -l advanced12.zip
```
