# Cloud Codex で研究を再開する

2026-12-14 / v0.66

正本は [e12-arithmetic の main](https://github.com/uedakazushi/e12-arithmetic/tree/main)。最初に [AGENTS.md](AGENTS.md)、[研究方針](00_research_plan.md)、[研究ノート](01_research_notes.md) の「直交保型形式と wild 還元」を読む。[主稿](papers/e12-arithmetic.tex) は圏の復元、[現在の独立稿](papers/integral-orthogonal-forms.tex) は整直交保型形式と wild 還元、[粗モジュライ稿](papers/categorical-modular-forms.tex) は全整数の粗空間と整 Fourier 環、[HMS 稿](papers/arithmetic-hms.tex) は相対 HMS を収める。各論文の依存と公表判断を分ける。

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

wild 還元稿の有限検算と単独組版は次で再現できる。integral_z は低重みの格子と2・3の規格化例、hermite_defect は整 Hermite 行列・norm 乗法と有限次数、low_f の限定モードは分極の分裂と実際の三代表を検査する。全次数の主張は本文の証明による。

```bash
.venv/bin/python -B scripts/verify_e12_integral_z.py
.venv/bin/python -B scripts/verify_e12_hermite_defect.py
.venv/bin/python -B scripts/verify_e12_low_f_defect.py --linear-only
latexmk -norc -r .latexmkrc papers/integral-orthogonal-forms.tex
.venv/bin/python scripts/verify_publication.py integral-orthogonal-forms
```

先行する粗モジュライ稿では次の三つの有限検算を使う。中心安定化群、原始 cusp の格子恒等式、重み20までの整係数格子を確認するものであり、粗商や全 Fourier 整性の構造証明を計算に置き換えるものではない。

```bash
.venv/bin/python -B scripts/verify_e12_central_stabilizers.py
.venv/bin/python -B scripts/verify_e12_fourier_cusp.py
.venv/bin/python -B scripts/verify_e12_integral_z.py
latexmk -norc -r .latexmkrc papers/categorical-modular-forms.tex
.venv/bin/python scripts/verify_publication.py categorical-modular-forms
```

検算は変更箇所に合わせて選ぶ。arithmetic HMS の基本的な有限計算と単独組版は次で再現できる。これは本文の一般環上の生成証明や解析的入力の検証とは別である。

```bash
.venv/bin/python -B scripts/verify_e12_novikov.py
.venv/bin/python -B scripts/verify_e12_framed_hms.py
.venv/bin/python -B scripts/verify_e12_formal_brauer.py
.venv/bin/python -B scripts/verify_e12_primitive.py
latexmk -norc -r .latexmkrc papers/arithmetic-hms.tex
.venv/bin/python scripts/verify_publication.py arithmetic-hms
```

モジュライ主稿では順に、整数 Hochschild 複体の初期値と証明書、中央の行列因子分解の Hom、作用とトレース、境界の巡回商、標識の交点・座標・Tate の有限 jet を検査する。共通節を変えた場合は、それを読む原稿を組版する。全六稿の組版を済ませた場合、引数なしの照合スクリプトで一括確認できる。

```bash
.venv/bin/python scripts/verify_e12_hh_sectors.py --check certificates/ams_hh_sectors.json
.venv/bin/python scripts/verify_e12_central_mf.py
.venv/bin/python scripts/verify_e12_weighted_trace.py
.venv/bin/python scripts/verify_e12_integral_mckay.py
.venv/bin/python scripts/verify_e12_marked_reconstruction.py
latexmk -norc -r .latexmkrc papers/e12-arithmetic.tex
latexmk -norc -r .latexmkrc papers/e12-research-volume.tex papers/mirror-map-integrality.tex
latexmk -norc -r .latexmkrc papers/arithmetic-hms.tex papers/categorical-modular-forms.tex
.venv/bin/python scripts/verify_publication.py
```

これらの有限検算はモジュライ同値の証明ではない。出力 PDF と SyncTeX は `build/`。セットアップの入力検査と実際の原稿組版も別の確認として報告する。

## 公表準備の再開手順

**現在の指定課題である保型形式稿を公表判断に供する。** 主定理の全整数の粗商、CY 切断環、原始 Fourier 整格子を中心とする。新しい有限作用射と収縮の証明は新稿にあり、圏の復元と小標数の局所解消は companion の明示的な入力である。適用範囲を広げる場合には全境界の周期射や任意非平坦基底変換を自動的に含めない。

HMS の原稿と公表判断、長期計画 A–G は保持する。新稿の証明の局所修復、先行研究との違い、整模型の仮定を優先し、他枝の追加探索を再開しない。

最新の main、research-hub の該当項目、AGENTS、研究方針の依存表と研究ノートの公表監査を確認する。全原稿の通読や全計算の再実行を開始条件にしない。主定理に必要な証明の局所修復、一次文献の仮定照合、原稿の編集を行う。検算はどの主張の何を判定するかを先に特定する。LuaLaTeX と latexmk、参照・書誌・根ファイル・再現手順の検査を分けて記録する。A–G の詳細と保留課題の再開先は研究方針とノートを参照する。

## 保存時の確認

PDF、`.venv`、キャッシュ、組版中間物は Git で追跡しない。研究の正本は `main` とし、並行変更を保持して通常コミット・通常の反映を行う。Cloud のタスクブランチから直接 main へ反映できない場合は、成果をコミットや PR として保持し、main 未反映であることと理由を報告する。アクセス制御を迂回しない。

研究 repo と research-hub の反映はそれぞれ確認する。hub にアクセスできない場合も研究成果の保存を進める。GitHub Actions の追加・起動、force push、Library への定常的な二重保存は行わない。詳しい保存許可と緊急保存の扱いは AGENTS.md に従う。
