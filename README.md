# E12 K3の算術ミラー対称性と整保型形式環

2026-12-11 / v0.11

入口は [研究方針](00_research_plan.md) と [AGENTS.md](AGENTS.md)。現行ソース・再現資産の正本は本リポジトリのmain。

## 現在の内容

[主原稿](papers/e12-arithmetic.tex) は日本語の公開研究草稿。B=Z[1/6]上で、full Γ=O⁺(2U⊥E8(-1))の幾何学的整保型形式環は、自明characterでR=S^Ga、両characterでR[s252]/(s252²+3Δ504)となる。Hermite相互律により正規化差を全f次数・全保型重みで決定し、残余因子の消滅、正規化の二元添加、導手の完全な有限商、全Veroneseとcoarse Projの正規性を証明した。全根合流によるtransfer評価とその核・判別式作用も全次数で決定した。

四次式のα7不変式環Kは最小30生成元、pure-gの整不変式環R^gは最小105生成元を持つ。後者の最高生成重み330は最適で、飽和停止段数は10以上44以下である。全混合環Rには、30904候補のtrace源へKの22方向の整持上げを加えた30926候補の全生成族があり、生成重みは644以下、A88=Rとなる。全Rの最小生成系、22個の持上げの全係数、R・R^g・Kの全定義関係式、全整数族HMSは未完成。計算の独立再実行と組版の確認状態は下記「再現」に記す。

| 結果 | 状態・所在 |
| --- | --- |
| 両characterの整環 R[s252]/(s252²+3Δ504) | Δ504=Disc(4f³+27g²)/Res(f,g)³、実際のdeterminant直線・平方自明化・全p≥5の原始性を指定した証明、§4,11 |
| 格子標識付きK3への開埋込みと十次元整周期 | D≠0、全p≥5。MP/HMP等と標識の復元・Hodge束・付値の論証、§11 |
| Rは有限生成・正規・平坦・非Cohen–Macaulay | R[1/7]は十一変数多項式環。Q(R)_20=B/(49)。Q(R^g)_36=B⊕B/(343)はFZZZ25の低次数結果とも一致し、本稿では明示式を与える、§5–8 |
| 正規化差M=C/(R/7)の全表示 | T0=F7[P196,Δg252]上で自由三元加群T0(-6)⊕T0(-34)⊕T0(-38)、基底は[c],[H34],[a4H34]。残余因子は零。四次外冪のHermite同型とnorm分解による全次数証明、§7 |
| 正規化・導手・全Veronese | C=A[c,H34]。導手fの商はA/fが階数3、C/fが階数6、後者は9二次関係・Hilbert(1,4,1)のGorensteinファイバー。d次Veroneseの正規性は4∣dまたは7∣dと同値、Proj A=Proj Cは正規、§7 |
| 全transfer評価と判別式作用 | ev:T→K=ker∂は全次数で全射。核はΔT=ΔT0{1,a4,I32}、全Δ-torsionはΔ一乗で消える。T=K×_(L0)L0[Δ]=K[δ]/(δ kerπ)、全二重Hilbert級数も決定、§7 |
| 四次式のα7不変式環Kの最小30生成元 | f次数11以下・根次数33以下・重み242以下。旧15元に13個の∂⁶(E^jD^k)とD⁷,E⁷を加える。34個の単項式錐の全Hilbert級数がHermite公式と一致するため全次数で生成する。全定義関係は未計算、§7 |
| transfer商の判別式上・低f次数の表示 | T[Δg⁻¹]=T0[Δg⁻¹][α,ι]/(α²,αι,ι²)、α=a4、ι=I32。Δgを零としたm≤6は15元・3本の関係で表示（f>6は切捨て）。Δgの作用も決定、§7–8 |
| X104・X132の明示的な整代表 | g²の係数とf側の微分を用いる短い公式で定義。B係数性・不変性・正確な評価を確認。一根環の98個のf剰余単項式への縮小に使う、§7–8 |
| pure-gの最小105生成元 | 既知の313候補を根次数61まで全て処理し、非分解元商を完全計算。二つの整置換でB全体の105生成族を得る。根次数55・最高保型重み330は最適。R^gの全定義関係は未計算、§8 |
| pure-gの停止段数は10以上44以下 | H90∈A8\A7、H108∈A9\A8、H144∈A10\A9が下界を与え、105生成元への中心化・Newton和の分母評価からA44^g=R^gを得る。停止上界や直接分母指数を最小停止段数と混同しない、§8 |
| pure-gの315単項式と313候補 | 十六入力・24式Gröbner基底は全正次数不変式の係数イデアルを与える。その標数7の商の長さは315で、標数7およびV=Z_(7)上の一根環の最小加群生成数も315。自由性は主張しない。313代数候補は105生成元を求める有限入力として保持、§8 |
| 四次式側の全Hilbert商の長さ98 | K_+が係数環に生成するイデアルを完全に決定。標準単項式98個・最高f次数11。根差零のファイバーで正次数不変式を増やしても98は縮まらない。全混合環の最小加群生成数とは区別する、§7–8 |
| 全混合環の有限なtrace源 | pure-gの315単項式と98個のf単項式の積30870個が一根環を加群生成する。24個の不変式、11個の初期中心化元、30869個のtraceから30904候補のA_trを構成。自由基底・最小生成系ではない、§8 |
| 全混合環の一回飽和と有限表示への帰着 | B全体で7R⊂A_tr、R=(A_tr∩7E)/7。標数7の核I7の全生成関係を一度7で割れば全Rを生成する。I7全体の実計算は未実施、§8 |
| 全混合環の30926候補・生成重み644・A88=R | 全transfer評価とKの30生成元から、A_trへ残る22方向のB上の整持上げを加えれば全Rを生成する。追加元は重み242以下・根次数33以下であり、源の重み644・分母指数88を増やさない。22持上げの全係数は未展開、§8 |
| 判別式上の追加生成元はa4,I32 | 多重対称式像A_msは非全射だが、R[Δg⁻¹]=A_ms[Δg⁻¹][a4,I32]。R/A_trはV(7,Δg)に支持される加法的な商加群である、§8 |
| Rの生成元数≥222、両character環では≥223 | pure-g105方向、混合窓のf次数正の116−21=95方向、Kの重み84超の30−8=22方向は二重次数で重ならない。合計105+95+22=222。証明と証明書の個数を独立点検した。全Rの最小性は未決定、§7–8 |
| 二係数平面の完全表示と必須の高重み生成元 | 像はF7[a⁶,…,a¹¹,D]、D=3a⁶b²−b⁷。7元15関係・正規化・導手を決定。重み180,210,240,270,300,330の非分解方向が必要、§8 |
| 六つの純冪を用いる自由箱の最適性 | 先頭冪(2,2,2,3,6,7)を使う方法では1008個の自由基底・最大根次数75が最適。全不変式を用いた局所的な315元加群生成や、105元の最小代数生成とは異なる主張である、§8 |
| 一根被覆・conductor・高次コホモロジー | 全H¹=M、7H^i=0（1≤i≤7）、一様conductorと全Wの385指標障害を保持、§7,10 |
| 算術HMSと標数2,3 | 標数7の境界μ7商と局所McKay比較を明記。局所比較の大域貼合・全射性・族上の適合、全整数族の全圏比較は未完、§1–3,9 |

全混合環の生成定理は、巨大な標数7の関係核I7を計算する前に得られる。30926は指定した候補族の個数であり、最小生成元数ではない。重み644は全Rの生成重み上界、A88=Rは停止上界である。pure-gの24式は一根係数環内の全不変式イデアルのGröbner基底であり、R^gの定義関係ではない。係数環の315個の加群生成元、313個の有限な代数候補、最小105代数生成元も区別する。

pure-gは既存のA6根格子のWeyl不変式・PGL7 adjoint quotient・BPU7のtorsion-freeコホモロジーに対応する。中心化、分母消去、多重対称式・tilting加群・Gröbner基底・消去次数の既知の一般原理を新しい結果とはしない。具体的な整環比較・生成族・計算の網羅的新規性確認は未完。詳細と次の着手点は [研究方針](00_research_plan.md)・[研究ノート](01_research_notes.md) を参照する。

## 再現

Python 3とSymPy 1.14.0を用いる。pure-gの最小生成系の検算には **python-flint 0.9.0** も必要である。格子算法の共通実装は `scripts/e12_lattice.py`。pure-gと混合環の既存の格子窓は同じ厳密な算術実装を使う。H90の検証は saturation_windows に含まれる。

現行の全次数構造・最小生成系の検算は次による。

```bash
python scripts/verify_e12_hermite_defect.py
python scripts/verify_e12_conductor.py
python scripts/verify_e12_alpha7_algebra.py
python scripts/verify_e12_pure_g_minimal_generators.py
```

Hermite・導手・α7代数の検算は本版で完了した。pure-gの105生成元についても納品スクリプトの根次数61までの完全検算を独立に再実行し、約526秒でPASSした。全313元のHilbertイデアル検査も軽量モードで別に実行してPASSした。現行TeXは日本語112頁に組版し、未解決参照・組版警告がないことと表示を確認した。計算、論証の確認、組版は別々の検証である。

- `hermite_defect`：整単三角写像・SL2作用・f次数12以下の全微分核・normの重みを検算する。全次数の結論は本文の構造証明による。
- `conductor`：9関係・6基底・socle pairing・Veroneseの全28剰余類を検算する。
- `alpha7_algebra`：f次数12以下の全核と全積の階数、最小30生成元、13個の微分公式、34個の単項式錐の閉包と全Hilbert級数の一致、全98 Hilbert商を検算する。実行は約6秒。
- `pure_g_minimal_generators`：313候補の全係数を標数7で展開し、根次数61までの非分解元商、105元の選択、五つの整復元式と二つの置換、最高重み330、分母指数44、全Hilbert商315を検算する。完全実行は約9分。`--limit 24` は部分検算であり、105元の全生成・最小性の証明にはならない。

pure-gの全Hilbert商315だけを検算する軽量モードは次である。約7秒で全313候補を既存24式のGröbner基底で簡約する。105生成元の完全検算とは独立した検査である。

```bash
python scripts/verify_e12_pure_g_minimal_generators.py --hilbert-ideal-only
```

既存の生成候補・分母評価の検算は次による。

```bash
python scripts/verify_e12_polarized_defect.py
python scripts/verify_e12_transfer_lifts.py
python scripts/verify_e12_trace_reduction.py
python scripts/verify_e12_mixed_reduction.py
```

四本の既存の厳密検証資産を保持する。対象は次の通りである。

- `polarized_defect`：全0≤m<49の整偏極係数の単元性、49次の境界、低対称冪のcharacter、normと重みのずれ、九次Cartan核の非tilting character。
- `transfer_lifts`：X104・X132の全係数のB上の整性、不変性、二重次数、既存のx104・x132への正確な評価、一根表示での先頭項。展開項数は284・496であり、本文の短い公式から再生成する。
- `trace_reduction`：十六入力からの24式Gröbner基底、全276組のS-pair、315標準単項式と313候補、初期中心化元とtraceの整数恒等式、分母指数49の評価と直接分母法における鋭さ。
- `mixed_reduction`：根係数を保持したf側のイデアル簡約、98単項式、30870加群候補・30904源候補、三種類の次数上界、源の分母指数88。

全次数の加群・代数生成性は本文の次数帰納法、Nakayamaの補題とtransfer商に依存する。Kの全生成性にはHermiteによる全Hilbert級数と有限な単項式錐の証明書を、pure-gの全生成・最小性には既知の全313候補を漏れなく処理したこととB上の整復元を用いる。全保型重みでの正規化差とtransfer評価の完全な記述は、整Hermite相互律・四次外冪・norm・Tateコホモロジーの構造証明による。有限のcharacter・係数検算だけから全次数の結論を出していない。混合30904候補の全展開、追加22持上げの全係数、標数7の全核I7、R・R^g・Kの全定義関係、全Rの最小生成系は未計算である。

既存の構造証明・低次数表示を支える検算も保持する。

```bash
python scripts/verify_e12_trace_parameters.py
python scripts/verify_e12_mixed_source.py
python scripts/verify_e12_tilting.py
python scripts/verify_e12_pure_g_plane.py
python scripts/verify_e12_f7.py
python scripts/verify_e12_transfer_low_degree.py
```

trace_parameters と mixed_source は、現在も有効な六つの純冪による1008個のpure-g自由箱と、その混合係数への自由箱拡張を検証する。これらの自由基底の構造と、現行の小さい加群生成族を区別する。残るスクリプトは低次数tilting分解、二係数平面の特性多項式・Newton trace・15関係と全105組のS-pair、七次・八次Cartan核の全Gram block、f次数6以下のtransfer核・積・15元3関係と整代表を支える。最大Gram blockは32次である。これらの検証資産は保持し、新しい検算が呼び出す共通部分と、各旧スクリプト全体の再実行を区別する。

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

pure_g_family はRydhの定理による独立な生成族の添字・重み・分母を検査し、各候補の厳密式を必要時に生成する。313候補は trace_reduction の315標準単項式と主稿のtrace公式・整数恒等式で指定する。そこから選ぶ105元と二つの整置換は pure_g_minimal_generators で再現する。R^gの全定義関係の消去計算は行っていない。

既存の独立した有限体coaction観察は次で再現できる。

```bash
python scripts/explore_e12_modular_dimensions.py 140
```

この範囲ではdim(C/A)_w=1となるのはw=6,34,38のみ。全Hilbert級数を意味しない。実装は重み294未満に限定される。低f次数の既存有限計算は理論上界40m−36を用いていたが、全f次数の正規化差の決定は整Hermite相互律と四次外冪による構造証明を用い、大きいcoaction行列の追加計算に依存しない。

LuaLaTeX・LuaTeX-ja・mathrsfs・latexmkを用意し、ルートで次を実行する。

```bash
latexmk
```

PDFとSyncTeXは build/ に出力する。Hermite・導手・最小生成系・全混合環の新しい上界を統合した現行稿は日本語112頁。最終ログに未解決参照・欠字・組版警告・overfull/underfull boxがないことを確認した。全頁の縮小一覧と、主要な新定理・生成元表・上界の証明の拡大表示を確認した。この実行環境では不足したTeX資産・formatを既存runtimeで補ったが、repo設定は変更していない。通常の完全なTeX Live環境では同梱設定で再生成できる。論証と一次文献の適用、厳密計算、組版・参照・表示確認は別々に扱う。形式証明器とVS Code UIは未使用。PDF・中間物・キャッシュはGit追跡しない。
