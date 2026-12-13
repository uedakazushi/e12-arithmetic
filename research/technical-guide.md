# 技術案内：証明の所在と再現

2026-12-14 / v0.67

研究の優先順位は [研究方針](../00_research_plan.md)、詳細な数学的注意・例・反例は [研究ノート](../01_research_notes.md)、現在の実行状態は [README](../README.md#確認状態) を正本とする。本案内は必要な課題へ直接進むための参照先と、検算が実際に判定する範囲をまとめる。本文に証明があること、有限計算、形式証明、外部査読は別の状態である。特記のない節・定理番号は [総合研究稿](../papers/e12-research-volume.tex) の番号を用いる。

<a id="ag-status"></a>

## A–G の到達点と残る差分

A は公表準備として進める。B–G の追加探索は、具体的な主定理の穴の修復または著者の課題選択があるときに再開する。下表の「到達点」は現行本文の主張であり、この再編で全証明を再監査したという意味ではない。

| 課題 | 現行の到達点と証明の入口 | 残る差分・再開条件 |
| --- | --- | --- |
| A：整数 HMS・モジュライ | 十二 B 標識から全射を復元し全スキームへ降下する [marked-arbitrary](../papers/sections/ams-marked-arbitrary.tex)。正の相対類を含む空語の Cardy と有限 bar 生成は [cardy-unit](../papers/sections/ams-cardy-unit.tex)。通常の語の積・作用比較は [action-integral](../papers/sections/ams-action-integral.tex)、指定比較の障害判定は [action-obstruction-test](../papers/sections/ams-action-obstruction-test.tex) | 三本の公表定理の入力・生成・符号・基底変更を監査する。因子系を変える忘却、次数 −2 の原像の選択差、通常端の規約を省略しない。絶対符号の結論と条件付きの比較を区別する |
| B：整 cyclic と接続 | [integral-cyclic](../papers/sections/ams-integral-cyclic.tex)、[pd-crystal](../papers/sections/ams-pd-crystal.tex)、[oc-five](../papers/sections/ams-oc-five.tex)、[absolute-rees](../papers/sections/ams-absolute-rees.tex) に整数鎖・PD・水平比較・絶対 de Rham の証明がある。全方向の Hasse 補正、法 u と法 u²、二・三捩れ、高次障害もノートに整理済み | 通常円板の解析・向き、通常 OC の擬同型・対と、純代数的な語の恒等式の依存を監査する。追加探索なら u=0、法 J⁵ の高さ二の二つのスカラー、六文字の ε4 と20個の四形式、正の u 次数の対・接続を対象として指定する |
| C：原始階数12 | 十二標識の整射影は [primitive](../papers/sections/ams-primitive.tex)、Betti 格子・単周は [direct-tube](../papers/sections/ams-direct-tube.tex) と [cox-betti](../papers/sections/ams-cox-betti.tex)、TC の射影・対は [cyclotomic](../papers/sections/ams-cyclotomic.tex) と [cyclotomic-pairing](../papers/sections/ams-cyclotomic-pairing.tex)。周期の全係数は [koszul-moments](../papers/sections/ams-koszul-moments.tex) | 全 Mukai 階数24からの直交因子と半直交分解を混同しない。捻りの四項積を元の球面上の短い語に戻し、接続の鎖・ツイストの Betti 単周と照合することが直接計算の差分 |
| D：形式 Brauer・高さ | [formal-brauer](../papers/sections/ams-formal-brauer.tex)、[height-local](../papers/sections/ams-height-local.tex)、[frobenius-jet](../papers/sections/ams-frobenius-jet.tex) に形式群・六段の高さ・de Rham Frobenius。[koszul-witt](../papers/sections/ams-koszul-witt.tex) は Hom の冪から有限長 Witt と F,V を構成し、[third-four](../papers/sections/ams-third-four.tex) は第三係数の最小入力数を扱う | 全係数模型と ordinary な HMS 局所化を分ける。直接 Witt 成分の先行イデアル上の微分を接続の余法線と照合する。位数四の下界と第四係数の最適入力数は再開候補であり公表条件ではない |
| E：Frobenius・TC⁻/TP | [crystalline-frobenius](../papers/sections/ams-crystalline-frobenius.tex) は幾何的原始 Frobenius 行列。[nygaard](../papers/sections/ams-nygaard.tex) は相対 Nygaard、[cyclotomic](../papers/sections/ams-cyclotomic.tex) は完全な標数 p 基底での絶対 TC⁻/TP と次数 −2 の結晶作用、有限円周骨格での法 pⁿ 出力。[tate-primitive-tc](../papers/sections/ams-tate-primitive-tc.tex) は指定非完全基底を扱う | 結晶の存在の再証明を新目標とせず、固定基底・素数で全十二成分を有限の A 側演算から直接求める差分を明確にする。幾何的行列を計算入力にする比較、傾き一未満の Witt、全十二成分を分ける。混標数・非完全基底への降下と can の逆の定義域を明示する |
| F：周期・Fourier | [flat-fourier](../papers/sections/ams-flat-fourier.tex) は逆鏡写像と整数周期、[siegel](../papers/sections/ams-siegel.tex) は楕円制限、[modular-fourier](../papers/sections/modular-fourier.tex) は整 Fourier 格子。SO 欠損・有限精度持上げ・超平面制限・特定移送法の障害はノート「標数二のSO全切断と法四の合同式」に整理 | Tang との比較を先に終える。大域 κ は未決。重み120・144・228・240・252の単項式判定、Fourier 係数の直接計数は具体的に選んだ場合のみ再開する |
| G：special cycles・Borcherds | [special](../papers/sections/ams-special.tex)、[special-excess](../papers/sections/ams-special-excess.tex)、[node-kernel](../papers/sections/ams-node-kernel.tex)、[root-several](../papers/sections/ams-root-several.tex) に局所枝・過剰交叉・一節点・複数 A 型点。[ten-global](../papers/sections/ams-ten-global.tex) は十標識を保つ自己同値の因子と延長可能な語を扱う | 根や形式的積の存在だけから大域的 Borcherds 構成を結論しない。回転が残る素数、複数切断の交叉、自由基底の条件、Borcherds 指数との対応は独立の研究課題 |

### 原始結晶の既存主張と直接計算の境界

`thm:ams-geometric-frobenius` は幾何側から普通部分の原始行列 `diag(p²,pI10,1)σ` を与える。`thm:ams-cyclotomic` は完全な標数 p 基底で、十二標識による primitive THH 因子と TC⁻/TP を用いて整結晶作用を取り出す。`thm:ams-cyclotomic-pairing` は交点対を同定する。残余円周の有限骨格による各法 pⁿ の出力は、有限鎖で Cp-Tate 構造や高い Witt 成分を全て直接計数したという主張ではない。

`thm:ams-frobenius-jet` の法 p の行列は Hasse と二階微分・接続・対から求める。`thm:ams-koszul-witt` は標数 p の `H²(W_m O)` の F,V と傾き一未満に関わる有限長実現であり、混標数の全十二成分の TC 比較そのものではない。二つの自然比較との照合は [tate-pv](../papers/sections/ams-tate-pv.tex)・[tate-dr](../papers/sections/ams-tate-dr.tex) の奇素数・完全体・指定 K3 という範囲で読む。

### 証明の注意を調べる入口

| 主題 | ノートと追加のソース |
| --- | --- |
| cyclic、接続、角領域、ordinary OC | [算術的実現を比較する際の留意点](../01_research_notes.md#arithmetic-realizations)。`ams-cardy-ends.tex`、`ams-cyclic-trace.tex`、`ams-cyclic-periods.tex` は通常端・trace・周期の該当証明 |
| 全基底の Perf、境界、標識付き復元 | [標識付きモジュライ比較](../01_research_notes.md#marked-moduli)。`ams-perfect-window.tex`、`ams-integral-mckay.tex`、`ams-tangent.tex`、`marked-boundary.tex`、`marked-koszul-extension.tex` を必要部分だけ読む |
| 整 Hodge 環・不変式・char 2/7 | [整Hodge環とA6不変式](../01_research_notes.md#integral-hodge)、[Cone・商・coarse Proj](../01_research_notes.md#coarse-moduli)。全切断、指標格子、基底変更、二つの導手を分ける |
| 楕円境界・HMS の外部入力・生成 | [HMSとの比較](../01_research_notes.md#hms-comparison) と [算術HMS稿](../01_research_notes.md#arithmetic-hms)。`ams-tate-etale-normalization.tex` は étale 局所での対の規格化 |
| 個別の精度・入力数・有限検算 | [比較・計算を使う際の検証条件](../01_research_notes.md#validation-conditions)。有限窓、任意 arity、全次数の構造証明、指定模型を区別する |

上表で拡張子だけ示したソースは全て `papers/sections/` にある。以前の表の節番号を固定的な依存関係とはせず、現行ラベルと仮定を読む。

## 再現環境と検算の選び方

ルートで `bash scripts/setup_codex.sh` を必要時に実行し、`bash scripts/setup_codex.sh --check` で環境を検査する。Python 3.12 推奨、3.11 以上。固定依存は [requirements-codex.txt](../requirements-codex.txt)（python-flint 0.9.0、NumPy 2.3.5、SymPy 1.14.0、mpmath 1.3.0）。格子算法の共通実装は [e12_lattice.py](../scripts/e12_lattice.py)。以下の Python コマンドは repo ルートの `.venv/bin/python` を使う。後続シェルの activation に依存しない。詳細な導入・アクセス制約は [CODEX.md](../CODEX.md) を参照する。

変更した主張から検算を選ぶ。各実行の成功は現在の README に記し、過去の実行と取り違えない。形式証明器、外部査読、VS Code UI 操作の実施を推測しない。

| 課題 | 最初に使うスクリプト | 確認する範囲 |
| --- | --- | --- |
| モジュライ主稿 | `verify_e12_hh_sectors.py --check-certificate certificates/ams_hh_sectors.json`、`central_mf`、`weighted_trace`、`integral_mckay`、`marked_reconstruction` | HH 初期因子・証明書、中央 Hom、trace、有限 Čech と交点・座標・Tate jet。全モジュライ同値は本文の証明 |
| 算術稿 | `verify_e12_central_stabilizers.py`、`fourier_cusp`、`integral_z`、`hermite_defect`、`low_f_defect --linear-only` | 中心群、原始 cusp、低重み格子と2・3の規格化、整 Hermite 行列、低 f 次数の分極と代表。全粗商・全 q 展開・全次数は構造証明 |
| HMS | `verify_e12_novikov.py`、`framed_hms`、`formal_brauer`、`primitive` | 支持不等式、指数・周期・Tate/Čech の有限恒等式、形式群係数、原始格子。一般環の生成と解析的 OC は本文・外部入力 |
| 鏡写像・高さ | `verify_e12_mirror_cartier.py`、`mirror_integrality`、`height_strata`、`binary_height` | 指定した係数・合同式・有限初期値。普遍整性や全高さの構造証明は本文 |
| pure-g の全加群分解 | 下の「全留数行列と自由分解」 | 全係数の再生成・独立代入・全合成・Hilbert 比較。像の切断 Gröbner 基底と全核を分ける |

上表の省略名は全て `scripts/verify_e12_<名前>.py`。通常の論文編集で下記全てを実行する必要はない。

### 原始部分・形式群・鏡写像

```bash
.venv/bin/python -B scripts/verify_e12_primitive.py
.venv/bin/python -B scripts/verify_e12_log_connection.py
.venv/bin/python -B scripts/verify_e12_formal_brauer.py
.venv/bin/python -B scripts/verify_e12_height_strata.py
.venv/bin/python -B scripts/verify_e12_angular_faces.py
.venv/bin/python -B scripts/verify_e12_binary_height.py
.venv/bin/python -B scripts/verify_e12_mirror_cartier.py
.venv/bin/python -B scripts/verify_e12_mirror_integrality.py
mkdir -p build
c++ -O3 -std=c++17 scripts/verify_e12_seven_height.cpp -o build/check-seven
build/check-seven
```

角領域の有限語の検算と、一般の円板領域の解析的構成は別である。接続・高さ・鏡写像の全命題は各本文の仮定を使う。

### 中央圏・境界・整数格子

```bash
.venv/bin/python scripts/verify_e12_mirror_boundary.py
.venv/bin/python scripts/verify_e12_hh_sectors.py --check-certificate certificates/ams_hh_sectors.json
.venv/bin/python scripts/verify_e12_hh_sectors.py --rectangles
.venv/bin/python scripts/verify_e12_central_mf.py
.venv/bin/python scripts/verify_e12_ks_map.py
.venv/bin/python scripts/verify_e12_tangent_reconstruction.py
.venv/bin/python scripts/verify_e12_central_stabilizers.py
.venv/bin/python scripts/verify_e12_weighted_trace.py
.venv/bin/python scripts/verify_e12_cyclic_trace.py
.venv/bin/python scripts/verify_e12_integral_mckay.py
.venv/bin/python scripts/verify_e12_fourier_cusp.py
.venv/bin/python scripts/verify_e12_integral_z.py
.venv/bin/python scripts/verify_e12_boundary_charts.py
```

- HH の標準証明書は約16.4KB。m=1 の初期因子、m=2,…,7 の gap 複体について d²、巡回作用、整数単位消去、cycle 復元・射影、Smith 型を検査する。`--factors 8` は重み7の追加検算、`--full-certificate` は全 pivot 列の再生成。`--rectangles` は初期値と証明済み Serre 周期を入力に十二通りの配置を生成し、周期自体や任意の非長方形を証明するものではない。
- 中央 MF は144組・twist 0,1、Hom 窓 −1,…,2、H0/H1 階数63/0・0/63、最大 chain rank50 と係数絶対値1以下を検査する。KS は十二 rank16 対象、252係数方向、120座標 vector field、有限座標変換の逆行列・共役・cocycle を検査する。比較類の非零性、tree 係数、coherent な最小模型移送は本文に依存する。
- 境界検算は Weierstrass 変換の両方向、PF–Ramanujan 恒等式、重み18の飽和と指数5、中心化係数、Q30、c6Δ² の持上げ、q_E と逆級数の4次まで、K_+ の障害、九関係・三 syzygy・二次初期形を扱う。全次数像、関係の完全性、深さは構造証明による。
- 中心安定化群の長さ512・81・7は標数2・3・7の有限群 scheme の検査であり、他の全標数への結論は構造証明を使う。`integral_z` は重み20までの格子と規格化例である。

### 全留数行列と自由分解

次の順序で再生成する。大きい JSON/JSONL.gz は出力であり、通常の追跡資産ではない。

```bash
.venv/bin/python scripts/e12_pure_g_residue_matrix.py --output build/pure-g-residue-matrix.jsonl.gz
.venv/bin/python scripts/verify_e12_pure_g_module_generators.py --matrix build/pure-g-residue-matrix.jsonl.gz --output build/pure-g-module-generators.json
.venv/bin/python scripts/verify_e12_pure_g_module_syzygies.py --matrix build/pure-g-residue-matrix.jsonl.gz --resolution --output build/pure-g-module-syzygies.json
.venv/bin/python scripts/verify_e12_pure_g_homological_data.py --matrix build/pure-g-residue-matrix.jsonl.gz --resolution build/pure-g-module-syzygies.json --verify-compositions --output build/pure-g-homological-data.json
```

全留数行列は標数7の六パラメータ上の1008×1008で、非零多項式成分183582、単項式3009364、零列20、最大列項数28881。全六パラメータ不変性、Tr=λm_c6、λ²=0を検査する。X=0で階数112、X=(1,2,3,4,5,6)で144。後者と理論上界から generic rank144となる。112は最小 P 生成数ではない。独立再読込では全1008列の λ² を504直接積と c1 可換性から検査する。

生成側は次数69以下で1008列と159 S-pairを処理し、236個の切断加群 Gröbner ベクトルを得る。既知の全生成源が次数69以下なので、次数別 Nakayama と Hilbert 比較から単位込み最小170源・最高次数69を得る。236は全 Gröbner 基底の個数ではない。最初の像の239元も次数91以下の切断である。一方、第一核の全 Gröbner 基底は42元、最高次数68。高次核の最小源は22,7,1,0。微分の係数単項式数は46644,817,94,5である。

独立チェッカーは生成側の還元・合成・Hilbert 関数を呼ばず、元の169留数列＋unitへの42関係の直接代入（264131多項式積）、全高次合成、72本の image-GB 変換式、9個の全 Hilbert 分子、終端核零を確認する。既知の170源の生成性と H_A を入力とし、先頭項錐⊂in(image)⊂in(kernel) の Hilbert 一致を使う。`--verify-compositions` を省くと有限表・斉次性だけの検算になる。

Betti 数は A_g で (170,42,22,7,1)、C_g で (166,32,12,2)、reg=−21。普遍係数列の26,16,6,1、特殊化112/113と Smith 因子31/32の次数表も検査する。パラメータ商の自由階数144・26個の7-primary因子の指数一、Buchsbaum性、整分解の最後の標準形は transfer 等の本文の証明を使う。整1008行列や全整微分を全展開した計算ではない。

### 再生成出力の照合値

| 対象 | 正規化・範囲 | SHA-256 |
| --- | --- | --- |
| 全留数行列 | header を除いた正規化済み非圧縮列レコード | `aa77d2cfeadd3d431e56e7dadfb12a5032c18aa8ff8a2571d5bb821947e4dcd9` |
| 第一核の係数 | 正規化済み係数データ | `bf498c0ad317f8a77592c65373837750f0eee380cf197fe601e207032abdb4a6` |
| 正規化の最小65元 | 既定の全313候補・根次数61までの JSON | `b9acf15bbde86d2d27d4208052f934126e81c3f2ca4e37a26aea5a06c4d52226` |

hash は該当する正規化と実行範囲にのみ使う。圧縮ファイルのバイト列や縮小した `--limit` の出力と比較しない。

### 生成系・関係・cohomology

```bash
.venv/bin/python scripts/verify_e12_pure_g_normalization_generators.py --quiet --output build/pure-g-normalization-generators.json
.venv/bin/python scripts/verify_e12_relation_obstructions.py
.venv/bin/python scripts/verify_e12_alpha7_minimal_relations.py
.venv/bin/python scripts/verify_e12_pure_g_relation_bound.py
.venv/bin/python scripts/verify_e12_pure_g_cohomology.py
.venv/bin/python scripts/verify_e12_mixed_lifts_explicit.py
.venv/bin/python scripts/verify_e12_residue_source.py
.venv/bin/python scripts/verify_e12_alpha7_relations.py
.venv/bin/python scripts/verify_e12_pure_g_relations.py
```

| 検算 | 有限入力と証明への依存 |
| --- | --- |
| normalization | 全313候補の c1 剰余、根次数61までの全積と Hilbert 次元から最小65元・Q次数表・全係数を再生成。小さい `--limit` は全候補の検証にならない |
| relation_obstructions | 59変数 Artin 商、関係次数48以上、有理 tail5、54 torsion方向・計225、関係下界324/436、次数55変数から110の障害。高さ・flatness・cotangent retraction・最適性は本文。54方向の指数や全関係係数は未計算 |
| alpha7_minimal_relations | 437関係の135候補二重次数から Koszul 第一 homology を計算し、最小328/358、kerπの最小30、m-adic Hilbert 初項を確認 |
| relation_bound / cohomology | 1008/315添字・101trace入力・91/93/110の次数算術、六つの正規化群持上げ・36合成・norm・十二周期 character。全次数性、深さ、regularity、Bへの下降は構造証明 |
| mixed_lifts_explicit / residue_source | 22整数式の漸化式・微分恒等式・評価・kerπ=im∂⁶、留数双対性、315×98入力から30868候補、重み608・分母83と直接分母法での鋭さ。大量展開の一括微分はしていない |
| alpha7_relations | 34加群生成式、561積、11重なり、4 unit cancellation、437関係の全代入、最小加群分解30,7,1、Tの467関係 |
| pure_g_relations | 根次数24以下の全単項式像・関係核・低次関係倍数・Smith 型、211局所代表と171 torsion方向。mod7⁶消去は既知有理階数まで行い、根次数12以下の整数 Smith と照合 |

必要なときだけ大きい入力表示・局所代表を再生成する。

```bash
.venv/bin/python scripts/verify_e12_alpha7_minimal_relations.py --output build/alpha7-minimal-relations.json
.venv/bin/python scripts/verify_e12_alpha7_relations.py --output build/alpha7-relations.json
.venv/bin/python scripts/verify_e12_pure_g_relations.py --relations-json build/pure-g-relations.json
```

pure-g の出力代表は Z_(7) 上であり、そのまま B 上の最小関係族とは主張しない。関係次数110の最適性と全関係係数リストの完成も異なる。R、R^g、C_g の全定義関係係数・最小本数、全 R の最小生成系は未計算である。

### 全次数構造を支える有限計算

```bash
.venv/bin/python scripts/verify_e12_hermite_defect.py
.venv/bin/python scripts/verify_e12_conductor.py
.venv/bin/python scripts/verify_e12_alpha7_algebra.py
.venv/bin/python scripts/verify_e12_pure_g_minimal_generators.py
```

Hermite は整単三角写像・SL2作用・f次数12以下の微分核・normの重み。導手は9関係・6基底・socle pairing・Veronese28剰余類。alpha7 は f次数12以下の核・積、30生成元、13微分式、34単項式錐の閉包・全 Hilbert 級数・98 Hilbert 商。pure-g は全313候補を展開し、根次数61までの非分解元商、105元、五つの整復元・二置換、最高重み330、分母44、全 Hilbert 商315を確認する。`--limit 24` は105元の全生成・最小性の検証にならない。

```bash
.venv/bin/python scripts/verify_e12_pure_g_minimal_generators.py --hilbert-ideal-only
.venv/bin/python scripts/verify_e12_polarized_defect.py
.venv/bin/python scripts/verify_e12_transfer_lifts.py
.venv/bin/python scripts/verify_e12_trace_reduction.py
.venv/bin/python scripts/verify_e12_mixed_reduction.py
```

`--hilbert-ideal-only` は全313候補を24式 Gröbner 基底で簡約し、315商だけを検査する。偏極は全 m<49・49次境界・低対称冪 character・norm と重み・九次 Cartan 核の非 tilting character。X104/X132 は284/496項の全整係数・不変性・二重次数・評価・先頭項。trace は16入力、24式、276 S-pair、315標準単項式・313候補、整数恒等式・分母49の直接法の鋭さ。混合簡約は98 f単項式、30870加群候補・30904源候補、三種の次数・分母88を検査する。

全次数性には次数帰納、Nakayama、transfer、Hermite の全 Hilbert 級数と有限単項式錐、全313候補の整復元、Symonds の regularity を用いる。全混合環の十二周期・深さ・非 CM locus・最高次以外の局所コホモロジーを有限 character 検算から外挿しない。30868候補の全展開は必要時に生成する。

### 補助構造・有限窓

```bash
.venv/bin/python scripts/verify_e12_trace_parameters.py
.venv/bin/python scripts/verify_e12_mixed_source.py
.venv/bin/python scripts/verify_e12_tilting.py
.venv/bin/python scripts/verify_e12_pure_g_plane.py
.venv/bin/python scripts/verify_e12_f7.py
.venv/bin/python scripts/verify_e12_transfer_low_degree.py
```

六つの純冪を用いる1008自由箱と混合係数への拡張を、170個の最小加群源や105個の代数生成元と区別する。補助検算は低次数 tilting、二係数平面の特性多項式・Newton trace・15関係と105 S-pair、七次・八次 Cartan の全 Gram block（最大32次）、f次数6以下の transfer 核・積・15元3関係・整代表を支える。

```bash
.venv/bin/python scripts/verify_e12_invariants.py
.venv/bin/python scripts/verify_e12_integral_charts.py
.venv/bin/python scripts/verify_e12_hasse.py
.venv/bin/python scripts/verify_e12_triangulation.py
.venv/bin/python scripts/verify_e12_saturation.py
.venv/bin/python scripts/verify_e12_normalization_classes.py
.venv/bin/python scripts/verify_e12_k3_geometry.py
.venv/bin/python scripts/verify_e12_hodge_34_38.py
.venv/bin/python scripts/verify_e12_root_atlas.py
.venv/bin/python scripts/verify_e12_saturation_third.py
.venv/bin/python scripts/verify_e12_polarization.py
.venv/bin/python scripts/verify_e12_saturation_slices.py
.venv/bin/python scripts/verify_e12_module_structure.py
.venv/bin/python scripts/verify_e12_determinant.py
.venv/bin/python scripts/verify_e12_discriminant_module.py
.venv/bin/python scripts/verify_e12_pure_g_family.py
.venv/bin/python scripts/verify_e12_saturation_windows.py --limit 24
.venv/bin/python scripts/verify_e12_mixed_window.py 84
.venv/bin/python scripts/verify_e12_low_f_defect.py
```

指定範囲は pure-g 根次数24（重み144）までの全格子と Smith 型、混合重み84までの全格子・二重次数別 Smith 型、f次数3・4・5の理論上必要な coaction 全範囲である。短縮時の `--limit 18`、mixed_window の引数 `60`、low_f_defect の `--max-f 4` は上位窓を検査しない。pure_g_family は Rydh の独立生成族の添字・重み・分母と必要時の厳密式を扱う。R^g の全定義関係の消去計算は行っていない。

```bash
.venv/bin/python scripts/explore_e12_modular_dimensions.py 140
```

この有限体 coaction 観察の範囲では欠損次元1は重み6,34,38のみである。全 Hilbert 級数の証明ではなく、実装は重み294未満に限る。低 f の旧有限計算の理論上界40m−36と、全 f の正規化差を決める整 Hermite・四次外冪の構造証明を分ける。

### その他の算術的実現を再開するとき

ノートの該当課題を選んだ場合に使う補助検算を主題別にまとめる。表中の名前は `scripts/verify_e12_<名前>.py` を表し、原則として `.venv/bin/python -B scripts/verify_e12_<名前>.py` で実行する。各スクリプトの入力・精度はノート・本文とソースの引数定義で確認する。計算の統計や有限恒等式を、TC の全構成・無限の接続・全単周の形式証明として扱わない。

| 主題 | スクリプト名の `<名前>` 部分 |
| --- | --- |
| 中央の符号・継続・窓 | `continuation`、`sign_eight`、`sign_window`、`sign_all_orders`、`sign_proper`、`pants_reindex`、`braid_flag`、`flip_stabilization`、`novikov_leading` |
| cap・通常端・混合比較 | `cap_normalization`、`cap_transport`、`cap_circle`、`mixed_simplices`、`mixed_absolute`、`mixed_boundary`、`mixed_finite`、`mixed_closure`、`mixed_cover` |
| OC・接続・絶対積 | `oc_obstruction`、`oc_cartan`、`oc_apex`、`flat_lift`、`flat_diagrams`、`flat_pair`、`absolute_koszul`、`metric_connection`、`cup_hasse`、`cup_restriction`、`cup_directions` |
| Cox・境界・標識 | `boundary_ring`、`boundary_cox`、`categorical_cox`、`cox_betti`、`cox_lines`、`cox_fibres`、`cox_recognition`、`grid_fibres`、`spherical_grid` |
| Hasse と入力数 | `hasse_support`、`hasse_sixteen`、`hasse_eighteen`、`hasse_kappa`、`hasse_five`、`hasse_fortysix`、`hasse_split`、`hasse_second`、`height_arity`、`second_projection`、`curvature_height`、`frobenius_jet` |
| 超特異・球面加群・交叉 | `seven_artin`、`supersingular`、`supersingular_special`、`special_excess`、`artin_fitting`、`module_jets`、`branch_rank`、`section_modules`、`section_mf`、`mf_signed` |
| Higgs の三・四入力 | `higgs_family`、`higgs_lift`、`higgs_four`、`higgs_shuffle`、`higgs_third_hasse`、`higgs_cyclic_four`、`higgs_four_model`、`higgs_four_term`、`higgs_four_eight`、`higgs_four_fixed`、`higgs_four_minimum`、`higgs_four_sphere` |
| Higgs の五・六入力 | `higgs_five`、`higgs_five_change`、`higgs_five_cyclic`、`higgs_five_hasse`、`higgs_five_line`、`higgs_five_six`、`higgs_five_zero`、`higgs_six_three`、`higgs_six_invariance`、`higgs_six_determinant` |
| 球面格子・Rees | `sphere_lattice`、`sphere_epsilon`、`sphere_four_residual`、`rees_two_directions` |
| Tate・cyclotomic | `cyclotomic`、`tate_modes`、`tate_obstruction` |
| 鏡写像・分母・傾き | `affine`、`mirror_defect`、`mirror_denominator`、`mirror_exponent`、`mirror_carry`、`carry_finite`、`carry_slope`、`rational_slopes`、`line_power`、`singleton_rays`、`singleton_walls`、`true_blocks` |
| 根・局所枝 | `root_twists`、`node_kernel`、`root_arrangement`、`root_several`、`root_exceptional`、`root_ten` |
| SO・標数二 | `so_ordinary`、`so_orientation`、`so_288`、`so_284`、`so_critical_two`、`so_derivation`、`so_nodal`、`so_components`、`so_slices` |

標数三の MF jet の C++ 実装を使う場合は次の順序による。

```bash
mkdir -p build
c++ -O3 -std=c++17 scripts/verify_e12_mf_jets.cpp -o build/check-mf-jets
.venv/bin/python -B scripts/verify_e12_mf_jets.py build/check-mf-jets
```

## 組版と保存

対象稿を `latexmk -norc -r .latexmkrc papers/<root>.tex` で組版し、`.venv/bin/python scripts/verify_publication.py <root>` で対応する参照・書誌・root所属を確認する。共通節の変更時はそれを読む稿を対象にする。引数なしの検査は全 root の組版後に行う。出力 PDF と SyncTeX は `build/`。図表の実際の見え方は別に確認する。

保存は [AGENTS.md](../AGENTS.md) に従い、repo と research-hub の反映を別々に確認する。実測していない組版・検算・表示・保存を成功と記さない。再生成可能な大量出力・中間物は原則追跡しない。
