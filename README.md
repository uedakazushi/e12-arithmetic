# E12の標識付き圏・K3モジュライと算術的鏡映対称性

2026-12-14 / v0.66

入口は [研究方針](00_research_plan.md) と [AGENTS.md](AGENTS.md)。現行ソース・再現資産の正本は本リポジトリのmain。

## 直交保型形式と wild 還元の公表用論文

現在の指定稿は [全整数上の直交保型形式と K3 モジュライの wild 還元](papers/integral-orthogonal-forms.tex)（v0.1）。全整数上の三つの保型格子と原始 determinant 形式を定義し、標数2の向き付け、標数7の基底変換、一節点の原始判別因子を扱う。公開研究草稿・未投稿。

- **標数2：** `B_SO/C_char ≅ Ann(κ(g))(-252)`。K3 の determinant 被覆の不分岐性から法4平方合同を導き、ordinary 開集合の偶数重み不変式を持ち上げる。欠損非零に巨大な計算証明書は不要。最初の欠損重みが252かどうかは未決。
- **標数7：** `C7/A7 ≅ F7[P,Disc(q)](-6) ⊕ F7[P,Disc(q)](-34) ⊕ F7[P,Disc(q)](-38)`。整 Hermite 相互法則で全次数を証明する。欠損は重み2 mod 4に限られ、**`A7^(4)=C7^(4)`、`Proj A7 ≅ Proj C7` は正規**。アフィン錐は非 seminormal である。
- **一節点：** 係数上の二次環の導手と分岐を計算する。滑らか固有な同時解消を入力として、球面対象の Artin 持上げ条件を原始因子 `τ252=0` と同定する。粗商の任意基底変換との可換性は主張しない。

[依存・次の一手](00_research_plan.md#直交保型形式と-wild-還元) と [証明の射程](01_research_notes.md#直交保型形式と-wild-還元) を参照する。全整数比較の幾何入力は既存の粗モジュライ稿・総合研究稿による。HU、DKW、HMP、Kim–Madapusi Pera と2020訂正、Saito、Raicu–Sam、Dolgachev–Keum、Shepherd-Barron の一次資料を確認し、既知結果と本稿の精密化を分けた。全特殊ファイバーの Shimura 切断環、網羅的新規性、形式証明、外部査読は未完である。

### wild 還元稿の確認状態

2026-12-14（日本時間）に本稿29頁を LuaLaTeX・latexmk で組版した。最終ログは警告、未解決参照、overfull/underfull、欠字なし。全29頁の画像で配置を確認し、主定理・全次数証明・一節点入力の頁を拡大確認した。照合スクリプトは本稿83ラベル・15文献と、全343節の root 指定を確認して通過した。既存五稿の再組版は今回の確認に含めない。

`verify_e12_integral_z.py`、`verify_e12_hermite_defect.py`、`verify_e12_low_f_defect.py --linear-only` の三検算が通過。法4合同・ordinary 持上げ・整 Hermite と norm の両立・一節点の Artin 持上げを重点点検した。有限検算を全次数の証明とは扱わず、本文の証明と入力の所在を分けた。外部査読・形式証明・全 companion 証明の独立再証明は未実施。PDF は Git で追跡せず、ソースと再現手順を main に保持する。

## カテゴリー的保型形式の公表用論文

先行する独立稿は [整数上の標識付き Calabi–Yau 圏のモジュライと保型形式](papers/categorical-modular-forms.tex)（v0.1）。全整数上で、十二 B 標識付き圏の CY 切断環を原始 cusp の Fourier 係数が整数である保型形式環と同定し、**半安定な直線版の粗モジュライがその Proj** になることを証明した。公開研究草稿・未投稿。

新しい商の証明は、[中心安定化群と有限作用射、収縮によるアフィン性、射影商](papers/sections/modular-quotient.tex) から成る。標構版の粗空間は `Spec R`、有限生成性もこの代数的証明から従う。[整周期・Fourier 比較](papers/sections/modular-fourier.tex) は全素数の垂直一般点を検出する companion の幾何入力を明示し、CY/Hodge frame と Fourier frame を固定する。

全 proper スタックには不安定な中心があり、平滑部分の粗空間は `D_+(F504)` である。整数上の切断環と特殊化後の全切断環は区別し、標数7の重み6に新切断が現れる cobar 計算を本文に含めた。一般の非平坦基底変換との可換性や全境界の period map は主張しない。

[方針・依存](00_research_plan.md#カテゴリー的保型形式と粗モジュライ) と [重点点検](01_research_notes.md#カテゴリー的保型形式と粗モジュライ) を参照。全圏の復元定理と小標数の境界解消は既存稿からの入力で、独立した外部査読・形式証明は未実施である。KM Appendix A.5 の適用対象を自己双対な格子に限定し、SO 有限射を A.6 から得る形に総合研究稿も訂正した。

### 保型形式稿の確認状態

2026-12-13（日本時間）に新稿19頁と、引用修正を含む総合研究稿1133頁を LuaLaTeX・latexmk で組版した。両稿の最終ログは警告、未解決参照、overfull/underfull、欠字なし。新稿の全19頁を画像化し、全体配置と主定理・中心安定化群・Fourier 比較の表示を確認した。新稿59ラベル・11文献、総合研究稿1934ラベル・190文献、全338節の root 指定を照合スクリプトで確認した。

中心安定化群、原始 cusp 格子、重み20までの整係数格子の三検算が通過。新しい粗商の論証、Hartogs、CY 次数と重み6の基底変換障害を独立に点検した。外部査読・形式証明・全 companion 証明の独立再証明は未実施。PDF は追跡せず、ソースと再現手順を main に保持する。

## 公表主稿

[整数上の十二対象標識付き圏と $U\perp E_8(-1)$ 標識付き K3 曲面のモジュライ](papers/e12-arithmetic.tex) を最初の一編に選んだ。公表判断用の公開研究草稿であり、未投稿。主定理は定理1.1、全基底での証明は [定理9.3](papers/sections/ams-marked-arbitrary.tex) とその直後にある。

六行二列の可換な矩形の十二対象が厚く生成し、次数零と二に集中する有限射影 Hom と非退化な right CY 標構を持つ固有圏を分類する。標識付き Morita 同値の二同型類を射とする古典的 fppf スタックを全スキーム上で取る。平滑部分は $H_{30}$ が豊富な $M$ 標識付き K3 曲面のスタックと同値で、標構固定では Hodge 標構も固定する。

* [依存表](00_research_plan.md#公表主定理からの依存表) と [証明・先行研究の監査](01_research_notes.md#公表主稿の証明と先行研究) に主張の条件、既知の比較、未実施の確認を記した。Lekili–Ueda の標数零での大域的同定と Hashimoto–Ueda の複素数上の実現・同型の記述を踏まえ、全整数上の対象の分類、全ての標識付き同値の復元と降下を扱う。
* [総合研究稿](papers/e12-research-volume.tex) は整数 HMS、算術、保型形式、不変式を含む既存の有効な成果と証明を保持する。共通の証明は同一の節ファイルから読み込む。本 README の以下の研究記録は特記しない限り総合研究稿の番号を使う。主稿の定理9.3 は総合研究稿の定理3.428 に対応する。
* [六稿の再現手順](CODEX.md#再開時の確認と短い検算) と [照合スクリプト](scripts/verify_publication.py) を参照。LuaLaTeX・latexmk で各稿を単独で組版できる。独立した外部査読と形式証明は未実施である。

## Arithmetic HMS の公表用別稿

独立した公表用別稿 [整数係数の K3 族に対するホモロジー的ミラー対称性](papers/arithmetic-hms.tex)（v0.1）である。最初のモジュライ主稿を保ち、その境界解消・window 比較を明示的な入力として、固定した相対対・錐・鏡写像に対する全圏の族同値を扱う。公開研究草稿であり、未投稿。

中心結果は $A^+=\mathbf Z[[\mathrm{NE}]]$ と全係数単項式の局所化 $A$ 上の $\operatorname{Perf}\mathcal F_A\simeq\operatorname{Perf}(Y_A)$ である。全ての素数の上に点を持ち、標数2・3を含む。GHHPS の整数部分圏比較から、原始 Hochschild 対で OC 単位の整数上の逆像を取り、有限 bar 複体により全相対圏を生成する。

- [平滑性](papers/sections/arithmetic-hms-smooth.tex) は任意階数の付値と積の項の微分から直接示す。保型判別式や、その開集合との一致はこの別稿の依存に含めない。
- [一般環上の生成定理](papers/sections/arithmetic-hms-generation.tex) と [基底変更](papers/sections/arithmetic-hms-basechange.tex) は、任意の導来係数変更と、正の完備環で新たな bounding cochain を許す場合を区別する。
- [周期と CY 類](papers/sections/arithmetic-hms-period.tex) では、left/right の対応を整数対角の Koszul 双対性から証明する。$\Omega_W/\tau$ という倍率の決定には GS Theorem 7.10 の接続比較を外部入力として使う。
- [算術的帰結](papers/sections/arithmetic-hms-arithmetic.tex) は、周期で規格化した形式 Brauer 群の整乗法座標、全正標数ファイバーの ordinary 性、十二標識からの円周同変な原始因子である。全整数の Hodge 実現や混標数 cyclotomic Frobenius の比較を主張しない。

数学的な重点監査と主要四検算を行った範囲は [研究ノート](01_research_notes.md) に記す。通常の Floer 理論の全解析を独立に再証明したものではない。[先行研究との比較](papers/sections/arithmetic-hms-literature.tex) は LP、SS、GHHPS、Hacking–Keating、Sheridan、Ganatra–Sheridan の適用範囲を区別する。標数7の体上 HMS は GHHPS の既知の範囲に入る。

**HMS 稿の位置付け。** 著者による公表判断の対象として保持する。現在の作業対象は wild 還元稿であり、HMS の追加探索を自動再開しない。

## 独立短稿と先行性

独立短稿 [正規化した定数項と鏡写像の整性](papers/mirror-map-integrality.tex) は公開研究草稿で、未投稿。短稿は総合研究稿 §§3.58–3.62 の [証明](papers/sections/ams-ct-integral.tex)、[§§3.78–3.79](papers/sections/ams-denominator.tex)、[§3.86](papers/sections/ams-carry-graph.tex)、[§3.93](papers/sections/ams-carry-finite.tex)、[§3.94](papers/sections/ams-carry-window.tex)、[§§3.106–107](papers/sections/ams-carry-slope.tex)、[§§3.119–120](papers/sections/ams-rational-slopes.tex)、[§3.134](papers/sections/ams-line-power.tex)、[§§3.150–151](papers/sections/ams-singleton-rays.tex)、[§§3.168–170](papers/sections/ams-singleton-walls.tex) と書誌を共有する。Bleau–Sheridan の予想 A(1)・B の証明を提示し、A(2) は一ブロックまたは反射的 Minkowski 和で証明、一般の Fano 配置には対数係数 −2 の反例を与える。さらに Adolphson–Sperber 予想6.3の証明と、非 Fano も含めた成分ごとの整性の有限判定を与える。特別な負指数を動かした逆と、十分大きい各素数での非整係数の最初の次数・分母の増大・収束半径を示す。固定した素数でも全ての対数に対する整性を有限グラフで判定し、全閉路の重みが非負なら指定した有理関数の対数でも整性・最初の非整次数・整にする最小冪を有限決定する。負の閉路がある場合も分母の上界から一定幅を検査できる。例3.318では各成分が整となる素数がちょうど2と3である。独立査読と網羅的な先行性確認は未了。

**公表前の先行性確認（2026-12-13）。** 鏡写像短稿の核心である正規化 Cartier の整性、Bleau–Sheridan A(1)・B、A(2)反例、一ブロックの非負性には、[Tang の公開草稿](https://aixiv.online/abs/2611.00016)（2026-11-01初版）との重複がある。本文と文献に比較を反映した。これらだけを本研究固有の新規性とはせず、反射的な和での非負性、非Fanoの場合の逆、有限判定と分母の増大を将来の候補として保持する。査読済みの先行定理との同一視はせず、[確認箇所・残る比較](01_research_notes.md#鏡写像短稿の先行性と独立な貢献候補)を参照する。

## 既存成果と長期計画（追加探索は停止）

圏側では十二生成対象、次数零の道代数B、次数0・2の有限射影Hom、非退化なproper/right CY類を指定し、独立に定義した全対象を全21係数族で実現した。各cohomological degreeの有限補助重みが実MF複体への移送を有限和にし、arityごとの正規化が非冪零係数にも適用できる。十二B標識付き全Morita射の座標復元と合わせ、全スキームの fppf site上でCY標構版は `[S/G]`、直線版は `[S/(G⋊Gm)]` と同値となる。圏のsmoothnessはちょうど `F504` の可逆性であり、平滑部分は `S_sm=D(F504)` への制限である。原始CY類全体を保存し、基底変換と降下にも両立する。

幾何側では、豊富標識が強制する十曲線と種数一束から、全幾何学的点を係数族へ復元した。quasi-ellipticをEuler数の矛盾で除外し、TateのII*正規形をO(4),O(2),O(6)の有限jetで大域化することで、全標数の係数次数(1,2,3,4,7)を得る。既存の全整数上の開埋込みと合わせて、`[S_sm/(G⋊Gm)]≃P_(M,H30)` とHodge標構版 `[S_sm/G]≃P_(M,H30)^ω` を証明した。従って十二B標識付きsmooth proper圏の内在的モジュライも、このK3モジュライ全体と同値となる。[定理3.428](papers/sections/ams-marked-arbitrary.tex) では普遍係数上の随伴を移して非 Noether 基底まで含める。別chamber・nef標識への拡張は別問題である。証明は [marked-k3-essential-image.tex](papers/sections/marked-k3-essential-image.tex)、現在の達成基準と次の課題は [研究方針](00_research_plan.md) に置く。

第二目標の主結果は [定理3.192](papers/sections/ams-framed-integral-hms.tex#L297) である。共通基底と相対生成性は [定理3.173](papers/sections/ams-novikov-period.tex#L204) で証明する。正のbounding cochainを取った後、鏡写像による判別式の引戻しだけを逆転する。三頂点係数はここで全て単元になる。各素数の上に点があり、[定理3.170](papers/sections/ams-novikov.tex#L460) の一変数 Z((T)) と多変数の明示的な族は共通基底の上の同値から得られる。open–closed写像は全次数で擬同型であり、積分traceを固定し、必要なら比較に楕円反転を一度合成することで原始CY標構は Ω/τ_GP に一致する。

補正前の符号は、第一の次数付きliftの中央で [Tate生成元](papers/sections/ams-framed-integral-hms.tex#L63) の像を積分open–closedで評価した整数 s である。s が負の場合だけ楕円反転を使う。[定理3.632](papers/sections/ams-mixed-weighted-sign.tex) の球面・被覆・枝・次数原点と向きの規約では s = −1 となる。標数2へ移す前にこの選択を行う。[順序付き定数項](papers/sections/ams-novikov-period.tex#L34) から得た整数係数の周期汎関数は、規格化した二形式に値 −1 を取る。

独立な二つの比較を同じ錐・次数の原点で比べる。[定理3.178](papers/sections/ams-marked-continuation.tex#L175) によれば、中央の第1〜21の次数付きliftを番号通りに保つ継続なら、局所化前から正規化した十係数が一致する。さらに第1〜42の全てを保てば、[定理3.181](papers/sections/ams-marked-continuation.tex#L339) により楕円反転の可能性も消え、標識を保つ一意な二同型で比較が一致する。[定理3.184と系3.185](papers/sections/ams-cone-descent.tex#L47) では、判別式の局所化を全単項式の局所化と同定し、有限個のMPCS細分で共通の整族比較を選んだ。

[定理3.188](papers/sections/ams-geometric-transport.tex#L113) は、両端で同じ四十二の次数付き球面を使うなら、補助因子系や相対Kähler形式を変えても、二重化と局所Moser移送で各番号が保たれることを示す。相対Kählerポテンシャルの空間の凸性と、固定した終域での完全同位を用いる。[補題3.191](papers/sections/ams-framed-integral-hms.tex#L176) により同じ規約でこの継続は積分traceも保つ。

対象は補集合で完全なコンパクトbraneを使う相対模型で、十二対象と矢をperfect包絡内に構成する。抽象的な番号のみを共有する別の被覆との比較、任意の継続でのtrace保存、形式中心への延長、負巡回 OC の接続入力の独立検証と混標数基底の cyclotomic Frobenius の比較は残る。解析的入力を含む公表前の証明監査と先行性調査も継続する。

第三目標は全素数における算術的Hodge鏡映対称性、第四目標は整保型形式論の圏論的・シンプレクティックな構成。ユーザー指定の課題 A–G は [研究方針](00_research_plan.md) を正本とする。A: 既存定理の監査・公表、B: 整数cyclic homologyとGauss–Manin接続、C: 原始階数12のHodge実現、D: 全素数のHasse不変量・形式Brauer群、E: TC^-・TPとFrobenius、F: Fukaya側の整数周期と保型Fourier展開、G: Borcherds積・special cyclesの圏論的説明。これらは長期計画であり、現在の別稿に必要な範囲を除いて追加探索は保留する。個々の到達点と未証明箇所は以下の通り。

- **捻りの積による算術計算**。[定理3.827](papers/sections/ams-koszul-moments.tex) の四項積と CY trace、[三開集合の整数座標](papers/sections/ams-koszul-units.tex)、[有限長 Witt 加法](papers/sections/ams-koszul-witt.tex) で高さ係数を計算する。
- **自己同値と因子**。[§§3.330–334](papers/sections/ams-ten-global.tex) で十標識の自己同値空間と二つのツイストによる自由群の延長を扱う。
- **生成重みの下限**。[系11.98](papers/sections/ams-so-arc-algebra.tex) で整数不変式環は重み119以下では生成されない。
- **補助節点の周期から整数上の形式 Brauer 群則へ**。[定理3.785](papers/sections/ams-cyclic-suspension.tex) は普遍二十一係数模型で $z$ の一次の係数を別に動かし、原始接続と対から対数の全係数を得る。標数零で計算し、群則の係数を整数に戻してから特殊化する。[定理3.787](papers/sections/ams-cyclic-suspension-two.tex) は標数二の六段を一次と三次の周期係数で読む。[命題3.789](papers/sections/ams-cyclic-typical.tex) は先行する高さ条件の商に Frobenius を仮定せず素数冪の再帰を比較する。
- **積・作用と継続**。[混合語](papers/sections/ams-action-copies.tex) と [相対複体](papers/sections/ams-action-restriction.tex) で [共有端と二つのホモトピー](papers/sections/ams-action-diagram.tex) を比較。[同じ積での摂動](papers/sections/ams-action-edge.tex) と [Morse 複体の変更](papers/sections/ams-action-morse-change.tex) を区別。[定理3.818](papers/sections/ams-action-integral.tex) では共通の直接評価を使って局所化前から同時に消去する。
- **対の二捩れ**。$u=0$、法 $J^5$。[五文字](papers/sections/ams-higgs-five-edges.tex) は高さ三以上で消滅。[定理3.804](papers/sections/ams-higgs-six-determinant.tex) の基底変更の項を訂正し、[六文字](papers/sections/ams-higgs-six-coordinates.tex) の消滅判定を法二の901座標に絞った。幾何的な値は未決。
- **第三係数と入力数**。[定理3.830](papers/sections/ams-third-four.tex) は高さ三以上の平滑幾何点で標数二・三・四十三に16・46・74、その他に86入力を得る。斉次環と粗商の差に標数421の例がある。
- **平方負六の枝と二乗の核**。[定理3.809–系3.813](papers/sections/ams-ten-square.tex) は奇数冪と偶数冪の変形の違い、自然変換の合成イデアルと標数二での跳び、十標識を保つ自己同値の非分離な開部分群を与える。Huybrechts–Thomas と [Toda §4](https://arxiv.org/abs/math/0603050v1) の曲線上の先行構成を踏まえ、多変数・混標数と非平坦基底変更での差分を監査する。
- **重み252の持上げ**。[五変数の一般の超平面](papers/sections/ams-so-hyperplane.tex) で幾何点固定後の共通解を構成。[六変数での移送の限界](papers/sections/ams-so-transfer-obstruction.tex) は特定の方法に対する障害であり、六変数での解の有無は未決。
- **消滅周期から形式 Brauer 群の第二係数へ**。[定理3.762](papers/sections/ams-cyclic-second.tex) は奇素数で原始接続、対と Hasse 多項式から Hasse 零上の $[p]$ の $p^2$ 次係数を復元する。節点での二桁目の誤差は $pH_p$ の倍数。混標数で先に割り、得られた斉次式を特殊化する。
- **延長分子の限界**。[五](papers/sections/ams-cyclic-blind.tex) と [二](papers/sections/ams-cyclic-even-second.tex) に制限後の延長イデアルが全段・全精度で等しく高さが異なる例がある。二での周期の微分による分離は指定した二例で示した。
- **通常の全語での積と単位**。[二標点の枝](papers/sections/ams-action-flags.tex) を出力に合わせ、[流線](papers/sections/ams-action-flow.tex) と [正の相対類](papers/sections/ams-action-relative.tex) を点検。[積と加群の式](papers/sections/ams-action-stokes.tex) から [曲率を残した HH 単位](papers/sections/ams-action-unit.tex) を導く。絶対符号の別計算は残る。
- **十標識の直交補**。[定理3.775–系3.777](papers/sections/ams-ten-orthogonal.tex) により、厚い生成には各幾何点で、Morita 同値の判定には平滑開全体で一様に連続十一が最小。直交する仮想階数二の球面対象とそのツイストが平方 $-6$ の枝を検出する。
- **二捩れと第三係数**。$u=0$ の [六文字](papers/sections/ams-higgs-six-two.tex) を反復語に、[五文字](papers/sections/ams-higgs-five-pairs.tex) を八代表と61個の共鎖に帰着。[定理3.782](papers/sections/ams-third-septic.tex) は高さ三以上の平滑幾何点で第三係数と高さ四以上の判定の最小入力数を $p\le43$ または $p\equiv2\bmod3$ で決定。
- **重み252の有限判定**。[移送](papers/sections/ams-so-residue-transfer.tex) で $Z_0$ の生成点での持上げを [法128と $(2,v)^{2352}$ の合同式](papers/sections/ams-so-finite-jets.tex) に帰着。[指定横断直線](papers/sections/ams-so-transverse-line.tex) ごとには解がある。共通の解は未決。
- **法 $p^2$ の負巡回鎖からの Hasse 復元**。[全分子](papers/sections/ams-cyclic-binary.tex) と [最初の相殺](papers/sections/ams-cyclic-numerator.tex) を計算。[定理3.737・系3.738](papers/sections/ams-cyclic-hasse.tex) は奇素数で全係数の斉次模型、原始接続と対を使い $u^{p-1+\lfloor(p-1)/504\rfloor}$ までの検査から標構付き Hasse 多項式を定める。
- **二出力の Cardy**。[内部節点の接合](papers/sections/ams-cardy-matching.tex) と [二本の帯](papers/sections/ams-cardy-ends.tex) を [共通の摂動](papers/sections/ams-cardy-relative.tex) で扱い、[空語の式](papers/sections/ams-cardy-stokes.tex) と [可逆元の消去](papers/sections/ams-cardy-unit.tex) から原始性と生成を示す。通常の全語は定理3.771 を参照。
- **十一連続捻り**。[補題3.747](papers/sections/ams-window-germs.tex) と [定理3.748–命題3.752](papers/sections/ams-eleven-window.tex) で全係数での厚い生成の最小長と、同値の降下に残る直線束を決定。通常 Hom と合成だけの復元には43が必要。
- **高次の比較と高さ**。$u=0$ で [六文字の選択独立性](papers/sections/ams-higgs-six-invariance.tex) と [三での消滅](papers/sections/ams-higgs-six-three.tex)、[五文字の六方向による検査](papers/sections/ams-higgs-five-six.tex) と [核の階数44の商](papers/sections/ams-higgs-five-square.tex) を得た。[標数三で高さ六以上](papers/sections/ams-sixth-ternary.tex) のとき超特異性の判定は74入力が必要十分。
- **SO の重み252**。[二進精度](papers/sections/ams-so-sixty-four.tex) を大域で法512、生成点で法64に縮め、[四乗の制約](papers/sections/ams-so-residue-field.tex) と [位数四での局所持上げ](papers/sections/ams-so-four-stabilizer.tex) を証明。有限次数を使う別の判定は定理11.93 を参照。
- **原始 left 類を表す負巡回鎖**。[§3.263](papers/sections/ams-cyclic-pole.tex) では $u^{N+1}$ を法とした全係数族の最小共通分母は整数上 $\Delta^{N+1}$。正標数では被約判別式の $p$ 乗で全段に延びる。[§3.264](papers/sections/ams-cyclic-node.tex) は奇素数冪での判定、[§3.265](papers/sections/ams-cyclic-weight.tex) は語長上界と原始十二本の鎖を与える。
- **右の負巡回 trace**。[§§3.266–270](papers/sections/ams-cap-bar.tex) は通常の Hochschild 鎖での補正を自由出力と切れ目から全次数で与え、正の挿入後の完備化と異なる共通圏を比較する。二出力の Cardy は §§3.279–283 を参照。
- **五文字と六文字の差**。[§3.271](papers/sections/ams-higgs-five-change.tex) と [§3.272](papers/sections/ams-higgs-five-zero.tex) は三次までの比較を替えたときの像、Hasse 零上の二捩れの自然性と法四での消去判定を与える。残る二捩れの幾何的な値は未決。
- **幾何点の高さ判定**。[§3.273](papers/sections/ams-height-arity.tex) により、十二標識と trace を固定したとき必要十分な最大入力数は標数二で46、奇標数で86。通常性の判定だけなら全標数で Hasse 値の最小入力数と一致。
- **根の交叉と SO の持上げ**。[§§3.274–275](papers/sections/ams-root-exceptional.tex) は六配置全ての垂直交叉と準楕円二配置の部分交叉、[§11.28](papers/sections/ams-so-nodal-inertia.tex) は十二節点での初期式と非被約な慣性による検査を扱う。
- **通常端の証明の訂正**。引用先の tame 性だけでは漸近作用素の自己共役性が出ない。[補題3.684–命題3.687](papers/sections/ams-cap-tame-strip.tex) で帯の逆と接合を証明し直し、[定理3.688](papers/sections/ams-cap-free.tex) で相対類零の自由な出力を使う。[定理3.690](papers/sections/ams-cap-transport.tex) は一つの拡大圏内で全長の Hochschild 鎖の継続と trace の合成を比較。
- **原始接続の計算**。[定理3.673・系3.674](papers/sections/ams-critical-metric.tex) は原始留数の微分の対を臨界代数で表し、十次小行列式と原始判別式を結ぶ。[定理3.675・系3.676](papers/sections/ams-metric-connection.tex) は対・標構を含む原始周期群の接続を、全標数で最大86入力から計算し、下界も示す。鎖の長さの上界は主張しない。
- **四入力と Hasse の三乗**。[定理3.677–命題3.680](papers/sections/ams-higgs-five-line.tex) は五文字の四捩れに標準直線を構成し、三次比較による法四の不定性を示す。[定理3.681・系3.683](papers/sections/ams-higgs-five-hasse.tex) は普遍族で $2[L]=H_2^3\,2[Z_4]$、標数二で指定した双曲基底と二入力の下に $\Psi_s(b_4)=H_2^3$ を与える。
- **第二係数の最小入力数**。[定理3.692・3.697](papers/sections/ams-second-projection.tex) により $H_p=0$ での第二係数には $p=2,3,5$ で順に8、18、50入力、$p=7,43$ で74入力、その他は86入力が必要十分。下界は標構付きの係数の判定に対するもの。
- **複数の内部 A 型点と向き**。[定理3.698–系3.703](papers/sections/ams-root-several.tex) は同時変形の六つの例外を分類し、五、七、十一で垂直な交叉を計算。[定理11.79–命題11.83](papers/sections/ams-so-constant-line.tex) は SO の持上げ障害の支持をさらに限定。重み252の大域的な持上げは未決。
- **独立に選んだ球面と継続**。[定理3.652–3.656](papers/sections/ams-pants-reindex.tex) は指定した正則被覆とグラフで trace を保つ継続を与える。初期番号と次数の差 $r$ が零のときに十二標識が一致し、整数族の混合複体での一致は42の倍数で足りる。[定理3.660](papers/sections/ams-pants-twist-order.tex) は内部 twist を逆順の十二の正の球面 twist に同定。
- **四形式での位数四**。法 $u$ で二・三入力の正規化を固定。[定理3.648](papers/sections/ams-higgs-five-cyclic.tex) と [系3.651](papers/sections/ams-sphere-four-residual.tex) で原始四入力の補正の類を四が消し、位数四を混標数の例で検出した。基底三形式までの消滅と両立する。
- **高さと積**。[定理3.643](papers/sections/ams-curvature-height.tex) は普遍接続の $p$ 曲率から逐次零点での形式 Brauer 群の係数と微分を全素数で計算。[定理3.645](papers/sections/ams-rees-surface-criterion.tex) は標数二の Hasse 零上の二方向で法 $u^2$ の厳密可換化の必要十分条件を与える。
- **十二標識の演算**。[定理3.661](papers/sections/ams-hasse-split.tex) は標数三で分裂を選び直して四定数を決定。[定理3.663](papers/sections/ams-hasse-second.tex) は Hasse 零上の第二係数を全素数で最大86入力から求め、一部の素数で最小性も示す。残りは定理3.692で扱う。
- **判別因子の局所構造**。[定理3.667–3.671](papers/sections/ams-root-arrangement.tex) は内部 A 型点一つで相対核の braid 関係と球面対象の同時持上げを計算。[定理11.74](papers/sections/ams-so-norm-support.tex) で SO の導手の支持を判別式上の次元五以下に限定。
- **基底三形式までの四入力障害の消滅**。[球面の格子](papers/sections/ams-sphere-lattice.tex) と [八項の式](papers/sections/ams-higgs-four-eight.tex) により [定理3.618・系3.619](papers/sections/ams-sphere-epsilon.tex) で $\epsilon=0$。$u=0$ では Hasse 補正後の二・三入力を変えずに全入力を比較できる。全基底形式を残すときは四形式以上の高次補正を許す。十方向では分裂を固定し、二十一方向ではエタール局所。
- **二方向での積の差**。[補題3.597](papers/sections/ams-rees-diagonal.tex) の閉性から対称性を導く推論を訂正し結論を維持。[定理3.620–系3.622](papers/sections/ams-rees-two-directions.tex) で標数二の Hasse 零点を通る二変数に限っても法 $u^2$ で非対称性が残ることを示す。基底形式の随伴次数で擬同型となり積を鎖ホモトピーまで保つ比較では厳密可換化できない。
- **整数 HMS の補正**。[端の選択](papers/sections/ams-mixed-linear-ends.tex) で外部弦に依存した摂動を訂正。[通常の帯の襟](papers/sections/ams-mixed-ordinary-collar.tex)、[反転側の計数](papers/sections/ams-mixed-pure.tex) と [重みを付けた120語](papers/sections/ams-mixed-weighted-sign.tex) を用いる。通常の整数 Floer 理論に依存する。別の次数シフトや任意の球面についての主張を含めない。
- **標数三の高さ四以上**。[定理3.633・系3.636](papers/sections/ams-hasse-fortysix.tex) で第三係数に四十六入力が必要十分。四隅の一頂点まで省略可能。二十一係数の平滑開集合で高さ四以上の特異部分は被約で、幾何点は超特異で Artin 不変量三。
- **節点の反射と向き被覆**。[§§3.235–236](papers/sections/ams-node-kernel.tex) は同時解消間の核と整反射を結び、球面対象の持上げ因子を一節点で $\tau_{252}=0$ と同定。[全係数での正規化](papers/sections/ams-so-orientation.tex)、[三つの導手](papers/sections/ams-so-orientation-conductors.tex) と [幾何的安定化群への制限](papers/sections/ams-so-stabilizers.tex) を計算。重み252の不変式への持上げは未決。
- **杯積と Frobenius**。[定理3.596・系3.598](papers/sections/ams-rees-diagonal.tex) は整数上の積の差から標数二の原始 de Rham Frobenius を復元。法 $u$ で消える差が法 $u^2$ では位数二となる例を得た。[定理3.599–601](papers/sections/ams-frobenius-jet.tex) は全素数で Hasse 関数の二階までの微分、対、標構と接続を使う復元式と、普遍係数の $p$ 進完備化での結晶整除を扱う。混標数の cyclotomic 比較は別の問題。
- **原始整格子**。[§3.225](papers/sections/ams-cox-betti.tex) は十二標識のツイストの積に第四十二円分多項式を施し原始射影を計算。複素十三係数族で十二周回から全単周像を生成し、原始接続の水平切断と対から整格子を復元。局所的な平行移動だけでは一意性は成り立たない。
- **基底の全形式での有限な比較**。$u=0$、十方向で [定理3.577](papers/sections/ams-higgs-four-model.tex) は三入力の類を保ち代表を変えることで、基底三形式まで全入力を比較する。[定理3.592](papers/sections/ams-higgs-all-forms.tex) では全形式を残し、四入力以降に基底四形式以上の補正を許す。始域の積は十二入力までで足りる。二十一方向にはエタール局所で移す。[定理3.602](papers/sections/ams-rees-transfer.tex) は積も補正して $u$ の全次数へ延長する。高次補正に幾何側を使い、標準濾過との同定は未了。
- **元の代表での障害**。[定理3.578](papers/sections/ams-higgs-four-directions.tex) と [定理3.579](papers/sections/ams-higgs-four-fixed.tex) は比較の一次・二次を固定すると標数二で五方向が検出に必要十分となる条件を与える。[定理3.580](papers/sections/ams-higgs-four-basis.tex) と [定理3.582](papers/sections/ams-higgs-four-scalar.tex) は $o_4=\epsilon H_2^2$ を示す。$\epsilon\in\mathbf F_2$ は一つの通常点で決まり、定理3.618 で零。[命題3.593](papers/sections/ams-higgs-four-term.tex) で始域の四次式を与え、[定理3.595](papers/sections/ams-higgs-four-sphere.tex) で定数の評価を半安定退化上の有限代数に移す。
- **通常の端と混合積**。[命題3.584](papers/sections/ams-mixed-closure.tex) で対の順序と出力への換算による二つの符号変化は相殺。[左作用](papers/sections/ams-mixed-downstairs.tex) と [境界の条件](papers/sections/ams-mixed-relations.tex) を絞った。[面積公式](papers/sections/ams-cap-mixed.tex) の負の端の符号を訂正し、収束後の結論を確認した。[被覆](papers/sections/ams-mixed-cover.tex) と [中央比較](papers/sections/ams-mixed-comparison.tex) は同じ球面・被覆・次数原点を使う。通常端と反転側の計数は §§3.230–233 で扱う。
- **標数三の高さ三以上**。[定理3.587](papers/sections/ams-hasse-eighteen.tex) は $H_3=0$ なら $V_3=-a^2-c$ を最大十八入力の積から求める。十八が最小。[定理3.608](papers/sections/ams-hasse-kappa.tex) で $\kappa=1$ を決定。十分な180集合のうち極小の43集合は全て八頂点で、[標数五の十入力](papers/sections/ams-hasse-five.tex) と共通。
- **十二直線束の判定**。二項積だけの [反例](papers/sections/ams-cox-binary.tex) と全標数での [三入力の非消滅](papers/sections/ams-cox-triple.tex) を与え、[定理3.591](papers/sections/ams-cox-recognition.tex) で各幾何点での同値を有限個の錐と合成で判定する。十二対象による生成を仮定。入力数552は上界である。
- **標数二の判別因子**。[定理11.63–系11.65](papers/sections/ams-so-normalization.tex) は正規化を二十変数多項式環上の五生成元一関係の加群として表示し、余次元三の特異軌跡と余次元四の非 Cohen–Macaulay 部分、制限との整合範囲を決める。
- **三入力と Hasse 係数**。$u=0$、十の変形方向で [定理3.545](papers/sections/ams-higgs-third-hasse.tex) は $o_3(I)=H_3[z]$ を示す。標数三の体上では [系3.547](papers/sections/ams-higgs-third-rank.tex) により $H_3$ が非零のとき制限した対の階数五以上で検出。[定理3.549](papers/sections/ams-higgs-third-jets.tex) で一変数の厚化の判定も得る。一次成分を法 $J$ の擬同型にする以外に固定せず、重みと増大を外しても結論は同じ。
- **二つの補正**。六つの標識球の積から求めた法二と法三の Hasse 係数を使い、[定理3.551](papers/sections/ams-higgs-third-model.tex) は整数上で始域の全恒等式と三入力までの比較を与える。全二十一方向でもエタール局所で同時に選べる。[系3.555](papers/sections/ams-higgs-cyclic-four.tex) の十方向・基底三形式までの全入力比較は法二の四入力障害の消滅が必要十分。値は定理3.582の二択を経て定理3.618で零。
- **標数二の高さ四以上**。[定理3.562](papers/sections/ams-hasse-sixteen.tex) は $U=V=0$ 上で第三の高さ係数を入力数十六までの積から計算する。これが最小で、十分な台は271集合、極小は七頂点30と十頂点8。
- **混合積・原始射影・別の標識**。[命題3.560](papers/sections/ams-mixed-five-boundary.tex) は五入力の関係を通常端などの仮定の下で扱う。[定理3.573](papers/sections/ams-cox-lines.tex) は十一の自己同値から混合複体上の原始射影を復元。[定理3.576](papers/sections/ams-cox-fibres.tex) は各幾何点で指定の十二直線束に対応する順序なし生成系の族を比較する。
- **整 SO 切断**。[定理11.56–命題11.59](papers/sections/ams-so-ordinary.tex) は法四の障害が全重みで消えることを示し、閉変数での混合切断を与える。二つの指標の整直和との差が初めて現れる重みは252以上284以下（[命題11.66–67](papers/sections/ams-so-284.tex)）。[定理11.61](papers/sections/ams-so-critical-two.tex) は標数二の被約判別因子の正規化を導分の核として与える。
- **絶対形式への高次比較**。$u=0$。局所的な補正積について [定理3.523](papers/sections/ams-higgs-four.tex) は基底二形式までを残し整数上で全入力を比較する。[定理3.524・3.526](papers/sections/ams-higgs-shuffle.tex) は十変形方向で全形式を残すとき、三を逆転して三入力まで比較。三の倍数の持上げでの障害は下記の法三の Hasse 係数。[定理3.518](papers/sections/ams-cup-minor-derivative.tex) は補正前の非被約な判定、[定理3.520](papers/sections/ams-cup-short-directions.tex) は対称な代表、[例3.522](papers/sections/ams-cup-nonsaturated.tex) は検出精度の下界。
- **標数二の高さ**。[定理3.527](papers/sections/ams-hasse-eight.tex) は Hasse 零の閉部分で形式 Brauer 群の第二係数を球面の四・六・八入力から読む。八入力までなら六球面が最小。[実装](scripts/verify_e12_hasse_eight.py) は1331配置で係数方程式を復元せず計算する。
- **混合符号と標識の乗法**。[§3.182](papers/sections/ams-mixed-finite.tex) で四次和の移送を五入力の境界関係の一係数に帰着。通常端の向きと左作用の整合は §§3.208–209 で扱う。通常の貼合せの解析、中央模型と cap の同定は入力。[§§3.183–184](papers/sections/ams-categorical-cox.tex) は Cox 環の積を平行移動後の対象の全通常 Hom によって実現する。
- **真の補正と差分の訂正**。[§3.185](papers/sections/ams-true-blocks.tex) は直線上の連続列で一ブロック一文字までの比を扱い、同一半直線上の二文字から全素数の障害を得る。[差分の証明](papers/sections/ams-singleton-limits.tex) では共通次数を $\eta=\sum_u V(u^+)$ に訂正した。閾値に使う定数が変わり、結論は維持される。
- **Higgs 模型の積**。$u=0$ で基底形式を残す。[定理3.513](papers/sections/ams-higgs-family.tex) は任意の係数環への変更で障害を決定し、双対数環上の例では四入力から $\epsilon$ を検出する。[定理3.514・命題3.515](papers/sections/ams-higgs-triangular.tex) は局所的に厳密に結合的な補正積を与える。[定理3.516](papers/sections/ams-higgs-commutativity.tex) は導来圏内の積を保つ厳密可換模型の存在を法二の Hasse 係数の消滅で特徴付ける。[定理3.517](papers/sections/ams-cup-restriction.tex) は部分方向の判定。全基底形式を残した全高次の比較は未了。
- **全境界因子の切断環**。[定理3.509・系3.510–511](papers/sections/ams-boundary-cox.tex) は標識格子に制限した相対 Cox 環の十三生成元一関係式と、全標識次数のコホモロジーの非平坦基底変更を証明。標数零の特異中心は Hausen–Süß の公式とも一致する。
- **通常点での絶対杯積の障害**。[定理3.482](papers/sections/ams-higgs-torsion.tex) と [定理3.483・系3.484–486](papers/sections/ams-cup-hasse.tex) で、普遍平滑開集合での二入力の差の位数がちょうど二と分かった。標数二で $u=0$ とし全変形方向を残すと、消滅は Hasse 係数の消滅と同値。通常点では適切な二方向と球面の四入力で検出でき、比較を変えても消せない。固定曲面の相対比較にはこの障害はない。[高次乗法性](papers/sections/ams-absolute-koszul.tex) は滑らかなアフィン基底の相対次元一以下なら整数上、二以下なら二を逆転して得られる。
- **全係数の幾何的標的**。[定理3.466](papers/sections/ams-arbitrary-perf.tex) は任意可換環で実際の二つの幾何的 Perf と比較。[定理3.473・系3.475](papers/sections/ams-boundary-ring.tex) は内部特異点を残した [豊富標識付き Gorenstein 曲面](papers/sections/ams-singular-marked.tex) と proper 圏全体の同値、K 群の十二類の分裂。[系3.481](papers/sections/ams-sign-stabilization.tex) は中央の補正前の符号 $s=-1$ を、整数混合模型と向きの貼合せを条件に与える。
- **枝と対の障害**。[定理3.495](papers/sections/ams-mf-signed.tex) は標数三で符号と三次までの障害を決定し、[定理3.496](papers/sections/ams-partial-radical.tex) は奇標数で根基類の部分交叉を計算。標数二の非完全基底で [TC の対の障害群](papers/sections/ams-tate-obstruction-full.tex) と [有限エタール局所の消滅](papers/sections/ams-tate-etale-normalization.tex) を証明。全素数で [整係数と有限係数の核の差](papers/sections/ams-tate-integral-kernel.tex) を決定。
- **短稿の整冪判定**。[一文字の積](papers/sections/ams-singleton-walls.tex) は非単体的な関係錐にも適用できる。[次数が分離する場合](papers/sections/ams-singleton-fibres.tex) と [直線上の連続列](papers/sections/ams-line-blocks.tex) を追加。全有理関数での有限停止は未決。
- **任意基底での標識比較**。[定理3.428](papers/sections/ams-marked-arbitrary.tex) は全 Morita 射を含む古典的 fppf スタックの同値。[定理3.429・系3.430](papers/sections/ams-grid-fibres.tex) は番号のない十二生成対象のファイバーの二項積から標識と CY 直線を復元し、大域表示の障害を決定。[命題3.434](papers/sections/ams-sign-flag.tex) は中央の向きを定数解二つと流線二本へ帰着する条件付きの式。
- **全方向の合成と積**。[定理3.435・例3.437](papers/sections/ams-flat-diagrams.tex) で三角形の一次項を指定できる条件と抽象的な反例を与え、[負巡回の積と対](papers/sections/ams-flat-pair.tex) と [鎖代表](papers/sections/ams-flat-pair-bar.tex) を比較。[定理3.446・系3.447](papers/sections/ams-absolute-cup.tex) は絶対杯積の差を二で消える原始三重テンソルの類に帰着。滑らかな相対曲線基底では整数上で二入力の比較が成立する。
- **小標数の高次積と障害計算**。[定理3.448](papers/sections/ams-hasse-support.tex) は四入力と六入力の式で Hasse 係数を直接読む。入力数2p以下での最小集合は標数2で四対象の9通り、標数3で六対象の12通り。[定理3.454](papers/sections/ams-mf-conormal.tex) は標数3の一例で全根基類の一次障害を記述する。
- **非完全基底と鏡写像**。[§§3.147–149](papers/sections/ams-tate-primitive-tc.tex) は標数 p の閉変数基底で二つの拡大と原始 TC 全次数を決定。混標数への拡張は未決。短稿では全ブロックが一文字なら[特別な変数の最小整冪](papers/sections/ams-singleton-rays.tex)を任意次元で有限判定し、[任意の対数の傾き](papers/sections/ams-singleton-limits.tex)を零か一に限定。
- **全方向の負巡回比較**。[定理3.423・系3.424](papers/sections/ams-flat-lift.tex) で全方向の一次作用と各辺のホモトピーを残して平坦な超接続と原始射影を構成。[定理3.425](papers/sections/ams-absolute-rees.tex) は普遍平滑族で絶対 de Rham の全基底形式に比較を延ばす。絶対巡回の標準濾過との同定は残る。[一導分の合成](papers/sections/ams-mixed-simplices.tex)、[逆と継続](papers/sections/ams-mixed-cylinder.tex)、[内部節点の照合](papers/sections/ams-oc-neck.tex)、[単体での比較](papers/sections/ams-oc-flags.tex) の仮定を区別する。
- **球面標識からの復元**。[定理3.396・系3.397](papers/sections/ams-lift-tree.tex) は十二個による生成と非連続十四個での中央の比較。[系3.751](papers/sections/ams-eleven-window.tex) で十三個に削減。[定理3.398](papers/sections/ams-spherical-grid.tex) は十二の球面対象の辺と積によるモジュライ同値。[定理3.400](papers/sections/ams-hasse-arity.tex) の標構付き Hasse 係数の必要十分な入力数は p≤37 で 2p、41 で 74、その後 86。[定理3.401](papers/sections/ams-hasse-square.tex) では標数二で四対象の四入力積十二項から直接読む。
- **整数上の継続と自己同値の像**。[§3.110](papers/sections/ams-mixed-higher.tex) の高次関手の接続ホモトピーと [§3.111](papers/sections/ams-oc-doubling.tex) の二重化を構成。[§3.112](papers/sections/ams-oc-transport.tex) の条件下で、指定した幾何的継続を十個の単位と一つの積分で検出する。[定理3.381](papers/sections/ams-root-twists.tex) は十二球面の反射の語で全ての根を実現。[定理3.382・系3.383](papers/sections/ams-oc-detector.tex) は族の自己同値の混合複体上の像を {±1} × O⁺(Λ_X) と決定し、指定した単位類での判定には十個が最小であることを示す。Λ_X は B 側の標識の張る部分に対応する。
- **完全化への降下**。[§3.115](papers/sections/ams-tate-descent.tex) は全素数で非完全な閉変数基底上の原始 cyclotomic 加群に二つの非分裂拡大を与え、第一の十成分の像を対数微分と同定する。[§3.131](papers/sections/ams-tate-kummer.tex) では中間基底の変更後に TC₁ の Kummer 類と同定し、基底の曖昧さを検出。[§3.132](papers/sections/ams-tate-finite-image.tex) では全素数、全ての法 pⁿ で TP と TC⁻ の偶数次の制限像を決定。
- **有限体での球面加群の入力**。[§3.116](papers/sections/ams-section-search.tex) は切断探索に上界を与え、[§3.117](papers/sections/ams-section-modules.tex) は標識付き極小模型から球面加群を構成。[§3.118](papers/sections/ams-three-sections.tex) では標数3の一成分で756本の切断と六つの差の切断の持上げを調べた。[§3.133](papers/sections/ams-section-mf.tex) は十八組の行列を構成し、一対象の二次障害を計算。六行列の高次障害は [§3.145](papers/sections/ams-mf-jets.tex) を参照。
- **短稿の追加結果**。[§3.119](papers/sections/ams-rational-slopes.tex) は固定した素数で最小整冪の付値の傾きとして零と一の間の全有理数を実現。[§3.120](papers/sections/ams-singleton-decision.tex) は二つの一文字ブロックでの有限判定と、一般の固定幅検査の限界を示す。[§3.134](papers/sections/ams-line-power.tex) は一次元の任意のブロック分けで有理関数の最小冪を有限判定。
- **五族の開閉写像**。[定理3.348](papers/sections/ams-oc-five.tex) は通常の OC の擬同型と対、通常の円板の解析と向きから、指定した整数係数の族で負巡回写像の接続と対を同時に得る。[正の挿入](papers/sections/ams-oc-insertion.tex)、[同じ積の継続](papers/sections/ams-oc-all-extension.tex)、[切れ目の頂点と出力合流](papers/sections/ams-oc-all-crossing.tex) を使い、点で二次、曲面で一次までの式から二十四列を決める。GS §§6–7 の定理を仮定しない。積を変更する場合は [§3.111](papers/sections/ams-oc-doubling.tex) の一出力の仮定を用いる。
- **中央の絶対符号**。[§3.99](papers/sections/ams-sign-eight.tex) は八対象の二十四項の比で最高外積を判定。継続に必要な中央のラベルは連続二十二個で十分で、[定理3.367](papers/sections/ams-sign-all-orders.tex) で連続二十一個の原点安定化では全入力で反転が残る。[§3.109](papers/sections/ams-sign-pearl.tex) は被覆と両立する実円錐曲線の計算。[最高点の cap](papers/sections/ams-cap-normalization.tex) は指定した座標で −1。[混合模型](papers/sections/ams-cap-mixed.tex) との向きの照合は定理3.632 を参照。
- **周期の規格化**。[定理3.352](papers/sections/ams-tate-scale.tex) は全素数で d=1。[Petrov–Vologodsky](papers/sections/ams-tate-pv.tex) と [Devalapurkar–Raksit](papers/sections/ams-tate-dr.tex) の射との一致は奇素数の完全体上の指定 K3 のスペクトルのホモトピー圏での主張。
- **球面加群からの復元**。[§3.103](papers/sections/ams-radical-modules.tex) は全係数側で σ≥3 なら六球面加群の同時持上げで超特異部分を非被約構造まで決める。[§3.104](papers/sections/ams-branch-rank.tex) は指定枝の階数を扱い、[§3.105](papers/sections/ams-module-jets.tex) は指定加群と演算の下で Artin 層の各有限次数を求める。[§3.102](papers/sections/ams-small-excess.tex) は標数3・7の過剰交叉の消滅範囲を与える。
- **短稿の負の閉路**。[§3.106](papers/sections/ams-carry-slope.tex) は閉路の平均重みと有限オートマトンから切断を整にする最小冪の付値の周期性を判定する十分条件を与える。[§3.107](papers/sections/ams-carry-half.tex) は二進の傾き 1/2 の例を全切断で解く。
- **混合複体と因子作用**。[§3.64](papers/sections/ams-mixed-lift.tex) は指定した負巡回比較を誘導する導来圏での一意性と、全素数での水平な一次持上げを与える。[§3.66](papers/sections/ams-cap-test.tex) は一つの方向の二度の cap 作用に閉変数の同定を帰着。[§3.67](papers/sections/ams-morse-divisor.tex) の別証は通常の円板理論を入力として区間族の相対正則性と貼り合わせを扱う。[§3.77](papers/sections/ams-cardy-ordinary.tex) には通常の対を得る別の区間族を示した。解析入力の独立監査は継続。
- **結晶 Frobenius**。[定理3.265](papers/sections/ams-crystalline-frobenius.tex) は十の反射と定数項から閉変数と指定鏡の p 進完備基底で、幾何側の原始行列 diag(p²,pI₁₀,1) を決定。系3.266 は持上げを変えた場合の式も与える。[§3.75](papers/sections/ams-nygaard.tex) で相対 Nygaard の各段を求めた。[§3.76](papers/sections/ams-cyclotomic.tex) で鏡を標数 p の完全環に引き戻した後の原始 TC⁻・TP の比較と絶対 THH の cyclotomic 加群としての分解を与えた。次数 −2 では整結晶作用、次数 0 の F/p には整除条件がある。
- **接続と鎖**。[§3.72](papers/sections/ams-pd-words.tex) は十二対象の語に分割冪で平行移動を構成。[§3.73](papers/sections/ams-pd-crystal.tex) はコホモロジーと収縮した鎖代表の p 進収束を扱う。[定理3.299](papers/sections/ams-oc-obstruction.tex) は原始部分の負巡回 OC の水平性を一つの一次係数の消滅に帰着し、水平な補正を構成する。[定理3.300](papers/sections/ams-oc-words.tex) は通常の OC・対・因子作用と十二標識を入力に、負巡回円板を使わず全二十四列で水平な比較を作る。[§3.82](papers/sections/ams-oc-scalar.tex) で誤って先頭を含む子を許した角領域を訂正し、正の微小角での通過数から三式を得た。[定理3.324](papers/sections/ams-oc-sublevel.tex) は準位集合での Morse 出力を使い、通常の円板の解析・向き、因子作用、巡回の対を仮定して未補正の計数と同定する。二節点の同時貼り合わせと [閉曲面への継続](papers/sections/ams-oc-surface.tex) は不要。[球面による別証](papers/sections/ams-oc-small.tex) は有限範囲の小摂動と二重化を扱う。
- **固定格子と交叉**。[§3.85](papers/sections/ams-cyclotomic-pairing.tex) は完全な標数 p の基底で射影直線により係数を規格化し、固定格子の対を求める。[§3.89](papers/sections/ams-tate-words.tex) は固定類の像を巡回語で計算し、法 p の半線型演算を完全化前の相対鎖へ降ろす。[§3.90](papers/sections/ams-tate-lift.tex) で指定した Witt 持上げを使い、[全24列で周期化と有限巡回群の Tate 構成](papers/sections/ams-tate-all.tex)を比較。[§3.84](papers/sections/ams-supersingular-special.tex) は全係数側の非被約超特異部分で直線束の同時持上げを線型化し、球面加群の一次障害と Euler 数から次元・長さを求める。
- **超特異層**。[定理3.276](papers/sections/ams-height-local.tex) は二十一係数側で全 p 倍係数のイデアルが六本で生成されることと完備局所形を与える。標数7の Artin 不変量5の例で横断長は16。[§3.91](papers/sections/ams-special-excess.tex) は一次障害の独立な枝で過剰法束を計算。奇素数で精密交叉類は3・7以外で零、3・7では9倍・7倍が零。[§3.92](papers/sections/ams-artin-fitting.tex) の Artin 不変量の Fitting 構造では同じ例で長さ13。
- **境界と局所変形**。[§§3.68–3.69](papers/sections/ams-siegel.tex) で整 Siegel 作用素の像、判別式の指数30と31の Fourier–Jacobi 係数を決定。[§3.71](papers/sections/ams-special.tex) は直線束に対応する球面対象の持上げを加群演算で検出し、指定した局所枝の方程式を形式 Brauer 群の乗法で与える。
- **十本の単純根**。[§3.63](papers/sections/ams-simple-walls.tex) で $K_+$ の自由基底を決めた。他の単純根変数を零にすると $x=t/(1+t)^2$、最低項で割った判別式は $1-4x$、正規化した重み252の形式は $1-t$ となる。全ての積指数の曲線計数による説明は残る。
- **原始階数12**。十二標識と境界の [整数行列と射影](papers/sections/ams-primitive.tex) は $K_0$ と円周作用の段階で定まる。[定理3.198](papers/sections/ams-hp-middle.tex) は全標数の濾過と対を原始 de Rham 部分に同定する。
- **平坦座標と Fourier 展開**。[定理3.221](papers/sections/ams-direct-tube.tex) は実球面の体積から飽和 Betti 格子と積分定数を決める。[命題3.223](papers/sections/ams-actual-gkz.tex) と [定理3.224・3.228](papers/sections/ams-flat-fourier.tex) は閉鏡写像の向きを訂正し、Hochschild での因子作用と対から CY 規格化と Fourier 展開を得る。係数を平坦座標で書くときは GHHPS v3 (1–3) の逆代入を使う。先頭符号を含む $q_p=\psi_p(0)r_p$ で評価する。系3.229 は判別式の先頭から平方1240の Weyl ベクトルを得る。
- **高さ層**。[§3.53](papers/sections/ams-height-exceptional.tex) では $H_{30}$ 豊富な標識付き K3 の標数2の高さは正確に 1–6。標数7の無限高さの平滑例と、標数3・5の二例の Artin 不変量 3 を得た。[定理3.252・系3.253](papers/sections/ams-height-rank.tex) で微分の階数を全標数で決定し、標数7の例で Artin 不変量5を得た。
- **接続と周期**。[定理3.193](papers/sections/ams-integral-cyclic.tex) は整係数で負巡回 open–closed を比較する。Ganatra–Sheridan の接続定理を入力に、[§3.47](papers/sections/ams-cyclic-periods.tex) は積の微分から同じ原始部分と整数平行移動格子を回収し、順序付き周期と $p$ 曲率を計算する。[定理3.213・系3.214](papers/sections/ams-horizontal.tex) で普遍族の接続の差を消し、整数上の共通鎖模型を構成した。[角領域の監査](papers/sections/ams-angular-faces.tex) は GS v1 の添字と符号、閉包の修正候補を与える。全退化層の貼り合わせは未検証。
- **全素数の高さ**。[§3.48](papers/sections/ams-formal-brauer.tex) では指定 Novikov 開集合の形式 Brauer 群に周期で規格化した整乗法座標を与える。この開集合では全て ordinary。[§3.49](papers/sections/ams-categorical-arithmetic.tex) と [§3.50](papers/sections/ams-height-strata.tex) は一般の標識付き族で有限な合成から方程式を復元して高さを六係数で判定する。標数 2・3・5・7 の各有限高さと標数 3・5・7 の無限高さを計算した。鏡の完全な標数 p の基底での TC⁻・TP の同定を、超特異点へ延長したものではない。

## Cloud Codexで始める

[CODEX.md](CODEX.md) に環境設定、短い確認コマンド、公表主稿の検査手順を用意した。研究の正本はmainであり、会話履歴を再開の前提としない。

```bash
bash scripts/setup_codex.sh
bash scripts/setup_codex.sh --check
.venv/bin/python scripts/verify_e12_hh_sectors.py --check certificates/ams_hh_sectors.json
.venv/bin/python scripts/verify_e12_central_mf.py
.venv/bin/python scripts/verify_e12_weighted_trace.py
.venv/bin/python scripts/verify_e12_integral_mckay.py
.venv/bin/python scripts/verify_e12_marked_reconstruction.py
latexmk -norc -r .latexmkrc papers/e12-arithmetic.tex
latexmk -norc -r .latexmkrc papers/e12-research-volume.tex papers/mirror-map-integrality.tex
latexmk -norc -r .latexmkrc papers/arithmetic-hms.tex
.venv/bin/python scripts/verify_publication.py
```

セットアップは `.venv` の固定Python依存と必要なLuaLaTeX環境を準備する。CloudのInstall script（旧画面ではSetup script）から明示的に実行する。リポジトリの更新とCloud環境の作成・公開は別の操作である。

## 既存成果の位置付け

全21係数・任意Noether基底の十二MF、weighted Proj stack、境界解消Yのperfect圏の比較と、原始proper/right CY類の保存を現行原稿で証明している。固定したYの最大平滑開集合は `D(F504)` で、その上では原始smooth/left CY類も構成済み。全Artinの形式groupoid比較、整数Hochschild接複体、中心慣性を第一目標の入力とする。非形式のモジュライ分類と、Fukaya側の相対生成性にはそれぞれ別の論証を用いる。

全Z整Hodge/Fourier環・原始determinant形式・SOの法4記述、標数7の正規化差と導手、楕円境界像、A6不変式とBPGL7/BPU(7)への応用は、公表価値のある現行成果として保持する。詳細は以下の結果表と原稿を参照する。巨大な全混合環最小表示・一般素数への拡張を、第一目標の必要条件にはしない。

## 現在の内容

[総合研究稿](papers/e12-research-volume.tex) は日本語の公開研究草稿。全Zで、full Γ=O⁺(2U⊥E8(-1))の幾何学的整保型形式環は、自明characterでR_Z^W=S_Z^Gとなる。有限生成・有限表示・正規・平坦であり、十一seedの42飽和として厳密に記述できる。二つのcharacterの直和環はR_Z^W[τ252]/(τ252²−F504)、τ252=s252/(4·3²⁰)、F504=−Δ504/(16·3³⁹)。両characterとも、Betti表示で(2πi)vという原始frameを用いた通常のFourier整数環に一致する。先頭係数一の既知のΦ252はτ252と符号を除いて一致する。SOの全整数環はC_char=R_Z^W⊕R_Z^Wτの正規化で、B_SO={(a+bτ)/2 : a,b∈R_Z^W, a²−Fb²∈4R_Z^W}。k<252では二つの環は一致し、k=252の差は0またはF2であるが、その成否は未決定。B=Z[1/6]へ移ると従来のRとR[s252]/(s252²+3Δ504)を回収する。Hermite相互律により正規化差を全f次数・全保型重みで決定し、残余因子の消滅、正規化の二元添加、導手の完全な有限商、全Veroneseとcoarse Projの正規性を証明した。全根合流によるtransfer評価とその核・判別式作用も全次数で決定した。

四次式のα7不変式環Kは最小30生成元・最小328関係、全transfer代数Tは最小31生成元・最小358関係を持つ。最大関係重みは484・494。Kの五変数部分環上の最小自由分解は階数30,7,1、頂点の深さはKが3、Tが2である。全混合環Rは30868留数候補・重み608以下で生成され、A83=Rとなる。pure-gは最小105生成元、その正規化C_gは最小65生成元を持ち、どちらも最高生成根次数55・保型重み330は最適。全関係の必要最大根次数も両環で正確に110・保型重み660である。全係数と最小関係本数は残り、pure-gの関係数下界324、全RのN生成元表示の下界N+214（特に436）を得た。

pure-gの六パラメータ環P=k[H1,…,H6]上の最小自由分解を決定した。A_gのBetti数は **(170,42,22,7,1)**、正規化C_gでは **(166,32,12,2)**。七局所の整環R^g_Vも同じBetti数・次数分布の最小P_V自由分解を持つ。第一P関係は最小42本・最高根次数68であり、全次数付きBetti多項式とreg(A_g)=reg(C_g)=−21を証明した。判別式切断のBuchsbaum構造による証明に加え、A_gの全四微分を係数付きで計算し、全代入・合成・最小性・核のHilbert級数を検査した。整パラメータ商はZ_(7)^144⊕(Z/7)^26で、全26因子の指数は1。正の整Koszul homologyの次元は16,6,1となる。 整分解の最後の微分は、適切な次数付き基底で(H5,H4,H3,H2,H1,7,0)ᵀと明示できる。整分解の他の微分係数は未計算である。

全混合環の群コホモロジーは十二周期で、ρ_j=j mod6、𝓑=A/f=T/τを用いるとH^(2j−1)=M(-42ρ_(j−1))、H^(2j)=𝓑(-42ρ_j)（ρ_j≠0）、H^(12j)=Tとなる。shiftは保型重みで、Δ-torsionは12の倍数にだけ残る。Zの全点でh=dim O_(Z,z)とすると、(dim,depth)はRが(10+h,2+h)、Aが(9+h,1+h)、正規化Cが(9+h,2+h)。三環の非Cohen–Macaulay部分は正確にZで、閉点の深さはR,Cが4、Aが3である。導手f⊂Aと逆像J⊂Rの最小生成数は、e=dim_F7 Q(A)≥222に対してμ_A(f)=e−1、μ_R(J)=e。pure-gの同じ導手はA_g上104元、C_g上64元で最小生成される。全Rの最小生成元数、全関係の係数・最小本数、最小停止段数は未決定である。

| 結果 | 状態・所在 |
| --- | --- |
| 原始標構を固定した整族HMS | 積分traceと Ω/τ_GP の対応。共通の次数付き球面を保つ指定の幾何的継続について補正の選択は共通。定理3.192、式 (3.66) |
| 整数上の周期と符号 | 順序付き定数項の射が基本周期の直和因子を与える。原点安定化の最高外積係数 +1 の射は層の側で −ξ_F に移り、奇数シフトによりtraceは +1。中央の二入力の円板で相対符号を判定。§§3.42–3.43 |
| 補助因子系とLiouville領域の変更 | 同じ対と錐での二重化と局所Moser移送は中央の対象の同型類上で経路によらない。共通の次数付き球面がある場合に四十二のliftの条件を検証。§3.41 |
| 継続と標識の復元 | 中央の二十一のliftから普遍拡大と周期性で十二標識を復元。二つの比較の十三係数の比は一意な格子指標となる。比較の差は恒等か楕円反転で、共通の原始CY標構に揃えたときの二同型は三重交叉で整合する。§§3.37–3.38 |
| 全四十二のliftを保つ継続（§3.99 で連続二十二に削減） | 重み1,6,14,21の四次積から、第一対象の自己Homの次数二への作用が中央で恒等だと分かる。局所化前の整数環で反転を除外。独立に定義した積分traceの相対符号は中央の整数生成元一つで判定できる。§3.39 |
| 複数の錐での同時構成 | 元の辺の隣接十五組の支持条件から非単体的な壁でも同じ最低単項式を得る。有限個のamb-nice錐の和から共通の比較を制限する。二つの四角形が現れる壁を含む例も記載。§3.40 |
| 完備モノイド環上の整族HMS | 鏡写像と幾何データを固定し、A⁺=Z[[NE_A]] の D(F504(W)) 上で Perf 𝓕_A ≃ Perf(Y_A)。十三方向の係数の単射で二つのスカラー等式を検出し、共通基底上で生成性を証明。全素数を残し、正の係数変更で増える対象にも適用。thm:ams-monoid-hms、§3.36 |
| 明示的Novikov基底・全標数の平滑性 | 同一MPCS錐内の一変数および多変数。混標数の付値でも積の項を検出して特異点を除外。F504 の初期項は (G₀⋯G₆D₀E₀H₀)²、例の一変数では次数4346・係数1。十方向の対数微分の行列式は単元。§§3.32–3.33 |
| 相対生成性とCY標構 | GHHPSの指定部分圏から、Mukai対と整数Cardyホモトピー、有限bar分解を通じて全相対圏を生成。形式トーラス上の水平な周期で積分traceの倍率を ±1/τ_GP と決定。thm:ams-integral-family-hms、prop:ams-novikov-cy-normalization、§§3.34–3.35 |
| 全平滑開集合のM標識と相対豊富類 | D(F504)上の任意Noether基底で境界十曲線が原始M=U⊥E8(-1)標識を与える。H_n=nO+(2n+1)F−ρ（n≥30）は原始相対豊富、H_n²=2n(n+1)−620。境界曲線と種数一ファイブレーションはPicard標識から復元できる。thm:marked-boundary-ample / cor:marked-boundary-recovery。追加内部RDP解消には同じ豊富性を主張しない。 |
| 幾何側の非形式・全整数の同値 | 全スキームの fppf site上で [D(F504)/(G⋊Gm)]≃P_(M,H30)、Hodge標構付きでは [D(F504)/G]≃P_(M,H30)^ω。既存の開埋込みに全標数の幾何学的点の実現を加え、非被約・混標数基底も含む同値を得る。cor:marked-k3-integral-equivalence。標構忘却は2-cartesian。 |
| 豊富標識からの全標数の係数復元 | 十境界曲線・唯一の可約II*ファイバーからquasi-ellipticを除外。一般Weierstrass係数の局所Tate形を有限jetで大域化し、次数(1,2,3,4,7)と七次先頭係数非零を得る。根抽出なしで21係数族へ移し、全幾何学的点を実現。lem:marked-no-quasi-elliptic / lem:marked-global-tate-normal-form / thm:marked-k3-geometric-surjectivity。 |
| 十二B標識からの内在的な全正列 | 全係数でHomは次数0・2に集中する。次数零の道代数Bからの自然な関手、固定境界加群U_r[-1]、二重fiberのseed、基底を選ばない普遍拡大により全M_rと隣接w射を構成する。任意Noether基底変換に両立。lem:marked-twelve-hom-all-bases / thm:marked-twelve-flag-reconstruction。 |
| 十二標識付き全Morita射の復元 | 十二B標識付き同値の自然同型類とw固定の次数付き座標同型が全単射。全twistの通常Hom上の比較を、負Hom消滅・自由余完備化・導来局所化で全関手へ一意に延長する。標識と可換する二同型は一意。thm:marked-twelve-morita-full-faithfulness。対象の実現は下の独立した正規形と結ぶ。 |
| 全可換環上の実MF移送と最小正規形 | 各cohomological degreeの有限補助重みによりHPL逆元は有限和となり、任意係数の実MF複体へ移送できる。中央接比較を用いるarity帰納で、指定binary積を持つ全最小構造は21係数族とf1=idで同型。lem:marked-degreewise-polynomial-transfer / thm:marked-global-minimal-normal-form。一様有限arityや任意形式級数の評価は主張しない。 |
| 内在的proper圏の全対象と全CY類の実現 | right CY双対性でbinary代数をB⊕B∨[−2]と同定し、射影cohomologyの最小模型と全係数正規形から実現する。全cyclic汎関数の一意性と正トーラス補正で指定CY類を保存する。prop:marked-intrinsic-proper-realization。strict cyclic最小模型を仮定しない。 |
| 内在的proper/smoothモジュライの商表示 | 全スキームの fppf site上でD_B^fr≃[S/G]、D_B^line≃[S/(G⋊Gm)]。圏がsmoothであることとF504が単元であることは同値で、C_BはS_smへの制限。thm:marked-intrinsic-moduli-equivalence / lem:marked-categorical-smooth-discriminant。基底変換・降下・全Morita射・原始CY類を含む古典的同値。全整数上滑らかな有限型Artin商の制限となり、相対次元は標構版11・直線版10。全基底への延長は thm:ams-arbitrary-marked。非切断の derived moduli は別。 |
| 43項の通常Homと11項の厚い生成 | 43個の連続対象の通常Homと合成から次数42の関係を復元し、42以下ではこの情報だけでは不足する。一方、全Morita同値が42対象を保てば、座標Koszul立方体で43番目と全twistへ延長できる。thm:marked-finite-graded-reconstruction / prop:marked-window-length-sharp / thm:marked-finite-morita-rigidity。直和因子を許すと11項が厚い生成の一様な最小長であり、同値の判定には十分（thm:ams-eleven-window / prop:ams-eleven-sharp）。 |
| 標数3の非被約基底における障害 | F3[ε]/(ε²)上のf=z²−y³−y−x⁷とf+εx⁴はy↦y+εx⁴で一般Weierstrass模型が同型になるが、この同型は境界の極の濾過を保存しない。特別ファイバーを恒等で標識した一次変形はM標識付きでは非同型。ex:marked-nilpotent-weierstrass。単なるWeierstrass模型の同型判定では足りない。 |
| 全Zの幾何的整環・有限生成 | 自明characterはR_Z^W=S_Z^G。整周期比較を先に示し、λ²⁰⁴⁸≅ω_KS²と最小コンパクト化から有限生成・有限表示を得る。Noether性の循環はない、§9,11 |
| 全Zの両character直和 | R_Z^W[τ252]/(τ252²−F504)、τ252=s252/(4·3²⁰)、F504=−Δ504/(16·3³⁹)。全素数でprimitive。両characterのFourier整数格子とも一致、§11 |
| 原始cusp・Fourier整数格子・Borcherds積 | 指数格子U⊥E8(-1)、代数的frameのBetti表示(2πi)v。全素数でmin Fourier付値＝垂直付値＝係数Gauss付値。一つの最大levelのcuspで全成分を検出。τ252は先頭係数一のΦ252と符号を除いて一致、§11 |
| SO全整数環の正規化・法4記述 | C_charの有限正規化B_SO、2B_SO⊂C_char、B_SO={(a+bτ)/2 : a²−Fb²∈4R}。各重みの差は法二の導手。k<252では零、k=252では0またはF2、284以上の全ての偶数重みで非零、§§11.13–18 |
| 標数二のdeterminant平方根 | Δ̄_W=E(x²)+xO(x²)、J=Res1,3(A1,A3)に対しsqrt(F̄)=Res6,6(E,O)/J^12。特殊係数環では不変多項式に延長する。絶対既約。R252/2への持上げは未決定、法4障害は零、§§11.14–15 |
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
| 算術HMSの既知定理とsmall Hodge比較 | GHHPSの整形式mirror mapと、lcm=6による標数≠2,3（7を含む）のNovikov体上stack版HMS。平坦座標からの代入は定理3.224で方向と符号を指定。本稿のweighted Proj stack上の相対生成性は別途証明した。境界解消schemeとの全族比較は別途証明した。相対圏の整族HMSは上記の範囲で証明。全整数VSHSは未完、§3 |
| 整保型形式の忠実なmirror評価 | 非次数付き核(C4−1)、商はZ平坦。重み付き評価は全Zで単射、Ω/τ_GPへの変更後も整かつ単射。Z[1/42]では商が十変数多項式環。周期規格化後の原始 K3 Fourier との一致は定理3.228。任意の基底変換後の単射性・像の全表示は未証明 |
| 普遍楕円境界の全整数像 | 自然なres_ellの像はB0⊕c6(c4,5Δ,Δ²)B0、B0=Z[c4,Δ]。余核はgraded Z加群としてZ{6}⊕(Z/5){18}で、Δ[c6]=[c6Δ]は非零。全5生成元に明示的持上げ。正規化は全楕円整数環、導手(c4,5Δ,Δ²)、Proj=P¹_Z。原始平面の整 Siegel 作用素と同定、§3.68 |
| 楕円境界像の最小完全表示と深さ | 五生成元c4,Δ,c4c6,5c6Δ,c6Δ²・九関係を決定。九関係は標数5の算術的頂点で最小。非分解商はZ{4,10,12,18}⊕(Z/5){30}。非CM locusは頂点Spec Z。次元3の算術的閉頂点の深さはp≠5で2、p5で1。次元2の特殊ファイバー頂点では1／0で、p5に平方零の埋め込まれた点がある。全Rの完全表示とは別の境界像の定理、§3 |
| E12中心の全負内部次数Hochschild複体 | 幾何重みwは内部−2w。整Serre周期・全冪trace・Smith形により全負内部次数を決定。HH²は自由11方向と2/3/7捩れ6/3/1方向で、係数側の全接方向と抽象的に一致。自由11重みにはHH³も存在。自然な接比較は全Zで同型（別の切断加群による証明）、古典的形式gauge比較は別の定理で証明、§3 |
| 標識MF族と整数上の一次比較射 | 普遍21係数族上の十二個のrank16対象、中央Homと積、strict dg formality、係数接複体からHochschild複体への明示的chain mapを構成。重み6ではdγ=7κ。全自由・捩れ接成分の単元性を証明済み、§3 |
| 全座標群のstrictなdg持上げ・降下 | Tσ=1+Qσε0による全Gの持上げ、両順序のcocycleと一次化id−tγを保持。x0↦s x0と第四exterior generatorのs倍によるS_sを加え、全係数族のdg模型はG⋊Gmに厳密降下する。最小模型上ではhomotopy類上の同変比較関手を得る。raw gauge上のstrict群作用や中央の番号を固定しない継続の一意性は別問題である、§3 |
| 重み6の長方形部分圏での検出障害 | 十二頂点の真の長方形I×Jでは、内部−12のHH²は任意の可換基底環で零。整数Serre周期と有限初期値から全二項模型を決定した。全十二対象でのκは非零と証明、両軸の全添字を含む非長方形への制限は未決定、§3 |
| 自然な接比較と全Artin形式groupoid | 全42 twist・切断加群の全Hom・graded/filtered環復元から、自然整数接擬同型と全Artin局所Z基底でのhomotopy gauge groupoid同値を証明。正係数s作用でr_sはB上1・DB[-2]上s⁻¹。全単元sを許すf1=r_sのscaled groupoidとも同値であり、復元のx0固定スカラーはt=s⁻¹。thm:ams-artin-groupoid-equivalence / thm:ams-scaled-artin-groupoid。標識付きの非形式分類は定理3.428を参照。非切断derived moduliは未完。 |
| 中心慣性と有限arity | 中心の標数2/3/7の慣性群の長さは512/81/7、高さは2/2/1。標数2・3では非可換だがLie代数は可換、標数7はα7。他の標数は自明。m^N=0のArtin基底ではarity≤84(N−1)+2の代表を選べる。prop:ams-central-wild-stabilizers / cor:ams-finite-arity-artin。上界の最適性は未主張。 |
| 全係数族の相対perfect window | 任意可換基底と任意21係数についてPerf C(W)≃Perf X_W、X_Wはweighted Proj stack。O(1),…,O(42)が生成し、切断加群windowと有限Čech模型によってdg Morita同値・任意の導来基底変換を証明。thm:ams-relative-perfect-window、任意基底は thm:ams-arbitrary-perf。全Dsgや未解消coarseの圏への拡張ではない。境界解消との比較は別定理による。 |
| 原始adjunction・Serre trace・標構 | Čech逆単項式の係数一の対から原始生成元ξ_Wと∫ξ_W=1を得る。binary trace τの対はunimodular。形式的最小模型の幾何Serre traceはu(c)τで、完全性・Gm同変性・正重みから中央符号を合わせてu(c)=1。prop:ams-primitive-serre-trace / cor:ams-binary-trace-framing。全族のproper/right cyclic enhancementは下記で構成した。 |
| 全係数族の原始right Calabi–Yau構造 | 任意Noether基底・全21係数でθ:HH_D(Perf X_W)_(hS¹)→D[−2]を構成。affineのcyclic-bar乗法augmentationをcoherentに降下し、原始Čech積分へ合成する。非退化性は既存のSerre pairingから従い、任意の導来基底変換と両立。thm:ams-integral-right-cy。HKR分解・巡回群の平均化・標数零の退化定理は使用しない。 |
| 原始cyclic classの同変性と標構 | θはG作用で保存され、共変なtrace直線のGm characterは+1。scaled formal groupoidで指定したθの類を保存する射はs=1に限られ、G-only groupoidを得る。prop:ams-cyclic-trace-character / cor:ams-cyclic-framed-formal-comparison。保存homotopyを射の追加データとはしない。原始traceを固定したright CY類の一意性と、平滑開集合上のsmooth/left構造は下記で証明した。strictly cyclic最小模型、原始Betti格子・Frobeniusは未構成。 |
| Artin基底のcyclic functionalの有限支持 | m_D^N=0の係数族のhomogeneous最小模型で、normalized cyclic chains C_HH[u⁻¹]上の代表を、bar length nが偶数、2r≤n、n+2r≤84(N−1)に支持させられる（rはu⁻ʳの指数）。従ってr≤21(N−1)。cor:ams-finite-cyclic-artin。代表の存在上界であり、任意代表の自動打切り・最適性は未主張。原始right CY類の一意性は独立の証明による。 |
| 全整数の境界解消と相対Morita同値 | μ2・μ3・μ7の重み(1,−1)商への強いétale chartから、全21係数で平坦・射影的な境界解消Yを構成。Perf X_W≃Perf Yは構造層・原始H²(O)を保存し、任意の導来基底変換と両立。thm:ams-boundary-resolution-morita。内部特異点の追加解消は含まない。 |
| 原始right CY類の保存と一意性 | scheme YのHH≤2かつH²HH≃H²(O)とordinary cyclic filtrationにより、全degree-two functional類はD·θ、非退化類はD×·θ。原始traceを固定したliftは全係数で一意で、Morita比較が全S¹不変類を保存する。lem:ams-top-cyclic-uniqueness / prop:ams-proper-surface-cyclic-uniqueness / cor:ams-mckay-cyclic-preservation。strict cyclic模型の存在とは区別する。 |
| 平滑K3開集合の原始smooth/left CY類 | D(F504)上の任意Noether基底でHHの振幅は[−2,2]、下端はH⁰(ω)。原始二形式は一意なnegative-cyclic liftを持ち、非退化left 2-CY構造を定める。smooth/proper双対性によるright構造は既存の原始traceに一致する。thm:boundary-smooth-left-cy。指定された類は任意Noether基底変換と両立するが、negative-cyclic複体全体の基底変換同型は主張しない。 |
| 正確なK3平滑開集合と臨界判別因子 | Q=A[x,y,z]/(f,f_x,f_y,f_z)は32単項式でA上有限生成され、Z上の20変数多項式環となる。Spec Qは原始既約臨界因子の正規化で、δcrit=±F504。固定境界解消の最大平滑開集合はD(F504)。prop:ams-maximal-smooth-open / prop:ams-critical-discriminant-normalization。標数二の平方化と追加RDPの解消後にK3となる範囲を区別し、正規化と特殊化の可換性を仮定しない。 |
| 全affine Tjurina長さの鋭い上界 | 全特異点のTjurina代数の合計次元は標数2/3/7で24/18/14、それ以外で12以下。各上界を中心z²−y³−x⁷で達成。cor:ams-total-tjurina-bounds。32は普遍A加群の生成元数であり、自由階数や最小生成数ではない。 |

全混合環の生成定理は、巨大な標数7の関係核I7を計算する前に得られる。30868は添字付き候補族の個数であり、最小生成元数ではない。重み608とA83=Rは上界である。trace源による30926候補・644/88も独立な方法として保持する。K/Tの437/467関係は完全な入力表示であり、その最小化が328/358関係である。pure-gの211局所関係は根次数24以下の完全窓である。全関係次数110は構造証明による最適上界であり、全係数の計算ではない。正規化65元とその全係数は指定済みだが、R^g・C_g双方の全関係係数と最小関係本数は未計算。pure-gの24式は一根係数環のHilbertイデアルであってR^gの定義関係ではない。315加群生成元、313有限候補、最小105代数生成元も区別する。

pure-gは既存のA6根格子のWeyl不変式・PGL7 adjoint quotient・BPU7のtorsion-freeコホモロジーに対応する。中心化、分母消去、多重対称式・tilting加群・Gröbner基底・消去次数の既知の一般原理を新しい結果とはしない。具体的な整環比較・生成族・計算の網羅的新規性確認は未完。詳細と次の着手点は [研究方針](00_research_plan.md)・[研究ノート](01_research_notes.md) を参照する。

Kは代数閉包後に長さ5の単一Jordan blockの線形α7商となる。terminal性・非Cohen–Macaulay性は[Posva–Yasuda（付録L. Rösler）](https://arxiv.org/abs/2603.07152v2)、factorial性は[Tonini–Yasuda](https://arxiv.org/abs/1803.09558)、固定直線の一般点の深さ2は[Posva](https://arxiv.org/abs/2311.16694v5)の既知結果に含まれる。本稿の最小328関係・具体的最小自由分解・頂点深さ3とは区別する。定理番号と適用条件は研究ノートに記載し、網羅的な新規性確認は未完である。

## 現行原稿の論理・組版確認

先行性比較の反映時（2026-12-13）の重点確認は、鏡写像の中心証明と二つの適用、v0.49 の任意基底の Perf 比較・境界切断環・条件付き符号・杯積と Hasse・高次障害の主要段階である。これらの全依存証明を独立に検証したわけではない。計算は `mirror_integrality` の `test_two_blocks()`・`test_cusp()`、`hasse_support` の全実行、`binary_height` の六段の合同、`cup_hasse`・`absolute_koszul` を実行して通過した。後二者の有限計算だけで幾何的障害の同定が保証されるわけではない。新規引用の共有先と差分も確認した。先行性比較時に日本語 TeX の不足で停止した組版は、別の作業用環境で同じ並行変更を取り込んだ v0.50 の両稿について完了した。全既存検算の再実行、形式証明、包括的査読はこの評価では行っていない。

補題3.132 の自然変換の持上げを双加群の bar 分解で、命題3.147 の trace を普遍多項式環の単元で点検した。曲率のある補助単位の処理を §3.44 で修正した。GS v1 の (31) に $u$ 因子が必要で、(29)–(34) をそのまま加えて接続定理を導くことはできない。定理3.193 の接続部分の最初の証明は同文献の Theorem 7.10 を外部入力とする。定理3.324 にはこの入力が不要である。定理3.348 ではさらに通常の対から巡回の対も導いた。命題3.172 の規格化には (29),(30) の通常の語の零次部分を用いる定理3.224 の別証がある。窓と境界 McKay、Antieau の二倍速の濾過、Vlasenko の素数冪合同、Zhang の共変結晶の適用範囲と先行性を総合研究稿・ノートに記した。

鏡写像については mirror_cartier と mirror_integrality の二本を実行した。前者は六素数の Cartier 合同を次数55まで検算し、E12 の十三成分は変換後の次数8まで確認した。負指数を含む 1,161 項があり、非整な対数係数は88個、指数化後の非零・非定数係数は 1,155 個で全て整数。三ブロックの反例は次数14まで検算した。後者は二ブロックの定数項と階乗式を一変数の次数16まで照合し、Weyl ベクトルと単純根に沿う十通り各三点で、整数の終結式を用いて判別式の比を法101で確認した。既存の mirror_boundary も通過した。

次の5本では、補助重みの窓と実評価の行列式、八個の各一個削除、十二反射と九元の125,970通り、標数3での切断と28次までの持上げ、最小冪の分数の傾きの例を検査する。加群行列自体は下記 section_mf で扱う。向き線の貼合せと一般配置の停止判定は含まない。

```bash
.venv/bin/python -B scripts/verify_e12_sign_all_orders.py
.venv/bin/python -B scripts/verify_e12_sign_proper.py
.venv/bin/python -B scripts/verify_e12_root_twists.py
.venv/bin/python -B scripts/verify_e12_section_modules.py
.venv/bin/python -B scripts/verify_e12_rational_slopes.py
```

探索を区切るまでに Python 161本と C++ 3本の有限検算が通過した。全件の再実行を通常手順にしない。局所課題に対応する追加検算は符号、五・六文字、整数座標と高さ、ツイスト、制限像を調べるもの。必要なものだけ選ぶ。

~~~bash
.venv/bin/python -B scripts/verify_e12_action_incidence.py
.venv/bin/python -B scripts/verify_e12_higgs_five_edges.py
.venv/bin/python -B scripts/verify_e12_higgs_six_auxiliary.py
.venv/bin/python -B scripts/verify_e12_koszul_witt.py
.venv/bin/python -B scripts/verify_e12_third_four.py
.venv/bin/python -B scripts/verify_e12_ten_global.py
.venv/bin/python -B scripts/verify_e12_so_arc.py
c++ -std=c++17 -O3 scripts/verify_e12_higgs_six_coordinates.cpp -o build/check-six
build/check-six
~~~

続く8本は周期と形式群、素数冪の再帰、二標点の継続、五・六文字、位数七の二点、ツイストの冪、五変数での持上げを検査する。

~~~bash
.venv/bin/python -B scripts/verify_e12_cyclic_suspension.py
.venv/bin/python -B scripts/verify_e12_cyclic_typical.py
.venv/bin/python -B scripts/verify_e12_action_continuation.py
.venv/bin/python -B scripts/verify_e12_higgs_five_vanish.py
.venv/bin/python -B scripts/verify_e12_higgs_six_determinant.py
.venv/bin/python -B scripts/verify_e12_third_axis.py
.venv/bin/python -B scripts/verify_e12_ten_square.py
.venv/bin/python -B scripts/verify_e12_so_hyperplane.py
~~~

続く7本は第二係数と延長分子、作用と単位、直交補、二捩れ、第三係数、SO の持上げを検査する。

~~~bash
.venv/bin/python -B scripts/verify_e12_cyclic_second.py
.venv/bin/python -B scripts/verify_e12_action_unit.py
.venv/bin/python -B scripts/verify_e12_ten_orthogonal.py
.venv/bin/python -B scripts/verify_e12_higgs_six_two.py
.venv/bin/python -B scripts/verify_e12_higgs_five_pairs.py
.venv/bin/python -B scripts/verify_e12_third_septic.py
.venv/bin/python -B scripts/verify_e12_so_transfer.py
~~~

続く8本は負巡回延長と Hasse、二出力の接合、十一項、六・五文字、標数三の高さ、SO の完備切片を検査する。

~~~bash
.venv/bin/python -B scripts/verify_e12_cyclic_numerator.py
.venv/bin/python -B scripts/verify_e12_cardy_neck.py
.venv/bin/python -B scripts/verify_e12_eleven_window.py
.venv/bin/python -B scripts/verify_e12_higgs_six_invariance.py
.venv/bin/python -B scripts/verify_e12_higgs_six_three.py
.venv/bin/python -B scripts/verify_e12_higgs_five_six.py
.venv/bin/python -B scripts/verify_e12_sixth_ternary.py
.venv/bin/python -B scripts/verify_e12_so_short.py
~~~

続く7本は節点での分割冪の再帰、円周作用、五文字の差と消去、幾何点の高さ、根の交叉、十二節点での向きを検査する。

~~~bash
.venv/bin/python -B scripts/verify_e12_cyclic_pole.py
.venv/bin/python -B scripts/verify_e12_cap_circle.py
.venv/bin/python -B scripts/verify_e12_higgs_five_change.py
.venv/bin/python -B scripts/verify_e12_higgs_five_zero.py
.venv/bin/python -B scripts/verify_e12_height_arity.py
.venv/bin/python -B scripts/verify_e12_root_exceptional.py
.venv/bin/python -B scripts/verify_e12_so_nodal.py
~~~

続く7本は通常端と合成の符号、五文字の直線と幾何的な検出式、計量と原始接続の四例、第二係数の根、複数点の変形、SO の持上げを調べる。有限検算の範囲には解析的な接合そのもの、任意の族での円板計数、全ての高次鎖比較は含まない。

~~~bash
.venv/bin/python -B scripts/verify_e12_cap_transport.py
.venv/bin/python -B scripts/verify_e12_higgs_five_line.py
.venv/bin/python -B scripts/verify_e12_higgs_five_hasse.py
.venv/bin/python -B scripts/verify_e12_metric_connection.py
.venv/bin/python -B scripts/verify_e12_second_projection.py
.venv/bin/python -B scripts/verify_e12_root_several.py
.venv/bin/python -B scripts/verify_e12_so_components.py
~~~

次の9本は曲率の反復と積の代数模型、五文字の巡回商と法四の検出、番号、正方形の分裂、第二係数、根の配置と標数三での実現、SO の切断を調べる。円板計数の解析や全接続の独立計算を含まない。

~~~bash
.venv/bin/python -B scripts/verify_e12_curvature_height.py
.venv/bin/python -B scripts/verify_e12_higgs_five_cyclic.py
.venv/bin/python -B scripts/verify_e12_sphere_four_residual.py
.venv/bin/python -B scripts/verify_e12_pants_reindex.py
.venv/bin/python -B scripts/verify_e12_hasse_split.py
.venv/bin/python -B scripts/verify_e12_hasse_second.py
.venv/bin/python -B scripts/verify_e12_root_arrangement.py
.venv/bin/python -B scripts/verify_e12_root_ten.py
.venv/bin/python -B scripts/verify_e12_so_slices.py
~~~

次の9本は球面上の格子、八項の式と最小性、四入力障害の値、二方向での積、符号、第三係数、節点、向き被覆を調べる。

~~~bash
.venv/bin/python -B scripts/verify_e12_sphere_lattice.py
.venv/bin/python -B scripts/verify_e12_higgs_four_eight.py
.venv/bin/python -B scripts/verify_e12_higgs_four_minimum.py
.venv/bin/python -B scripts/verify_e12_sphere_epsilon.py
.venv/bin/python -B scripts/verify_e12_rees_two_directions.py
.venv/bin/python -B scripts/verify_e12_mixed_absolute.py
.venv/bin/python -B scripts/verify_e12_hasse_fortysix.py
.venv/bin/python -B scripts/verify_e12_node_kernel.py
.venv/bin/python -B scripts/verify_e12_so_orientation.py
~~~

次の8本は、四入力の恒等式、退化の球面の格子遷移、双曲加群上の二階微分と曲率の式、被覆での次数、標数三の定数と標数五の台、原始射影と反射積、SO の導手を検査する。

~~~bash
.venv/bin/python -B scripts/verify_e12_higgs_four_term.py
.venv/bin/python -B scripts/verify_e12_higgs_four_sphere.py
.venv/bin/python -B scripts/verify_e12_frobenius_jet.py
.venv/bin/python -B scripts/verify_e12_mixed_cover.py
.venv/bin/python -B scripts/verify_e12_hasse_kappa.py
.venv/bin/python -B scripts/verify_e12_hasse_five.py
.venv/bin/python -B scripts/verify_e12_cox_betti.py
.venv/bin/python -B scripts/verify_e12_so_284.py
~~~

次の8本では四入力の生成元と原像、五方向への制限、持上げの二つの差、通常端の符号516通り、標数三の台、十二対象の次数・木と入力数の上界、重み288の持上げ、導分と正規化の式を検査。幾何的計数や十八入力・552入力の全成分の列挙は含まない。

~~~bash
.venv/bin/python -B scripts/verify_e12_higgs_four_model.py
.venv/bin/python -B scripts/verify_e12_higgs_four_fixed.py
.venv/bin/python -B scripts/verify_e12_higgs_lift.py
.venv/bin/python -B scripts/verify_e12_mixed_closure.py
.venv/bin/python -B scripts/verify_e12_hasse_eighteen.py
.venv/bin/python -B scripts/verify_e12_cox_recognition.py
.venv/bin/python -B scripts/verify_e12_so_288.py
.venv/bin/python -B scripts/verify_e12_so_derivation.py
~~~

三重対角、巡回作用と基本因子、厚化、混合境界、標数二の台、原始射影と剰余対象、重み300の持上げと終結式の検算は次にある。

~~~bash
.venv/bin/python -B scripts/verify_e12_higgs_five.py
.venv/bin/python -B scripts/verify_e12_higgs_third_hasse.py
.venv/bin/python -B scripts/verify_e12_higgs_cyclic_four.py
.venv/bin/python -B scripts/verify_e12_mixed_boundary.py
.venv/bin/python -B scripts/verify_e12_hasse_sixteen.py
.venv/bin/python -B scripts/verify_e12_cox_lines.py
.venv/bin/python -B scripts/verify_e12_cox_fibres.py
.venv/bin/python -B scripts/verify_e12_so_ordinary.py
.venv/bin/python -B scripts/verify_e12_so_critical_two.py
~~~

前節までの補助検算のうち関連するものも再実行した。

~~~bash
.venv/bin/python -B scripts/verify_e12_cup_directions.py
.venv/bin/python -B scripts/verify_e12_higgs_four.py
.venv/bin/python -B scripts/verify_e12_higgs_shuffle.py
.venv/bin/python -B scripts/verify_e12_hasse_eight.py
.venv/bin/python -B scripts/verify_e12_mixed_finite.py
.venv/bin/python -B scripts/verify_e12_categorical_cox.py
.venv/bin/python -B scripts/verify_e12_true_blocks.py
~~~

境界の856類で三通りの次元計算、対の32行列で補正と四形式の相殺、双対数環上で四入力の十二項、法二の1096行列と混標数63例で部分方向の消滅を検査した。以下を含む。

~~~bash
.venv/bin/python -B scripts/verify_e12_boundary_cox.py
.venv/bin/python -B scripts/verify_e12_higgs_family.py
.venv/bin/python -B scripts/verify_e12_cup_restriction.py
~~~

他の検査項目は境界の木と次数840まで・極次数の対252まで、安定化500件と Morse 制約1024件、対角の8次元までの境界式、三巡回の3600列と二方向での検出、長さ8までの収縮と反例の結合則、標数三の285単項式と六対、標数二の障害群の次元220と174、一文字ブロックの Fourier 抽出9604件と相殺例を含む。

~~~
.venv/bin/python -B scripts/verify_e12_boundary_ring.py
.venv/bin/python -B scripts/verify_e12_flip_stabilization.py
.venv/bin/python -B scripts/verify_e12_cup_hasse.py
.venv/bin/python -B scripts/verify_e12_absolute_koszul.py
.venv/bin/python -B scripts/verify_e12_mf_signed.py
.venv/bin/python -B scripts/verify_e12_tate_obstruction.py
.venv/bin/python -B scripts/verify_e12_singleton_walls.py
~~~

再実行した検算には、矩形の780全域木、向きの144旗、球面の24三角形と錐の収縮、積を検出する八単位の21組、標数2・3の4096部分集合と整数消去、標数3の六行列と十三曲線・756ラベル、標数2・3・7の外積、関係錐の符号付き差分と相殺がある。行列の各曲線は最初の障害または28次までを計算する。標識のスタック化、解析の向き、絶対杯積や TC の全次数の証明は有限検算の範囲外である。

```bash
.venv/bin/python -B scripts/verify_e12_grid_fibres.py
.venv/bin/python -B scripts/verify_e12_braid_flag.py
.venv/bin/python -B scripts/verify_e12_flat_diagrams.py
.venv/bin/python -B scripts/verify_e12_flat_pair.py
.venv/bin/python -B scripts/verify_e12_hasse_support.py
mkdir -p build
c++ -O3 -std=c++17 scripts/verify_e12_mf_jets.cpp -o build/check-mf-jets
.venv/bin/python -B scripts/verify_e12_mf_jets.py build/check-mf-jets
.venv/bin/python -B scripts/verify_e12_tate_modes.py
.venv/bin/python -B scripts/verify_e12_singleton_rays.py
```

次の6本は順に、35,721個の最小標識集合と十二項の境界、cap の次数線の符号、接続の二段分割と写像柱、四方向の定数行列での平坦性と27個の三角形、標数3の十八組の行列と二次障害、一次元の315グラフと特殊化8例を検査する。超接続の行列検査は u=1 で偶奇を用いる。円板の解析、TC のスペクトルでの比較や全精度の主張は有限検査に含まない。

```bash
.venv/bin/python -B scripts/verify_e12_spherical_grid.py
.venv/bin/python -B scripts/verify_e12_cap_normalization.py
.venv/bin/python -B scripts/verify_e12_mixed_simplices.py
.venv/bin/python -B scripts/verify_e12_flat_lift.py
.venv/bin/python -B scripts/verify_e12_section_mf.py
.venv/bin/python -B scripts/verify_e12_line_power.py
```

mixed_simplices の既定は 46,582 項。`--length 4 --budget 2` では 6,074,426 項を検査した。section_mf は `--json build/section-mf.json` を付ければ全行列を再生成できる。

次の3本では標数7の四次小行列式 4、E8 正根120本・楕円周期の Wronskian と積入力を次数20まで、非整な例の分母を97以下の全25素数で検査した。

```bash
.venv/bin/python -B scripts/verify_e12_seven_artin.py
.venv/bin/python -B scripts/verify_e12_affine.py
.venv/bin/python -B scripts/verify_e12_mirror_defect.py
```

さらに次の7本で、非分裂二次空間の極大全等方部分空間と横断長、2 から 19 までの素数で Nygaard の列・円周の骨格の長さ、22 変数の平行移動と対、非整係数の付値と特別な負指数を検算した。mirror_denominator と mirror_exponent は有理数の厳密計算で、それぞれ一変数の次数380と37まで。supersingular_special は標数3・5・7の交叉長を商環で照合。mirror_carry は例3.318の70遷移と係数を確認し、最初の非整次数を第三成分は一変数で59次、他は193次まで直接展開と照合。oc_obstruction は22成分の復元と三角行列の逆も検証する。円板の計数やスペクトルの同値そのものは検証範囲に含まない。

```bash
.venv/bin/python -B scripts/verify_e12_supersingular.py
.venv/bin/python -B scripts/verify_e12_cyclotomic.py
.venv/bin/python -B scripts/verify_e12_oc_obstruction.py
.venv/bin/python -B scripts/verify_e12_mirror_denominator.py
.venv/bin/python -B scripts/verify_e12_mirror_exponent.py
.venv/bin/python -B scripts/verify_e12_supersingular_special.py
.venv/bin/python -B scripts/verify_e12_mirror_carry.py
```

次の3本で過剰交叉の数値型100通りと標数7の局所 Koszul 微分、標数3・5・7の二次形式の商、桁の差商と一ブロックの整性の閾値を検算した。最後の検算は一般の有限オートマトンの実装を含まない。cyclotomic は二次不分岐拡大で基底を変え、精度1桁から12桁までの固定部分と、Frobenius を所定の p 冪で割った後の反復も検査する。

```bash
.venv/bin/python -B scripts/verify_e12_special_excess.py
.venv/bin/python -B scripts/verify_e12_artin_fitting.py
.venv/bin/python -B scripts/verify_e12_carry_finite.py
```

次の7本は、補助単位と曲率を含む語で126通りの偶奇と298,096個の合成項、頂点の符号19,444例、八対象の二十四項と二十一対象の6,174本の式に対する939成分の整数解、Moore 行列と完備局所環の長さ、枝の階数、二進の分数の傾きと180次までの階乗比を検算する。円板そのものの計数、球面加群の構成、一般の負閉路の全例判定を実行するものではない。

```bash
.venv/bin/python -B scripts/verify_e12_oc_cartan.py
.venv/bin/python -B scripts/verify_e12_oc_apex.py
.venv/bin/python -B scripts/verify_e12_sign_eight.py
.venv/bin/python -B scripts/verify_e12_sign_window.py
.venv/bin/python -B scripts/verify_e12_module_jets.py
.venv/bin/python -B scripts/verify_e12_branch_rank.py
.venv/bin/python -B scripts/verify_e12_carry_slope.py
```

他は鏡写像の3本、次の13本、角領域・標数2の Python 検算、標数7の C++ 検算である。C++ は C++17、最適化 O3、assert 有効で行い、第六段の 16,428,883 項の和は法 117649 で零。角の六通りの順序と、懸垂次数の偶奇510通りで曲率を含む46,594項、さらに角の通過数と重みの跳びを405,769本の有向線分で検査した。摂動の存在証明は含まない。

この13本は下記の4本と既存の framed_hms、continuation、novikov、novikov_leading、marked_reconstruction、integral_mckay、weighted_trace、cyclic_trace、fourier_cusp の計13本である。十二標識の基底変換の行列式は −1、Euler 行列は行列式 1。十三方向の169組の積と六素数での78組の行列を照合した。形式群では十単項式の全次数3以下の286項につき座標の次数49まで、周期合同は素数 2,3,5,7,11,13 で順に指数 7,5,4,3,2,2 まで確認した。平滑性・高さ・二十一係数方向の微分は26例。これらは有限計算で、鎖ホモトピーや全素数の証明は総合研究稿にある。

[Sheridan v1](https://arxiv.org/abs/2511.01656v1) の §4.6 で、Definition 4.11 直前の空の木の条件と同定義のbulk標点の扱いに食い違いがある。補題3.191では同定義と §5.5 に従い、中央で非定数bubbleが出ない理由を示した。基準概複素構造、端点を固定した摂動、出力半直線、Hochschild境界の符号を点検した。これは原稿での論証であり、引用する解析定理の独立した再証明や査読は未完である。

`verify_e12_framed_hms.py` で順序付き汎関数の b に対する15625例、B と交換順序の恒等式の有限例、全十三係数を t にしたときの定数項 1+60t⁶+41580t¹²（次数十二まで）、普遍係数での16次Tate行列の恒等式と Čech の符号を検算した。有限計算は全て通過した。円板の符号付き計数を実行したものではない。

幾何データの移送については、Perutz–Sheridan Proposition 1.5、§§5、7–9、Sheridan の相対Kählerポテンシャルの定義と Lemma 4.11、次数と向きの直線の定義、Sheridan–Smith Lemma 3.7 を点検した。補助因子の比較には同じ錐を使う。経路を比較するのは中央の同型類で、正の面積の円板の符号の比較には別の論証が必要である。

継続と錐の比較では、GHHPS Lemma 3.4 の四次積、Perutz–Sheridan の Proposition 7.1 と §7.6 の二重化、Sheridan の Definition 3.39 の支持条件を確認した。指定した次数の原点と中央の番号の保存を仮定に明記した。`verify_e12_continuation.py` は既存の三角形分割とNovikov方向の検算を含み、四次積の24順序・隣接交換で相殺する36組・外積の平方で消える12項、反転の標数2への還元、壁の両側と中央の22,20,22個の最大錐と判別式の次数43438,43440,43442を検査する。これらの有限検算は全て通過した。

第二目標では、GHHPS Proposition 3.5 と §3.4、Perutz–Sheridan の相対圏、Sheridan の Theorems 5.8, 5.10、Ganatra–Sheridan の Corollaries 6.2, 6.5 と Theorem 7.10、Sheridan の接続の自然性と Mukai 対の記述を一次資料で点検した。GHHPS Theorem C の体上の生成性や Sheridan Lemma 2.26 を整数環へそのまま適用しない。係数変更の際は幾何データを固定し、曲率を消す挿入の前の鎖ホモトピーを用いる。補正前の絶対符号の数値には定理3.632 の規約を要し、引用した解析的構成の全証明の独立検証や査読を終えたものではない。

`verify_e12_novikov.py` で二十二錐の支持不等式・標数2,3の従属面・十列の行列式を検算した。`verify_e12_novikov_leading.py` では T=101 の十一例について整数Sylvester行列から終結式と判別式を計算し、初期項の指数十個と符号を確認した。初期項が単一の単項式となることは本文の付値による論証を用いる。両検算と `verify_e12_marked_reconstruction.py`、`verify_e12_integral_mckay.py` を再実行し全て通過した。大規模な既存の不変式窓は再実行していない。

第一目標では、全標数の幾何的復元と `cor:marked-k3-integral-equivalence` の証明を本文へ統合した。quasi-ellipticのEuler公式はRams–Schütt §5 (5.7)、全域一般Weierstrass模型はSchütt–Shioda §12.7、Tateの変換は§2 (2.2)と§8 pp.51–52 Steps 8–10を一次資料で確認した。Tateの原典画像で小標数の分岐を確認し、既存の参照頁も訂正した。担当を分けて、豊富境界と幾何的開埋込みの入力、切断の法線束からの一般Weierstrass構成、有限jetの相対変換の交差項、五次先頭係数の保存、有限部分の同型と全標識の一致を点検した。新しい幾何的同値と、既存の内在的圏分類との合成を区別する。全既存数学的証明の再監査・非切断の導来比較・任意の継続による整族HMSの貼り合わせを報告するものではない。

全係数の実MF移送、arity正規形、内在的proper/smooth圏の分類には、固定cohomological degreeの有限性・arity帰納・単位を保つ最小模型・全CY類の補正・Orlov Proposition 3.31の適用について既存の独立点検がある。十二標識の全正列、Koszul立方体、導来局所化と二同型の一意性の証明も入力として保持する。今回の幾何的同値では、これらの全体を再証明してはいない。

`python scripts/verify_e12_marked_reconstruction.py` をPython 3.12.14・SymPy 1.14.0で再実行し、全検査にPASSした。五つのWeierstrass座標変換を元の式へ整数上で直接再代入し、相対変換の交差項、誤差付値(3,4,5,6,8)、全体の切断次数、次数制約(1,2,3,4,7)と根抽出なしの先頭係数正規化も確認した。既存の境界Gram行列・E8・H_nの交点数・単項式数・標数3の双対数例・Lie階数10/11/12に加え、42対象のKoszul立方体の重み、整数Clifford演算と局所収縮、全十二MFのzによる奇shift、r=1,…,43の境界切断加群の乗法行列とTate恒等式を検算した。固定境界加群の最大階数は23である。有限検算を幾何復元・Morita剛性・モジュライ同値の証明とはしない。Toënの任意可換基礎環上の導来Morita理論Theorem7.2(1)と、Kellerの§4.3・Theorem4.6を一次本文で確認した。網羅的新規性確認、第三者査読、形式証明器による検証は未実施。

Python 3.12.14仮想環境には固定依存（python-flint 0.9.0、NumPy 2.3.5、SymPy 1.14.0、mpmath 1.3.0）を導入済みで、import・版・ネイティブFLINTの計算、`verify_e12_weighted_trace.py` と `verify_e12_tangent_reconstruction.py` に既存のPASSがある。`setup_codex.sh` の構文、再実行、`--check`、TeX入力・format不足時の失敗検出も確認済みである。今回の組版にも利用可能なTeX runtimeを用いた。aptによるTeXの新規導入分岐とformat再生成分岐は、この環境では未実行。Cloud環境の作成・Install scriptの設定・Publishは、このリポジトリの準備とは別の操作である。

全Zの比較には既存の独立点検があり、一般Weierstrass三境界チャート、p2/p3の一次座標変換、H′²=1426・H′E1=1、HMPのmaximality/有限射、グラフ閉包、全level成分の検出、Gauss付値、実際のHodge作用を独立に点検した。一次資料はDeligneの全標数K3変形、Kim–MP Appendix A.5/A.12と2020訂正、HMP6.6.1・8.2.4の証明・8.2.5・9.1.3、GHSの反射生成である。新しい小標数証明は任意の非被約基底でのmonomorphismを前提とせず、接写像の単射を使う。

有限生成ではHMP6.1.3・8.1.2の完全交代形式とsimilitude直線の自明化、MPCompact Definition5.1.1・Theorem5.2.11(2)を確認した。λ²⁰⁴⁸≅ω_KS²は二で割らずに証明し、有限群不変式にも平均化は使わない。determinantのGauss付値12/6、原始正規化τ252、二つのcharacter直和とSO全切断の区別も独立に再点検した。新規性の網羅的確認は未完。

Fourier比較ではHMP4.6.3・8.2.1・8.2.3・8.2.4の証明と9.1.3を一次本文で確認し、格子・符号・(2πi)vの原始frame、全level成分、古典的関数からの逆向き有理降下を独立点検した。SO環の正規性・有限性・法4条件、二段階線型算法、標数二の平方根も別に点検した。DKW Corollary5.3・Remark5.4のΦ252は既知の形式であり、本稿のτ252との整数正規化の比較を区別する。新小節の統合後にも独立確認を行った。これは形式証明器による検証ではない。

`python scripts/verify_e12_fourier_cusp.py` を再実行しPASSした。偶数ユニモジュラー格子、Eichler変換、tube vector、Levi作用と符号を厳密な多項式恒等式で検算し、E4²/Δの初期係数1,504,73764,2695040,54755730,778640256とBorcherds重み252を確認する。一般q展開原理や周期比較の証明、直交保型形式そのもののFourier係数表の計算ではない。

`python scripts/verify_e12_integral_z.py` と `python scripts/verify_e12_boundary_charts.py` には既存の独立PASSがある。前者は重み20以下の完全な整数基底、分母なし恒等式、原始性・飽和証明書、重み20のSmith形、十一seedの平行移動恒等式、二例の整数resultant/判別式とdeterminantの尺度を検算する。後者は一般21係数の三境界チャートと単元微分を全Zで検算する。今回はこの二本を再実行していない。コード単独で周期理論や有限生成を証明したとはせず、それらは本文の構造証明と一次資料による。

標数2,3のordinary係数商とK3の例、標数7の長いtransfer/Hermite計算、A6の全自由分解、Vistoli/Fanへの適用には既存の証明・独立確認・厳密計算がある。今回、これらの既存大規模計算を全て再実行していない。新しい全整数上の主張の点検と区別する。形式証明器とVS Code UIは未使用。

算術HMSではGHHPS Proposition3.5・Theorems B,C・Appendix A、GS25 Theorems1.13,1.15–1.17・Remark1.18・§1.5、Tu24 Theorem0.1・Remark0.3を一次本文で照合済み。LU Theorem1.6・Example2.2・§3.5・作用(1.15)に加え、Theorem4.2の証明と(4.12)直後を確認し、内部次数とHodge重みの倍率2を反映した。整数上の有効作用には独立点検がある。GHHPS等の新論文全証明を独立再構成したものではない。

普遍楕円制限の全Z像・導手・正規化・Proj・p5の基底変換には本文の証明と独立点検がある。楕円側はHU Cor3.2の既知の複素境界からD=Z[1/42]上の像を求め、整数の低重み持上げとBézoutで全Zへ降ろす。重み30の明示持上げも多項式恒等式で検算した。五生成元・九関係の完全表示、両者の最小性、局所コホモロジーと深さにも既存の独立点検がある。関係の完全性は整数上のsyz(u,5δ,δ²)の計算、九関係の最小性は(5,u,δ,α,β,γ)での二次初期形の独立性、深さは短完全列と正規化のCohen–Macaulay性による。余核の二次数の分解はgraded Z加群の分解であり、B0加群の直和ではない。

全負内部次数の整数HH模型は、Guccione–Guccione Theorem3.2とGroth–Šťovíček Cor5.20/Rem5.21/Thm7.7/Rem7.8を一次本文で照合し、整Serre周期・全冪trace・Smith形で証明した。有限窓の外挿や巡回群の平均化は用いない。真の長方形部分圏の内部−12二項模型にも本文の構造証明と有限初期値の厳密検算がある。これらの消滅を、十二対象全体での比較類の非零性の証明とはしない。幾何データを任意に変える場合の局所比較の貼り合わせと網羅的新規性調査は残る。古典的形式gauge比較は下記の独立した証明による。自然な接比較の同型性は新しい切断加群の論証による。

中央MFのHom・積・formalityとκ/γのchain-map恒等式には本文の証明と独立点検がある。全144対象対・二twistの有限Hom窓と48個のClifford恒等式も厳密検算した。全次数のHom消滅は単項式区間と合同条件、formalityは補助重みの純粋切断による。Ueda Hyperplane Theorem1.1のx0²仮定、Markl Theorem5とnon-unital規約を一次本文で照合した。中央formalityはstrict dg zigzag、形式族transferは強い収縮による単位保持を用いる。weighted Proj stackに対する相対perfect windowと十二対象の生成性は独立した定理で証明した。全特異圏・未解消coarse schemeとの同定ではない。全係数の境界解消との比較は別に構成した。比較射の各成分の単元性は切断加群の論証によって別途証明した。

全Gの有限座標変換の持上げはClifford関係から直接証明した。Koszul factorizationの基本操作はRasmussen §3.3の既知手法を背景とし、本稿の任意基底への適用・周期的grading・厳密cocycleは本文で証明する。具体的応用の網羅的新規性確認は未完である。Nσ²=0と、異なる変換に対するNσ·σ(Nτ)=σ(Nτ)·Nσ=0を用い、共役式の二次項の相殺とcocycleを整数上で確認する。degree/twist、変換の合成順序、非対角Homのsource/target、一次化の符号を独立点検した。この構造証明は任意の可換基底に有効であり、基底変換後の有限例の検算だけを根拠としない。普遍dg族の降下と、選んだ最小模型へのhomotopy類上の比較関手を構成済み。後者をhomotopyで割る前のstrictな群作用と混同しない。

`python scripts/verify_e12_triangulation.py` は既存の再実行でPASSした。自己双対格子、13点、22錐、体積分布8/8/6、総体積42、MPCS条件、最小支持差1/2000000、lcm=6を厳密に検算した。他の大規模計算の再実行と区別する。

現行の自然接比較・全Artin切断加群・graded環復元・形式groupoid同値は、証明を本文へ統合し、担当を分けた独立の論理点検を行った。coneのgrading、非正則基底でのMF完全忠実性、作用差Koszul分解、二段階Verdier直交性、剛直対象の持上げ、復元写像の選択非依存性、bar homotopy端点持上げの両向きの符号、small extensionでのHH²/HH¹補正を確認した。一般手法の一次資料としてBergh–Jorgensen Theorem3.4、Chen Theorem2.1、Markl Remark4/Theorem5、Polishchuk §4.1/Lemma4.5.2を照合した。第三者査読、形式証明器、網羅的新規性確認は未実施。

`verify_e12_tangent_reconstruction.py` の18符号付きcone・CRTの42残余・Q/F2/F3/F5/F7/F11のTjurina単項式比較と、`verify_e12_central_stabilizers.py` の全21係数ideal・p2/3/7のGröbner基底・長さ・高さ・非可換性には既存の独立PASSがある。`verify_e12_weighted_trace.py` は21係数方向・10群パラメータの重み、十二MFのトーラス共役、63本のpathと双対の係数一pairing、原始traceとcharacterを厳密に確認しPASSした。これは有限の行列・多項式検算であり、相対windowの生成性・dg Morita同値・Serre双対・全族cyclic enhancementの形式検証ではない。既存の不変式・大規模格子計算は今回再実行していない。

相対perfect windowは、局所コホモロジーの負次数性、四十二直線束の生成、Tate安定化、dg singularity quotientへの周期tailと有限Čech模型による導来基底変換を本文で証明した。Hall–Rydhのcompact/perfect・生成性の一次資料と、Bergh–Jorgensen/Chenの完全忠実性を照合した。MF cokernelの直接sheafificationや、非有界Hom複体の項別自由性だけに基づくK-flat性は使わない。重み作用とSerre traceの符号・characterも担当を分けて点検した。原始adjunction・binary Serre traceの比較と全族proper/right cyclic functionalは別々の構成で証明した。原始 Betti 格子は定理3.221、標数 p の完全環での Frobenius は §3.76 を参照。

全族right CYの構成では、affineのcyclic objectから定数cyclic objectへの全因子の乗法を使い、trace-to-functionsを導来limitによって降下した。大域HH自体のdescent同値や、通常のČech cup積のstrict cyclicityを仮定しない。KellerのICM論文§2.1・§5.3/Theorem5.2(a),(b)と2021訂正を一次本文で確認し、任意可換基礎環上のmixed-complex/Morita不変性を用いた。Kellerのringed-space traceとChen–Tu Theorems1.2・4.7のscheme上の比較も一次本文で確認し、それぞれの適用範囲を本稿のweighted stackと区別した。非退化性、任意基底変換、群作用との自然性を独立に論理点検した。proper/right functionalはhomotopy orbitsを用い、smooth/left negative-cyclic classや固定pairingに関するstrictly cyclicな最小模型と区別する。有限支持上界は正重みの半自由cyclic模型による構造証明であり、有限窓の計算からの外挿ではない。

`verify_e12_cyclic_trace.py` には既存の実行PASSがある。Z[t]/(t³)のunnormalized bar length 0–5にある1092個の基底tensorでcyclic乗法augmentationのface・degeneracy・rotationとの両立を確認した。normalized length 0–6の381 chainではb²=B²=bB+Bb=εb=εB=0を、次数付きrank 3/2のsupertraceでは625 matrix pairと25 differential commutatorを整数演算で確認した。さらにn≤256・r≤128の次数二support 8385成分で次数・重み条件を確認した。この有限検算は、大域θの構成・coherent descent・非退化性・半自由模型上の代表の存在・全次数の有限支持上界の証明ではない。これらは本文の構造証明による。

全係数の整数McKay比較は、強いétale商chart、整数toric tilting束の全Homと生成性、full transformの大域化、構造層cornerの一致を組み合わせた証明である。μnの対角化可能性を用い、nによる除算は使わない。通常の二形式のsliceへの引戻しにはn倍が現れるため、原始規格化はcoarse dualizing frameとH²(O)の双対性で比較する。right CY類の一意性はHHの上方有界性とordinary cyclic filtrationから証明し、負次数に非有界なHHの収束も有限Čech filtrationで確認した。臨界代数の多項式正規化、δcrit=±F504、鋭いTjurina上界には構造証明と独立点検がある。HU §6のD=D1+3D2におけるD1の重複度一を一次本文で確認した。

平滑開集合D(F504)上のsmooth/left CY構造は、整数上の相対対角のKoszul分解によるHHの下端、離散mapping spaceに対するcircle作用、相対Serre双対性を用いて証明した。原始二形式のnegative-cyclic liftの存在・一意性と非退化性、既存right traceとの一致を本文へ統合して論理点検した。大域HKR分解、Hodge–de Rham退化、二による除算は用いない。基底変換は指定された類について証明し、homotopy fixed point複体全体と導来tensor積の可換性を仮定しない。特異な全族にsmooth/left構造を延長したという主張ではない。

`python scripts/verify_e12_integral_mckay.py` には既存の実行PASSがある。n=2,3,7のtoric chart・単項式Hom、1772個の有限単項式Čech複体と30個の符号配置、全12 chartのcluster syzygy 24本、臨界代数の中心関係を整数演算で検算した。さらに独立21係数の方程式から偏微分を生成し、a61,a40,a30,a60のpivot −1,−1,+1,−1による三角消去と元の全四式への再代入を確認した。これは生成性・大域Morita同値・原始CY類保存・判別因子の全域同定の形式証明ではない。全次数の単項式計算、大域化、cyclic一意性は本文の構造証明による。旧大規模計算は今回は再実行していない。

v0.64 の arithmetic HMS 別稿は日本語 LuaLaTeX・latexmk で31頁（参照ラベル72、書誌キー16）に組版した。共有節を読む総合研究稿も1133頁（1934、190）へ再組版し、両稿の PDF と SyncTeX を生成した。両最終ログの警告・未定義参照・行超過・欠字はなく、336節ファイルの input とルート指定を確認した。別稿は全31頁の配置を縮小表示、主定理・CY 双対性・形式群のページを拡大して確認した。総合研究稿は変更に関係する冒頭・座標比較・形式群のページを確認した。内容を変えていないモジュライ主稿82頁と鏡写像短稿56頁は v0.63 の組版確認を保持し、今回は再組版していない。形式証明器と独立した外部査読は未実施であり、生成物は Git に含めない。

公表主稿の有限検算は上記五件を実行した。整数 Hochschild 複体の証明書は保存値と一致した。幾何的な本質的全射性や降下の根拠は本文の証明である。変更のない大規模探索は公表用の検査に含めない。


補助節点の重み10の $xy$ 項と Toda §4 を含む並行変更を保持した。

## 再現

原始部分、接続、形式群、高さの検算はリポジトリ直下で実行する。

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

算術mirror評価・楕円像を支える恒等式、全負内部次数HH公式と長方形部分圏の有限初期値、中央MF Homと一次比較・有限座標変換の行列恒等式は、repo直下から次で再現する。

```bash
python scripts/verify_e12_mirror_boundary.py
python scripts/verify_e12_hh_sectors.py --check-certificate certificates/ams_hh_sectors.json
python scripts/verify_e12_hh_sectors.py --rectangles
python scripts/verify_e12_central_mf.py
python scripts/verify_e12_ks_map.py
python scripts/verify_e12_tangent_reconstruction.py
python scripts/verify_e12_central_stabilizers.py
python scripts/verify_e12_weighted_trace.py
python scripts/verify_e12_cyclic_trace.py
python scripts/verify_e12_integral_mckay.py
```

境界検算はSymPyを使い、短いWeierstrass係数変換の両方向、PF–Ramanujanの記号恒等式、重み18の飽和係数と指数5、普遍境界の中心化係数、Q30の整数係数・平行移動不変性とc6Δ²の明示持上げ、q_Eと逆級数の4次まで、K_+の障害、九関係の代入・三syzygy・最小性を支える二次初期形を確認する。全次数像と九関係の完全性、最小性、深さは本文の構造証明による。境界検算には既存の独立再実行のPASSがあり、今回このスクリプト全体を再実行していない。

HH検算はPython標準ライブラリのみで、m=1の初期factorとm=2,…,7の有限gap複体についてd²、巡回作用、整数単位消去、cycle復元・射影、Smith形を確認する。保存証明書には独立再生成との完全一致の確認がある。全m公式には証明入力、qの下界による有限打切り、HH²/HH³表を区別して収録する。`--factors 8`は追加の重み7直接検算、`--full-certificate`は全pivot列の再生成。既定証明書は約16.4KBで、明示cycle・回転行列・消去統計・pivot hashを保持する。`--rectangles`は新しい初期値(n,m)=(3,3),(4,2),(5,1)と既存初期値を整数単位消去で検算し、証明済みのSerre周期を入力として十二通りの(r,s)の配置次数・微分を再生成する。Serre周期そのものや任意の非長方形部分圏を計算で検証した結果ではない。

中央MF検算はPython標準ライブラリだけで全144組とtwist0,1を扱い、Hom窓−1…2におけるH0/H1のrank63/0・0/63、最大chain rank50、係数絶対値≤1を確認する。整数単位消去はHH検証器の共通関数を再利用し、独立再実行のPASSがある。`verify_e12_ks_map.py`はSymPyを使い、十二個のrank16対象について微分の平方、252個の係数方向の恒等式、120個の座標vector fieldの恒等式を厳密検算する。さらに独立な一般記号を用い、有限座標変換の逆行列・共役・両順序のcocycleを普遍整数恒等式として検算し、全てPASSした。これはκ/γとdg群作用を支える行列恒等式の検証であり、比較類の非零性・tree係数・最小模型へのcoherentな移送を検証するものではない。出力JSONはbuild/へ再生成し、Gitには重複保存しない。全次数証明の独立点検、厳密計算、形式証明器は別の状態であり、形式証明器は未使用。

他の全整数不変式と境界chartの既存計算は次で再現する。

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

この三本は既存の独立再実行でPASSしている。`alpha7_minimal_relations` は約7.0秒で、437関係の全135候補二重次数を計算して最小328/358、kerπの最小30、m-adic Hilbert初項を確認する。`pure_g_relation_bound` は約0.35秒で1008/315添字・101trace入力と91/93/110の次数算術を検算する。`pure_g_cohomology` は約0.35秒で六つの正規化群持上げ・36合成・norm係数・十二周期characterを検算する。後二者の全次数性・深さ・Bへの下降は総合研究稿の構造証明に依存し、全関係係数や無限cochain複体を計算した結果ではない。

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

pure_g_family はRydhの定理による独立な生成族の添字・重み・分母を検査し、各候補の厳密式を必要時に生成する。313候補は trace_reduction の315標準単項式と総合研究稿のtrace公式・整数恒等式で指定する。そこから選ぶ105元と二つの整置換は pure_g_minimal_generators で再現する。R^gの全定義関係の消去計算は行っていない。

既存の独立した有限体coaction観察は次で再現できる。

```bash
python scripts/explore_e12_modular_dimensions.py 140
```

この範囲ではdim(C/A)_w=1となるのはw=6,34,38のみ。全Hilbert級数を意味しない。実装は重み294未満に限定される。低f次数の既存有限計算は理論上界40m−36を用いていたが、全f次数の正規化差の決定は整Hermite相互律と四次外冪による構造証明を用い、大きいcoaction行列の追加計算に依存しない。

LuaLaTeX・LuaTeX-ja・mathrsfs・latexmkを用意し、ルートで次を実行する。

```bash
latexmk
```

PDFとSyncTeXは build/ に出力する。現行稿の確認状態は上の「現行原稿の論理・組版確認」を参照する。通常の完全なTeX Live環境では同梱設定で再生成できる。Cloudでの環境導入は `CODEX.md` と `scripts/setup_codex.sh` を参照する。論証と一次文献の適用、厳密計算、組版・参照・表示確認、保存は別々に扱う。形式証明器とVS Code UIは未使用。PDF・中間物・キャッシュはGit追跡しない。
