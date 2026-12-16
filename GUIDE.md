# テンソル幾何入門 I　テンソルの変換可能性から距離空間へ

[試読版HTMLを取得](https://github.com/KyosukeHigashida/tensor_geometry_for_human/raw/refs/heads/main/Tensor.html) 。保存したファイルをMathML対応のブラウザで開く。GitHub上のソース表示やスマートフォンのファイルプレビューでは操作できない場合がある。

## 読書と注釈

- 第1章で用語の導入、第5章で証明の密度、第6章で幾何学への接続を試す。通読用の完成稿はまだ作成していない。
- 一段落内で本文を選択して「選択に注釈」。数式は段落右の＋で式を含めて引用する。範囲を特定できない場合は段落に印を残す。
- 注釈と読書位置はブラウザ内に保存。同じ端末でもファイル名・場所・ブラウザの変更時には「書き出す」でJSONを退避し、新版で「読み込む」。同一IDの既存注釈が優先される。非公開のメモを含むJSONの取り扱いに注意。
- 共有する注釈だけ「GitHubで下書きを開く」。ログインして引用と本文を確認し、Issueを作成する。ローカル注釈や解決状態はGitHubに自動同期されない。Issueはリポジトリの参加者が読める。チャットでまとめて確認を依頼できる。
- 章を改訂する際は既存の段落IDを保持し、廃止IDを再利用しない。旧版の引用は保存した形で表示する。版番号は原稿のSHA-256先頭10桁。

## 構成案

|章|主題|目安|
|---|---|---:|
|1|局所線形写像、対角、ランクとサブランク、行列の分類|18|
|2|直和と積、半環、退化、Wテンソル|16|
|3|漸近的変換、Fekete、補間、行列積|18|
|4|単調な指標、平坦化、エントロピー|16|
|5|コンパクト性、分離、Strassenの双対性の証明|30|
|6|ワイヤー、擬距離、行列積、ユークリッド幾何への入口|22|
|補遺|割線多様体、情報理論、記号・参照|15|

前提は有限次元線形代数、抽象代数と位相の初歩。試読版は第4章の定義を第5章冒頭に再掲し、各節の番号は仮。完成時には第3章の極限の証明、特に逆向きの双対性を第5章のコンパクト性と区別する。第6章で使う擬距離と三角形の計算は本文で導出する。新しいプレプリントの主張は出典・版・検証状況を分ける。

## 再生成

Python 3、Pandoc 3、PDF用にXeLaTeX、amsmath、amssymb、fontspec、geometry、xcolor、Noto Serif CJK JPを使用。リポジトリ直下で python3 build.py を実行すると Tensor.html を更新する。python3 build.py --pdf では同時に Tensor.pdf も生成する。sample.md の見出しごとに一節、@英小文字で段落を識別し、@! は解答用。現在のPDF変換はこの試読用の記法だけに対応する。原稿中の数式はLaTeX、HTMLはPandocのMathML、PDFはXeLaTeXで組版する。

## 出典

- [Christandl, Vrana, Zuiddam, Universal points in the asymptotic spectrum of tensors](https://arxiv.org/abs/1709.07851) — restriction、対角テンソル、漸近スペクトル。
- [OpenAI, Euclidean geometry in the asymptotic spectrum of tensors, §2](https://github.com/openai/math/tree/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026) — ワイヤーと擬距離。今回の試読範囲は行列積指数の新たな値を仮定しない。
