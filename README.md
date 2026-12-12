# E12 K3の整Hodge環・Fourier整数格子とwildな基底変換

2026-12-12 / v0.21

入口は [研究方針](00_research_plan.md) と [AGENTS.md](AGENTS.md)。現行ソース・再現資産の正本は本リポジトリのmain。

## 現在の重点

中心は **全整数上の整Hodge環と特殊ファイバーでの基底変換**、および **A6不変式とBPGL7/BPU(7)への応用**。全Zで一般Weierstrass不変式環との比較・有限生成・determinantの原始正規化を証明し、十一個の整数不変式の42飽和と停止する有限表示算法を得た。標数2,3でも一様判別式開集合のK3族と整周期写像を構成し、全垂直一般点を検出する。原始cusp・指数格子・Hodge frameを固定したFourier整数格子との一致も全素数で確定し、τ252を先頭係数一のBorcherds積に同定した。SOの全整数環は二character環の有限正規化であり、差は法4の合同式で決まる。次の研究固有の主課題は arithmetic mirror symmetry との接続であり、Greene–Plesser係数からの明示比較とZ_(7)の標識付きA∞変形比較を進める。公表監査、重み252のSO欠損、小標数の全特殊ファイバー切断環も有効な課題として保持する。代数側の最小105/65元、正規化・導手、最高次数55/110は独立した公表の核として保持する。全混合環の最小表示は、具体的な応用が必要とする範囲で進める。

Vistoli・Fanの既知公式と現行の最小生成系から、CH*(BPGL7,C)⊗Z[1/6]、H*(BPU7;Z[1/6])、H*(BPU7;F7)の最小代数生成数を **106、107、68** と得る。最高必要生成次数はChow55／cohom110、自然な最小族の関係最高次数は110／220。主稿の「PGL7のChow環とBPU(7)のコホモロジー」に短い証明と相対表示を置く。追加の大規模計算を行った結果ではなく、全関係係数・全整数Z上の最小数・unstable最小数とは区別する。

W7上のHodge切断環Cと、Shimura特殊ファイバー上の全切断環との比較は別の未完了課題。主稿にある整環Rの比較から、この特殊ファイバー比較を推定しない。全整数族HMSも長期目標として残る。

## 現在の内容

[主原稿](papers/e12-arithmetic.tex) は日本語の公開研究草稿。全Zで、full Γ=O⁺(2U⊥E8(-1))の幾何学的整保型形式環は、自明characterでR_Z^W=S_Z^Gとなる。有限生成・有限表示・正規・平坦であり、十一seedの42飽和として厳密に記述できる。二つのcharacterの直和環はR_Z^W[τ252]/(τ252²−F504)、τ252=s252/(4·3²⁰)、F504=−Δ504/(16·3³⁹)。両characterとも、Betti表示で(2πi)vという原始frameを用いた通常のFourier整数環に一致する。先頭係数一の既知のΦ252はτ252と符号を除いて一致する。SOの全整数環はC_char=R_Z^W⊕R_Z^Wτの正規化で、B_SO={(a+bτ)/2 : a,b∈R_Z^W, a²−Fb²∈4R_Z^W}。k<252では二つの環は一致し、k=252の差は0またはF2であるが、その成否は未決定。B=Z[1/6]へ移ると従来のRとR[s252]/(s252²+3Δ504)を回収する。Hermite相互律により正規化差を全f次数・全保型重みで決定し、残余因子の消滅、正規化の二元添加、導手の完全な有限商、全Veroneseとcoarse Projの正規性を証明した。全根合流によるtransfer評価とその核・判別式作用も全次数で決定した。

四次式のα7不変式環Kは最小30生成元・最小328関係、全transfer代数Tは最小31生成元・最小358関係を持つ。最大関係重みは484・494。Kの五変数部分環上の最小自由分解は階数30,7,1、頂点の深さはKが3、Tが2である。全混合環Rは30868留数候補・重み608以下で生成され、A83=Rとなる。pure-gは最小105生成元、その正規化C_gは最小65生成元を持ち、どちらも最高生成根次数55・保型重み330は最適。全関係の必要最大根次数も両環で正確に110・保型重み660である。全係数と最小関係本数は残り、pure-gの関係数下界324、全RのN生成元表示の下界N+214（特に436）を得た。

pure-gの六パラメータ環P=k[H1,…,H6]上の最小自由分解を決定した。A_gのBetti数は **(170,42,22,7,1)**、正規化C_gでは **(166,32,12,2)**。七局所の整環R^g_Vも同じBetti数・次数分布の最小P_V自由分解を持つ。第一P関係は最小42本・最高根次数68であり、全次数付きBetti多項式とreg(A_g)=reg(C_g)=−21を証明した。判別式切断のBuchsbaum構造による証明に加え、A_gの全四微分を係数付きで計算し、全代入・合成・最小性・核のHilbert級数を検査した。整パラメータ商はZ_(7)^144⊕(Z/7)^26で、全26因子の指数は1。正の整Koszul homologyの次元は16,6,1となる。 整分解の最後の微分は、適切な次数付き基底で(H5,H4,H3,H2,H1,7,0)ᵀと明示できる。整分解の他の微分係数は未計算である。

全混合環の群コホモロジーは十二周期で、ρ_j=j mod6、𝓑=A/f=T/τを用いるとH^(2j−1)=M(-42ρ_(j−1))、H^(2j)=𝓑(-42ρ_j)（ρ_j≠0）、H^(12j)=Tとなる。shiftは保型重みで、Δ-torsionは12の倍数にだけ残る。Zの全点でh=dim O_(Z,z)とすると、(dim,depth)はRが(10+h,2+h)、Aが(9+h,1+h)、正規化Cが(9+h,2+h)。三環の非Cohen–Macaulay部分は正確にZで、閉点の深さはR,Cが4、Aが3である。導手f⊂Aと逆像J⊂Rの最小生成数は、e=dim_F7 Q(A)≥222に対してμ_A(f)=e−1、μ_R(J)=e。pure-gの同じ導手はA_g上104元、C_g上64元で最小生成される。全Rの最小生成元数、全関係の係数・最小本数、最小停止段数、全整数族HMSは未決定である。

| 結果 | 状態・所在 |
| --- | --- |
| 全Zの幾何的整環・有限生成 | 自明characterはR_Z^W=S_Z^G。整周期比較を先に示し、λ²⁰⁴⁸≅ω_KS²と最小コンパクト化から有限生成・有限表示を得る。Noether性の循環はない、§9,11 |
| 全Zの両character直和 | R_Z^W[τ252]/(τ252²−F504)、τ252=s252/(4·3²⁰)、F504=−Δ504/(16·3³⁹)。全素数でprimitive。両characterのFourier整数格子とも一致、§11 |
| 原始cusp・Fourier整数格子・Borcherds積 | 指数格子U⊥E8(-1)、代数的frameのBetti表示(2πi)v。全素数でmin Fourier付値＝垂直付値＝係数Gauss付値。一つの最大levelのcuspで全成分を検出。τ252は先頭係数一のΦ252と符号を除いて一致、§11 |
| SO全整数環の正規化・法4記述 | C_charの有限正規化B_SO、2B_SO⊂C_char、B_SO={(a+bτ)/2 : a²−Fb²∈4R}。各重みの差は二段階のF2線型計算、k<252では零、k=252では0またはF2。差の非零性は未決定、§11 |
| 標数二のdeterminant平方根 | Δ̄_W=E(x²)+xO(x²)、J=Res1,3(A1,A3)に対しsqrt(F̄)=Res6,6(E,O)/J^12。特殊係数環では不変多項式に延長する。R252/2への持上げと、持上げの法4障害は未決定、§11 |
| 十一seed・42飽和・停止算法 | N=6048、D=[x⁶]c6による中心化。整数核/Smith標準形で指定重みを完全計算。42飽和（またはB生成族からの6飽和）は有限段階で停止し全関係も消去可能。具体的停止上界・最小表示は未計算、§9,11 |
| 重み20以下の完全整数格子 | U,I10,K12,K16,K18,K20による全基底と飽和証明書。Q(R_Z^W)_20=Z/(48,771,072)=Z/(2¹²3⁵7²)。古典c4,c6,Δ係数の不変式は重み12で指数6だけ不足、§9 |
| 全素数を扱うK3族と十次元整周期 | 一般WeierstrassのDisc14(D_W)≠0上で整数上の同時解消・M標識。p2はH′²=1426・smooth locus・修正済みKM。HMP有限射と接写像からétale周期射、全level成分を検出。全非ordinary境界の分類は不要、§11 |
| R,A,Cの全層の深さ・非CM locus | Z上のh=dim O_(Z,z)に対し、Rはdim10+h・depth2+h、Aはdim9+h・depth1+h、Cはdim9+h・depth2+h。非CM部分は三環とも正確にZ、閉点の深さはR,Cが4、Aが3、§5–8 |
| 非分解元商の整torsion | R自体はtorsion-freeだがQ(R)_20=B/(49)、Q(R^g)_36=B⊕B/(343)。後者はFZZZ25の低次数結果に含まれ、本稿では明示代表を与える、§5–8 |
| 正規化差M=C/(R/7)の全表示 | T0=F7[P196,Δg252]上で自由三元加群T0(-6)⊕T0(-34)⊕T0(-38)、基底は[c],[H34],[a4H34]。残余因子は零。四次外冪のHermite同型とnorm分解による全次数証明、§7 |
| 全混合環の十二周期コホモロジー | H^(2j−1)=M(-42ρ_(j−1))、H^(2j)=𝓑(-42ρ_j)（ρ_j≠0）、H^(12j)=T。Δ-torsionは12の倍数だけでτ。Hq(S7,D/7)は1≤q≤10でT0自由6、§7 |
| 頂点の最高次以外の局所コホモロジー | H^i(R)=H²_(P,Δ)(H^(i−3)(S7,D))（4≤i≤11）、H^i(C)=H²_(P,Δ)(H^(i−3)(S7,D/7))（4≤i≤10）。各々自由三・六方向から決まり、最高次は含めない、§7 |
| 正規化・導手・全Veronese | C=A[c,H34]。導手fの商はA/fが階数3、C/fが階数6、後者は9二次関係・Hilbert(1,4,1)のGorensteinファイバー。d次Veroneseの正規性は4∣dまたは7∣dと同値、Proj A=Proj Cは正規、§7 |
| 全transfer評価と最小358関係 | ev:T→Kは全射、核ΔT=ΔT0{1,a4,I32}。T=K[δ]/(δkerπ)、kerπ=im∂⁶は最小30イデアル生成元。Tは最小31生成元・358関係、最大関係重み494、m-adic Hilbert初項(1,31,141)、depth2・次元5、§7–8 |
| 四次式Kの最小30生成元・最小328関係 | 437関係の完全表示を入力に全135候補二重次数のKoszul第一homologyを求め、328本を選ぶ。最大f次数22・根次数66・保型重み484、m-adic Hilbert初項(1,30,137)。437/467関係は計算入力として保持、§7 |
| K/Tの完全な計算入力表示 | Kの437関係はf次数≤26・根次数≤72・重み≤536。Tではδ倍30式を加えた467関係を保持する。これらの完全性を用いて328/358への全最小化を保証する、§7–8 |
| Kの最小加群自由分解 | P0=k[A,5K20,I32,2x132,E⁷]上の自由階数30,7,1、二次syzygy次数(13,29)。全Hilbert級数で完全性を証明し、斉次原点のdepth K=3、§7 |
| transfer商の判別式上・低f次数の表示 | T[Δg⁻¹]=T0[Δg⁻¹][α,ι]/(α²,αι,ι²)、α=a4、ι=I32。Δgを零としたm≤6は15元・3本の関係で表示（f>6は切捨て）。Δgの作用も決定、§7–8 |
| X104・X132の明示的な整代表 | g²の係数とf側の微分を用いる短い公式で定義。B係数性・不変性・正確な評価を確認。一根環の98個のf剰余単項式への縮小に使う、§7–8 |
| pure-gの最小105生成元 | 全313候補を根次数61まで処理し、二つの整置換でB上の105生成族を得る。最高根次数55・保型重み330は最適。全関係は次数上界を証明済みだが全係数は未計算、§8 |
| pure-gの低次数関係と全関係数下界324 | 根次数24以下は関係商の自由階数40、7・49・343-torsionが109・56・6方向、Z_(7)上の最小関係211個。根次数48以上に新54torsion方向以上が必要で、全225方向以上・関係数99+225≥324。新54方向の指数は未知、§8 |
| pure-gの最適関係次数110 | 固定105元のB上およびA_gの関係イデアルは根次数110・保型重み660以下で生成され、110の非分解関係が必須。全係数・最小本数、Gröbner基底上界は未決定、§8 |
| pure-gの全留数行列 | F7[X1,…,X6]上1008×1008、非零成分183582・係数単項式3009364、全Tr=λm_c6・λ²=0。rank X=0 は112、generic rank144。最小170源の核と全自由分解を係数付きで計算、§8 |
| pure-gの最小P自由分解 | A_gのBetti数(170,42,22,7,1)、各項の最高次数(69,68,62,61,55)。C_gでは(166,32,12,2)、最高次数(69,68,62,61)。R^g_VもA_gと同じBetti表。Buchsbaum切断による構造証明とA_gの全微分の係数計算。P核は階数26・最小42元・最高次数68、§8 |
| pure-gのregularityと直和因子 | A_g,C_gはいずれもP(-69)を直和因子に持ち、reg=−21。全次数付きBetti多項式・Ext表も決定、§8 |
| 整パラメータ商とSmith指数 | V=Z_(7)上でV^144⊕(V/7)^26。包含の余核はV^864⊕k^31、特殊化留数行列は112単元・32個の7・864零。正の整Koszul homologyは7で消え、次元16,6,1・四次以上零。指数はtransferによる構造証明、§8 |
| pure-g正規化の最小65元・導手64元 | C_gはc1,Δgと63traceで最小生成、最高根次数55・重み330。導手はC_g上c1²と63traceの64元が最小。A_g上104元とは異なる。65元表示でも関係最大根次数110・重み660は最適、§8 |
| pure-gの全群コホモロジーと深さ | 全q>0で$H^q(S_7,\operatorname{Sym}_V A_6)=\mathbb F_7[\Delta_g](-s_q)$、s_(2j)=7(j mod6)、s_(2j−1)=1+7((j−1) mod6)、十二周期（根次数）。V=Z_(7)の頂点でR^g深さ3、A_g深さ2、C_g深さ3。C_gの値はKemperの既知結果、§7–8 |
| cotangent torsionと全Rの関係下界 | 少なくとも225個の7-primary torsion方向がpure-gから全Rのcotangent第一homologyへ直和因子として移る。N生成元の全R表示はN+214関係以上、N≥222より少なくとも436関係。斉次表示に限定しない、§8 |
| pure-gの停止段数は10以上44以下 | H90∈A8\A7、H108∈A9\A8、H144∈A10\A9が下界を与え、105生成元への中心化・Newton和の分母評価からA44^g=R^gを得る。停止上界や直接分母指数を最小停止段数と混同しない、§8 |
| pure-gの315単項式と313候補 | 十六入力・24式Gröbner基底は全正次数不変式の係数イデアルを与える。その標数7の商の長さは315で、標数7およびV=Z_(7)上の一根環の最小加群生成数も315。自由性は主張しない。313代数候補は105生成元を求める有限入力として保持、§8 |
| 四次式側の全Hilbert商の長さ98 | K_+が係数環に生成するイデアルを完全に決定。標準単項式98個・最高f次数11。根差零のファイバーで正次数不変式を増やしても98は縮まらない。全混合環の最小加群生成数とは区別する、§7–8 |
| 全混合環の有限なtrace源 | pure-gの315単項式と98個のf単項式の積30870個が一根環を加群生成する。24個の不変式、11個の初期中心化元、30869個のtraceから30904候補のA_trを構成。自由基底・最小生成系ではない、§8 |
| 全混合環の一回飽和と有限表示への帰着 | B全体で7R⊂A_tr、R=(A_tr∩7E)/7。標数7の核I7の全生成関係を一度7で割れば全Rを生成する。I7全体の実計算は未実施、§8 |
| 22方向の整数係数持上げ | Y=s[t^-1]f^j f′^k/g。指数・整数sの全表とmonic逆数漸化式で全係数を指定し、既存のK生成元への評価を完全照合。既存の整代表と同じtransfer類である、§7 |
| 留数イデアルと導手 | I=Tr(E)、J=λ(E)に対しI⊂J、ΔJ⊂I、J/I=Ann_T(Δ)、導手f=J/7R。λの完全双対性と全transfer構造による大域的な同定、§7 |
| 導手の最小イデアル生成数 | e=dim_F7 Q(A)≥222に対しμ_A(f)=e−1≥221、全B上のμ_R(J)=e≥222。斉次原点の局所最小数も一致。pure-gではμ_(A_g)(f_g)=104、μ_(C_g)(f_g)=64、μ_(R^g)(J_g)=105。e自体と全Rの最小代数生成数の値は未知、§7–8 |
| 全混合環の30868候補・生成重み608・A83=R | 315×98入力から30833正次数留数を取り、24パラメータ・11初期中心化元を加える。全係数は漸化式で再生成できる。83は直接A0分母指数として鋭いが最小停止段数とは限らない、§8 |
| 判別式上の追加生成元はa4,I32 | 多重対称式像A_msは非全射だが、R[Δg⁻¹]=A_ms[Δg⁻¹][a4,I32]。R/A_trはV(7,Δg)に支持される加法的な商加群である、§8 |
| Rの生成元数≥222、両character環では≥223 | pure-g105方向、混合窓のf次数正の116−21=95方向、Kの重み84超の30−8=22方向は二重次数で重ならない。合計105+95+22=222。証明と証明書の個数を独立点検した。全Rの最小性は未決定、§7–8 |
| 二係数平面の完全表示と必須の高重み生成元 | 像はF7[a⁶,…,a¹¹,D]、D=3a⁶b²−b⁷。7元15関係・正規化・導手を決定。重み180,210,240,270,300,330の非分解方向が必要、§8 |
| 六つの純冪を用いる自由箱の最適性 | 先頭冪(2,2,2,3,6,7)を使う方法では1008個の自由基底・最大根次数75が最適。全不変式を用いた局所的な315元加群生成や、105元の最小代数生成とは異なる主張である、§8 |
| 一根被覆・conductor・高次コホモロジー | 全H¹=M、7H^i=0（1≤i≤7）、一様conductorと全Wの385指標障害を保持、§7,10 |
| 標数2,3のHasseとordinary係数商 | Ha2=u、Ha3=u²+v。C4逆転後はHa3が整持上げを持つ一方、Ha2には奇重み障害が残る。Hasse非零のG商はp3で十一変数Laurent slice、p2で同様のslice×BC2。Gm商はA10×Bμ2／A10×BC2で、p2のみwild慣性を持つ。係数商の完全な証明であり、全偏極K3 stackの同定ではない、§9 |
| 標数2,3の非空ordinary K3開集合 | 一様Disc14開集合の特殊化は13I1+II*、wild指数1、U⊥E8(-1)は原始。一般境界チャートで族の同時解消・整Hodge比較まで構成。全K3 locus・全特殊ファイバー切断環は未決定、§9,11 |
| 算術HMSの既知定理とsmall Hodge比較 | GHHPSの整形式mirror mapと、lcm=6による標数≠2,3（7を含む）のNovikov体上stack版HMS。GS25・Tu24でsmall Hodge平坦座標との比較の旧基礎論条件は充足。全整数VSHS・相対生成性・解消schemeの全族比較は未完、§3 |
| 整保型形式の忠実なmirror評価 | 非次数付き核(C4−1)、商はZ平坦。重み付き評価は全Zで単射、Ω/τ_GPへの変更後も整かつ単射。Z[1/42]では商が十変数多項式環。任意の基底変換後の単射性・像の全表示・原始K3 Fourierとの一致は未証明、§3 |
| 楕円境界と低重みの整比較 | G6=tの非RDP境界からE_t: Z²−YZ=Y³−t。整なq_Eと基本周期によりU→E4、I10→−E4E6、K12→−Δ、K18→5E6Δ。重み18像の余核Z/5。K_+上の単純特殊化はG6=vwが妨げ、K3 Siegel作用素との同定は未証明、§3 |
| E12中心と整数Hochschild複体 | 幾何重みwは内部−2w。有効作用は全Zで定義され、gradingだけの標数2障害はない。重み1,2,3,6は[Z --2,3,2,7→ Z]（全次数1,2）へ整数縮約し、係数側と抽象的に一致。自然な比較射・全重み・高次gauge比較は未完成、§3 |

全混合環の生成定理は、巨大な標数7の関係核I7を計算する前に得られる。30868は添字付き候補族の個数であり、最小生成元数ではない。重み608とA83=Rは上界である。trace源による30926候補・644/88も独立な方法として保持する。K/Tの437/467関係は完全な入力表示であり、その最小化が328/358関係である。pure-gの211局所関係は根次数24以下の完全窓である。全関係次数110は構造証明による最適上界であり、全係数の計算ではない。正規化65元とその全係数は指定済みだが、R^g・C_g双方の全関係係数と最小関係本数は未計算。pure-gの24式は一根係数環のHilbertイデアルであってR^gの定義関係ではない。315加群生成元、313有限候補、最小105代数生成元も区別する。

pure-gは既存のA6根格子のWeyl不変式・PGL7 adjoint quotient・BPU7のtorsion-freeコホモロジーに対応する。中心化、分母消去、多重対称式・tilting加群・Gröbner基底・消去次数の既知の一般原理を新しい結果とはしない。具体的な整環比較・生成族・計算の網羅的新規性確認は未完。詳細と次の着手点は [研究方針](00_research_plan.md)・[研究ノート](01_research_notes.md) を参照する。

Kは代数閉包後に長さ5の単一Jordan blockの線形α7商となる。terminal性・非Cohen–Macaulay性は[Posva–Yasuda（付録L. Rösler）](https://arxiv.org/abs/2603.07152v2)、factorial性は[Tonini–Yasuda](https://arxiv.org/abs/1803.09558)、固定直線の一般点の深さ2は[Posva](https://arxiv.org/abs/2311.16694v5)の既知結果に含まれる。本稿の最小328関係・具体的最小自由分解・頂点深さ3とは区別する。定理番号と適用条件は研究ノートに記載し、網羅的な新規性確認は未完である。

## 現行原稿の論理・組版確認

全Zの比較には既存の独立点検があり、一般Weierstrass三境界チャート、p2/p3の一次座標変換、H′²=1426・H′E1=1、HMPのmaximality/有限射、グラフ閉包、全level成分の検出、Gauss付値、実際のHodge作用を独立に点検した。一次資料はDeligneの全標数K3変形、Kim–MP Appendix A.5/A.12と2020訂正、HMP6.6.1・8.2.4の証明・8.2.5・9.1.3、GHSの反射生成である。新しい小標数証明は任意の非被約基底でのmonomorphismを前提とせず、接写像の単射を使う。

有限生成ではHMP6.1.3・8.1.2の完全交代形式とsimilitude直線の自明化、MPCompact Definition5.1.1・Theorem5.2.11(2)を確認した。λ²⁰⁴⁸≅ω_KS²は二で割らずに証明し、有限群不変式にも平均化は使わない。determinantのGauss付値12/6、原始正規化τ252、二つのcharacter直和とSO全切断の区別も独立に再点検した。新規性の網羅的確認は未完。

Fourier比較ではHMP4.6.3・8.2.1・8.2.3・8.2.4の証明と9.1.3を一次本文で確認し、格子・符号・(2πi)vの原始frame、全level成分、古典的関数からの逆向き有理降下を独立点検した。SO環の正規性・有限性・法4条件、二段階線型算法、標数二の平方根も別に点検した。DKW Corollary5.3・Remark5.4のΦ252は既知の形式であり、本稿のτ252との整数正規化の比較を区別する。新小節の統合後にも独立確認を行った。これは形式証明器による検証ではない。

`python scripts/verify_e12_fourier_cusp.py` には既存の実行PASSがあり、今回は再実行していない。偶数ユニモジュラー格子、Eichler変換、tube vector、Levi作用と符号を厳密な多項式恒等式で検算し、E4²/Δの初期係数1,504,73764,2695040,54755730,778640256とBorcherds重み252を確認する。一般q展開原理や周期比較の証明、直交保型形式そのもののFourier係数表の計算ではない。

`python scripts/verify_e12_integral_z.py` と `python scripts/verify_e12_boundary_charts.py` には既存の独立PASSがある。前者は重み20以下の完全な整数基底、分母なし恒等式、原始性・飽和証明書、重み20のSmith形、十一seedの平行移動恒等式、二例の整数resultant/判別式とdeterminantの尺度を検算する。後者は一般21係数の三境界チャートと単元微分を全Zで検算する。今回はこの二本を再実行していない。コード単独で周期理論や有限生成を証明したとはせず、それらは本文の構造証明と一次資料による。

標数2,3のordinary係数商とK3の例、標数7の長いtransfer/Hermite計算、A6の全自由分解、Vistoli/Fanへの適用には既存の証明・独立確認・厳密計算がある。今回、これらの既存大規模計算を全て再実行していない。新しい全整数上の主張の点検と区別する。形式証明器とVS Code UIは未使用。

算術HMSではGHHPS Proposition3.5・Theorems B,C・Appendix A、GS25 Theorems1.13,1.15–1.17・Remark1.18・§1.5、Tu24 Theorem0.1・Remark0.3を一次本文で照合済み。LU Theorem1.6・Example2.2・§3.5・作用(1.15)に加え、Theorem4.2の証明と(4.12)直後を確認し、内部次数とHodge重みの倍率2を反映した。整数上の有効作用には独立点検がある。GHHPS等の新論文全証明を独立再構成したものではない。

整mirror評価の核・平坦性・重み付き単射性、周期による正冪正規化、楕円境界のPF–Ramanujan証明と重み18の指数5には明示証明と独立点検がある。Guccione–Guccione Theorem3.2はIntroductionの任意基礎環への拡張を確認し、標数零の平均化を用いず四つの整数HHブロックを計算する。これらは全整数族HMS・自然な変形比較射・全重みの計算ではない。古典的hypergeometric恒等式と本稿の整不変式の規格化の比較を区別し、新規性の網羅調査は未完。

`python scripts/verify_e12_triangulation.py` は既存の再実行でPASSした。自己双対格子、13点、22錐、体積分布8/8/6、総体積42、MPCS条件、最小支持差1/2000000、lcm=6を厳密に検算した。他の大規模計算の再実行と区別する。

現行v0.21をLuaLaTeX・latexmkで組版し、206頁、未解決参照・警告・Overfull/Underfull各0を確認した。静的検査は384ラベル・366参照・51文献項目・180引用キー（重複使用を含む）で、重複ラベル・欠落参照・未定義引用は0。表紙および新しい比較と証明を含む10–11,13–16,18–23頁を画像で確認した。PDFのSHA-256は `76746668dcb8894d2a74810b0f0c075d38b286149666e77f7618e3e1d3a34d9b`。これは組版・表示の確認であり、数学的証明の点検とは別である。

## 再現

算術mirror評価・楕円境界と四つの整数Hochschildブロックは、repo直下から次で再現する。

```bash
python scripts/verify_e12_mirror_boundary.py
python scripts/verify_e12_hh_sectors.py --check certificates/ams_hh_sectors.json
```

境界検算はSymPyを使い、短いWeierstrass係数変換の両方向、PFからRamanujanへの記号恒等式、重み18の飽和係数と指数5、q_Eと逆級数の4次まで、K_+のモノイド障害を確認する。全次数の証明は本文にある。HH検算はPython標準ライブラリだけを使い、m=2,3,4,7の有限gap複体のd²、巡回作用、整数単位消去、cycle復元・射影、Smith形、保存証明書との完全一致を確認する。`--factors 7`で重み6に限定し、`--full-certificate`で全pivot列を再生成できる。既定の証明書は明示cycle・回転行列・Smith形・消去統計とpivot列のhashを保持する。今回、両スクリプトを独立再実行してPASSした。形式証明器は用いていない。HH¹はhomotopyを割る前のraw gauge stabilizerそのものではない。

全整数上の新しい計算は次で再現する。

```bash
python scripts/verify_e12_fourier_cusp.py
python scripts/verify_e12_integral_z.py
python scripts/verify_e12_boundary_charts.py
```

Python 3とSymPy 1.14.0を用いる。pure-gの最小生成系と関係式の検算には **python-flint 0.9.0**、関係式には **NumPy** も必要である。格子算法の共通実装は `scripts/e12_lattice.py`。pure-gと混合環の既存格子窓は同じ厳密な算術実装を使う。

証明資産である全自由分解と算術的な次数表は次で再生成する。以下の大規模計算結果は既存の実行・独立検算によるものであり、今回再実行した結果ではない。全留数行列を先に生成する（後述）。

```bash
python scripts/verify_e12_pure_g_module_syzygies.py --matrix build/pure-g-residue-matrix.jsonl.gz --resolution --output build/pure-g-module-syzygies.json
python scripts/verify_e12_pure_g_homological_data.py --matrix build/pure-g-residue-matrix.jsonl.gz --resolution build/pure-g-module-syzygies.json --verify-compositions --output build/pure-g-homological-data.json
```

全自由分解の実計算は417.776秒でPASSした。最小170源に対する第一核は最小42元・最高次数68で、全核GBは42元。高次の最小源は22,7,1,0。全微分の元の列への代入・全合成・正次数性を検査し、各核の全Hilbert分子が一致する。最初の像GBは91以下の239元であり、その全Hilbert分子は一致しないため全像GBとは主張しない。微分d1,d2,d3,d4の係数単項式数は46644,817,94,5。第一核の正規化済み係数SHA-256は `bf498c0ad317f8a77592c65373837750f0eee380cf197fe601e207032abdb4a6`。

`homological_data` の独立再実行は、上記の `--verify-compositions` を含めて4.824秒でPASSした。元の留数169列＋unitに対する第一関係42列の直接代入（264131個のスカラー多項式積）、高次22/7/1列の全合成、72本のimage-GB変換恒等式、実際の先頭項から別実装の包含排除で再計算した9個の全Hilbert分子、終端核零を確認した。自由加群の位置を多項式変数にせず辞書の添字に保持し、生成側の還元・合成・Hilbert検証関数を呼ばない。既知の170元の生成性とH_Aを入力とし、先頭項錐⊂in(image)⊂in(kernel)の両端のHilbert一致で完全性を保証する。

同じチェッカーはA_g/C_gの全Betti多項式、普遍係数列の26,16,6,1、reg=−21、特殊化階数112/113とSmith因子31/32の次数表も照合する。`--verify-compositions` を省いた場合はこの有限表・斉次性の検算だけとなる。Buchsbaum性とtransferによる指数一、整分解の最後の標準形は本文の構造証明に依存し、整1008行列や他の整微分を全展開した計算ではない。

正規化・関係下界・全関係次数の既存入力は次による。



```bash
python scripts/verify_e12_pure_g_normalization_generators.py --quiet --output build/pure-g-normalization-generators.json
python scripts/verify_e12_relation_obstructions.py
python scripts/verify_e12_pure_g_relation_bound.py
```

これら三本には保存済みの独立PASSがある。正規化の計算は6.869秒で、全313候補の正確なc1剰余・根次数61までの全積・Hilbert次元を照合し、最小65元、全Q次数表、全係数を再生成する。生成JSONのSHA-256は `b9acf15bbde86d2d27d4208052f934126e81c3f2ca4e37a26aea5a06c4d52226` で一致した。`--limit` を下げた実行は全候補の検証にはならない。大きなJSONは再生成出力であり、通常の追跡資産ではない。

`relation_obstructions` は59変数Artin商の添字、関係次数48以上、有理tailの階数5、新54torsion方向、合計225、関係下界324/436、次数55変数による110の障害の有限入力を確認する。高さ定理・flatness・cotangent retraction・関係次数の最適性は本文の証明による。新54方向の指数や全関係係数を計算した結果ではない。全混合環の十二周期・C深さ・非CM locus・局所コホモロジーは構造証明を独立点検し、新たな無限cochain計算や形式証明器による検証とは区別する。

全留数行列は次で再生成する。

```bash
python scripts/e12_pure_g_residue_matrix.py --output build/pure-g-residue-matrix.jsonl.gz
```

標数7の六パラメータ多項式環上で1008×1008行列を全計算し、非零多項式成分183582、係数単項式3009364、零列20、最大列項数28881を得た。全六パラメータの不変性、全Tr=λm_c6、全λ²=0の現行環境での再生成が356.054秒でPASSした。X=0のrankは112、X=(1,2,3,4,5,6)では144で、理論上界と合わせgeneric rank144となる。rank112は最小P生成数ではない。

全コードの独立点検と保存行列の独立再読込検証も完了し、全1008列のλ²を504直接積とc1可換性で検査、統計・rank112/144を55.049秒で照合した。headerを除いた正規化済み非圧縮列レコードのSHA-256は `aa77d2cfeadd3d431e56e7dadfb12a5032c18aa8ff8a2571d5bb821947e4dcd9` で一致する。再生成可能な大きい行列出力は通常の追跡資産ではない。最小170源のP核・全自由分解は上記の通り計算済み。全代数表示が具体的な応用に必要になった場合は、十係数作用・315源への変更≤93、代数作用関係≤110から再開する。代数関係の全係数・最小本数は未決定である。

最小P加群生成族は次で再生成する。

```bash
python scripts/verify_e12_pure_g_module_generators.py --matrix build/pure-g-residue-matrix.jsonl.gz --output build/pure-g-module-generators.json
```

この行列に基づく次数69以下の切断加群Gröbner計算は、全1008列・全159 S-pairを処理し、236加群GBベクトルとHilbert級数の69以下での一致を得た。既存の全P加群源が次数69以下なので、μ_P(A_g)=170（単位込み）、最高最小生成次数69・その次数一方向は全次数の結果である。236は切断GBの個数であり、全GBの個数ではない。全コードと最小性の証明を独立点検し、全計算の独立再実行も240.338秒（加群計算220.033秒）でPASSした。次数別Nakayamaにより同じ族がV=Z_(7)上も最小生成する。さらに標数零のHilbert分子との差を厳密比較し、パラメータ商の自由階数144と非零7-primary巡回因子26個を確認した。各因子の指数は相対transferにより全て1と証明した。P核の全GB・全最小自由分解も計算済みであるが、全像GBと全代数関係は未計算として区別する。

最小関係・全関係次数上界・群コホモロジーの検算は次による。

```bash
python scripts/verify_e12_alpha7_minimal_relations.py
python scripts/verify_e12_pure_g_relation_bound.py
python scripts/verify_e12_pure_g_cohomology.py
```

この三本は既存の独立再実行でPASSしている。`alpha7_minimal_relations` は約7.0秒で、437関係の全135候補二重次数を計算して最小328/358、kerπの最小30、m-adic Hilbert初項を確認する。`pure_g_relation_bound` は約0.35秒で1008/315添字・101trace入力と91/93/110の次数算術を検算する。`pure_g_cohomology` は約0.35秒で六つの正規化群持上げ・36合成・norm係数・十二周期characterを検算する。後二者の全次数性・深さ・Bへの下降は主稿の構造証明に依存し、全関係係数や無限cochain複体を計算した結果ではない。

留数・完全表示の入力・低次数関係商の検算は次による。

```bash
python scripts/verify_e12_mixed_lifts_explicit.py
python scripts/verify_e12_residue_source.py
python scripts/verify_e12_alpha7_relations.py
python scripts/verify_e12_pure_g_relations.py
```

これら四本はコード点検と独立再実行でPASSした証明入力である。Kの完全表示検算は約1.3秒、pure-gの根次数24以下の関係検算は約9.3秒。

- `mixed_lifts_explicit`：22整数式の係数漸化式・微分恒等式・評価の完全一致、kerπ=im∂⁶。全係数を指定しているが、大量展開の全てを一括微分した検算ではない。
- `residue_source`：完全留数双対性、trace公式、315×98入力からの30868候補、重み608・分母83、その直接分母指数の鋭さ。
- `alpha7_relations`：34加群生成式、全561積・11重なり・4unit cancellation、全437関係の独立再代入、最小加群分解30,7,1、Tの467関係。
- `pure_g_relations`：根次数24までの全単項式像・全関係核・全低次数関係の倍数・Smith型。既知の有理階数まで到達するmod7⁶消去と、根次数12以下の通常の整数Smith形式で照合する。211局所代表・171torsion方向・全関係下界を検証する。

Kの最小関係・完全な入力表示と復元写像、pure-gの局所関係代表は必要時に次で再生成できる。これらの大きな出力は入力資産ではない。

```bash
python scripts/verify_e12_alpha7_minimal_relations.py --output build/alpha7-minimal-relations.json
python scripts/verify_e12_alpha7_relations.py --output build/alpha7-relations.json
python scripts/verify_e12_pure_g_relations.py --relations-json build/pure-g-relations.json
```

pure-gの出力係数はZ_(7)であり、同じ代表がB上の最小関係族であるとは主張しない。`--limit` を小さくした実行は省略範囲の検証ではない。全R・R^g・C_gの定義関係の全係数と最小本数は未計算である。R^g・A_g・C_gの関係次数110は最適であるが、関係リストが完成したことを意味しない。

既存の全次数構造・最小生成系の検算は次による。

```bash
python scripts/verify_e12_hermite_defect.py
python scripts/verify_e12_conductor.py
python scripts/verify_e12_alpha7_algebra.py
python scripts/verify_e12_pure_g_minimal_generators.py
```

Hermite・導手・α7代数とpure-gの105生成元の既存検算は完了している。pure-gは根次数61までの完全検算を独立に実行して約526秒でPASSし、全313元のHilbertイデアル検査も軽量モードで別にPASSした。現行の新しい検算と、これら既存スクリプト全体の再実行を区別する。組版・表示の確認状態は末尾に記し、mainとの一致は各保存時に個別確認する。計算・論証・組版・表示・保存を別々の状態として扱う。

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

全次数の加群・代数生成性は本文の次数帰納法、Nakayamaの補題とtransfer商に依存する。Kの全生成性にはHermiteによる全Hilbert級数と有限な単項式錐の証明書を、最小328関係には437関係の完全性と全候補二重次数のKoszul計算を用いる。pure-gの全生成・最小性には既知の全313候補とB上の整復元を用い、全関係上界110にはSymondsのregularityと1008/315留数源を用いる。全正規化差、transfer評価、全混合環を含む十二周期群コホモロジー、正規化を含む全Zの深さ・非CM locus・最高次以外の局所コホモロジーは構造証明による。有限のcharacter・係数検算だけから全次数の結論を出していない。30868留数候補の全展開は再生成に委ねる。22持上げの全係数とK/Tの最小関係は指定済みだが、標数7の全核I7、R・R^g・C_gの全定義関係の係数と最小本数、全Rの最小生成系は未計算である。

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

PDFとSyncTeXは build/ に出力する。現行v0.21の頁数・確認状態は上記を参照する。今回の組版・表示確認は上の「現行原稿の論理・組版確認」を参照する。通常の完全なTeX Live環境では同梱設定で再生成できる。この実行環境では不足するTeX資産・formatを補う必要がある。論証と一次文献の適用、厳密計算、組版・参照・表示確認、保存は別々に扱う。形式証明器とVS Code UIは未使用。PDF・中間物・キャッシュはGit追跡しない。
