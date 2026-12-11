# E12 K3の算術ミラー対称性と整保型形式環

2026-12-11 / v0.11

入口は [研究方針](00_research_plan.md) と [AGENTS.md](AGENTS.md)。現行ソース・再現資産の正本は本リポジトリのmain。

## 現在の内容

[主原稿](papers/e12-arithmetic.tex) は日本語の公開研究草稿。B=Z[1/6]上で、full Γ=O⁺(2U⊥E8(-1))の幾何学的整保型形式環は、自明characterでR=S^Ga、両characterでR[s252]/(s252²+3Δ504)となる。Hermite相互律により正規化差を全f次数・全保型重みで決定し、残余因子の消滅、正規化の二元添加、導手の完全な有限商、全Veroneseとcoarse Projの正規性を証明した。全根合流によるtransfer評価とその核・判別式作用も全次数で決定した。pure-gには313個の明示的な全生成候補があり、飽和の停止段数は10以上49以下である。全混合環は30904候補のtrace源から一回の標数7の核計算で生成できる。全環の生成元数は156以上で、重み330以上の斉次生成元が必要となる。全核の実計算、最小生成系・定義関係式リスト、全整数族HMSは未完成。

| 結果 | 状態・所在 |
| --- | --- |
| 両characterの整環 R[s252]/(s252²+3Δ504) | Δ504=Disc(4f³+27g²)/Res(f,g)³、実際のdeterminant直線・平方自明化・全p≥5の原始性を指定した証明、§4,11 |
| 格子標識付きK3への開埋込みと十次元整周期 | D≠0、全p≥5。MP/HMP等と標識の復元・Hodge束・付値の論証、§11 |
| Rは有限生成・正規・平坦・非Cohen–Macaulay | R[1/7]は十一変数多項式環。Q(R)_20=B/(49)、Q(R^g)_36=B⊕B/(343)、§5–8 |
| 正規化差M=C/(R/7)の全表示 | T0=F7[P196,Δg252]上でT0[c]⊕T0[H34]⊕T0[a4H34]。残余因子は零。四次外冪のHermite同型とnorm分解による全次数証明、§7 |
| 正規化・導手・全Veronese | C=A[c,H34]。導手fの商はA/fが階数3、C/fが階数6、後者は9二次関係・Hilbert(1,4,1)のGorensteinファイバー。d次Veroneseの正規性は4|dまたは7|dと同値、Proj A=Proj Cは正規、§7 |
| 全transfer評価と判別式作用 | ev:T→K=ker∂は全次数で全射。核はΔT=ΔT0{1,a4,I32}、全Δ-torsionはΔ一乗で消える。T=K×_(L0)L0[Δ]=K[δ]/(δ kerπ)、全二重Hilbert級数も決定、§7 |
| transfer商の判別式上・低f次数の表示 | T[Δg⁻¹]=T0[Δg⁻¹][α,ι]/(α²,αι,ι²)、α=a4、ι=I32。Δgを零としたm≤6は15元・3本の関係で表示（f>6は切捨て）。Δgの作用も決定、§7–8 |
| X104・X132の明示的な整代表 | g²の係数とf側の微分を用いる短い公式で定義。B係数性・不変性・正確な評価を確認。一根環の98個のf剰余単項式への縮小に使う、§7–8 |
| pure-gの全有限生成系 | 十六不変式の係数イデアルの24式Gröbner基底から315個の加群生成単項式を得て、R^gを313候補・根次数61以下・重み366以下で生成する。自由性・最小性は主張しない。R^gの全定義関係は未計算、§8 |
| pure-gの停止段数は10以上49以下 | H90∈A8\A7、H108∈A9\A8、H144∈A10\A9が下界を与え、中心化した根のNewton和による分母評価が上界を与える。直接分母指数49を停止下界とはしない、§8 |
| 全混合環の有限なtrace源 | pure-gの315単項式と98個のf単項式の積30870個が一根環を加群生成する。24個の不変式、11個の初期中心化元、30869個のtraceから30904候補のA_trを構成。自由基底・最小生成系ではない、§8 |
| 全混合環の一回飽和と有限表示への帰着 | B全体で7R⊂A_tr、R=(A_tr∩7E)/7。標数7の核I7の全生成関係を一度7で割れば全Rを生成する。I7全体の実計算は未実施、§8 |
| 全混合環の生成重み・飽和停止上界 | 下記のDについて重み644D以下で生成、A_(88D+1)=R。源の補助次数100・保型重み644・全根座標での通常次数111と分母指数88を用いる理論的上界、§8 |
| 判別式上の追加生成元はa4,I32 | 多重対称式像A_msは非全射だが、R[Δg⁻¹]=A_ms[Δg⁻¹][a4,I32]。R/A_trはV(7,Δg)に支持される加法的な商加群である、§8 |
| Rの生成元数≥156、両character環では≥157、pure-gでは≥53 | 完全な有限窓・wild像・六つのpure-g高重み方向・七つの混合transfer方向から証明。最小性は未決定、§7–8 |
| 二係数平面の完全表示と必須の高重み生成元 | 像はF7[a⁶,…,a¹¹,D]、D=3a⁶b²−b⁷。7元15関係・正規化・導手を決定。重み180,210,240,270,300,330の非分解方向が必要、§8 |
| 六つの純冪を用いる自由箱の最適性 | 先頭冪(2,2,2,3,6,7)を使う方法では1008個の自由基底・最大根次数75が最適。より多くの不変式を加えた現行の315元加群生成・313元代数生成とは両立する、§8 |
| 一根被覆・conductor・高次コホモロジー | 全H¹=M、7H^i=0（1≤i≤7）、一様conductorと全Wの385指標障害を保持、§7,10 |
| 算術HMSと標数2,3 | 標数7の境界μ7商と局所McKay比較を明記。局所比較の大域貼合・全射性・族上の適合、全整数族の全圏比較は未完、§1–3,9 |

全混合環の上界で用いる数は

\[
N=30904,\qquad D=2\cdot6272^{\,2^{N+10}}.
\]

trace源の候補の重み644は全Rの生成重み上界ではない。全Rの上界644Dには、源の標数7の関係を持ち上げて7で割る追加生成元も含む。この上界はDubéの消去次数評価によるもので、実用的な計算量を意味しない。また、pure-gの24式は一根係数環内の不変式イデアルのGröbner基底であり、R^gの定義関係ではない。

pure-gは既存のA6根格子のWeyl不変式・PGL7 adjoint quotient・BPU7のtorsion-freeコホモロジーに対応する。中心化、分母消去、多重対称式・tilting加群・Gröbner基底・消去次数の既知の一般原理を新しい結果とはしない。具体的な整環比較・生成族・計算の網羅的新規性確認は未完。詳細と次の着手点は [研究方針](00_research_plan.md)・[研究ノート](01_research_notes.md) を参照する。

## 再現

Python 3とSymPy 1.14.0を用いる。格子算法の共通実装は `scripts/e12_lattice.py`。pure-gと混合環は同じ厳密な算術実装を使う。H90の検証は saturation_windows に含まれる。

現行のHermite・導手の検算と、既存の生成候補・分母評価の検算は次による。

```bash
python scripts/verify_e12_hermite_defect.py
python scripts/verify_e12_conductor.py
python scripts/verify_e12_polarized_defect.py
python scripts/verify_e12_transfer_lifts.py
python scripts/verify_e12_trace_reduction.py
python scripts/verify_e12_mixed_reduction.py
```

Hermiteと導手の二本を本版で実行し、残る四本の既存の厳密検証資産を保持する。Hermiteは整単三角写像・SL2作用・f次数12以下の全微分核・norm重みを、導手は9関係・6基底・socle pairing・Veroneseの全28剰余類を検算する。既存四本の対象は次の通りである。

- `polarized_defect`：全0≤m<49の整偏極係数の単元性、49次の境界、低対称冪のcharacter、normと重みのずれ、九次Cartan核の非tilting character。
- `transfer_lifts`：X104・X132の全係数のB上の整性、不変性、二重次数、既存のx104・x132への正確な評価、一根表示での先頭項。展開項数は284・496であり、本文の短い公式から再生成する。
- `trace_reduction`：十六入力からの24式Gröbner基底、全276組のS-pair、315標準単項式と313候補、初期中心化元とtraceの整数恒等式、分母指数49の評価と直接分母法における鋭さ。
- `mixed_reduction`：根係数を保持したf側のイデアル簡約、98単項式、30870加群候補・30904源候補、三種類の次数上界、源の分母指数88。

全次数の加群・代数生成性は本文の次数帰納法、Nakayamaの補題とtransfer商に依存する。全保型重みでの正規化差とtransfer評価の完全な記述は、整Hermite相互律・四次外冪・norm・Tateコホモロジーの構造証明による。有限のcharacter・係数検算だけから全次数の結論を出していない。30904候補の全展開、標数7の全核I7、Dubé上界までの行列、RとR^gの全定義関係・最小化は実行していない。

既存の構造証明・低次数表示を支える検算も保持する。

```bash
python scripts/verify_e12_trace_parameters.py
python scripts/verify_e12_mixed_source.py
python scripts/verify_e12_tilting.py
python scripts/verify_e12_pure_g_plane.py
python scripts/verify_e12_f7.py
python scripts/verify_e12_transfer_low_degree.py
```

trace_parameters と mixed_source は、現在も有効な六つの純冪による1008個のpure-g自由箱と、その混合係数への自由箱拡張を検証する。これらの自由基底の構造と、現行の小さい加群生成族を区別する。残るスクリプトは低次数tilting分解、二係数平面の特性多項式・Newton trace・15関係と全105組のS-pair、七次・八次Cartan核の全Gram block、f次数6以下のtransfer核・積・15元3関係と整代表を支える。最大Gram blockは32次である。これらの検証資産は保持し、今回四つの新検算が呼び出す共通部分と、各旧スクリプト全体の再実行を区別する。

既存の証明・有限窓・明示式の検証資産は次でも再現できる。

```bash
python scripts/verify_e12_invariants.py
python scripts/verify_e12_integral_charts.py
python scripts/verify_e12_hasse.py
python scripts/verify_e12_triangulation.py
python scripts/verify_e12_saturation.py
python scripts/verify_e12_normalization_classes.py
python scripts/verify_e12_k3_geometry.py
python scripts/verify_e12_hodge_34_38.py
python scripts/verify_e12_root_atlas.py
python scripts/verify_e12_saturation_third.py
python scripts/verify_e12_boundary_charts.py
python scripts/verify_e12_polarization.py
python scripts/verify_e12_saturation_slices.py
python scripts/verify_e12_module_structure.py
python scripts/verify_e12_determinant.py
python scripts/verify_e12_discriminant_module.py
python scripts/verify_e12_pure_g_family.py
python scripts/verify_e12_saturation_windows.py --limit 24
python scripts/verify_e12_mixed_window.py 84
python scripts/verify_e12_low_f_defect.py
```

完了済みの有限窓は、pure-gの根次数24（重み144）までの全格子・Smith型、混合環の重み84までの全格子・二重次数別Smith型、f次数3,4,5の理論上必要な全重みでのcoactionである。これらは厳密計算による証明資産として保持し、今回再実行していない。pure-gの大窓は約16分、混合窓は約7分、低f次数は数分を要する。短い再現には `--limit 18`、mixed_window の引数 `60`、low_f_defect の `--max-f 4` が使えるが、省略した上位窓の検証にはならない。

pure_g_family はRydhの定理による独立な生成族の添字・重み・分母を検査し、各候補の厳密式を必要時に生成する。現行の313候補は trace_reduction の315標準単項式と主稿のtrace公式・整数恒等式で指定する。いずれについても、全候補の最小化とR^gの定義関係の消去計算は行っていない。

既存の独立した有限体coaction観察は次で再現できる。

```bash
python scripts/explore_e12_modular_dimensions.py 140
```

この範囲ではdim(C/A)_w=1となるのはw=6,34,38のみ。全Hilbert級数を意味しない。実装は重み294未満に限定される。低f次数の既存有限計算は理論上界40m−36を用いていたが、全f次数の正規化差の決定は整Hermite相互律と四次外冪による構造証明を用い、大きいcoaction行列の追加計算に依存しない。

LuaLaTeX・LuaTeX-ja・mathrsfs・latexmkを用意し、ルートで次を実行する。

```bash
latexmk
```

PDFとSyncTeXは build/ に出力する。組版済みの既存稿は日本語100頁。Hermite・導手を追加した現行稿は組版前であり、追加部分の表示確認は未実施。この実行環境では不足したTeX資産・formatを既存runtimeで補ったが、repo設定は変更していない。通常の完全なTeX Live環境では同梱設定で再生成できる。論証と一次文献の適用、厳密計算、組版・参照・表示確認は別々に扱う。形式証明器とVS Code UIは未使用。PDF・中間物・キャッシュはGit追跡しない。
