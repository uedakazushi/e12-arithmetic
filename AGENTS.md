# 研究リポジトリの作業指示

2026-12-12 / v0.28

## 入口と正本

- 全体の入口：[research-hub](https://github.com/uedakazushi/research-hub)。再開時に該当研究の概要、他研究との関係、再開先を確認する。
- 最初に読む研究方針：`00_research_plan.md`。本AGENTS.mdと方針を短い必読入口とし、`01_research_notes.md`、原稿・検証記録は着手課題に必要な箇所だけ読む。入口に詳細todo・証明・計算を重複記載せず、全資料の通読を再開条件にしない。
- 主たる公表用原稿：`papers/e12-arithmetic.tex`。リポジトリ直下からの相対パスであり、本文のある主原稿とする。節のソースを別ファイルから読み込んでもよい。独立した別論文には内容を表す名前を付け、役割をREADMEと研究方針に記す。
- 本研究の現行ソース・入力・再現資産の正本はGitHubの `main`。研究以外の日常todoは別に管理する。

共通原則の参照先は [CHATGPT_CUSTOM_INSTRUCTIONS.md](https://github.com/uedakazushi/research-hub/blob/main/CHATGPT_CUSTOM_INSTRUCTIONS.md)。実行に必要な規則は以下にも記載し、hubへ接続できない場合にも対象研究の既存資料に基づく作業と保存を進める。未確認のhub情報は推測しない。

## 研究と執筆

1. 数学的重要性、新規性、理解の深化、応用可能性、正確性、実現可能性から研究全体の価値を最大化する。方針は現在有効な目標、到達基準、成果、核心、次の具体的な課題へ書き換える。一般原則・保存許可と研究固有の計画を分ける。
2. 証明済み、追加仮定付き、証明未完成、予想、計算的観察を区別する。仮定、依存結果、証明の所在、未解決箇所を示す。原稿中の証明、今回の点検、計算、形式証明器、新規性の確認を混同しない。
3. 重要な既知結果と文献情報は一次資料で確認し、Introductionで既存結果との関係を具体的に説明する。他研究から用いる定理にも仮定と出典を付す。未確認の文献内容や新規性を推測しない。
4. 別指定がなければ日本語LuaLaTeXで書く。[論文テンプレート](https://github.com/uedakazushi/research-hub/blob/main/papers/paper-template.tex) と [導入手順](https://github.com/uedakazushi/research-hub/blob/main/papers/README.md) を参考にし、説明文・例を研究内容に置き換える。公表価値のある内容と十分な証明を現行論文に統合し、軽量化のために削らない。主原稿の改名・移動時は分割原稿のroot指定、input、文献、README、研究方針、ビルド・エディタ設定も更新する。
5. 研究ノートは現在有効な知識を整理する。論文外の着想、計算、例、反例、失敗した方法の本質的な障害、再取得困難な情報を保持し、論文の証明は参照する。旧会話、日誌、更新履歴、重複原稿を蓄積しない。
6. 誤りが判明したら、依存する主張と本文・要約・方針を訂正する。有用な反例や障害はノートに保持する。訂正をhubにも反映する。

## 保存と再現

- 現行資料だけで研究を再開できるようにする。必要なソース、入力、証明書、文献情報、依存関係、再現手順を保持する。元資料だけが持つ有用な内容を移行・検証前に失わない。
- 研究の区切りでは、追加の承諾を求めず、必要な通常コミットと `main` へのpushを行う。長時間作業では15〜30分を目安に切りのよいところで保存する。最新内容と並行変更を保持し、force pushとGitHub Actionsの追加・起動は行わない。
- research-hubの [.latexmkrc](https://github.com/uedakazushi/research-hub/blob/main/.latexmkrc)、[settings.json](https://github.com/uedakazushi/research-hub/blob/main/.vscode/settings.json)、[extensions.json](https://github.com/uedakazushi/research-hub/blob/main/.vscode/extensions.json) を参考に、既存の有効な設定を保持して本研究に合わせる。LuaLaTeX・latexmkとVS CodeのLaTeX Workshopから組版できるようにし、PDFの出力先とSyncTeXを整合させる。program magic commentによるレシピの迂回にも注意する。設定の検査、レシピ相当コマンドの実行、VS Code UIの操作を区別して検証結果を報告する。生成PDF、組版の中間ファイル、キャッシュ、旧版ZIPは原則Gitで追跡しない。数学的内容や検証可能性を損なう削除はしない。
- GitHub管理中はLibraryへの定常的な二重保存やZIP作成は不要。pushできない場合は現行成果を失わないよう緊急保存し、未反映の変更と理由を報告する。Libraryへの別途保存依頼には従う。既存Libraryファイルの削除は明示的な指示なしには行わない。
- 日付・版、ファイル名、参照、記法、主張の状態を整合させる。必要な範囲の組版・検算・参照確認を行い、生成、論理点検、計算、組版、pushの成否を別々に報告する。

## 研究の区切りにresearch-hubを更新する

1. 先に本repoの原稿・研究ノート・研究方針・READMEを現在の内容へ更新して保存する。
2. [research-hub](https://github.com/uedakazushi/research-hub) の最新READMEと適用される指示を読み、本研究の該当項目を更新する。主要到達点、主張の確実性、未解決の核心、次の一手、依存関係、正本・再開先、実際の資料確認日を反映する。誤りの訂正や重要な障害の発見も対象とする。
3. 詳細なtodo・証明・作業履歴をhubへ重複させず、概要と参照先を保つ。実質的な変化がなければ形式的な書換えや日付だけの更新はしない。文書の編集日、コミット日、数学的な検証日を区別する。
4. 他研究の記述と並行変更を保持し、必要な範囲を通常コミットでhubの `main` に反映する。保存された本repoの内容とhubの要約を対応させ、未保存の成果を反映済みと記さない。
5. 本repoの保存とhub更新の成否を別々に確認する。hubにアクセスできない場合や更新が失敗した場合も研究成果を保存し、未反映項目と理由を報告する。指定された公開範囲を維持する。

## 本研究で守る区別と次の作業

- 優先順位の正本は `00_research_plan.md`。現在は整Hodge環の公表監査を続けつつ、次の研究固有の主課題を算術的mirror symmetryとの具体的比較に置く。A6不変式の位相応用・一般素数への構造抽出も独立した公表単位として保持する。全混合環の最小表示を自動的な最優先に戻さない。詳細な主張一覧と実行状態はREADME、証明と再開入力は原稿・ノートに置く。
- writable boxは使用しない。主原稿は `papers/e12-arithmetic.tex`。公開研究草稿であり、新規性・投稿・査読完了を推定しない。
- 複素保型環、Weierstrass不変式環、幾何的整Shimura Hodge環、Fourier係数の整格子を区別する。全Zのfull O⁺自明character環はR_Z^Wで、原始cuspのframeと指数を固定した通常のFourier整数環にも一致する。B=Z[1/6]の短い係数環R、特殊ファイバー上の全切断を区別する。
- R_Z^Wの全整数比較は主稿§11。一様Disc14開集合、M標識、H30/H32およびH′=H31+Fの豊富性、p2でのL713のalmost self-duality、修正済みKMのsmooth locus、neat level全成分、GSpin/SO/O⁺の降下、実際のHodge作用を保つ。有限群の平均化や偶数rankのdeterminant twistで代用しない。
- Fourier規約はT=U(e,f)⊥L0、正錐はu+vを含む成分、v(z)=f+z−(z,z)e/2、指数格子L0、原始frame(2πi)v(z)。HMPにはV=T(-1),ℓ=−e,ℓ*=f,α_HMP(−ξ)で合わせる。全a持上げの一致を確認して一つの最大level cuspへ帰着し、任意のneat一成分だけで全成分を検出したとしない。q展開原理自体は既知。Φ252の先頭係数一によりτ252の符号を固定できる。
- 両character直和環は全ZでR_Z^W[τ252]/(τ252²−F504)。τ252=s252/(4·3²⁰)、F504=−Δ504/(16·3³⁹)、Δ504=Disc(4f³+27g²)/Res(f,g)³。実際のdeterminant直線・平方自明化を保つ。p2でこの直和をSO全切断環と自動同定しない。SO全環はその有限正規化で、2B_SO⊂C_char、B_SO={(a+bτ)/2:a²−Fb²∈4R}。重み252未満の一致は証明済み、252での差の有無は未決定。特殊係数環のsqrt(Fbar)をR/2からの持上げと混同しない。複素スカラーで算術的正規化を消さない。
- W7上のHodge環Cと、Shimura特殊ファイバー上の全Hodge切断環との同定は別問題。全WからDMへのHodge保存射には385の指標障害がある。D≠0上の整周期開埋込みを全Wへ自動延長しない。
- R/7の非正規性、正規化C、graded cone、Gm商stack、coarse Projを区別する。Proj A=Proj Cは正規。weighted ProjからHasseをK3高さへ移す際には正規性・有理特異点・K3解消を確認する。小標数のordinary開集合には楕円曲面からの直接の証明もある。RDP模型のα7作用と滑らかなK3への作用は異なる。
- 標数2,3のHasse非零係数商A10×BC2／A10×Bμ2は全K3 stackの同定ではない。13I1+II*開集合は一様Disc14開集合のp2/3ファイバーで、整数上の同時解消・M標識を構成済み。全K3 locusの同定とは別。p2のC2は定数étale群でwild、μ2と混同しない。C4逆転後のHa3持上げとHa2の奇重み障害を区別する。p2の周期理論はKim–MPと2020訂正のsmooth-locus条件を保ち、full O⁺とsignの降下は等化子と延長の一意性で行う。全整数の有限生成はλ²⁰⁴⁸≅ω_KS²と最小コンパクト化による。42飽和算法の停止保証と最小表示の実計算を区別する。
- 正規化差は全次数でT0(-6)⊕T0(-34)⊕T0(-38)、C=A[c,H34]。Hasse一元だけの添加ではない。全H¹(W,λ*)は7で消えるが、49/343-torsionを持つ代数非分解商・関係商は別の対象である。7H^i=0のW上の範囲は1≤i≤7とし、削除前のaffine stackの全次数消滅と区別する。
- 純g最小105元、正規化65元、根次数55/110は全次数の結果。全関係係数・最小関係本数は未計算。105/65という代数生成数、315という一根環の局所加群生成数、1008自由箱、P上170/166源を区別する。24式はHilbertイデアルでありR^gの全定義関係ではない。
- 全Rの30868留数候補、生成重み608、停止83は上界であり、最小生成数は222以上という下界だけが確定。純gの停止10–44、全Rの10–83と、直接分母指数の鋭さを区別する。全関係次数110は関係イデアルの生成上界でありGB上界ではない。
- P上Betti表(170,42,22,7,1)/(166,32,12,2)と整最終微分の標準形を、全整微分係数の計算と混同しない。Buchsbaum性はTrung3.10のweighted gradingと逐次次数条件を確認して使う。一般pの公式はノートの作業定理候補であり、p7の添字置換だけで証明済みにしない。
- 位相の系106/107/68はB=Z[1/6]またはF7上の通常のgraded代数の最小数。全Z・unstable最小数ではない。Fanの第一Chern類は一根係数の−c。restriction kernel I_F、trace理想、mod7での像、抽象加群I_F/7I_Fを区別する。
- 全代数表示が必要になったら、最小170源・42関係、十係数作用と315源への変更の93上界、代数作用関係の110上界から再開する。K/Tの最小328/358関係と437/467の完全入力表示、低f次数の切捨て表示を区別する。
- 留数λ(h)=[t^-1]h/gはmonic代数の完全双対性による。解析的な無限遠留数とは符号が逆。I=Tr(E)、J=λ(E)はRのイデアルで、R/A_tr等は加法商である。未知の全Rの生成数eと導手のμ(f)=e−1、μ(J)=eを区別する。
- 既知の一般方法や既知結果を新規性に数えない。HU、MP/HMP、Vistoli/Crowley–Gu/Fan、Kemperの深さ、Trung/Goto、Hermite・留数双対性・Symondsは出典と適用を明示する。根次数6の343現象、Kのterminal/factorial/非CM性にも既知結果がある。詳細はノートの文献比較を読む。
- GHHPSの形式的部分圏比較、体上の生成性、全整数族のHMSを区別する。GS25・Tu24によりsmallなHodge平坦座標との比較の旧基礎論条件は満たされている。全整数VSHS・原始格子・Frobeniusの比較を既知としない。全21係数でB側stackと境界解消schemeのperfect圏を比較済み。境界だけを解消した全族と、その最大平滑開集合D(F504)上のK3族を区別する。
- GHHPSの積の単項式の形式中心とLUのE12中心は異なる。十三係数・十次元トーラス商・十一変数Hodge coneを次元だけで同定しない。三頂点係数の局所化でのWeierstrass変換、基礎環準同型の延長、族同型の延長、原始cusp frameとの一致を分ける。
- E12中心の全係数商の接複体には×2六方向・×3三方向・×7一方向がある。LU (4.12)直後により幾何重みwはHochschild内部次数−2w。非零最小演算にはs^((d−2)/2)、gaugeにはs^((d−1)/2)が全Zで作用する。偶数cohomological gradingから標数2の奇偶障害を推定しない。全負内部次数の整数HH cochainは整Serre周期・全冪trace・Smith形で決定済み。HH²は自由11方向と2/3/7捩れ6/3/1方向で全係数接方向を回収する。標識MF族・中央formality・明示的な一次比較射は構成済み。剛直な切断加群から座標環を復元して自然な接比較の全整数擬同型と全接成分の単元性を証明し、古典的versalityと全Artin局所Z代数上のhomotopy gauge groupoidの同値も得た。各自由方向のHH³を保持し、古典的係数商と非切断の導来変形問題を同一視しない。C/Aを一つのK3圏のHH torsionと同一視しない。
- 十次元座標群Gはx0を固定しmodulo x0で恒等となる。Tσ=1+Qσε0による全Gのstrictな持上げと普遍endomorphism dg族の降下は整数上で構成済み。両順序のcocycle、degree/twist、非対角Homのsource/target、一次化id−tγを保つ。x0↦s x0と第四exterior generatorの作用S_sを加え、普遍dg族はG⋊Gmに厳密降下する。最小模型への移送はhomotopy類上でGm同変かつ基底変換と両立する。f1=r_s（B上1、DB[-2]上s⁻¹）を許すscaled formal groupoidまで比較済み。raw gauge上のstrict作用、非形式A∞分類、未解消coarseの圏・全整数族HMSは別の課題として保持する。境界解消のPerf比較は独立に証明済みである。
- 重み6の比較類κのZ/7上の非零性・単元性は切断加群による構造証明で確定した。具体的gap基底に対するscalarは未計算。任意Artin局所基底でgraded/filtered座標環復元とhomotopy gauge groupoid比較を証明済み。復元だけで残る対角スカラーを1と断定しない。正係数作用のsに対し復元のx0固定スカラーはt=s⁻¹。原始binary traceの標構を固定したときに限りs=1となり、標数2でもμ2は残らない。指定した全族proper/right S¹-cyclic classの保存条件でもs=1が従う。これは保存homotopyを射に追加するgroupoidではなく、既存のhomotopy類が指定したclassを保存する条件である。境界解消との相対Morita同値と原始CY classの保存は証明済み。次はこれを入力としてHodge filtration・de Rham・Gauss–Maninを比較し、strict cyclic模型への整数補正も有限support窓で調べる。全整数Fukaya族HMS・原始Betti格子・Frobeniusは独立の未完課題として保持する。真の長方形部分圏I×Jでは内部−12のHH²が任意基底で零になるため、この制限だけでは検出できない。両軸の全添字を含む非長方形部分集合への制限まで消滅としない。有限初期値は `verify_e12_hh_sectors.py --rectangles`、一次比較・有限座標変換の普遍行列恒等式は `verify_e12_ks_map.py` で再現し、全次数証明や比較類の非零性と区別する。
- 整mirror評価は非次数付き核(C4−1)、Z平坦な商、重み付き単射を持つ。Ω/τでの係数はτの正の重み乗。G6=tの楕円境界評価とK_+上のmirror mapの特殊化を区別し、G6=vwというaugmentationの障害を保持する。普遍楕円制限の全Z像はB0⊕c6(c4,5Δ,Δ²)B0。余核Z{6}⊕(Z/5){18}はgraded Z加群の分解で、Δ[c6]=[c6Δ]は非零。正規化・導手・coarse Proj=P¹_Z、最小五生成元・九関係の完全表示と局所コホモロジーを決定した。非CM locusは頂点Spec Zで、算術的閉頂点の深さはp≠5で2、p5で1、特殊ファイバーの頂点では1／0である。これは境界像の結果であり、全Rの完全表示ではない。K3 Siegel作用素との同定は未証明。p5のconeの平方零核と、特殊ファイバーの全モジュラー形式・Hasseの新生を区別する。
- 任意Noether可換基底・全21係数でPerf C(W)≃Perf X_Wを証明した。X_Wはweighted Proj stackであり、O(1),…,O(42)の生成、切断加群のperfect windowと有限Čech計算を用いる。全graded特異圏、全MF圏、Dbcoh、未解消coarse schemeへの同値と取り違えない。別定理により全係数で境界解消YとのPerf同値を構成したが、Yの内部特異点を追加解消したという意味ではない。導来基底変換は有限D-Tor振幅と有界D-flat Čech模型で確認し、非有界MF Homの項別自由性だけからK-flat性を推定しない。
- 原始adjunction生成元とH²(O)のČech生成元の対を一で固定し、relative Serre traceを構成した。中央のbinary trace τ(b,f)=f(1)はunimodularで、trace直線はZ(B)=Dにより自由階数一。homogeneousな転送で選ぶ形式的最小模型ではSerre trace=u(c)τの係数がGm不変・重み零なので、中央の共通符号を合わせればu(c)=1。この原始adjunction/binary traceの比較に加え、全Noether基底・全21係数でproper/right S¹-equivariant 2-CY functional θを構成した。affine cyclic-barの全因子の乗法augmentationをcoherentに降下し、Čech積分へ合成する。元のSerre pairingにより非退化で、任意の導来基底変換・G作用と両立し、共変trace直線のGm characterは+1。homotopy orbitsを使うright functionalと、smooth/left negative-cyclic classを区別する。境界解消との比較とHH≤2から、全係数で固定した原始traceのright cyclic liftの類の一意性も証明した。平滑開集合D(F504)上では原始二形式の一意なnegative-cyclic liftによるsmooth/left構造を構成し、既存right traceとの一致も証明した。strictly cyclic模型、原始Betti格子・Frobeniusまで構成したとはしない。
- 全Noether基底・全21係数の境界解消Yは平坦・射影的で、Perf X_W≃Perf Yは構造層・原始H²(O)・全right CY classを保存し、任意の導来基底変換と両立する。μ2/μ3/μ7の商chartはcoarseのétale射からのCartesianな引戻しであり、有限群の平均化やnによる除算を用いない。full transformは普遍整域上で作り、非被約基底では引き戻して使う。特殊化後にtorsion商を取り直さない。
- 固有な平坦曲面schemeのsheaf HHは非正次数でH⁰=O、有限Čech filtrationと相対cohomological dimension二からHH≤2・H²HH≃H²(O)となる。これとordinary cyclic filtrationにより全functional類はD·θ、非退化類はD×·θ。raw chain代表、strict cyclic最小模型、smooth/left構造の条件、保存homotopyを追加する高次moduliとは区別する。
- smooth/left CY構造の範囲は固定境界解消の平滑開集合D(F504)であり、任意Noether基底を許す。整数上の相対対角のKoszul分解によりHHの振幅[−2,2]と下端H⁰(ω)を同定し、離散mapping spaceのcircle不変性から指定された原始二形式のnegative-cyclic liftを一意に得る。非退化性とright traceとの一致は相対双対性で証明する。任意Noether基底変換との両立は指定された類についての主張であり、negative-cyclic複体全体の基底変換同型や特異全族へのleft構造の延長を主張しない。本文の定理はthm:boundary-smooth-left-cy。
- 臨界代数Q=A[x,y,z]/(f,f_x,f_y,f_z)は32単項式でA上有限生成され、Z上の20変数多項式環である。Spec Qは整数上の原始既約判別因子の正規化で、δcrit=±F504。D(F504)は固定した境界解消Yの最大平滑開集合である。標数二ではF504の特殊化は平方になり得る。正規化と特殊化の可換性、追加RDPをさらに解消するとK3になる範囲の分類を主張しない。全affine Tjurina長さの上界24/18/14/12（p2/p3/p7/その他）は中心で達成される。32をA加群の自由階数や最小生成数としない。
- 形式groupoid比較では中央への還元、十二冪等元・単位・binary積・f1=idを固定し、m値homotopyのzigzagで射を割る。全非形式基底や非切断derived moduliとの同値に拡張しない。中心慣性のp2/3は長さ512/81・高さ2の非可換群であり、表示された座標環をα群の群直積と取り違えない。Lie代数は可換。p7はα7。他標数は自明。有限arity≤84(N−1)+2はm^N=0の下で選べる代表の上界であり、任意のraw gaugeに対する打切りではない。
- m_D^N=0の係数族から選ぶhomogeneous最小模型では、cyclic functionalの代表をbar length n偶数・2r≤n・n+2r≤84(N−1)に支持させられ、r≤21(N−1)となる。rはnormalized cyclic chains C_HH[u⁻¹]のu⁻ʳの指数である。この存在上界を任意代表の自動打切りや上界の最適性に拡張しない。原始right CY類の一意性は、この有限支持上界とは独立に境界解消・HH最高次数から証明する。
- 厳密計算は `scripts/` の既存資産を使用する。python-flint 0.9.0、NumPy、SymPy 1.14.0の依存を保つ。像の切断GB・核の全GB、有限窓・全次数証明、生成側と独立検算を区別する。新しい方針・文献確認だけで旧大窓を再実行済みとしない。`verify_e12_weighted_trace.py` は21係数・10群重み、十二MFのトーラス共役、63pathの原始trace pairingとcharacterの有限検算であり、windowの生成・dg同値・全cyclic構造の形式検証ではない。`verify_e12_cyclic_trace.py` の有限検算と、affine cyclic augmentationのcoherent descent・right CY構造の非退化性の証明を区別し、実行状態はREADMEに記す。`verify_e12_integral_mckay.py` の1772有限Čech複体・30符号配置・toric chart・臨界代数の整数検算を、全次数証明、大域同値、CY保存、判別因子同定の形式検証としない。
