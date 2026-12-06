### コマンドライン引数の受け取り：`argparse`

これまでのプログラムでは分割数などの設定値をPythonファイルに直接記述してきた．コマンドライン引数を利用すると，ファイルを編集せずに実行時の設定を変更できる．

**`argparse`**：コマンドライン引数を受け取るためのPythonの標準ライブラリ．次の例を `show_sizes.py` に保存する．

```python
import argparse

parser = argparse.ArgumentParser(description="分割数を受け取る")
parser.add_argument("--sizes", nargs="+", type=int, required=True)
args = parser.parse_args()

print(args.sizes)
```

```sh
python3 show_sizes.py --sizes 20 40 80
```

**出力例**

```text
[20, 40, 80]
```

```{dropdown} コードの補足
- `ArgumentParser`：コマンドライン引数の設定を管理する．
- `add_argument`：受け付ける引数を定義する．`--sizes` は引数の名前である．
- `nargs="+"`：値を1個以上受け取る．
- `type=int`：受け取った値を整数に変換する．
- `required=True`：`--sizes` の指定を必須にする．
- `parse_args()`：コマンドライン引数を読み取り，設定された条件に合っているか確認する．`args.sizes` で受け取った整数のリストを参照できる．
```

引数の指定方法は次のコマンドでも確認できる．

```sh
python3 show_sizes.py --help
```

分割数の範囲や順序など，問題に固有の条件は `if` 文などで確認する．条件を満たさない場合は `parser.error("理由")` を使うと，理由を表示してプログラムを終了できる．

````{note} 発展的課題2：実行時に分割数を指定する数値積分プログラム
課題1の `main.py` を複製し，`main_cli.py` を作成せよ．課題1の被積分関数と区分求積法をそのまま使用する．分割数はファイルに直接記述するのではなく，コマンドライン引数 `--sizes` で指定できるようにせよ．

1. `argparse` を用いて分割数のリストを受け取る．分割数は2以上100000以下の整数を2個以上指定し，重複のない昇順とする．条件を満たさない場合には理由を表示して終了する．入力の確認は計算や画像保存より前に行うこと．
2. 指定した分割数それぞれについて絶対誤差を計算し，ターミナルに分割数と絶対誤差を表示する．課題1と同様に折れ線グラフを作成し，`graph_cli.png` に保存する．
3. 次の二つのコマンドを `11` フォルダから実行する．ファイルを編集せずに，指定した分割数に対応するグラフを作成できることを確かめる．各実行の直後にターミナルの出力と画像を確認すること．2回目の実行では画像が上書きされる．

   ```sh
   python3 main_cli.py --sizes 20 40 80 160
   python3 main_cli.py --sizes 100 300 1000
   ```

4. 次の誤った入力を試し，理由が表示されることを確認する．この実行では画像を新たに作成したり上書きしたりしないこと．以前の正常な実行で作成した画像が残っていても誤りではない．

   ```sh
   python3 main_cli.py --sizes 20
   ```

5. `README.md` に発展的課題2の実行コマンドと確認結果を追記する．正常な二つの実行について指定した分割数とグラフの点の数を記録し，誤った入力の場合に表示された理由も記す．

ヒント：課題1の `n_values` の定義を，`args.sizes` から値を受け取る処理に置き換えればよい．保存先は `graph_cli.png` とし，通常課題で作成したファイルは上書きしないこと．
````

````{hidden-answer} 発展的課題2の解答例
課題1のコードに引数の受け取りと入力の確認を追加する．次は完成した `main_cli.py` の例である．

```python
import argparse

parser = argparse.ArgumentParser(description="数値積分の絶対誤差を可視化する")
parser.add_argument("--sizes", nargs="+", type=int, required=True)
args = parser.parse_args()
n_values = args.sizes

if len(n_values) < 2:
    parser.error("分割数を2個以上指定してください")

for i in range(len(n_values)):
    if not 2 <= n_values[i] <= 100000:
        parser.error("分割数は2以上100000以下にしてください")
    if i > 0 and n_values[i - 1] >= n_values[i]:
        parser.error("分割数は重複のない昇順にしてください")


def riemann_sum(f, a, b, n):
    width = (b - a) / n
    area = 0
    for i in range(n):
        x = a + i * width
        area = area + f(x) * width
    return area


def f(x):
    return 4 * x ** 3 - x


exact = 1 / 2
errors = []

for n in n_values:
    approximation = riemann_sum(f, 0, 1, n)
    error = abs(approximation - exact)
    errors.append(error)
    print(n, error)

import matplotlib.pyplot as plt
import matplotlib_fontja

fig, ax = plt.subplots()
ax.plot(n_values, errors, marker="o")
ax.set_xlabel("分割数")
ax.set_ylabel("絶対誤差")
ax.set_title("区分求積法の絶対誤差")
ax.grid()
fig.savefig("graph_cli.png")
```

`n_values` にコマンドラインから受け取った整数のリストが入る．入力の確認を計算や画像保存の前に行うことで，条件を満たさない場合には画像を作成・更新せずに終了できる．

1回目の正常な実行では4点，2回目は3点が描かれる．例えば分割数20の絶対誤差は約0.0725，分割数1000では約0.001499である．分割数を1個だけ指定した場合は，分割数を2個以上指定するよう求めるエラーが表示される．

提出する `graph_cli.png` は最後に正常に実行した結果でよい．
````
