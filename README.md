# E12 K3の算術ミラー対称性と整保型形式環

2026-12-11 / v0.7

入口は [研究方針](00_research_plan.md) と [AGENTS.md](AGENTS.md)。現行ソース・再現資産の正本は本リポジトリのmain。

## 現在の内容

[主原稿](papers/e12-arithmetic.tex) は日本語の公開研究草稿。B=Z[1/6]上で、full Γ=O⁺(2U⊥E8(-1))の幾何学的整保型形式環は、自明characterでR=S^Ga、両characterでR[s252]/(s252²+3Δ504)となる。今回、pure-g部分の全次数を生成する明示族、全混合環の143生成元という下界、低f次数の正規化差の全重みでの決定まで進んだ。最小生成系と全混合環の全関係式、全整数族HMSは未完成。

| 結果 | 状態・所在 |
| --- | --- |
| 両characterの整環 R[s252]/(s252²+3Δ504) | Δ504=Disc(4f³+27g²)/Res(f,g)³、実際のdeterminant直線・平方自明化・全p≥5の原始性を指定した証明、§4,11 |
| 格子標識付きK3への開埋込みと十次元整周期 | D≠0、全p≥5。MP/HMP等と標識の復元・Hodge束・付値の論証、§11 |
| Rは有限生成・正規・平坦・非Cohen–Macaulay | R[1/7]は十一変数多項式環。Q(R)_20=B/(49)、Q(R^g)_36=B⊕B/(343)、§5–8 |
| 正規化差M=C/(R/7)の一般階数3と大域分解 | T0=F7[P196,Δg252]上の自由三方向と有限個のT0/(Δg^n)(−d)。残余の全リストは未決定、§7 |
| Mの低f次数を全重みで決定 | m0,1,2はk[Δg]上自由階数1、m3,4,5は零。残余はm≥6、coarse Projへの寄与はm≥7のみ、§7 |
| pure-gの全有限生成系 | 根を中心化した117654個の明示候補Fβ、最大重み756。transfer商とRydhの既知定理で証明。消去入力は指定済み、関係基底は未計算、§8 |
| pure-gの停止段数は10以上126以下 | H90∈A8\A7、H108∈A9\A8、H144∈A10\A9。上界は全生成族の分母評価。全混合環の上界ではない、§8 |
| Rの生成元数≥143、両character環では≥144 | 全Rの重み≤84、pure-gの重み≤144の完全な非分解元商とwild像から証明。最小性は未決定、§8 |
| 重み196,252の非分解方向が必要 | wild像への全射からP196とΔg252が独立。自明characterにも高重み生成元が必要、§8 |
| 多重対称式から混合環への写像は非全射 | a4が像に入らない。判別式反転後にも障害が残る、§8 |
| 一根被覆・conductor・高次コホモロジー | 全H¹=M、7H^i=0（1≤i≤7）、一様conductorと全Wの385指標障害を保持、§7,10 |
| 算術HMSと標数2,3 | 既知定理の適用範囲と仮定を明記、全整数族の全圏比較は未完、§1–3,9 |

pure-gは既存のA6根格子のWeyl不変式・PGL7 adjoint quotient・BPU7のtorsion-freeコホモロジーに対応する。中心化、分母消去、多重対称式の生成定理を新規とはしない。具体的な整環比較・計算の網羅的新規性確認は未完。詳細は [研究ノート](01_research_notes.md)。

## 再現

Python 3とSymPy 1.14.0を用いる。新しい格子算法の共通実装は `scripts/e12_lattice.py`。pure-gと混合環は同じ厳密な算術実装を使う。旧H90の検証は拡張された saturation_windows に統合した。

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

新しい有限窓は、pure-gの根次数24（重み144）までの全格子・Smith型、混合環の重み84までの全格子・二重次数別Smith型、f次数3,4,5の正規化差の全必要範囲を厳密演算で実行した。pure-gの大窓は約16分、混合窓は約7分、低f次数は数分を要した。拡張コードの最終追加assertは同じ算法の計算済み窓でも全確認し、共通実装への整理後に小窓を再実行した。共有格子実装の混合窓84も最初から再実行し、全段階と全Smith型が一致した。

短い再現には `--limit 18`、mixed_window の引数 `60`、low_f_defect の `--max-f 4` が使える。ただし、その短縮実行だけでは省略された上位窓の検証にはならない。f次数6の全消滅は未確認で、大規模な直接計算は資源不足で完了していない。本文は理論的な重み上界とΔg殺滅だけを主張する。

pure_g_family コードは全117654個の添字と重み上界・中心化分母を検査し、各Fβの厳密式を必要時に生成できる。全候補の展開・最小化・関係基底の消去計算は行っていない。生成系の完全性はtransfer商とRydhの定理による証明であり、有限数の数値例から推定していない。

既存の独立した有限体coaction観察は次で再現できる。

```bash
python scripts/explore_e12_modular_dimensions.py 140
```

この範囲ではdim(C/A)_w=1となるのはw=6,34,38のみ。全Hilbert級数を意味しない。実装は重み294未満に限定される。新しい固定f次数の検証では、理論的な上界40m−36によって全重みの消滅判定へ帰着した。

LuaLaTeX・LuaTeX-ja・mathrsfs・latexmkを用意し、ルートで次を実行する。

```bash
latexmk
```

PDFとSyncTeXは build/ に出力する。v0.7は日本語70頁で、latexmkとLuaLaTeXによる組版が成功した。未解決参照・未解決引用・組版警告・はみ出しはない。全頁の縮小表示と、新しい分裂の証明・生成族・Smith表・生成元下界の頁の拡大表示を確認した。論証と文献の適用、厳密計算、組版・参照・表示確認は別々に行っている。形式証明器とVS Code UIは未使用。PDF・中間物・キャッシュはGit追跡しない。通常のTeX Liveと同梱のLaTeX Workshop設定で再生成できる。
