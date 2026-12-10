# 現行研究ノート

2026-12-11 / v0.2

## 整構造を比較する際の区別

主稿§4・10のWeierstrass不変式環、整Shimura模型のHodge環、整Fourier環は、現段階では別の環である。複素ファイバーの一致だけでは整比較は従わない。Hodge residueの正規化、levelと有限群降下、垂直因子、反射因子のstack構造、境界の延長が必要。

Rは正規でB-flatだがR/7は非正規。R/7の正規化は標数7で直接取った不変式環で、ordinary openおよびa4≠0では両者が一致する。これは基底変換と不変式の非可換性であり、整保型環との不一致そのものを証明しない。全証明と導手J12は主稿§7。

p7のHasse 4b6が重み6の整不変式から持ち上がらないことと、Res(f,g)^N*b6が重み196N+6で全N非持上げになることを区別する。後者は穿孔coneでも障害が残ることを示す。wild stabilizerのcoaction証明は有効で、有限個の数値例からの推測ではない。

## Cone、商stack、coarse Proj

graded localizationの非正規性だけでは次数零部分の非正規性は従わない。例としてA=F2[c4,c6,Δ]/(c4³−c6²)、重み(4,6,12)の正規化はF2[a,Δ]、deg a=2、c4=a²,c6=a³である。A[1/Δ]は非正規だが、正規化の次数零部分と共にF2[a6/Δ]になる。この初等的な例は、coarse Projの正常性を使って整Hodge環の一致を否定する推論を防ぐ。

Hasse切断がコンパクト化まで延長するなら、H0(λ6)/7→H0(λ6_F7)のcokernelはH1(λ6)[7]。延長とHodge束の比較は未証明であり、非持上げをそのままcohomology torsion定理にしてはいけない。wild stabilizerを持つstack上と、coarse上のampleな直線束の切断環についても、Serre消滅の適用範囲を分ける。

## p7周期比較の入口

主稿§10の垂直DVR基準を使う。MP arXiv:1301.6326v3のProp4.7/Thm4.8/Prop4.11/Cor4.15は、整周期写像・étale性・Hodge束・ample偏極locusの開埋込みの入力。M偏極の追加類とchamberを固定する部分、RDP模型との降下を補う必要がある。J12≠0ではU18/J12をsliceにでき、S/(U18)[1/J12]という明示的で滑らかな整chartが使える。

標準的な整Hodge環のspecial fiberが整域で、同じ有理環内の垂直一般点のDVRが一致すれば、正規性から全環比較が従う。ordinary locusでの不変式の基底変換だけでは、そのDVR比較を代用できない。

## 全表示の実行方針

主稿§8のA0から始め、ker(A_n/7→S/7)を消去計算し、核の生成元hをh/7として加える。有限停止はRの有限生成性と合併=Rから証明済。全算法の実行・最小生成数・次数上界は未取得。Q(R)_20=B49は第1,2段の7飽和の必要性を示すが、全環に7-torsionがあるという意味ではない。

S7有限表示は理論的な有限生成証明として保持する。平均化5040^{-1}は使わない。a4≠0 sliceと7≠0 sliceの環の共通部分がRとなることも、結果の相互検証に使える。

## Wild translationと関連文献

char7で非零sによる平行移動がf,gを固定すれば、deg f<7からfは定数、gはx7−s6*x+βとなる。f=1,g=x7+xはその明示例。安定化群は加法群内のétale Z/7で、重み付き射影stackの対角化可能なμ7とは区別する。後者が非étaleであることは非tameを意味しない。

Dolgachev–Keum, Wild p-cyclic actions on K3 surfaces, arXiv:math/9812094（https://arxiv.org/abs/math/9812094）のIntroductionを確認。既知のwild K3族との個別同定・先行性比較は未了で、本稿の不変式定理には用いていない。

HLYY arXiv:1801.01189、Cao–Elmi–Movasati arXiv:2603.03055v2のHasse/period/CY modular form比較は関連一次文献。後者の一般比較は予想であり、本研究の整直交保型環の一致を与えない。詳細な確認箇所は主稿の文献表に集約する。

## HMSと小標数の注意

GHHPS Proposition3.5 / Theorem CとTheorem Bの射程を分ける。toric13係数を3次元トーラスで割る10次元moduliと、体積形式込みの11次元係数空間も区別する。標数7のstack版HMSを解消schemeの圏へ移す比較は未実施。

全ZのJacobi商Z[x,y,z]/(7x6,3y2,2z)を標数零の12次元Jacobi代数として扱わない。p2,p3のHasse係数はweighted Proj schemeのH²(O)に対して証明し、K3高さへの解釈は正規・有理特異点・K3解消を仮定する。

## 検証と未実施事項

4本のPythonコードは厳密演算で実行成功。整格子の完全性、正規化、有限停止、全N非持上げは本文の論証で支え、有限計算だけから推論していない。LuaLaTeXで13頁に組版。形式証明器、全生成元探索、整周期比較、網羅的新規性調査、VS Code UIは未実施。
