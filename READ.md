<a name="contents"></a>

# テンソル幾何入門 I　試読版

テンソルの変換可能性から距離空間へ

第1・5・6章から二節ずつを収めました。各節末の「この節について質問・修正依頼を書く」を押すと、原稿の版と節番号を記入した下書きが開きます。送信するまで投稿されません。

- [1.1 ひとつの添字を共有する](#s1)
- [1.2 ランクを写像で読む](#s2)
- [5.1 最大値を取る前に](#s3)
- [5.2 一つの測り方で全ての冪を見る](#s4)
- [6.1 線をつなぐと距離が生まれる](#s5)
- [6.2 三本の線と一つの番号](#s6)

<a name="s1"></a>

## 1.1 ひとつの添字を共有する

<a name="cards"></a>

三人にそれぞれ二枚のカードを渡す。どのカードにも、表には 1 か 2 が、裏にはベクトルが一つ書かれている。三人の手元にあるベクトルを順に $a_i,b_i,c_i$ としよう。表の番号が同じでも、裏に書かれたベクトルは人ごとに違ってよい。

<a name="choice"></a>

三人が同じ番号を一つ選び、裏のベクトルをテンソル積にする。可能な二通りの結果を足すと


```math
a_1\otimes b_1\otimes c_1+a_2\otimes b_2\otimes c_2
```


を得る。ここで番号を各自が独立に選んだらどうなるだろう。八通りの結果を足したものは


```math
(a_1+a_2)\otimes(b_1+b_2)\otimes(c_1+c_2)
```


と、かえって一項にまとまってしまう。

<a name="why"></a>

差を生んだのは、三人の選択がどこで結びついているかだ。最初の和には $a_1\otimes b_2\otimes c_1$ という組合せが現れない。この制約を、カードの裏にどんなベクトルを書くかとは切り離して記述したい。

<a name="diag"></a>

**定義 1　対角テンソル**　体 $k$ 上で $k^r$ の標準基底を $e_1,\ldots,e_r$ とする。三人が同じ番号を参照する仕組みを


```math
\Delta_3(r)=\sum_{i=1}^r e_i\otimes e_i\otimes e_i
```


と書く。成分を三つの添字で書けば、三つが一致する場所でだけ値が 1 になる。これが「対角」の意味である。

[この節について質問・修正依頼を書く](https://github.com/KyosukeHigashida/tensor_geometry_for_human/issues/new?title=%E3%80%90%E8%A9%A6%E8%AA%AD%E3%80%911.1+%E3%81%B2%E3%81%A8%E3%81%A4%E3%81%AE%E6%B7%BB%E5%AD%97%E3%82%92%E5%85%B1%E6%9C%89%E3%81%99%E3%82%8B&body=sample.md+%2F+d2c71feef6+%2F+1.1+%E3%81%B2%E3%81%A8%E3%81%A4%E3%81%AE%E6%B7%BB%E5%AD%97%E3%82%92%E5%85%B1%E6%9C%89%E3%81%99%E3%82%8B%0A%0A%E8%A9%B2%E5%BD%93%E7%AE%87%E6%89%80%0A%0A%3E+%0A%0A%E8%B3%AA%E5%95%8F%E3%83%BB%E4%BF%AE%E6%AD%A3%E4%BE%9D%E9%A0%BC%0A%0A)　・　[目次へ](#contents)

---

<a name="s2"></a>

## 1.2 ランクを写像で読む

<a name="local"></a>

カードの裏を書き込む操作は、基底ベクトルの行き先を決める操作である。例えば $e_i\mapsto a_i$ と決めると、線形写像 $A:k^r\to U$ が一意に定まる。同様に $B,C$ を選べば


```math
(A\otimes B\otimes C)\Delta_3(r)
=\sum_{i=1}^r a_i\otimes b_i\otimes c_i.
```

<a name="restriction"></a>

**定義 2　局所線形写像による変換**　各因子に一つずつ線形写像を施して $S$ から $T$ が得られるとき、$T\preceq S$ と書く。英語では $T$ を $S$ の restriction という。写像の行き先が記号の左に来る。小さい側に、手元の材料から作れるものを置いた。

<a name="rank"></a>

**命題 1**　非零テンソル $T\in U\otimes V\otimes W$ を純テンソルの和で表す最小項数を $R(T)$ とする。このとき


```math
R(T)=\min\{r\ge 1\mid T\preceq\Delta_3(r)\}.
```

<a name="proof"></a>

**証明**　上の等式を左から読めば、変換があれば高々 $r$ 項の表示が得られる。右から読めば、表示を一つ決めるたびに、各項の三つの因子をそれぞれ $A,B,C$ の第 $i$ 列に指定できる。どちらの読み方でも同じ $r$ が使える。よって最小値は等しい。　□

<a name="check"></a>

**手を動かす**　$T=u\otimes v\otimes w_1+u\otimes v\otimes w_2$ で $u,v,w_1+w_2$ は非零とする。カードは何枚まで減らせるか。

<a name="answer"></a>

<details>
<summary>解答を読む</summary>

第三の人が裏に $w_1+w_2$ と書けば、各人一枚で足りる。表示に使った枚数と、必要な最小枚数は区別しよう。

</details>

[この節について質問・修正依頼を書く](https://github.com/KyosukeHigashida/tensor_geometry_for_human/issues/new?title=%E3%80%90%E8%A9%A6%E8%AA%AD%E3%80%911.2+%E3%83%A9%E3%83%B3%E3%82%AF%E3%82%92%E5%86%99%E5%83%8F%E3%81%A7%E8%AA%AD%E3%82%80&body=sample.md+%2F+d2c71feef6+%2F+1.2+%E3%83%A9%E3%83%B3%E3%82%AF%E3%82%92%E5%86%99%E5%83%8F%E3%81%A7%E8%AA%AD%E3%82%80%0A%0A%E8%A9%B2%E5%BD%93%E7%AE%87%E6%89%80%0A%0A%3E+%0A%0A%E8%B3%AA%E5%95%8F%E3%83%BB%E4%BF%AE%E6%AD%A3%E4%BE%9D%E9%A0%BC%0A%0A)　・　[目次へ](#contents)

---

<a name="s3"></a>

## 5.1 最大値を取る前に

<a name="setting"></a>

ここでは体 $k$ と因子の数 $d\ge 2$ を固定する。各因子が有限次元のテンソルの同型類全体を $\mathcal T$ とする。各空間を座標空間に取り替えれば、これは集合として扱える。第1章の[変換](#restriction)も $d$ 因子に拡張して使う。

<a name="spectrum"></a>

**定義 3　スペクトル**　$F:\mathcal T\to\mathbb R_{\ge 0}$ のうち、零と単位を保ち、$S\preceq T$ ならば $F(S)\le F(T)$ を満たし、さらに


```math
F(S\oplus T)=F(S)+F(T),
```




```math
F(S\boxtimes T)=F(S)F(T)
```


を満たすもの全体を $X$ と書く。直和は各因子で二つのブロックを分け、積は対応する因子を組にする。単位は各因子が一次元のテンソル $1$ である。

<a name="example"></a>

例えば、第一因子と残りの因子の間でテンソルを行列に開き、そのランクを取ると $X$ の点が得られる。局所線形写像は行列の左右からの積に、直和は零の行や列を除けばブロック対角和に、積は行と列の並べ替えを除けば行列の Kronecker 積に移るからだ。特に $X$ は空でない。

<a name="bound"></a>

[対角テンソル](#diag) $\Delta_d(r)$ は単位の $r$ 個の直和だから、どの $F$ でも値は $r$ である。[命題 1](#rank) の証明は因子の数によらない。従って


```math
0\le F(T)\le R(T).
```


$R(0)=0$ とした。右辺は $T$ ごとに異なる。この違いを残したままコンパクト性を得たい。

[この節について質問・修正依頼を書く](https://github.com/KyosukeHigashida/tensor_geometry_for_human/issues/new?title=%E3%80%90%E8%A9%A6%E8%AA%AD%E3%80%915.1+%E6%9C%80%E5%A4%A7%E5%80%A4%E3%82%92%E5%8F%96%E3%82%8B%E5%89%8D%E3%81%AB&body=sample.md+%2F+d2c71feef6+%2F+5.1+%E6%9C%80%E5%A4%A7%E5%80%A4%E3%82%92%E5%8F%96%E3%82%8B%E5%89%8D%E3%81%AB%0A%0A%E8%A9%B2%E5%BD%93%E7%AE%87%E6%89%80%0A%0A%3E+%0A%0A%E8%B3%AA%E5%95%8F%E3%83%BB%E4%BF%AE%E6%AD%A3%E4%BE%9D%E9%A0%BC%0A%0A)　・　[目次へ](#contents)

---

<a name="s4"></a>

## 5.2 一つの測り方で全ての冪を見る

<a name="compact"></a>

**補題 1**　各点収束の位相で $X$ はコンパクトである。

<a name="product"></a>

**証明**　直前の評価により $X$ を積空間


```math
K=\prod_{T\in\mathcal T}[0,R(T)]
```


の部分集合とみなせる。各因子がコンパクトだから、Tychonoff の定理により $K$ もコンパクトである。積位相を選んだのは、評価 $p_T(f)=f(T)$ を全て連続にするためである。

<a name="closed"></a>

例えば乗法性を一組 $S,T$ に限って課すことは、連続関数 $p_{S\boxtimes T}-p_Sp_T$ の零点集合を取ることに等しい。単調性も $S\preceq T$ ごとに $p_S-p_T\le 0$ という閉条件になる。加法性と零・単位の条件も同様である。これら全ての共通部分が $X$ なので、$X$ は $K$ の閉部分集合である。　□

<a name="lower"></a>

いま $T$ を固定する。$p_T$ は空でないコンパクト空間 $X$ 上で最大値を取る。しかも任意の $m\ge 1$ について


```math
F(T)^m=F(T^{\boxtimes m})\le R(T^{\boxtimes m}).
```


両辺の $m$ 乗根を取り、$m$ について下限を取れば


```math
\max_{F\in X} F(T)\le \widetilde R(T).
```


右辺は第3章で導入する漸近ランクである。極限と下限の一致にはランクの劣乗法性を使った。

<a name="gap"></a>

ここで何が残ったか。最大値を達成する $F$ が存在しても、その値が右辺に届く保証はまだない。逆向きの不等式を得るには、変換できないという事実から、それを検出する $F$ を作る必要がある。これがこの先の分離定理の役割である。

[この節について質問・修正依頼を書く](https://github.com/KyosukeHigashida/tensor_geometry_for_human/issues/new?title=%E3%80%90%E8%A9%A6%E8%AA%AD%E3%80%915.2+%E4%B8%80%E3%81%A4%E3%81%AE%E6%B8%AC%E3%82%8A%E6%96%B9%E3%81%A7%E5%85%A8%E3%81%A6%E3%81%AE%E5%86%AA%E3%82%92%E8%A6%8B%E3%82%8B&body=sample.md+%2F+d2c71feef6+%2F+5.2+%E4%B8%80%E3%81%A4%E3%81%AE%E6%B8%AC%E3%82%8A%E6%96%B9%E3%81%A7%E5%85%A8%E3%81%A6%E3%81%AE%E5%86%AA%E3%82%92%E8%A6%8B%E3%82%8B%0A%0A%E8%A9%B2%E5%BD%93%E7%AE%87%E6%89%80%0A%0A%3E+%0A%0A%E8%B3%AA%E5%95%8F%E3%83%BB%E4%BF%AE%E6%AD%A3%E4%BE%9D%E9%A0%BC%0A%0A)　・　[目次へ](#contents)

---

<a name="s5"></a>

## 6.1 線をつなぐと距離が生まれる

<a name="wire"></a>

三つの因子に $A,B,C$ と名前をつけ、地点と呼ぶ。二地点だけで番号を共有する[対角テンソル](#diag)をワイヤーと呼ぼう。例えば


```math
E_{AB}=\sum_{i=0}^1 e_i^A\otimes e_i^B\otimes 1^C.
```


第三因子は一次元である。以下、こうした自明な因子は式から省くが、どの地点にあるかは添字に残す。

<a name="join"></a>

$A,B$ の間と $B,C$ の間に一本ずつワイヤーを置く。その積は


```math
\sum_{i,j=0}^1 e_i^A\otimes(e_i^B\otimes e_j^B)\otimes e_j^C.
```


第一章のカードに戻ると、真ん中の人だけが二つの番号を同時に見ている。そこで $B$ に、二つの番号が一致する項だけを残してもらう。

<a name="contract"></a>

具体的には $e_i^B\otimes e_j^B\mapsto\delta_{ij}$ を線形に延長する。すると和には $i=j$ の二項が残り、両端に $E_{AC}$ ができる。つまり


```math
E_{AC}\preceq E_{AB}\boxtimes E_{BC}.
```

<a name="distance"></a>

[スペクトル](#spectrum)の点 $F$ を一つ取り、異なる地点で $d_F(A,B)=\log_2 F(E_{AB})$、同じ地点で $d_F(A,A)=0$ と置く。$1\preceq E_{AB}$ なので対数は非負である。先ほどの変換に単調性と乗法性を使い、対数を取ると


```math
d_F(A,C)\le d_F(A,B)+d_F(B,C).
```


対称性も明らかだから、これは擬距離である。ここまで三地点の座標を一度も決めていない。

[この節について質問・修正依頼を書く](https://github.com/KyosukeHigashida/tensor_geometry_for_human/issues/new?title=%E3%80%90%E8%A9%A6%E8%AA%AD%E3%80%916.1+%E7%B7%9A%E3%82%92%E3%81%A4%E3%81%AA%E3%81%90%E3%81%A8%E8%B7%9D%E9%9B%A2%E3%81%8C%E7%94%9F%E3%81%BE%E3%82%8C%E3%82%8B&body=sample.md+%2F+d2c71feef6+%2F+6.1+%E7%B7%9A%E3%82%92%E3%81%A4%E3%81%AA%E3%81%90%E3%81%A8%E8%B7%9D%E9%9B%A2%E3%81%8C%E7%94%9F%E3%81%BE%E3%82%8C%E3%82%8B%0A%0A%E8%A9%B2%E5%BD%93%E7%AE%87%E6%89%80%0A%0A%3E+%0A%0A%E8%B3%AA%E5%95%8F%E3%83%BB%E4%BF%AE%E6%AD%A3%E4%BE%9D%E9%A0%BC%0A%0A)　・　[目次へ](#contents)

---

<a name="s6"></a>

## 6.2 三本の線と一つの番号

<a name="cut"></a>

第一因子 $A$ で行列に開く[ランク](#example)を $F$ に取ってみよう。$E_{AB}$ と $E_{AC}$ は切断をまたぐのでランク 2、$E_{BC}$ は $A$ 側が一次元なのでランク 1 である。従って


```math
d_F(A,B)=d_F(A,C)=1,\quad d_F(B,C)=0.
```


異なる二地点の距離が零になった。測り方がこの二地点を区別しないのである。

<a name="matrix"></a>

今度は三辺に独立な番号を一つずつ置き、それぞれ $1$ から $n$ まで動かす。各頂点で出会う二つの番号をまとめて書けば


```math
M_n=\sum_{i,j,k=1}^n e_{ij}^A\otimes e_{jk}^B\otimes e_{ki}^C.
```


最初の二因子に行列の成分 $x_{ij},y_{jk}$ を代入すると、$e_{ki}^C$ の係数は $\sum_j x_{ij}y_{jk}$ となる。出力の添字を入れ替えれば行列積である。

<a name="triangle"></a>

$n=2$ とすると各辺が一本のワイヤーなので、乗法性から


```math
\log_2 F(M_2)=d_F(A,B)+d_F(B,C)+d_F(C,A).
```


一方、$r$ 項のランク分解では三人が一つの項番号を共有する。従って $M_2\preceq\Delta_3(r)$ であり、上の周長は $\log_2 r$ 以下になる。

<a name="end"></a>

最初の切断なら周長は 2 だから $r\ge 4$。同じ議論をテンソル冪に施してもこの下界は残る。では、周長が 2 を超えるような $F$ はあるか。三角形を紙に描き直すだけでは答えられない。三辺の長さは、全てのテンソルを同時に測る一つの $F$ から来なければならないからだ。

[この節について質問・修正依頼を書く](https://github.com/KyosukeHigashida/tensor_geometry_for_human/issues/new?title=%E3%80%90%E8%A9%A6%E8%AA%AD%E3%80%916.2+%E4%B8%89%E6%9C%AC%E3%81%AE%E7%B7%9A%E3%81%A8%E4%B8%80%E3%81%A4%E3%81%AE%E7%95%AA%E5%8F%B7&body=sample.md+%2F+d2c71feef6+%2F+6.2+%E4%B8%89%E6%9C%AC%E3%81%AE%E7%B7%9A%E3%81%A8%E4%B8%80%E3%81%A4%E3%81%AE%E7%95%AA%E5%8F%B7%0A%0A%E8%A9%B2%E5%BD%93%E7%AE%87%E6%89%80%0A%0A%3E+%0A%0A%E8%B3%AA%E5%95%8F%E3%83%BB%E4%BF%AE%E6%AD%A3%E4%BE%9D%E9%A0%BC%0A%0A)　・　[目次へ](#contents)

---

原稿版 `d2c71feef6`　／　[参考文献と構成案](GUIDE.md)
