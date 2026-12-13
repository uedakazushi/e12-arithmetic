# Cloud Codex で研究を再開する

2026-12-13 / v0.63

正本は [e12-arithmetic の main](https://github.com/uedakazushi/e12-arithmetic/tree/main)。最初に [AGENTS.md](AGENTS.md) を確認する。現在の入口は [公表主定理からの依存表](00_research_plan.md#公表主定理からの依存表) と [公表監査](01_research_notes.md#公表主稿の証明と先行研究)。[主稿](papers/e12-arithmetic.tex) はモジュライ比較の一編を収める。[総合研究稿](papers/e12-research-volume.tex) は整数 HMS・算術・保型形式を含む他の成果と証明の参照先である。[鏡写像短稿](papers/mirror-map-integrality.tex) は独立候補として保持する。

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

主稿の検算は変更箇所に合わせて選ぶ。順に、整数 Hochschild 複体の初期値と証明書、中央の行列因子分解の Hom、作用とトレース、境界の巡回商、標識の交点・座標・Tate の有限 jet を検査する。主稿だけの組版では最初の latexmk だけを実行する。共通節変更後は三稿を組版してから参照とルートを確認する。

```bash
.venv/bin/python scripts/verify_e12_hh_sectors.py --check certificates/ams_hh_sectors.json
.venv/bin/python scripts/verify_e12_central_mf.py
.venv/bin/python scripts/verify_e12_weighted_trace.py
.venv/bin/python scripts/verify_e12_integral_mckay.py
.venv/bin/python scripts/verify_e12_marked_reconstruction.py
latexmk -norc -r .latexmkrc papers/e12-arithmetic.tex
latexmk -norc -r .latexmkrc papers/e12-research-volume.tex papers/mirror-map-integrality.tex
.venv/bin/python scripts/verify_publication.py
```

これらの有限検算はモジュライ同値の証明ではない。出力 PDF と SyncTeX は `build/`。セットアップの入力検査と実際の原稿組版も別の確認として報告する。

## 公表準備の再開手順

**当面の目標は一編の公表準備である。** 十二標識付き圏と $H_{30}$ 豊富な $M$ 標識付き K3 の整数上の古典的モジュライ比較を選ぶ。主定理から対象・全 Morita 射・全標数の実現・任意基底と降下・CY 標構と直線へ遡り、主稿の証明と直接の一次資料を確認する。証明本文の有無、今回の監査、検算、形式検証を区別する。重大な誤りか決定的な先行結果が出た場合だけ選択を再検討する。

A–G は長期計画として保持し、並行した拡張と新しい命題・計算のノルマを停止する。整数 HMS は、正の相対類を含む摂動から Cardy・積・作用への依存のうち、総合研究稿の命題3.817 に関する外部二辺の限定監査で区切った。ほかの算術・保型・高次障害の探索を公表の前提に加えない。中心証明が閉じなければ具体的な障害と証明済みの範囲を示す。公表判断ができる状態で止め、探索は自動再開しない。

最新の main、research-hub の該当項目、AGENTS、研究方針の依存表と研究ノートの公表監査を確認する。全原稿の通読や全計算の再実行を開始条件にしない。主定理に必要な証明の局所修復、一次文献の仮定照合、原稿の編集を行う。検算はどの主張の何を判定するかを先に特定する。LuaLaTeX と latexmk、参照・書誌・根ファイル・再現手順の検査を分けて記録する。A–G の詳細と保留課題の再開先は研究方針とノートを参照する。

## 保存時の確認

PDF、`.venv`、キャッシュ、組版中間物は Git で追跡しない。研究の正本は `main` とし、並行変更を保持して通常コミット・通常の反映を行う。Cloud のタスクブランチから直接 main へ反映できない場合は、成果をコミットや PR として保持し、main 未反映であることと理由を報告する。アクセス制御を迂回しない。

研究 repo と research-hub の反映はそれぞれ確認する。hub にアクセスできない場合も研究成果の保存を進める。GitHub Actions の追加・起動、force push、Library への定常的な二重保存は行わない。詳しい保存許可と緊急保存の扱いは AGENTS.md に従う。
