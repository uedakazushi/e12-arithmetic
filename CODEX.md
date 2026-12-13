# 環境と再開手順

2026-12-14 / v0.67

正本は [e12-arithmetic の main](https://github.com/uedakazushi/e12-arithmetic/tree/main)。最初に [AGENTS.md](AGENTS.md) と [研究方針](00_research_plan.md) を読む。現在の公表単位はモジュライ主稿、粗モジュライと wild 還元を統合した算術稿、整相対 HMS 稿の三本。鏡写像短稿は新規性を再評価する。着手課題のノートと証明だけを読み、全原稿通読・全計算実行を再開条件にしない。

## 環境の導入

Cloud の環境は `uedakazushi/e12-arithmetic` の main を基準とし、可能なら更新先 `uedakazushi/research-hub` にもアクセスできるようにする。install/setup 用の設定から、対象 repo のルートで次を実行する。ファイルを置くだけでは導入は走らない。モデルや推論量は環境側で選び、repo に特定モデル・sandbox・approval を固定しない。

```bash
bash scripts/setup_codex.sh
```

Python 3.12 を推奨し、3.11 以上を必要とする。セットアップは [requirements-codex.txt](requirements-codex.txt) の固定依存を `.venv` に入れ、不足時には LuaLaTeX・latexmk・日本語 TeX/フォントを導入する。計算には `.venv/bin/python` を明示する。後続シェルに activation や PATH の変更が残るとは仮定しない。

導入には PyPI（`pypi.org`、`files.pythonhosted.org`）と環境の apt ミラー、apt には root または非対話 sudo が必要。不足する権限・ネットワークは利用可能な環境で用意し、失敗を成功扱いしない。正本と hub の取得・反映には GitHub、一次資料確認には arXiv・Stacks 等へのアクセスが必要である。必要なドメインの例は `github.com`、`api.github.com`、`raw.githubusercontent.com`、`arxiv.org`、`export.arxiv.org`、`stacks.math.columbia.edu`。資格情報・トークンは repo に保存せず、環境や接続サービスの認証を用いる。

## 再開時の確認

```bash
git status --short --branch
git ls-remote origin refs/heads/main
bash scripts/setup_codex.sh --check
```

手元の変更と最新 main を確認してから編集する。`--check` は新規導入せず、Python の版・import、TeX 入力・フォント・`lualatex.fmt` を検査する。Python だけなら `bash scripts/setup_codex.sh --check --python-only` を使えるが、TeX の確認は含まない。

## 主張に対応する短い検算

変更箇所に必要な検算を選ぶ。以下は有限の係数・行列・符号・初期値の検査であり、全次数の構造証明、全モジュライ同値、解析的 OC を計算で証明するものではない。追加のコマンド、依存、検査射程、証明書、出力 hash は [技術案内](research/technical-guide.md#再現環境と検算の選び方) にまとめる。

モジュライ主稿：

```bash
.venv/bin/python scripts/verify_e12_hh_sectors.py --check-certificate certificates/ams_hh_sectors.json
.venv/bin/python scripts/verify_e12_central_mf.py
.venv/bin/python scripts/verify_e12_weighted_trace.py
.venv/bin/python scripts/verify_e12_integral_mckay.py
.venv/bin/python scripts/verify_e12_marked_reconstruction.py
```

粗モジュライ・整 Fourier・wild 還元：

```bash
.venv/bin/python -B scripts/verify_e12_central_stabilizers.py
.venv/bin/python -B scripts/verify_e12_fourier_cusp.py
.venv/bin/python -B scripts/verify_e12_integral_z.py
.venv/bin/python -B scripts/verify_e12_hermite_defect.py
.venv/bin/python -B scripts/verify_e12_low_f_defect.py --linear-only
```

整相対 HMS：

```bash
.venv/bin/python -B scripts/verify_e12_novikov.py
.venv/bin/python -B scripts/verify_e12_framed_hms.py
.venv/bin/python -B scripts/verify_e12_formal_brauer.py
.venv/bin/python -B scripts/verify_e12_primitive.py
```

## 組版と参照

対象稿の root 名を指定する。共通節を変えたときはそれを読む稿を組版する。

```bash
latexmk -norc -r .latexmkrc papers/e12-arithmetic.tex
.venv/bin/python scripts/verify_publication.py e12-arithmetic
```

他の root は `integral-orthogonal-forms`、`arithmetic-hms`、`mirror-map-integrality`、`e12-research-volume`。PDF と SyncTeX は `build/`。現行の五つの root を組版した後は、`verify_publication.py` を引数なしで実行できる。環境の入力検査、原稿の組版、参照・書誌・root 所属の検査、PDF の表示確認はそれぞれ別に報告する。VS Code の設定検査と実際の UI 操作も分ける。

## 公表準備と保存

研究方針の三本の主定理から依存を読み、仮定の照合と局所的な証明修復を優先する。大域 κ、全 Shimura 特殊ファイバー、global Borcherds、全不変式最小表示を完成条件に加えない。原始結晶や TC⁻/TP は既存の本文の到達点と直接計算の差分を先に確認する。A–G の追加探索は方針で選んだ場合のみ再開する。

生成・論理点検・有限計算・組版・表示・repo 反映・hub 更新は [README](README.md#確認状態) で区別する。PDF、`.venv`、キャッシュ、中間物は Git 追跡しない。並行変更を保持して通常コミットと main への push を行い、force push と GitHub Actions の追加・起動は行わない。

アクセス制御上 main に反映できない場合は成果をコミットや PR 等で保持し、未反映内容と理由を報告する。repo と research-hub の反映は別々に確認する。hub にアクセスできなくても研究成果の保存は進める。Library への定常的な二重保存は不要で、緊急保存と別途指定は [AGENTS.md](AGENTS.md) に従う。
