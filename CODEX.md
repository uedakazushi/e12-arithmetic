# Cloud Codex で研究を再開する

2026-12-12 / v0.32

研究の正本は [e12-arithmetic の main](https://github.com/uedakazushi/e12-arithmetic/tree/main)。最初に [AGENTS.md](AGENTS.md) と [研究方針](00_research_plan.md) を読む。第一目標は整数上の標識付きモジュライ比較、第二目標は整数係数の族としての HMS。[研究ノート](01_research_notes.md) と [主原稿](papers/e12-arithmetic.tex) は着手課題の指定箇所から読む。

## Cloud 環境を作る

1. Cloud Codex の **Work in → Cloud → Create environment** を開く。
2. `uedakazushi/e12-arithmetic` を選び、作業の基準ブランチを `main` にする。研究全体の入口・更新先として、アクセス可能なら `uedakazushi/research-hub` も環境に追加する。
3. **Install script** に次を指定して実行し、成功を確認して **Publish** する。旧環境の **Setup script** でも同じコマンドを使う。

```bash
bash scripts/setup_codex.sh
```

このファイルをリポジトリに置くだけでは Install script は自動実行されない。画面での設定・実行・Publish は別の操作である。複数リポジトリの環境では、`e12-arithmetic` のルートで上のコマンドを実行する。

公式手順：[Cloud environments](https://learn.chatgpt.com/docs/environments/cloud-environments)・[Codex Cloud（Legacy）](https://learn.chatgpt.com/docs/environments/cloud-environment)。モデルと推論量は Cloud 側で選択し、リポジトリには特定モデル・sandbox・approval の設定を固定しない。

## 依存とアクセス

Python **3.12 を推奨**する（3.11 以上が必要）。セットアップは [requirements-codex.txt](requirements-codex.txt) の固定依存を `.venv` に導入し、不足時には LuaLaTeX・latexmk・日本語 TeX/フォントの必要パッケージを導入する。計算は `.venv/bin/python` で実行する。後続シェルに activation や PATH の変更が残るとは仮定しない。

Install 時には PyPI（`pypi.org`, `files.pythonhosted.org`）と環境イメージの apt ミラーへのアクセスが必要である。apt 導入には root または非対話 sudo が必要。不足する権限やネットワークは設定可能な環境で用意し、失敗を成功扱いしない。

研究中は、正本と hub の取得・反映用に GitHub、一次資料確認用に arXiv と Stacks Project 等への必要なアクセスを用意する。例は `github.com`, `api.github.com`, `raw.githubusercontent.com`, `arxiv.org`, `export.arxiv.org`, `stacks.math.columbia.edu`。追加文献はその一次資料のドメインを必要に応じ許可する。資格情報・トークンをリポジトリへ保存せず、環境または接続サービスの認証機構を使う。

## 再開時の確認と短い検算

次をリポジトリのルートで実行する。`--check` は依存を導入せず、Python の版と import、TeX 入力・フォント・`lualatex.fmt` の存在を検査する。

```bash
git status --short --branch
git ls-remote origin refs/heads/main
bash scripts/setup_codex.sh --check
```

手元の変更と最新 main を確認してから作業する。ネットワークなしで Python だけを確認する場合は `bash scripts/setup_codex.sh --check --python-only` を使う。これは TeX 環境の確認ではない。

必要な範囲の軽い検算と組版は次から始める。全計算の再実行を毎回の前提にしない。

```bash
.venv/bin/python scripts/verify_e12_weighted_trace.py
.venv/bin/python scripts/verify_e12_tangent_reconstruction.py
.venv/bin/python scripts/verify_e12_marked_reconstruction.py
latexmk -norc -r .latexmkrc papers/e12-arithmetic.tex
```

これらの有限検算はモジュライ同値の証明ではない。出力 PDF と SyncTeX は `build/`。セットアップの入力検査と実際の原稿組版も別の確認として報告する。

## 最初の研究タスクに貼り付ける指示

```text
e12-arithmetic の研究を進めてください。
AGENTS.md、00_research_plan.md、および 01_research_notes.md の
「標識付きモジュライ比較の定式化と着手点」を読み、必要な現行本文を確認してください。
第一目標は標識付き圏と標識付き K3 曲面のモジュライの整数上での比較、
第二目標は整数係数の族としての HMS です。この優先順位を守ってください。

圏側は、十二生成対象・B標識・次数0/2の有限射影Hom・proper/right CY類の
内在的条件から全21係数族への実現を証明しました。全Morita射の復元と合わせ、
Noether fppf site上でproper圏のCY標構版は[S/G]、直線版は[S/(G⋊Gm)]です。
smoothnessはF504の可逆性と同値です。最小正規形の代数的部分は任意可換環で成立します。
papers/sections/marked-arity-normal-form.tex と marked-intrinsic-essential.tex が証明の所在です。

幾何側はD(F504)全体でM標識・相対豊富性を持ち、H30豊富なM標識付きK3
モジュライへの射は全整数上の開埋込みです。marked-k3-essential-image.tex を起点に、
この開部分が全標的かを調べてください。豊富標識から十境界曲線、切断付き種数一束、
指定ファイバー以外の整性は従います。全代数閉体上の点を重み(1,6,14,21)・次数42の
係数模型で実現できれば、開埋込みの全射性から非被約・混標数基底の族の同値も従います。
まず標数2・3のquasi-ellipticの可能性と、境界からのWeierstrass正規形を具体化し、
一つの限定定理または具体的な補集合を得てください。
通常のWeierstrass模型の同型が標識境界の同型へ持ち上がるとは仮定しないでください。
43個の最小性は通常Homと合成だけの連続列についての主張です。
42個は全圏のMorita同値に対して十分ですが、その最小性は未主張です。
内在的な平滑圏モジュライとK3モジュライの開部分との同値は証明済みですが、
全K3標的との同値、全非Noether基底の内在的定義との比較、整数族HMSは未証明です。
E12 の特異中心のArtin形式比較と非形式比較を区別し、任意形式級数の評価を使わないでください。
G と G⋊Gm、原始 CY 類の固定と直線の保存、古典的モジュライと非切断 derived moduli、
接 Lie 代数と小標数の同型群スキームを混同しないでください。

計画の再述だけで終えず、証明できる限定命題か具体的な障害を得てください。
有効な成果を日本語 LuaLaTeX の papers/e12-arithmetic.tex に統合し、
ノート・方針・README を現状へ更新してください。未証明箇所と仮定を明記してください。
必要な検算・参照確認・組版を行い、通常コミットで main に反映してから、
research-hub の該当項目を最新の保存内容に基づいて更新してください。
並行変更を保持し、force push と GitHub Actions を行わないでください。
実行・証明点検・組版・研究repo反映・hub反映を別々に報告してください。
権限や接続の不足があれば成果を保持し、未反映の内容と理由を正確に報告してください。
```

## 保存時の確認

PDF、`.venv`、キャッシュ、組版中間物は Git で追跡しない。研究の正本は `main` とし、並行変更を保持して通常コミット・通常の反映を行う。Cloud のタスクブランチから直接 main へ反映できない場合は、成果をコミットや PR として保持し、main 未反映であることと理由を報告する。アクセス制御を迂回しない。

研究 repo と research-hub の反映はそれぞれ確認する。hub にアクセスできない場合も研究成果の保存を進める。GitHub Actions の追加・起動、force push、Library への定常的な二重保存は行わない。詳しい保存許可と緊急保存の扱いは AGENTS.md に従う。
