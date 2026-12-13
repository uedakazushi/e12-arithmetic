# Cloud Codex で研究を再開する

2026-12-13 / v0.49

研究の正本は [e12-arithmetic の main](https://github.com/uedakazushi/e12-arithmetic/tree/main)。最初に [AGENTS.md](AGENTS.md) と [研究方針](00_research_plan.md) を読む。第一目標は整数上の標識付きモジュライ比較、第二目標は整数係数の族としての HMS。第三・第四目標と A–G の統合長期計画は研究方針を正本とする。[研究ノート](01_research_notes.md) と [主原稿](papers/e12-arithmetic.tex) は着手課題の指定箇所から読む。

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
.venv/bin/python scripts/verify_e12_novikov.py
.venv/bin/python scripts/verify_e12_novikov_leading.py
.venv/bin/python scripts/verify_e12_continuation.py
.venv/bin/python scripts/verify_e12_framed_hms.py
latexmk -norc -r .latexmkrc papers/mirror-map-integrality.tex papers/e12-arithmetic.tex
```

これらの有限検算はモジュライ同値の証明ではない。出力 PDF と SyncTeX は `build/`。セットアップの入力検査と実際の原稿組版も別の確認として報告する。

## 最初の研究タスクに貼り付ける指示

```text
e12-arithmetic の研究を進めてください。
AGENTS.md、00_research_plan.md、および 01_research_notes.md の
「標識付きモジュライ比較の定式化と着手点」を読み、必要な現行本文を確認してください。
第一目標は標識付き圏と標識付き K3 曲面のモジュライの整数上での比較、
第二目標は整数係数の族としての HMS です。これらを基礎として、第三目標を全素数の算術的 Hodge 鏡映対称性、第四目標を整保型形式論の圏論的・シンプレクティックな構成とします。
研究方針の A–G を全て長期目標として研究してください。
A: 既存のモジュライ同値・整数 HMS の証明監査と公表準備。
B: 整数 cyclic homology、Hodge filtration、Gauss–Manin 接続と対の比較。
C: 標識付き圏から原始階数12の Hodge 実現・格子・対を復元。
D: 全素数の Hasse 不変量・形式 Brauer 群・高さを A-model から計算。
E: TC^-・TP による Frobenius、Nygaard filtration 等の算術比較。
F: Fukaya 側の整数周期展開と整保型形式の Fourier 展開の比較。
G: Borcherds 積の因子・指数と special cycles の圏論的・シンプレクティックな説明。
A と B を優先し、C・D・F の独立に着手できる部分も並行してください。
E・G は必要な実現・比較を確立して進め、既存成果の公表を遅らせないでください。
Morita 不変量の形式的な一致と A-model から直接の構成・計算を区別してください。
全単項式を逆転した Novikov 基底から任意の有限体点や q=0 への特殊化を仮定せず、
整数性・分母・完備化・小標数・格子・各比較定理の適用範囲を明示してください。
初回は A の最重要監査箇所を一つ選び、B の鎖レベル比較の最初の限定命題を得るか、
C・D・F でより価値の高い具体的結果が得られる場合は理由を明記して着手してください。

圏側は、十二生成対象・B標識・次数0/2の有限射影Hom・proper/right CY類の
内在的条件から全21係数族への実現を証明しました。全Morita射の復元と合わせ、
全スキームの fppf site上でproper圏のCY標構版は[S/G]、直線版は[S/(G⋊Gm)]です。
smoothnessはF504の可逆性と同値です。最小正規形の代数的部分は任意可換環で成立します。
papers/sections/marked-arity-normal-form.tex、marked-intrinsic-essential.tex と ams-marked-arbitrary.tex が証明の所在です。

幾何側は全整数上で [S_sm/(G⋊Gm)]≃P_(M,H30)、標構付きでは
[S_sm/G]≃P_(M,H30)^ω を証明しました。marked-k3-essential-image.tex の
cor:marked-k3-integral-equivalence が正本です。quasi-elliptic除外、Tate正規形の
有限jetによる大域化、全標数の点の実現と既存の開埋込みを組み合わせます。
この第一目標はH30豊富な固定標識と全スキームの fppf siteについて到達基準を満たしました。

整族HMSは papers/sections/ams-novikov.tex と ams-novikov-period.tex に
完備モノイド環の平滑開集合上の比較、ams-marked-continuation.tex と
ams-cone-descent.tex に継続の剛性と有限個の錐での同時構成があります。
ams-geometric-transport.tex では共通の次数付き球面を使う場合に
PSの二重化・相対Kähler形式の局所Moser移送で四十二ラベルの対応を検証しています。
ams-framed-integral-hms.tex の定理3.192で原始標構付きの同値を得ています。
主稿 §§3.44–3.170 に負巡回比較と標識の格子、原始 de Rham 濾過と対、
形式 Brauer 群と高さの判定を統合しました。A は通常の円板の向きと積も動かす継続、中央の絶対符号の監査を優先します。B は定理3.213・系3.214で幾何側との水平性と共通模型を得ました。
主稿 §§3.58–3.62、3.78–3.79、3.86、3.93–3.94、3.106–3.107、3.119–3.120、3.134、3.150–3.151、3.168–3.170 と証明を共有する独立短稿 mirror-map-integrality.tex は Bleau–Sheridan の整性と非負性を扱います。
§3.64 は全素数で絶対鎖の商を使い、§3.65 は標数7の例で Artin 不変量5を得ます。
§3.66 の一方向判定、§3.67 の通常の因子公式の区間族と共有する摂動系、§§3.68–69 の整 Siegel 作用素と Jacobi 係数、
§3.70 の幾何的結晶 Frobenius、§3.71 の球面対象の局所変形を区別してください。
定理3.224・3.228 で閉鏡写像の向きと Fourier 座標を決めました。§§3.72–73 は分割冪で鎖上の平行移動と結晶比較を行います。
§3.74 の超特異層は全二十一係数側です。§3.75 は指定した閉変数での相対 Nygaard、
§3.76 は鏡を標数 p の完全環に引いた後の絶対 THH です。混標数の THH への外挿はしません。
§3.77 は二出力間の挿入と対称標点の商を明示しました。§3.81 は通常の入力だけで水平な比較を構成します。
§3.82 の角の不等式は時計回りの語に合わせて訂正しました。§3.83 の曲面への継続と、§3.87 の球面の小摂動による別証を区別してください。
§3.88 は準位集合に適合した通常の Morse 出力で未補正の計数との同定を与えます。通常の円板・向き、因子作用、巡回の対を仮定します。
§§3.89–90 では完全環上の比較と、完全化前へ降りる相対鎖の半線型演算を区別してください。
§§3.91–92 の超特異部分の交叉では六本の高さ方程式と Fitting イデアルは異なるスキーム構造を与えます。
§3.86 の全対数の有限判定、§3.93 の閉路条件付きの個別判定、§3.94 の分母の検査を区別してください。
§§3.95–98 の五族による別証では通常の対・擬同型と通常の円板の解析・向きを使います。点の二次と曲面の一次から巡回の対も得ます。命題3.344 の積と節点近傍の条件を確認してください。
§3.99 は継続で必要な中央ラベルを連続二十二個に削減します。全圏の Morita 窓の長さとは別です。
§§3.100–101 で d=1 を得ました。奇素数の完全体での PV・DR との一致はスペクトルのホモトピー圏の主張です。
§§3.102–105 は全係数側での交叉と有限語長による Artin 層の復元を扱います。加群模型を見つける段階は別です。
§§3.106–107 は負の閉路を許す最小冪の判定と傾き 1/2 の例です。全例での停止は未証明です。
§§3.108–109 の連続22個の最小性は中央の原点安定化に関するものです。絶対符号は二つの同定と cap への移送を要します。
§§3.110–114 は高次関手、一出力の二重化、中央の継続、十二反射、十単位の順です。作用の像の上界にだけ複素 K3 の向きの定理を使います。十個の最小性は単位類の像だけで扱います。
§3.115 は非完全な閉変数基底での拡大を扱います。TP と TC⁻ の有限係数での制限像は法 p、TC の偶数次は全ての法 pⁿ です。
§§3.116–118 で有限体上の指定極小模型から加群を構成し、標数3で切断の方程式を28次まで検査しました。§3.133 は十八組の MF 行列と一対象の二次障害を計算します。
§§3.119–120 では任意の固定素数で零と一の間の全有理数の傾きを実現し、二つの一文字ブロックで有理関数の最小冪を有限判定しました。
§§3.121–124 は十二球面と矩形からのモジュライ復元、全素数での Hasse 係数の入力数、標数二での直接公式です。§§3.125–126 は最高点の cap と混合模型の向きの条件を分けています。
§§3.127–130 は関手の合成・逆向き、内部節点の解析・単体での比較です。§§3.131–132 の TC₁ は基底変更を伴い、TP と TC⁻ の偶数次の像は全ての法 pⁿ に拡張しました。
§3.134 は一次元の全配置を扱います。§§3.135–136 は負巡回の平坦な超接続と、普遍係数上の全基底形式での絶対 de Rham 比較です。各辺の一次項を保ちます。
§§3.137–138 は任意の基底上での標識比較と番号のない十二対象の判定です。§3.139 は符号付きの非反転の Morse 模型の実現を仮定します。
§§3.140–143 では終対象への射が擬同型の有限半順序集合で三角形の一次項まで指定し、負巡回の積と対を扱います。普遍基底で絶対杯積の差はちょうど位数二です（定理3.483）。
§§3.144–146 は標数2・3の Hasse 係数の最小部分集合と、標数3の高次障害の独立計算です。§§3.147–149 は非完全な標数 p の閉変数基底の二つの拡大と原始 TC の全次数です。
§§3.150–151 は短稿と共有し、全て一文字のとき特別な変数を任意次元で有限判定します。追加検算のコマンドは README の「現行原稿の論理・組版確認」にあります。
§§3.152–155 は全係数での Perf と標識付き曲面の比較、条件付きの向きの計算です。
§§3.156–161 は全方向を残す Higgs 特殊化で絶対杯積の障害を Hasse 係数で検出し、相対曲線基底で整数上の高次乗法比較を構成します。次は共通模型の積の補正と u 方向の検査です。
§§3.162–167 は標数三での行列の符号、根基類の部分交叉、非完全な基底での対と TC の核です。§§3.168–170 は短稿と共有し、一文字ブロック上での任意の特別変数の積、直線上の連続列を扱います。
中央のcapの正則性、Sheridan v1の空の木の扱い、向きの線の同定を監査し、
補正前の絶対符号の数値と、共通の球面での相対符号の一致を区別してください。
独立に選んだ球面の完全同位の条件も点検してください。

第一目標の独立した公表監査・先行性調査も継続しますが、解決済みの点分類を
再び未解決と扱わず、新目標の一般論を既存の第二目標の公表の不要な前提にしないでください。
43個の最小性は通常Homと合成だけの連続列についての主張です。
42個は全圏のMorita同値に対して十分ですが、その最小性は未主張です。
内在的な平滑圏モジュライとH30豊富な固定M標識付きK3モジュライ全体との同値は、
全スキームの fppf site 上で証明済みです。
別chamberへの拡張、任意の継続での無補正のtrace保存は未証明です。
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
