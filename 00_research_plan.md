# 現行研究方針

2026-12-12 / v0.28

## 研究固有の目標と達成基準

中心課題は、U⊥E8(-1)偏極K3の全整数上の整Hodge環と、特殊ファイバーで不変部分を取る操作が基底変換と可換にならない機構を解明することである。幾何側の整周期・Hodge切断と、代数側の正規化・導手・群コホモロジーを結び付ける。pure-g部分はA6根格子のWeyl不変式環であり、PGL7の随伴商、BPGL7のChow環、BPU(7)のコホモロジーにも独立した公表価値を持つ。

正本は [uedakazushi/e12-arithmetic](https://github.com/uedakazushi/e12-arithmetic) のmain、主原稿は `papers/e12-arithmetic.tex`。公開研究草稿・未投稿であり、網羅的新規性確認は未完了。整Hodge環の比較対象が定まったため、次の研究固有の主課題を arithmetic mirror symmetry との具体的な接続に置く。全整数族HMSは未完成の長期目標として維持し、既知の整mirror map・体上HMSと新たに必要な変形・降下の比較を分ける。

### 現在の中心成果と射程

| 公表の核 | 現行の到達点 | 証明・限界 |
| --- | --- | --- |
| 算術的HMSの現在の射程 | GHHPSの整数形式mirror mapと、MPCSのlcm=6から得る標数≠2,3のNovikov体上stack版HMS。GS25・Tu24によりsmallなHodge平坦座標との比較の旧基礎論条件も充足 | 主稿§3。既知定理の適用であり新HMS定理ではない。B側のweighted stackと境界解消schemeの全係数Perf比較は下記で確定したが、Fukaya側の相対生成性・全整数VSHS・原始格子の比較は未完 |
| 整保型形式の忠実なmirror評価 | GP閉座標でK≥0≅N10。非次数付き評価の核は(C4−1)、商はZ平坦。重み付き評価は全Zで単射、周期τの正冪による正規化後も整かつ単射 | 主稿§3。Z[1/42]ではR/(C4−1)が十変数多項式環。像の全表示・任意の基底変換後の単射性・原始K3 Fourierとの一致は未証明 |
| 普遍楕円境界の全整数像と最小表示 | 像は B0⊕c6(c4,5Δ,Δ²)B0、B0=Z[c4,Δ]。最小5生成元・9定義関係を決定。余核は重み6のZと重み18のZ/5で、非分解商には重み30のZ/5も現れる | 主稿§3、prop:ams-elliptic-nine-relations。正規化・導手・Proj=P¹_Z、頂点の局所コホモロジーと深さも決定。整数coneの閉頂点の深さはp≠5で2、p5で1、特殊fiberでは1/0。HUの複素境界は既知、網羅的新規性確認とK3 Siegel作用素との同定は未完 |
| E12中心の全負内部次数Hochschild複体 | 整Serre周期と巡回作用の全冪traceから全負内部次数の二項模型を決定。HH²は自由11、2捩れ6、3捩れ3、7捩れ1方向で係数側の全接方向と一致。各自由方向に整数HH³も伴う | 主稿§3。有限初期値の整数単位消去＋全次数の構造証明。自然な切断接複体の同型を証明。homotopy gauge groupoidの全Artin比較も証明。古典的係数商を非切断の導来変形問題と同一視できない |
| 整数matrix factorizationと全座標群のdg降下 | 十二個のrank16対象、中央Hom・積・strict dg formality、整数接chain map、全10次元座標群と係数重みGmの普遍strict dg半直積作用を構成 | 主稿§3、prop:ams-strict-integral-coordinate-lift / prop:ams-full-weight-dg-action。全接方向の単元性、最小模型のhomotopy類への同変移送を証明。真の長方形部分圏ではHH²内部−12が零。非形式のA∞分類、全higher係数展開、全族HMSは未完 |
| 自然な接比較と全Artin変形groupoid | 自然な整数切断接比較は擬同型。任意のArtin局所Z代数上、中央形式係数groupoidと固定積・十二標識の正重み最小A∞変形のhomotopy groupoidはGm同変に同値。scale sを含む射にも拡張 | 主稿§3、thm:ams-artin-groupoid-equivalence / thm:ams-scaled-artin-groupoid。圏側のlinear partはB上1・DB[-2]上s⁻¹。m^N=0ならarity≤84(N−1)+2の代表。raw gauge、非形式族、非切断derived moduliとは区別 |
| 全Noether基底のPerf windowとArtin復元 | 任意のNoether可換Dと全21係数でPerf C(W)≃Perf X_W、X_Wはweighted Proj stack。M_j=R(j)≥0のwindowをO(j)へ送り、O(1),…,O(42)が生成する。中央Artin近傍ではgraded Rとfiltered affine環を選択に依存せず復元 | 主稿§3、thm:ams-relative-perfect-window。非Gorenstein・混標数・非形式係数を含み、基底変換に両立。このwindow定理単独では全Dsg/Dbcohやcoarse schemeのPerfを同定しない。境界解消との比較は下記の整数McKay定理で別途証明 |
| 原始dualizing/Serre直線と中心慣性 | Čech生成元[(x0xyz)⁻¹]への値1の原始Serre traceを全Noether基底で構成し、relative Serre functorは[2]。原始residueとtrace直線の順方向Gm characterは+1、Gはframeを保存。中心G慣性はp2/3で長さ512/81の高さ2・非可換群、p7はα7 | 主稿§3、prop:ams-projective-primitive-trace / prop:ams-central-wild-stabilizers。形式最小模型のbinary traceは中央の符号を一度固定してτ(b,f)=f(1)と一致。中心群のLie代数は可換、大域étale C7・C/Aとは別 |
| 全整数族のproper/right Calabi–Yau構造 | 全Noether基底・全21係数で、primitive Serre traceをS¹不変functional θ:HH_D(Perf X_W)→D[-2]へ持ち上げた。局所supertrace、affine atlasのhomotopy coherent cone、原始Čech積分を用い、任意基底変換とG⋊Gm作用に両立 | 主稿§3、thm:ams-integral-right-cy / prop:ams-cyclic-trace-character。canonical classを固定した形式groupoidもG-only比較に一致する。正重みArtin模型では有限support代表を選べる。固定した原始Serre traceのright cyclic liftは下記の最高次数論証で一意。strict cyclic最小模型、Betti格子・Frobeniusは未完 |
| 全整数の境界解消とのPerf比較とCY保存 | 全21係数・任意Noether基底でPerf C(W)≃Perf X_W≃Perf Y_W。Y_WはA1/A2/A6境界だけを解消し、相対tilting束と代数層により大域Morita同値を得る。任意の導来基底変換・構造層・原始right CY classを保存 | 主稿§3、thm:ams-boundary-resolution-morita / cor:ams-mckay-cyclic-preservation。固有平坦曲面のHHは上限二でH²HH=H²(O)。原始traceを固定したright cyclic classは一意。内部特異点の全解消や全整数族HMSではない |
| 最大のK3開集合と臨界判別因子 | 境界解消が滑らかな最大開集合はU_sm=D(F504)。臨界代数Q=A[x,y,z]/(f,fx,fy,fz)は二十変数Z多項式環で、臨界判別因子の有限正規化。A上32単項式・重み≤65で生成され、全affine Tjurina長さの鋭い上界はp2/3/7/その他で24/18/14/12 | 主稿§3、prop:ams-maximal-smooth-open / prop:ams-critical-discriminant-normalization / cor:critical-discriminant-504 / cor:ams-total-tjurina-bounds。原始臨界方程式δcrit=±F504。Disc14≠0の開集合を真に広げる。F504=0上の追加RDPを含む全K3 locus・同時解消は未決定 |
| 平滑K3開集合のsmooth/left Calabi–Yau構造 | U_sm=D(F504)上の任意Noether基底で、原始二形式Ωは一意なnegative-cyclic lift η:D[2]→HH_D(Perf Y)^(hS¹)を持ち、非退化なleft 2-CY構造を定める。指定した類は任意基底変換と両立し、smooth/proper双対性で既存の原始right classを与える | 主稿§3、prop:ams-boundary-primitive-dualizing / thm:boundary-smooth-left-cy。対角Koszulの最下次数を用い、HKRの分裂・2の除算は不要。Morita同値でweighted stack・十二MFへ移る。特異係数上のsmooth/left構造やnegative-cyclic複体全体の基底変換同型は主張しない |
| 幾何的整保型環 | 全Z・full O⁺の自明characterで R_Z^W=S_Z^G。有限生成・有限表示・正規・平坦。両character直和は R_Z^W[τ252]/(τ252²−F504)、τ252=s252/(4·3²⁰)、F504=−Δ504/(16·3³⁹) | 主稿§9,11。一様Disc14開集合の整数上のK3族、修正済みKM、HMP有限射、全垂直一般点、Clifford/Hodgeによる有限生成。原始cusp・指数格子・(2πi)vのframeを固定し、通常のFourier整数格子とも一致。p2のSO全切断は下記の正規化で扱う |
| 全整数上の有効記述 | 十一個の明示的な整数seedの42飽和。各重みの整数基底・乗法を有限計算でき、全有限表示を求める飽和算法も停止。重み20の非分解元はZ/(2¹²3⁵7²) | 主稿§9,11。重み≤20の完全格子と分母なし恒等式を確定。古典c4,c6,Δ係数不変式は重み12で指数6だけ不足。最小生成系・全関係係数・具体的停止上界は未計算 |
| Fourier整数格子と規格化Borcherds積 | 両character・全素数で幾何的整数格子＝通常のFourier整数格子。一つの原始cuspで全level成分を検出し、min Fourier付値＝係数Gauss付値。先頭係数一のΦ252は符号を選べばτ252 | 主稿§11。HMPの既知の整q展開原理、全成分の一致、Betti–de Rham正規化を具体化。有限係数だけの判定上界や十一不変式の展開表は未計算 |
| SO全整数環と標数二の格子差 | B_SOはC_char=R_Z^W⊕R_Z^Wτの有限正規化、2B_SO⊂C_char。B_SO={(a+bτ)/2 : a²−Fb²∈4R}。各重みは二段階のF2線型判定、252未満は一致 | 主稿§11。252での差は0またはF2、a²≡F mod4の成否は未計算。特殊係数環でのsqrt(Fbar)=Res6,6(E,O)/Res1,3(A1,A3)^12は確定、R/2への持上げは未決定 |
| Hodge切断の基底変換 | A=R/7、C=(S/7)^GaはAの正規化で、WeierstrassスタックW7のHodge切断環。C/A=T0(-6)⊕T0(-34)⊕T0(-38)、T0=F7[P196,Δg252]。全H¹(W,λ*)=C/A | 主稿§7,10。全次数の構造証明。これはW側の切断環であり、Shimura特殊ファイバーの全切断環との同定は別課題 |
| 導手とwild幾何 | C=A[c,H34]、導手商はT0自由階数3と6、後者は9二次関係・Gorensteinファイバー。非CM locusは正確にwild像Z。d次Veroneseの正規性は4∣dまたは7∣dと同値、Proj A=Proj Cは正規 | 主稿§7。次数環・商stack・coarse Proj・滑らかなK3を区別する。全WからDMへのHodge保存射には385の指標障害 |
| A6不変式の全次数構造 | pure-g最小105元、正規化最小65元、最高根次数55、固定最小族に対する関係の最高必要根次数110 | 主稿§8。全関係の係数・最小本数は未計算。105/65・55/110を加群Betti数と区別する |
| ホモロジーによる説明 | 六パラメータP上でA_gのBetti数(170,42,22,7,1)、C_gは(166,32,12,2)。整最終微分(H5,H4,H3,H2,H1,7,0)ᵀ、整パラメータ商V^144⊕k^26、全正次数群コホモロジーは十二周期 | 主稿§7–8。Betti表は選んだPに関するもの。既知Buchsbaum理論、構造証明、A_g全微分の厳密計算・独立検算を区別。その他の整微分係数は未計算 |
| 位相・Chowへの具体的な系 | CH*(BPGL7,C)⊗Bは最小106元、H*(BPU7;B)は107元、H*(BPU7;F7)は68元。最高生成次数はChow55／cohom110、自然な最小族の関係最高次数は110／220 | 主稿の「PGL7のChow環とBPU(7)のコホモロジー」。Vistoli・Fanの既知公式と105/65元からの演繹。全整数Z・Steenrod作用を許す最小数・全関係係数は別問題 |
| 小標数の係数商とK3開集合 | Ha2=u, Ha3=u²+v。Hasse非零商はp2でA10×BC2、p3でA10×Bμ2。一様Disc14開集合上で整数上の同時解消・M標識と整周期比較。Ha3はC4逆転後に持上がり、Ha2は奇重みのため持上がらない | 主稿§9,11。全K3 locus・非ordinary/準楕円部分・全特殊ファイバー切断環は未決定。整切断環の同定と基底変換は区別する |

補助的だが有効な成果は全て保持する。K/Tの最小30元328関係／31元358関係、全混合環の30868留数候補・生成重み608・停止83、生成数222以上・関係数436以上、cotangent torsion、全層の深さなどの詳細はREADME・ノート・主稿に置く。原稿に証明があることと、今回その全依存証明を再検証したことは同一ではない。

## 価値判断と優先順位

研究資源の目安は、算術的ミラー対称性・Hodge理論50%、整保型形式環の公表監査25%、一般素数への構造抽出15%、小標数・formal Brauer群10%とする。機械的な時間割ではなく、数学的な進展に応じて柔軟に変更する。A6の独立公表単位を保持し、未完成HMSを公表済みと扱わない。

全混合環の最小生成元・全関係係数の完成を、研究全体の公表の前提条件にしない。主要な幾何・ホモロジー構造は既に記述され、位相への系にも全係数は不要である。今後の計算は、具体的な比較定理、自然な作用、または一般化の証明に必要なものを選ぶ。完全表示という元目標は未解決のまま保持するが、現時点では最優先としない。

### 1. 全整数の整Hodge環を幾何側の中心定理として固定する

主稿§9の十一seed・42飽和・低重み格子と、§11の全Z比較・有限生成・determinant原始正規化を中心に置く。全境界分類を整切断環の比較の前提にしない。一様開集合Disc14(D_W)≠0が各素数の垂直一般点を含み、そこへのétale周期射と整Hodge比較だけで全重みの整性を判定できる。この点が全Zへの拡張を可能にする。

今回、一般Weierstrassの三境界チャート、p2/p3の接写像、H′²=1426とsmooth-locus条件、HMPのfinite map/maximality、全level成分、Gauss付値、Clifford/Hodgeの符号・中心characterを独立点検した。Kim–MPの旧A.12だけを使わず2020訂正を併用する。全非被約基底でのmonomorphismを新定理の前提にせず、接写像の単射で十分とする。新規性の網羅的確認と公表用の再監査は続ける。

原始cuspのFourier比較も全素数で確定した。T=U(e,f)⊥L0、v(z)=f+z−(z,z)e/2、指数格子L0=U⊥E8(-1)、正錐の成分、HMPとの符号V=T(-1)を固定する。代数的frameはBetti表示で(2πi)v(z)である。HMP4.6.3・8.2.1・8.2.3・8.2.4の証明と9.1.3の全level比較から、一つの最大level展開で全垂直付値を検出できる。最初から有理な幾何的切断に定義を限定せず、古典的Fourier係数が有理なら幾何的にも有理である逆向きも示した。

次の最優先は、これらの構造定理を公表用のまとまりとして再監査し、既知q展開原理・既知Borcherds積と、本稿の不変式環・原始正規化との新しい比較をIntroductionで明確にすることである。Φ252はE4²/Δを入力とする先頭係数一の積であり、τ252と符号を除いて一致する。全不変式のFourier表や巨大な最小表示を公表の前提にしない。具体的な追加比較が必要なら重み4,10,12のWeierstrass基底と正規化Eisenstein級数の対応から始める。

**独立した未解決課題：** 整環R_Z^Wの特殊化と、Shimura特殊ファイバー上の全Hodge切断環との比較。整環の同定から基底変換同型は従わない。全WからDMへの射を前提にせず、開部分と境界を扱う。

### 2. 算術的mirror symmetryへの具体的な比較を次の主課題にする

既知の整Hodge環・Fourier整数格子はB側の比較対象を与える。これを全整数族HMSの証明としない。GHHPS Proposition 3.5は整数形式基底上の指定部分圏の比較、Theorem Cは体への特殊化後の全圏HMSである。本例の22錐の体積は1,2,3、lcmは6なので標数7も含む。GS25のTheorems 1.13,1.15–1.17・§1.5とTu24 Theorem 0.1により、smallなHodge平坦座標との比較を現在も基礎論待ちとはしない。Tuのrational structureを整数格子の同定へ強めない。

**構成済みの接続：** Greene–Plesserの十三係数からWeierstrass係数への多項式代入を明示し、K≥0≅N10の自由座標を得た。非次数付き評価の核は正確に(C4−1)、商はZ平坦で、重み付き整mirror評価は単射である。ΩをΩ/τ_GPへ変更すると係数にはτ_GPの正の重み乗が掛かり、整性と単射性を保つ。三頂点係数を逆転した族同型と、形式中心まで定義される係数評価を区別する。

**境界で確定した比較：** 一変数G6=tのPF–Ramanujan比較は、一般楕円Weierstrass族への自然なgraded制限へ拡張された。全Zで像はZ[c4,Δ]⊕c6(c4,5Δ,Δ²)Z[c4,Δ]、余核はZ{6}⊕(Z/5){18}であり、2,3,7に格子余核のtorsionはない。最小5生成元・9定義関係、全5元の明示的持上げ、正規化・導手・coarse Proj=P¹_Zを決定した。coneの非CM locusは頂点のSpec Zであり、p5で深さがさらに一段落ちる機構を局所コホモロジーで記述した。重み18の平方零核と重み30の非分解Z/5は異なる対象である。次は原始モノドロミー格子と拡張Hodge frameを比較し、この自然な制限をK3 Siegel作用素と同定できるか判定する。特殊ファイバーの全形式・Hasse持上げとの比較は別問題であり、K_+のG6=vwによる単純特殊化の不存在も保持する。

**自然接比較と全Artin分類の到達点：** 全21係数・10座標変換方向からτ≤0(CC(A)_{<0}[2])への自然な整数chain mapは擬同型である。HH²の自由重みは4,10,12,16,18,22,24,28,30,36,42、2捩れは1,3,7,9,15,21、3捩れは2,8,14、7捩れは6。十二対象から全次数シフトの剰余体安定化を構成し、切断加群による座標環復元で全標数の自然な類を検出する。small extensionごとのHH²・HH¹の比較と、終点を動かすnormalized bar homotopyの持上げにより、中央形式係数groupoidと正重み最小A∞変形のhomotopy gauge groupoidの同値を任意のArtin局所Z代数上で証明した。固定するのはbinary product・十二冪等元・strict unit・gaugeのf1=idである。raw gaugeをそのまま座標群と同定しない。m_D^N=0なら係数族から選ぶ構造のarityは84(N−1)+2以下となる。任意に与えたraw Taylor成分すべての消滅上界ではない。

**全Artinの復元と有限慣性：** R=D[x0,x,y,z]/(W)、M_j=R(j)≥0に対し、非GorensteinなDも含め、全Homはq=0のR_(j−i)とq=2のHom_D(R_(i−j),D)だけである。x0矢を保存するように対象同型を調整すると、その選択に依存しないgraded Rの復元を得る。局所化後のアフィン環の重みfiltrationも保ち、strict座標作用からは元の座標変換を回収する。中心のstabilizerは標数2で長さ512、標数3で長さ81の高さ2・非可換有限群schemeであり、Lie代数は可換である。標数7ではα7、その他の標数では自明。接Lie代数の計算だけでは高さ・群法・非可換性は分からず、全係数idealと合成式の確認が必要である。

**全係数族のPerf windowと原始直線：** 任意のNoether可換基底Dと全21係数に対し、十二MFのPerf圏はweighted Proj stack X_WのPerf圏と同値である。M_j=R(j)≥0の局所コホモロジーが負内部次数だけにあることからsheafificationの全Homが同型になり、T_jの次数filtrationとTate安定化でMF側を、四座標Koszul複体とČech計算でstack側を生成する。H²(O)の生成元を[(x0xyz)⁻¹]へ送る連結写像で固定し、その値を1とする原始traceを得る。Serre双対の対は全Noether基底で完全で、[2]がrelative Serre functorとなる。全Dsg/Dbcohやcoarse schemeのPerfを同定する定理ではない。境界解消Y_WのPerfとの比較は整数McKayの局所計算と大域代数層によって別に得る。

**Gm同変比較と尺度：** 正係数作用sはW_sc=W_c(sx0,x,y,z)で、圏側ではr_sがB上1・DB[-2]上s⁻¹として作用する。全Artinのhomotopy groupoid同値はこの作用と両立し、任意のs∈D×と中央恒等のσ∈G(D)による射(σ,s)にも拡張する。x0固定のgraded復元で(a,b,c)=(t⁶,t¹⁴,t²¹)と書く場合、同じ正係数作用にはt=s⁻¹が対応する。幾何的引戻しφ_s*Ω_sc=s⁻¹Ω_cに対し、直線の順方向の作用はsである。trace functionalの共変移送もsであり、このprimitiveな代数的直線を同定した。形式最小模型でのbinary traceは中央の符号を一度固定するとτ(b,f)=f(1)に厳密に一致する。比較の比u(c)は単元かつ重み零で、全係数の正重みからu(c)=u(0)=1となる。

**全族cyclic traceの到達点：** 局所perfect複体のsupertraceをHochschild bar length零へ、他の長さへ零と拡張すると、整数上のmixed-complex射になる。affine atlasの神経へ制限してhomotopy coherentにtotalizeし、HH_D(Perf X_W)→RΓ(O)→D[-2]を構成した。HHのstack descent同値やHKR、Hodge–de Rham退化は不要である。通常のtraceは既存のSerre対と一致するので非退化、全functionalがGでは不変・正係数作用sではs⁻¹倍となる。canonical classの標構を保存する射はs=1であり、標数2でも同じ。m^N=0では正重みhomogeneous代表を選ぶと、bar length nとordinary cyclic項u⁻ʳの指数rはn+2r≤84(N−1)、r≤21(N−1)に限られる。これは存在上界で、任意代表の自動打切りや最適性ではない。

**境界解消と原始cyclic classの比較：** μ2/μ3/μ7の三境界には、整数上の[ A²/μ_n ]をcoarseのétale射で引き戻す強い局所表示がある。巡回商のtilting束の全Homを整数単項式Čechで計算し、Van den Berghのprojective generator判定と相対Morita理論により、全係数でPerf X_W≃Perf Y_Wを得た。構造層とRΓ(O)の標準同定を保つ。全係数のY_Wは相対Gorensteinであり、原始residueが双対化層を自明化し、ξへのtraceの値一を保つ。HHは次数二以下でH²HH=H²(O)だから、原始Serre traceを固定したright cyclic classは一意であり、同値がその類を保存する。通常の有限平坦μ_n被覆上の微分形式にはnの因子が現れるため、その除算を規格化に使わない。

**正確なK3開集合：** 全係数の臨界代数QはA上32単項式で生成され、四係数を係数±1で消去するとQ≃Z[20変数]となる。有限な臨界incidenceの像は原始既約因子δcritで、その正規化がSpec Qである。HU §6の複素判別因子と既存の全整数原始性を照合してδcrit=±F504を得た。従ってU_sm=D(F504)が、境界だけを解消した固定模型の最大平滑開集合である。これはDisc14≠0より広く、例えばZ[1/42]上のz²−y³−x⁷−1を含む。F504=0の全点を解消した、あるいはこの開集合が追加RDPを許す全K3 locusであるとはしない。

**平滑開集合の両向きCY構造：** U_sm上では相対対角のKoszul分解からHHの振幅[-2,2]とH⁻²HH=H⁰(ω)を得る。最下次数のmapping spaceは離散で、連結なS¹の作用から原始二形式のnegative-cyclic liftは一意となる。対角双対性で非退化性を確認し、smooth/proper双対性で得るright functionalは既存の原始traceに一致する。指定したleft classの基底変換はこの一意性による。negative-cyclic複体全体と任意の基底変換の交換は用いない。

**次の核心：** B側の全係数Perf比較・原始right CY保存と、U_sm上の原始left/right構造は解決したため、第一にU_sm上のK3族と十二MFのHodge理論を比較する。共通の原始Serre/Hodge線とnegative-cyclic classを起点に、Gauss–Manin接続とcycle map、原始Betti格子、特殊ファイバーのFrobeniusのどの構造を保存できるかを個別に示す。既知の有理VSHS比較を整数格子の同定へ強める箇所が核心となる。第二に、strictly cyclicな最小A∞模型への整数strictificationを有限support窓の最小重み・小標数から調べる。除算が必要ならその障害を抽出し、strict化をHodge比較全体の前提にはしない。第三に、形式A∞分類の非形式化ではRees族と正重み帰納を用い、非冪零係数上の転送写像・homotopyの有限性を明示する。全整数族HMSという元の目標にはFukaya側の相対生成性と比較の整数構造が残る。

**比較対象の精密化：** 十一自由方向はHH³にも現れるため、古典的な滑らかな係数商stackとCC[2]を接複体とする非切断の導来変形問題は同値にならない。HH³非零だけで実際の障害写像が非零とは結論しない。普遍係数族でのweighted stackのPerf同値と、全ArtinのGm同変形式分類は確定した。境界解消のPerf比較は得たが、非形式最小A∞分類、全Dsg/Dbcoh比較、内部特異点の追加解消、全整数族HMS・Frobenius比較はまだ得ていない。全整数族HMSという元の目標は未完成の長期課題として保持する。

LU (4.12)直後の尺度はinternal=2×geometricである。最小演算にはs^((d−2)/2)、gaugeにはs^((d−1)/2)が全Zで作用し、奇偶だけから標数2の障害は得られない。Hasse形式の奇重みの非持上げという大域的現象はこれとは別である。C/Aの鏡側対応は、変形モジュライ上のHodge線と導来大域切断の比較として定式化する。局所HH²のZ/7、E12中心のα7慣性、大域wild平面のétale C7慣性、大域H¹(W,λ*)[7]を同一視しない。

この課題への再開は主稿§3とノート「HMSとの比較」、特に普遍Perf window・整数境界McKay・U_sm=D(F504)・原始right CY classの一意性と保存から行う。自然接比較、全半直積群のdg作用、Marklの整数transfer、Chenの相対特異圏への完全忠実性、Hall–Rydhのcompact/perfect一般論、Kellerのmixed Morita不変性、Van den Bergh §2–3のprojective generator判定、HU §6の複素判別因子と明示Čech計算が入力である。Kellerのsheafified traceとChen–Tuのscheme上の基底環一般化は先行研究として区別し、本例のstackでは必要な比較射をatlasから直接構成した。一般的なtrace・完全分解・perturbation・変形帰納の方法と、本稿のE12での原始規格化・整数分類・wild群schemeの具体的成果を分け、網羅的新規性確認は未完とする。構造証明の独立論理点検、有限検算・全組版・形式証明を区別する。

再現入口は `verify_e12_ks_map.py`（一次比較と全群の普遍行列恒等式）、`verify_e12_hh_sectors.py --rectangles`（真の長方形での検出不能性の有限入力）、`verify_e12_tangent_reconstruction.py`（cone・42残余・Tjurinaの有限入力）、`verify_e12_central_stabilizers.py`（中心群の係数ideal・群法・長さ）、`verify_e12_cyclic_trace.py`（cyclic augmentation・supertrace・有限supportの次数重みの有限検算）、`verify_e12_integral_mckay.py`（整数toric chart・有限Čech・臨界代数の恒等式）である。実行状態と組版・反映の状態はREADMEを正本とする。これらの計算をgroupoid比較の形式証明としない。全Rの巨大な最小表示やcyclic open–closedの一般基礎論の再構築は前提にしない。

### 3. A6の成果を外部の読者に届く公表単位へ整理する

最小105/65元、正規化差・導手、最高次数55/110、106/107/68の系を中心に置く。FanのL7=C_g、通常の第一Chern類と一根係数の符号、restriction kernelのmod7像が導手となることを本文に明示する。既知の一般公式と本研究の具体化を分ける。

次の追加計算を選ぶなら、105元を自然なChern多項式へ翻訳すること、mod7の非分解元へのBockstein・Steenrod作用を優先する。68は通常のgraded代数の最小数であり、unstable代数の最小数ではない。period-indexへの新しい評価はまだ得ていない。

### 4. 小標数の残る構造を、整環とは分けて調べる

整環の比較・有限生成・Fourier格子比較は全Zで証明した。SO-oriented全切断環は、二character直和C_charの有限正規化として確定し、差は二で消える。各重みの差は、まずā²−F̄b̄²=0を解き、次に(a²−Fb²)/2 mod2を零にする二段階のF2線型計算で決まる。k<252では差零、k=252では0またはF2である。

次の具体課題は、g252=Res6,6(E,O)/J^12（Δ̄_W=E(x²)+xO(x²), J=Res1,3(A1,A3)）がR252/2から来るか、来るなら持上げaに対してa²≡F504 mod4が成立するかを決めることである。sqrt(F̄)は特殊係数環の不変式としては証明済みであり、これを整環の還元からの持上げと混同しない。R252の階数257784、R504の階数50696827なので、まず明示式・幾何・合同式の構造を使い、全巨大行列を直ちに列挙しない。係数環で二・四の可除性を判定できる。欠損が非零であること自体も未証明である。

全特殊ファイバーHodge切断、非ordinary/準楕円部分は別の課題として残る。orientationのC2と、ordinary係数商の楕円反転に由来するBC2を同一視しない。

全整数の有限表示が必要なら、主稿の42飽和算法、または既存のB=Z[1/6]生成族を分母払いした後の6飽和から再開する。停止は保証されるが、具体的な生成重み・停止段数上界は未計算。最小表示の大規模列挙を公表の前提に戻さない。重み12の指数6、重み20の2¹²3⁵7²-torsionを最初の比較入力とする。

p2ではordinary係数商にも定数étale C2のwild慣性とHa2の奇重み障害が残る。p3ではHa3の局所持上げが存在するが、これを全ordinary基底変換の同型としない。全K3 locusや全正規化差を、p7の結果の添字置換で推定しない。

### 5. 一般素数への構造抽出を、小さな検証例で進める

R_p=Sym_(Z_(p))(A_(p−1))^S_p、A_p=R_p/p、C_p=Sym_(Fp)(A_(p−1)⊗Fp)^S_pを考える。cyclic Sylowとnormalizerから、正規化差、2(p−1)周期、transferで切ったBuchsbaum構造を取り出す。次のp=11巨大生成系の列挙から始めない。

p≥5、d=p−2、transferから選ぶhsop(H1,…,Hd,Δ)を仮定すると、判別式切断のBuchsbaum性と μ_P(A_p)=r+2^d−d−1、μ_P(C_p)=r+2^d−2d（rはP階数）という作業定理候補がある。p7では170/166を回収する。これは**一般pでの証明完了としない**。ノートの仮定・証明入力を点検し、まずp5で、cohomology・hsop・次数を独立照合する。p3は別扱い。計算依存を外せる定理が得られれば、この方向を次の主要成果とする。

### 6. Hodge理論へ進む次の限定課題

wild平面f=u、g=t7+βtのweighted曲線上で、formal Brauerの高さとsupersingular層の方程式・接触を調べる。Hasse4b6はここで恒等的に零なので、非ordinaryの確認だけでは足りない。Wang–Zhengの既知分類を用いる場合は、β≠0のétale C7作用が滑らかな解消に持ち上がる範囲を先に確認する。β=0のRDP模型上のα7作用と混同しない。一般の群分類の再計算は目標にしない。

これはSOの巨大行列と一般pの両方へ同時に大規模展開するための指示ではない。まず上の二つの公表単位を固定し、次にこの曲線の一つのhigher Hasse計算で見込みを判断する。

### 必要性が生じたときに再開する課題

- 全R/R^g/C_gの全関係係数・最小本数、全Rの最小生成数、最小飽和停止段数。pure-gの最小170源と42関係、作用次数93・代数関係次数110は有効な再開入力として保存する。
- 標数2,3の全K3 locus・準楕円部分・全特殊ファイバーの正規化差。全Zの整切断環・有限生成は証明済みであり、残るのはこれらの幾何と基底変換の構造である。
- 全整数族HMSの完成。B側weighted stackのPerf生成・整数McKayの大域比較・境界解消との族上の本質的全射性は確定した。Fukaya側のrelative generationとU_sm上の原始整数構造の比較を構成する。小Hodge比較の既知基礎論は利用し、全整数格子・Frobenius・big B-modelの未完の比較を混同しない。

## 公表単位と再開方法

論理的には二単位に整理する。幾何側は「整K3 Hodge環・wildな基底変換・導手」、代数側は「A6の整不変式・正規化・Buchsbaum構造・BPGL/BPUへの応用」である。現時点では物理的な分割・本文の重複を行わず、主稿に全ての有効な証明を保つ。独立稿を作るときは主稿の幾何的本文を `papers/e12-arithmetic.tex` に残し、代数稿へ有効内容を移して相互参照する。HMSを未完成のまま独立した成果論文として切り出さない。

再開は本方針→該当する主稿§3または§7–11→研究ノートの該当節。全Zでは§9の飽和・低重み格子と§11の全整数比較・有限生成・determinant・Fourier・SO正規化を読む。小標数の次課題はノート「標数2・3：ordinary係数商と整Hodgeへの接続」を使う。詳細な再現コマンド・hash・実行済み範囲はREADME。全微分計算などのv0.15の証明資産は保持し、方針の改訂だけで再検算済みとはしない。形式証明器は未使用。既知の複素HU定理、MP/HMP、Kim–MPと訂正、Vistoli/Crowley–Gu/Fan、Kemper、Trung等と本稿の具体的成果を区別する。e14/k3-modularの未公表成果には依存しない。

## 一般原則と保存許可

数学的重要性、新規性、理解、応用、正確性、実現可能性を総合して方針を更新する。変更時は現在有効な理由と元目標の解決部分・残存部分を整理し、時系列の作業日誌を蓄積しない。

証明済み、仮定付き、未完成、予想、計算的観察を区別する。仮定・出典・証明の所在を明記し、誤りの依存先も訂正する。原稿の証明、今回の論理点検、計算、形式証明は別々に報告する。公表前に一次資料と先行性を徹底確認する。

方針・ノート・本文と必要な再現資産だけから再開できる現行一式を維持する。有効な証明や再取得困難な着想は保持し、旧版・重複・ログ・キャッシュ・組版中間物を混ぜない。日本語LuaLaTeXで成果の論理順に構成する。

本研究はGitHub管理段階にあり、mainを正本とする。Libraryへの定常的な二重保存・ZIP作成は行わず、push不能時の緊急保存または別途依頼時だけ用いる。通常コミットとmainへのpushは承諾不要、長時間作業は15〜30分ごとに保存。他者の変更を保持しforce push・GitHub Actionsを行わない。PDFはGit追跡しない。既存保存物は明示指示なしに削除しない。

区切りには先に研究資料を保存し、その内容でresearch-hubの到達点・確実性・核心・次の一手・依存・正本・確認日を更新する。他研究と並行変更を保持する。研究保存・組版・計算・hub反映をそれぞれ確認し、未実施事項を明示する。

