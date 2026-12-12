# 現行研究ノート

2026-12-13 / v0.48


## 算術的実現を比較する際の留意点

### 巡回鎖、向きと検出

[GS v1](https://arxiv.org/abs/2511.04498v1) §2.3 の補助単位だけの語は曲率のある退化部分に加えられない。しかも曲率零でも正の定数成分を持つ関手では、単位だけの語から挿入項が出る。内側の退化だけを割り、補助単位への射影の核を使う。[§3.44](papers/sections/ams-integral-cyclic.tex) は通常の鎖との比較で、コホモロジーの平坦性を使わず bar の端の単位挿入との交換子を利用する。局所化前に正の挿入を行い、局所化後は各 $u$ 係数で有限長の語を使う。$u$ 完備化は最後であり、$\mathfrak m A=A$ での再完備化は零環を与える。

GS (32) の $k-1$ は (31) に戻すと $u$ を生む。Definition 7.1 と §2.5 の符号、Example 2.7 と Lemma 7.2 の証明の違いも要注意。具体的な負巡回 OC の水平性の最初の証明は Theorem 7.10 の主張と Definition 7.1 に依存する。指定した Morse データでは定理3.324 と定理3.348 の別証がある。独立監査では $H_{12},H_{23},H_{34}$ の共有面と外側の $B^{1|1}$ 項の次数を別々に突き合わせる。通常の OC 単位・有限 bar 生成と、接続を使う標構決定の依存範囲を分ける。脆弱なところは単なる符号全体の反転より、同じホモトピー内の相対符号である。

### 接続と原始部分

[§3.46](papers/sections/ams-hp-middle.tex) の $P$ は Antieau のスキームから来る濾過で、$L$ は $u$ による濾過である。両者を混同すると $F^2$ と $H^0$ の位置を間違える。$P$ は中間部分への写像を作るためだけに使い、核は標識から作る。Keller の加法性、Chen–Tu の相対 mixed 比較、Antieau の逐次商は既知の入力。整数上での切り出しに使った交点切断の $K_0$ 類と十境界類への変換行列は [§3.45](papers/sections/ams-primitive.tex) にある。$H_X^2$ の十二対象の像と鏡の原始階数12は別の直交因子である。

[§§3.51–3.52](papers/sections/ams-horizontal.tex) で一次判定を解決した。$R=\mathbf C[\varepsilon]/\varepsilon^2$ の一次係数は剰余体に値を取る。絶対圏の文字への作用 $E(x+\varepsilon y)=y$ は二乗零で、$1-TE$ による体上の基底変更から積と語の微分を同時に得る。Mathew 4.4 の入力は相対 smooth proper 性。絶対 HKR は擬同型を要さず、三形式を残して $d\varepsilon$ の項で幾何的微分を読む。標数零の分母は普遍族の有限射影加群上の等式を検出する。Rees 模型の矢は非標準で、全高次整合性の一括の構成は含まない。

[角領域の監査](papers/sections/ams-angular-faces.tex) では、GS v1 §7.2 で角を落とす閉包だと $k=0,t=0$ で必要な一辺が点になる。角を保持するグラフ、$k-1$ へのシフト、共有面の向きを揃えたときの形式的な二重境界の条件を記した。時計回りの語で必要な領域は $0\le\theta\le\psi\le2\pi$。以前の逆の不等式では、先頭と因子標点が同じ滑らかな子へ行くと $\theta\to2\pi^-$ なので、全ての開いた切れ目を数えてしまう。二文字でも $D\mu^1(a_0)$ が混じり、Sheridan Formulae (14) と合わない。従って旧領域による補題3.302 の証明とそれによる系3.303、補題3.304、定理3.305 および球面の別証の最後の推論をそのまま使えない。§3.81 の鎖式と整族 HMS はこの角の計数から独立。懸垂次数で $hJ-EN=-b_{D\mu}$ を語ごとに証明し、曲率込みで長さ8まで510通り、$J$ の46,594項を検算した。一般の角領域の解析的な構成はなお監査対象である。命題3.172 と定理3.192 の標構には [定理3.224](papers/sections/ams-flat-fourier.tex) の別証があり、対と (29),(30) の通常の語での零次の式だけで足りる。

### 鏡写像の二つの対数と十壁

[短稿](papers/mirror-map-integrality.tex) の中心は [定理3.230](papers/sections/ams-ct-integral.tex) である。$\omega=F^{-1}/\operatorname{CT}(F^{-1})$ の正規化を落とせない。実際、$F=1-t(X+X^{-1}),h=1-z$ のとき未規格化では $(1-z)^{(1-4t^2)^{-1/2}}$ の $t^2z^3$ 係数が $-2/3$。内部格子点が原点だけという条件は任意の対数を許す普遍命題では必要十分である。有限次数で打ち切って Cartier を反復し、二進でも $j-v_2(j!)$ の発散を使わない。これは Laurent 係数の作用であり、TC や TP の Frobenius の構成ではない。

[Bleau–Sheridan v3](https://arxiv.org/abs/2409.07601v3) pp.3–5 の二つの級数は、$B=r_px^{v_p}$ として $h=(1-f_b+B)^{-1}$ と $h=f_b/B$ を選ぶことで得る。後者では成分ごとに異なるモノイドを使う。一般に全ての負成分を同時に完備化できるとは仮定しない。対数の非負性は、異なるブロックをまとめた互いに素な二群の列の錐に共通の非零ベクトルがなければ、切断の成分ごとの最小値を取る方法で示せる。反射的な和ならこの条件が成り立つ。命題3.236 の非反射的反例は $[XY](\tau_p/\tau)=6-4-4=-2$。負なのは対数の係数である。

先行性調査では [Beukers–Vlasenko I](https://arxiv.org/abs/1903.11155v4) §§3–4 の階乗付き展開と [III](https://arxiv.org/abs/2105.14841v3) §§7,9、Delaygue と Schug の適用条件を区別した。[Adolphson–Sperber](https://arxiv.org/abs/2410.04293v1) は基本解一の場合を扱う。主稿の短稿部分は基本解が非定数の場合を含む。arXiv の題名・要旨による追加探索を行ったが、優先権の確定には至らない。

[§3.63](papers/sections/ams-simple-walls.tex) の $K_+$ は十本の単純根の自由モノイド。$K_{\ge0}$ の自由基底とは異なる。各単純根で $t=x/\phi_i^2,\ \phi_i=(1+\sqrt{1-4x})/2$。正規化した判別式の $1-4x$ と重み252の $1-t$ を混同しない。標数2の判別式から積の係数は復元できない。単純根壁は係数の形式的な制限で、K3 の滑らかな全単項式局所化に零を代入していない。

### 高さと Frobenius の範囲

[§3.53](papers/sections/ams-height-exceptional.tex) の標数2では六条件を逐次課すと最後の二式が同じ点での二つの導関数になる。標数7では各重複数を七進で走査し、繰上がりの和で枝を除く。第六段は16,428,883項。標数3・5では七次巡回商を使った。標数7では同じ円分表現を仮定できない。

[Huang–Lian–Yau–Yu](https://arxiv.org/abs/1801.01189v1) Theorem 1.2 は滑らかなトーリック周囲空間等での周期切断、[Cao–Elmi–Movasati](https://arxiv.org/abs/2603.03055v2) Conjecture 2 は全周期の冪と Hasse 係数の積の合同を扱う。十三係数の全次数による切断を代入前に行うと後者の積は既に 1 mod p になる。形式座標の整数性とこの積の恒等式を分ける。[Vlasenko](https://arxiv.org/abs/1501.04280v1) Theorem 1(ii) の単元合同と [Zhang](https://arxiv.org/abs/2009.10512v1) Theorem 2.14 の共変結晶は先行結果である。

[§3.48](papers/sections/ams-formal-brauer.tex) の $E$ は単元で書くので通常の形式群座標は $E-1$。形式中心で $\ell=-\log(1-t)$ となり、対数自体は整数係数でない。Vlasenko の合同を二つの係数環に別々に適用する。鏡写像が二つの単項式 Frobenius を交換する必要はない。形式 Brauer 群の乗法座標は開集合全体の結論であり、§3.50 の非 ordinary 例はこの開集合の特殊化ではない。

[六係数判定](papers/sections/ams-height-strata.tex) は任意の持上げを使えるが、低い高さの条件が消えてから初めて次の除算が正当化される。微分では次数 $p^s$ 未満の $[p]$ の値が $p$ で割れれば足り、その微分の消滅は要らない。標数3の $g=y$ と標数5の $g=z$ では六条件の一次部分が二方向しか見ない。残る四条件の完備局所形は §3.74 で得た。有限高さの例の階数をここへ外挿できない。van der Geer–Katsura §14 の偏極次数の条件も確認する。

[§3.49](papers/sections/ams-categorical-arithmetic.tex) の水平行列は $p$ 進完備環の各係数を個別に検出できる。一つの単項式で全 $p$ 進精度を通して分母を払えるとは限らない。単位根と強い整除を仮定しても $M_X\otimes\mathbf Z_p$ の平行移動が残る。[定理3.265](papers/sections/ams-crystalline-frobenius.tex) でこの自由度を幾何的に決定した。

### 一次変形、反射と整係数の検出

- [§3.64](papers/sections/ams-mixed-lift.tex) の射の一意性は負巡回ホモロジーでの比較を固定した導来圏の主張で、写像空間の第2、第4ホモトピー群の階数は45,1。$B$ は語を長くするので、K 平坦性には $u$ の冪を先に使う。絶対 $HP_0$ の双対数環での特殊化は全ての正標数で核があり、二文字以上の微小項を除いて Euler 導分で収縮する。[PVV の商](papers/sections/ams-mixed-lift.tex) を使うこの論法で通常の微分に $\varepsilon d\varepsilon=0$ を課していない。これは p=2 で PD 微分を使う結晶側との違いである。
- [§3.66](papers/sections/ams-cap-test.tex) の一方向は十三成分を有理一次独立にする。次数25の高さは閉方向の平方の既約性を使う。任意の有限 jet の後で係数を取り直せるため、圏同値と対の有限データでは代用できない。[§3.67](papers/sections/ams-morse-divisor.tex) は一点を因子まで流す別証。長さ零で合流する二標点の条件の差を取ると法方向のブロックは複素向きを保つ。共通の摂動系を選び、終端の時間一の場を円板領域に依存させない。外側に長さ線があるときの挿入は内側の奇な演算線を跨ぐ。GS の (29),(30) を用いる元の経路は保持する。
- [§3.65](papers/sections/ams-height-rank.tex) は [van der Geer–Katsura](https://ems.press/content/serial-article-files/31479) §§6,9,11 の像の次元と切断単元の Artin–Hasse 指数を使い、同論文 §14 の偏極次数条件を必要としない。無限高さのとき最初の四微分の階数は σ−1。標数7で $x^6,x,1,x^5$ 方向の行列式が4。σ=6 の除外には M の単模性と階数12の正定値偶単模格子の不存在を使う。一次部分だけでは超特異層の非被約構造までは決まらない。
- [§3.70](papers/sections/ams-crystalline-frobenius.tex) で反射を使えるのは、他の九指数を固定したとき整形式の係数が一変数多項式となるからである。$Q_i\mapsto Q_i^{-1}$ を十変数の完備環の自己同型としてはいけない。反射を許す環と元の環を一変数 Laurent 級数で比較し、各 $p^j$ 商での単射を使う。任意の持上げでの補正は十の単元比の対数を $-p$ で割る。p=2 で符号を変えても対数は零。この計算単独で cyclotomic 作用を同定せず、下記の Nygaard 比較を用いる。
- [§§3.68–3.69](papers/sections/ams-siegel.tex) は $v=G_6$ の指数と原始等方平面での Fourier 展開を比較する。$m=30,31$ の二係数の商は [Gritsenko](https://arxiv.org/abs/1203.6503v1) の一般式と整合する。入力の回収自体は既知であり、ここでは判別式の支持と反不変性から二係数を先に決める。[§3.71](papers/sections/ams-special.tex) の球面対象は復元した直線束に由来する。L の冪を直和と取り違えると高さによる重複度が失われる。標識を忘れた整 cycle の局所環や安定 Lagrangian は別問題。
- [§3.62](papers/sections/ams-ct-integral.tex) の判定は内部格子点ごとの二次小行列式を消す。十分性では Cartier 反復の後も対数に対し消える部分を保つ。必要性では変数ごとの一桁で非零係数を分離する。負成分を許すときは変換後に再び極小指数を取る。例えば二ブロック (1,−1), (−3) で −1 の成分を指定すると、関係 (1,1,0) は元の指数 (2,0,0) を割らないが変換後は割る。Adolphson–Sperber [2014](https://arxiv.org/abs/1402.5173v1) §6 の特殊変数は $-U_i$、[2018](https://arxiv.org/abs/1802.08348v1) の階乗比の判定とは仮定を区別する。有限判定では [Chen–Li](https://arxiv.org/abs/1110.5577v2) の次元計数を使う。係数の整性だけで幾何的な平坦座標の同定までは従わない。

### 負巡回 OC の判定と公表前監査

- [定理3.299](papers/sections/ams-oc-obstruction.tex) は GS の接続比較を外し、通常の因子作用と巡回の対を残す。$Q'(z)=1$ と規格化し、隣接二根の $T_\alpha T_\beta z$ の像を $\mathrm{pt}+u c+u^2(c^2/2)$ と書く。係数 $c$ は階数22の一つのベクトルで、原始部分の水平性はその消滅に同値。これは負巡回類の $u$ 一次までで計算可能である。$Q'_1$ だけを数える方法では、$z_1$ と $B^{1|1}$、係数微分の三つを落とす。$c$ の値にかかわらず整数上で等長な補正ができる。以下では検査に必要な入力を区別する。
- [定理3.300・命題3.301](papers/sections/ams-oc-words.tex) で $U_\gamma$ は局所化前の単位の整数和なので定数項 $U^0$ を持つ。$U^0 U^{-1}$ は標識像だけに作用する。通常の比較から作る縮約を $p_{j+1}=-p_jBh$ で延ばし、$u^3$ を法として $z,-Tz,T_\alpha T_\beta z,w$ の列を規格化すると、巡回の円板計数を入力せず水平な比較ができる。通常の OC を変えない持上げには $U=U^0$ が必要十分。鎖式 $Z_\lambda$ では通常の因子ホモトピーに起因する $-h_\lambda B$ を落とせない。双曲平面の一つの等方ベクトルに対する二方向の値で $c$ 全体が分かる。
- [一点出力](papers/sections/ams-oc-scalar.tex) は $\theta=\arg w$ を一般の正の $\eta$ で切る。$\chi_\eta=\mathbf1_{0<(\theta-\eta)_{2\pi}<\psi}$ は二種類の通過で $+1,-1$ と跳び、切れ目の終端が $-D(F)$ を与える。一つの係数で正則値を選んでから通過数の安定値を取り、二節点の同時平滑化を避ける。隙間内に曲率の子が入れば隙間を二つに分ける。[閉曲面](papers/sections/ams-oc-surface.tex) では有限時間の Morse 継続も入力である。
- 旧角 $\arg w-\arccos|w|$ を残して二節点を調べる場合、$w=(i-\xi)/(i+\xi),\ \xi=x+iy,\ r=y/x$ とすれば零角は $x(1+r^2)-r=0$。領域のグラフが一枚でも、解空間に制限したグラフが一枚とは限らない。切る前に独立な平滑化変数で $x\asymp q_1,\ r\asymp q_2$ の一様評価と固定長の一意性があれば、$q_1+q_2=s$ の小さい正則値で横断し、$q_1$ 増加方向に負から正へ変わるので符号和だけは $+1$ と分かる。現行の三式にはこの追加解析を使わない。
- [準位集合](papers/sections/ams-oc-sublevel.tex) の要点は $W=\{f\le0\}$ とし、出力の場に境界で $df(v)>0$ を課すこと。上昇流を使うので低い臨界点の余鎖は商。点と十二方向を [Schwarz (4.19)](https://arxiv.org/abs/math/9905152v1) の交点で検出し、Morse 破断では切断も重みも円板側にだけ残るため、汎関数を通すと消える。これで定理3.324 は一次の三族で足りる。この方法では巡回の対が入力である。異なる系の比較には命題3.344 の条件を確認する。
- [§3.87](papers/sections/ams-oc-small.tex) は埋込み球面ごとに有限範囲でデータを小さくして $U=U^0$ と $[u]Q'(w)=0$ を得る別の経路。円板全体の長い首での $K$ の二乗積分は一様有界と仮定せず、因子との交点または指数零出力を原点に残す。$w_1$ は消さず、二つの長さ二の語で扱う。補題3.319 で両純粋ラベルを固定した延長と内部の木の近くでの一様評価を構成。PS (27) の軌道計数は配分の安定化群で各因子の積に移る。Sheridan v1 Definition 4.14 で商は明記されていない。これだけからは $c\in M_X\otimes A$ までで、一点出力との併用で零になる。
- [通常の Cardy](papers/sections/ams-cardy-ordinary.tex) の経路は、入力に極小点を付ける円板と出力で極大点を読む円板を同じ内部点で比較し、一方の出力を Serre trace で閉じる。通常の OC が同型であることを生成性の入力に戻してよい順序であり、生成性から OC の同型を推定するものではない。二つの指標の積と個別の絶対符号は別である。Sheridan 2511.01656v1 の (40) は第三弧に沿う両端の並びに注意し、縮約は第二因子とする。分配 $k+m+\ell$ で二出力の間の $\ell$ 個も入る。対称標点は PS の軌道を一回ずつ数え、ラベル付きのままの階乗倍を使わない。正エネルギー解を含めて両方の半直線と共通の曲面データに対する横断性と、向き線の同定を再点検する。
- [分割冪の鎖](papers/sections/ams-pd-words.tex) は順序を選んだ $T_i/u$ の反復で、次数 $a$ の極も高々 $a$。収縮のホモトピーから作る畳込みのゲージ変換により基点間の合成ホモトピーを全次数で得る。[結晶比較](papers/sections/ams-pd-crystal.tex) の $p$ 進収束はコホモロジーと収縮経由の代表についての結論。$p=2$ で $2^{2^a}/(2^a)!$ の付値は一のままである。生の鎖で同じ主張をするには別の評価が必要である。

### 通常の円板五族で閉じる範囲

- [補題3.341](papers/sections/ams-oc-insertion.tex) で $t=D_q\mathfrak b$ は懸垂後偶の零入力。補助単位から始まる語でも、その直後と末尾の両方に挿入する。$I_t(e^+[P])=-t[P]$ を落とすと $BI_t$ が作る二端が欠ける。検算は曲率を含む自由な奇演算を使い、定数項を $\mu\{\mu\}$ の展開と比較する。
- [命題3.345](papers/sections/ams-oc-all-crossing.tex) の頂点は $G_k$ で $\rho=0$ のとき。$\theta$ だけを切ると見えない。$\theta-\psi$ の正の通過を内周で取ると $P_{k-1}h+D(G_{k-1})$ が残る。出力合流を抜いた小円の符号は逆。出力の法方向が複素線で、残りの対称標点だけで商を取るため交数の倍率は一である。これらは [GS v1](https://arxiv.org/abs/2511.04498v1) §5 の面と [Sheridan](https://arxiv.org/abs/2511.01656v1) の向き線を使う本稿の角の計算。
- [補題3.347・定理3.348](papers/sections/ams-oc-five.tex) は、点で $u^2$ まで、次数二の全二十二方向で $u$ までを使う。補助単位を含まない定数項に替えてから切るので $G_2$ は不要。合流点から一般点への道で単純接触が複素正の一枚の襟を与える。降下胞体の逆像を使う場合、胞体ごとの面は閉じず、Morse サイクルで破断を消してから使う。
- 対を入力にして次数二の直交補だけを検査する §3.88 と区別する。五族では $V(m)$ と $t$ のスカラー補正を一点から消し、$t$ の次数二を全曲面で消す。最後に $D_qU_\gamma=a_\gamma l_q$ の両辺が直交する二つの直和因子にある。$U$ が定数とは特殊化前に示す。通常の OC の擬同型と通常の対、円板の解析・向きが残り、GS の巡回の対・接続比較を入力にせずに済む。
- [命題3.344](papers/sections/ams-oc-all-extension.tex) は積、端、厚薄分解、Morse 複体を揃える。内部節点付近の Hamiltonian 一形式に制御を仮定しており、領域上の連続性だけでは極限の曲率積分を評価していない。比較関手が積を動かす場合、二重化・向き線・正の零入力の三点を独立に点検する。

### 完全な標数 p の基底と相対結晶の区別

- [§3.75](papers/sections/ams-nygaard.tex) では閉変数の局所化後に $p$ 進完備化した $B$ と指定した Frobenius 持上げを使う。絶対 BMS の係数規約と相対プリズムの初期対象の比較では Witt Frobenius が一回入る。閉変数を Teichmüller 元に移す写像はゴースト成分で作り、無限級数への項別代入を使わない。$S/p$ の完全化は全素数で使えるが有限体点を供給しない。
- [§3.76](papers/sections/ams-cyclotomic.tex) では記号 $X$ が評価のファイバーである。任意の完全な標数 $p$ の基底への引戻しで、絶対 THH の原始部分は cyclotomic 加群として次数 $2,0,-2$ にそれぞれ $1,10,1$ 個の係数加群に分かれる。次数 $-2$ は can が同型。次数零の $F/p$ は単位根方向を $p$ 倍した格子で定義される。十二評価に対して BMS 濾過の関手性を置かず、曲線・切断への引戻しの後で最上段を使う。次数 $-2$ の法 $p^n$ の入力は円周の $n+2$ 段、出力は残余円周の $n$ 段で足りる。$C_p$ の Tate 構成自体を打ち切るには別の議論を要する。
- [§3.74](papers/sections/ams-height-local.tex) の超特異層は ordinary な鏡の外にある。Ogus の偏極付き局所方程式を引き戻す前に形式群の係数イデアルと比較し、次に標識直交補を使う。$s=σ$、$r=6-s$ とすると斉次正則列の次数は $2,p+1,…,p^r+1$。被約成分の数と長さを区別する。標数7の例では横断面に $xy=x^8+y^8=0$ が現れる。$x^8$ と $y^8$ を別々に零にすると長さを一つ失う。

- [§3.84](papers/sections/ams-supersingular-special.tex) の $\nu$ は判別形式の根基で割った後の法 $p$ の交点形式に関する写像。根基の類にも非被約な消滅が必要で、$p$ と素な平方を持つ偏極だけを残した Ogus の $F_{11}$ で別の標識を加える。指定した局所枝と全 special cycle の像は区別する。系3.308では十二対象の加群の一次障害の張る次元と Euler 数から Witt 指数を求める。系3.309 の二格子の商は非分裂二次平面。標数7の例では横断長 $16,2,1$ を得る。ここでは全係数側の標数 $p$ の変形を使い、鏡の開集合で超特異点を仮定しない。
- [§3.85](papers/sections/ams-cyclotomic-pairing.tex) は $\mathbf P^1$ の点の類で生成元 $b$ を定め、語の反転と完全双対による作用の符号を第一商で決める。原始の $L_a,L_{2-a}$ には $(-1)^a$ 倍した評価を用い、射影の入力に幾何的 Frobenius 行列を与えない。連結な完全基底での固定格子の等長性は、非完全環への降下や混標数比較を含まない。

- [§3.89](papers/sections/ams-tate-words.tex) で固定格子の像は $z,-T_\lambda z,-T_\alpha T_\beta z$。相対の $C_p$ への制限は偶数次で同型。絶対 THH への任意の持上げでは共役濾過で一段下の自由度がある。Tate 対角の像が Hodge 濾過に入る条件で一意に選び、$HH\to HC^-$ を相対鎖で $u^3$ を法として計算する。通常の語の単なる $p$ 重反復ではなく、双対基底の係数の $p$ 乗を使う。共通符号は消える。
- [§3.90](papers/sections/ams-tate-lift.tex) の係数射は NS IV.4.10 と完全性によるスペクトルの相対余接複体の法 $p$ での消滅を使う。[周期化と有限巡回群](papers/sections/ams-tate-all.tex) は $u\mapsto db^{-1},\ d\equiv1\bmod p$ として列を $d^{1-a}$ 倍する。[定理3.352](papers/sections/ams-tate-scale.tex) はモノイド環の円周同変射を射影直線の二開に貼り、第一 Chern 類の積分で $d=1$ と決める。次数 $-2$ を通る整作用から重み $a$ を抽出するには、法 $p^{n+a}$ の行列を格子上で一度割り、法 $p^n$ で $n$ 回反復する。Witt 持上げの相対鎖からの比較であり、混標数上の絶対 THH は別。[Petrov–Vologodsky Theorem 1](https://arxiv.org/abs/1912.03246v2) の完全体・奇素数での自然比較の逆射とは [定理3.355](papers/sections/ams-tate-pv.tex) の指定 K3 で一致する。Remark 2.8 の標数2での中間比較の反例を回避するのは本例の固定基底である。
- [Devalapurkar–Raksit 0.5.1、5.2.2](https://arxiv.org/abs/2505.02218v2) は奇素数で一般の線型な比較を与える。ここでの比較対象は特定の射で、[系3.357](papers/sections/ams-tate-dr.tex) の同定はスペクトルのホモトピー圏に限る。非平坦な被覆環では導来テンソルの後に積へ写す。完備化前の導来 de Rham からの射を先に一意化する。無限 PD 級数の代入やホモトピー群だけによる射の同定を避ける。$HW(k)$ の作用は係数射 $\iota$ による。一般の完全体で $\pi_0 TC(k)=W(k)$ とはしない。
- [§3.91](papers/sections/ams-special-excess.tex) で $n$ 本の一次障害が独立なら余分な高さ方程式が過剰法束を与える。$F_{504}$ により最後の重み $p^6-1$ は $p\nmid504$ で自明。標数3・7の消去整数9・7は上界。障害が従属するときの局所 Koszul ホモロジーを全ての枝の Tor と混同しない。[§3.92](papers/sections/ams-artin-fitting.tex) の Fitting 条件には小行列式の $p$ 乗が入る。標数7の生成点で $k[x,y]/(x^7,y^7,xy)$ は長さ13。六本の高さ方程式の長さ16、被約化の長さ1と異なる。交叉の議論は全係数側の奇素数で行う。
- [§3.102](papers/sections/ams-small-excess.tex) の精密交叉類は $\sigma\le5-n$ に支持され、標数3で $n\ge3$、標数7で $n\ge4$ なら零。残る範囲の捩れは未決。[§3.103](papers/sections/ams-radical-modules.tex) の核 $D$ と $\operatorname{NS}/p$ の Chern 類を混同しない。法 $p$ の交点対の根基でも、Chern 類は $\mathbf F_p$ 上で単射である。反復表示の先頭係数から Moore 行列の独立性を得る。$\sigma\ge3$ では任意の独立な六類で十分。小さい $\sigma$ では線型式の積で飽和し、Artin の閉条件では積の $p$ 乗を使う。
- [§3.104](papers/sections/ams-branch-rank.tex) の枝では生成点の階数を使う。閉点の階数を開条件とはしない。[§3.105](papers/sections/ams-module-jets.tex) の語長の近似は真のイデアルに含まれ、二次障害の単射が始まる位置を知らずに商の長さで停止する。有限語での一次障害の消滅だけでは十分でない。$H^1$ の遷移が零になるまで前段を長く取り、後段で真の持上げと比較する。入力は全係数側の完備局所族と特定の球面加群の計算可能な模型である。

### 鏡写像の整性と分母の判定範囲

[§§3.78–3.79](papers/sections/ams-denominator.tex) の最初の非整次数は、最低次の内部格子点ごとの不一致と、桁を一つに抑えた整数最適化の組合せ。頂点に沿った項で付値の下限が達成される。標数二では同じ次数の別の寄与を排除するのに階乗の付値を使う。任意の素数に対する有限還元は一つの非整係数が既知のときの収束半径の計算である。Richard の定理を使う際は、次数上界を素数冪に取る。Adolphson–Sperber の特別な負指数の変更では、全ての特別変数を同時に検査し、列が生成する格子を使う。非 Fano で全ての通常変数について負の台の極小性が続くとは限らない。

[§3.86](papers/sections/ams-carry-graph.tex) の固定素数での判定は、多項係数を桁ごとに分け、単元部分の一桁強い合同と対数微分による分母評価を使う。$S_\ell$ の定義では最後の辺を渡る前の値が零であることが必要で、更新後だけを調べると偽陽性を生む。$S_\ell=\varnothing$ が全対数に対する判定。個別には $D_m\in\ell\mathbf Z_\ell[[\mathbf y]]$ を全係数で調べる必要がある。最初の非整次数は証拠となる道を両方向に追って求める。例3.318での有限検算は元の $r$ の全次数と一変数の次数の比が九であることを使う。

[§3.93](papers/sections/ams-carry-finite.tex) は二つの定数項の交代積で同じ状態に着いたときに一桁得る。この除算を繰り返すため、法 $\ell^M$ の値に加え、差商の最初の $M+1$ 段を保持する。全閉路が非負なら分母は有界で、残る有理式の桁抽出は [Rowland–Yassawi Theorem 2.1](https://arxiv.org/abs/1310.8635v2) の方法による。$e_i,-\ell\sum e_i$ の一ブロックは $d\ge\ell$ で Lucas 合同が成立し、各鏡写像が整となるのは $d\ge2\ell$。[Delaygue の Theorem 3 直後](https://arxiv.org/abs/1310.4131v2) は全素数での条件を扱う。単一素数で同じ含意は使えない。[§3.94](papers/sections/ams-carry-window.tex) は負閉路があっても分母の上界から一定幅を検査する。どの幅でも非零出力が有限個であることから一様有界性は導いていない。

[§3.106](papers/sections/ams-carry-slope.tex) では最小閉路平均の負値 $\lambda>0$ に対し、分母の周期でグラフを複製し、$\lfloor\lambda n\rfloor$ の増分で辺を補正する。ある固定精度で非零出力の長さが非有界なら、切断を整にする最小冪の付値は最終的に $\lfloor\lambda n\rfloor$ と周期関数の和になる。[§3.107](papers/sections/ams-carry-half.tex) の三列では $\ell=2$、$\lambda=1/2$。第一・第三・特別な変数は $c=1$、第二は $3$、関係 $(1,3,1)$ の積は $2$ として $e_n=\max(0,\lfloor n/2\rfloor-c)$。旧検査の全ての固定幅で非零出力は有限個だが、どの正整数冪でも一様には整にならない。指数を取った後の級数の係数付値と $e_n$ は異なる。一般の負閉路で検出精度の上限は未決。

### 中央の積、継続と作用の像（§§3.108–114）

[定理3.367](papers/sections/ams-sign-all-orders.tex) は原点安定化の部分圏で、$F=az^2-Cz+B$ と $z^2-Cz+aB$ を連続21ラベル上で比較する。$z$ の補助重みを $-1$、周期を $1$ とすると、Tate 基底の重みは $\mathbf1_{z\in U}+m$。差の絶対値が20以下の全 Hom で零になる。共通の重み零部分は Koszul 収縮を持つので非平坦な特殊化にも使える。後者の式で可逆な $l_z$ による次数付き共役が最高外積を反転する。中央のラベルだけに関する全入力での反例であり、正の bounding cochain を保つ幾何的な継続の反例ではない。差21では $l_z,l_wl_xl_y$ の重みが分かれ、§3.99 の八対象が反転を排除する。八対象の各一個削除での整数解は四入力まで。

[§3.109](papers/sections/ams-sign-pearl.tex) は被覆と両立する模型で、順序付き実境界の四入力を $0,\alpha,1-\beta,1$ に取る。[Sheridan の円錐曲線](https://arxiv.org/abs/1012.3238v3) Proposition 5.13 に対して実評価の行列式は $16$、二つの三角形との間の領域の行列式は双方 $-1$。残る向きは二節の貼合せと懸垂の変更、Morse から cap への移送に分ける。Corollary 2.11 と p.56 の $n-\mu_M$ の記載は代入が合わず、向きの異なる射の添字には補集合を使う。この違いから補正前の符号自体は決まらない。

[命題3.370](papers/sections/ams-mixed-higher.tex) で関手 $F$ の微分を $U_F(DF)-R_F(D\mu)$ に入れる。第二項は先頭のブロック内の挿入で、高次成分があるときに必要。曲率と零次項は正の係数で足し、各係数商では語の直和を取る。中央だけの生成性からは完備化を外せない。対象の同型を持ち上げてから局所化する。これで接続の比較ができても、独立に選んだ円板の比較が残る。

[命題3.375](papers/sections/ams-oc-doubling.tex) は [PS](https://arxiv.org/abs/2203.15482v2) Proposition 7.1 の固定因子系で、積、帯の端、Floer データを別々に保ち、混合ラベルへ一出力の全巡回演算を延ばす。共通の Morse 複体では制限は厳密、別々なら整数コホモロジーへの射影後の濾過ホモトピー。軌道を数え、安定化標点の階乗で割らない。bulk 零、内部節点の制御、最大原理を使う襟、基準概複素構造の条件を保持する。一般の多出力系や高次の道の空間については未決。

[命題3.379・補題3.380](papers/sections/ams-oc-transport.tex) では全対数方向の接続と対を使い、比較の差を $(a,g)$ に分ける。$a$ は $1,M_X,[\mathrm{pt}]$ の共通符号、$g$ は $\Lambda_X=M_X^\perp$ の整数等長写像。単項式環の局所化に増大写像はない。$A^+$ での単位と積分の還元と、$A$ 上の水平性での係数比較を分ける。分数体での自然性は写像の等式にだけ用いる。各有限 $u$ 商の導来引き戻しから完備化する。標数 $p$ で先に微分の核を取ると $p$ 乗を除けず、標数二では符号を検出できない。

[定理3.381](papers/sections/ams-root-twists.tex) の根格子は A 側の通常のコホモロジーの $\Lambda_X$ で、B 側では十二標識の張る部分。B 側の原始周期領域の根の実現は別の問題である。[Ebeling](https://arxiv.org/abs/1905.12435v1) Theorem 34 の消滅格子の結果、[Sheridan–Smith](https://arxiv.org/abs/1709.09439v3) Remark 3.2 の閉曲面上の存在、[GHS](https://arxiv.org/abs/0810.1614v1) Propositions 3.3–3.4 の群論を区別する。本稿では指定十二個の反射から Eichler 変換を実際に生成し、領域内に台を持つ語の作用と族の球面ツイストの混合複体上の作用を合わせる。

[定理3.382・系3.383](papers/sections/ams-oc-detector.tex) の下界は正確な主小行列式検査と不定直交補の無限位数の自己同型による。九元で代表元を1に揃えると、負・零・正は 9,801、71,133、45,036。十元 $1,2,3,5,6,8,9,11,12,13$ では直交補が $4I_2$ で、固定群が消える。一模型の自己同値の像は $\{\pm1\}\times O^+(\Lambda_X)$。[Huybrechts–Macrì–Stellari](https://arxiv.org/abs/0710.1645v4) Theorem 2 と代数的 Mukai 格子の指数を用いる。これにより一模型なら連続十個でもよい。条件は単位類の像と一つの積分値に課す。関手そのものの一致、作用の忠実性は主張していない。

### 算術的実現の基底と独立計算（§§3.115–120）

[定理3.384](papers/sections/ams-tate-descent.tex) では閉変数の局所化後の $p$ 進完備環を $B$、$B_0=B/p$ とし、絶対 $T=\mathrm{THH}(B_0)$ 上で原始部分の二つの余ファイバー列を構成した。下から $\Sigma^{-2}T,T^{10},\Sigma^2T$ の三段で、完全化 $R=B_0^{\mathrm{perf}}$ へ移すと分裂するが、$B_0$ では両方とも非分裂。第一列の連結射の十成分は $\pi_1TC(B_0)$ 上で $\Z_p$ 線型に独立で、$\Omega^1_{B_0/\mathbf F_p}$ には共通符号まで $d\log q^l$ として写る。一次形式だけから TC の類そのものを Kummer 類とは同定しない。$TP,TC^-$ の制限像は整係数と法 $p$、偶数次 $TC$ では全ての法 $p^n$ まで決定。全有限精度への拡張と中間基底の選択は §§3.131–132 を参照。[BMS](https://arxiv.org/abs/1802.03261v2) の層としての偶数性と環での値を区別する。$TC$ のテンソル基底変更は使わない。アフィンのサイトの上界を曲面全体に移さず、絶対 de Rham の点切断で基底の項を除く。

[定理3.388](papers/sections/ams-section-search.tex) は有限体上の超特異点から一つの拡大次数 $e\le210$、$d=2+S\cdot O\le24p^{2\sigma}$ の探索で Mordell–Weil 基底を求める。[定理3.389](papers/sections/ams-section-modules.tex) でグラフの斉次イデアル $J_S(6d)$ を境界 McKay で検査し、非負次数の導来切断を取ってから行列因子分解を作る。変形側の圏の入力数86は標識付き極小模型の係数を復元するための上界。一般の加群の高次演算に同じ上界は使えない。

[定理3.390・系3.391](papers/sections/ams-three-sections.tex) は標数三の $z^2-y^3+y-x^7+ux^3+vx^4$ で、被約 Artin 層の一連結成分を $[\mathbf A^2/((\Z/3)\rtimes\mu_{28})]$ と決定した。原点で短い切断756本、十二本の Gram 行列式729、法三の階数6を検算。六つの差の切断に対し $x^3,x^4,x^5,xy,x^2y,x^3y,x^4y,y^2,xy^2,x^2y^2$ の順に接触次数は $\infty,\infty,28,11,5,13,2,28,1,1$。無限の二方向には族の証明を使う。計算は28次までの切断の方程式で、十八組の加群行列は [§3.133](papers/sections/ams-section-mf.tex) で別に計算した。全係数の標識付き模型で行い、局所化済みの Novikov 環に有限体点を仮定しない。

[定理3.392](papers/sections/ams-rational-slopes.tex) の増大率は切断を整にする最小の正整数冪の付値を桁数で測る。素数を固定したまま $0<\theta<1$ の任意の有理数を実現し、最終周期まで得る。[定理3.393・系3.395](papers/sections/ams-singleton-decision.tex) は互いに素な二つの一文字ブロックで有理関数に対する有限判定を与え、一般配置では上界1と実際の任意の有理傾きとの隔たりを示す。各固定精度で長い語の検出が止まることは一様な整冪の存在を意味しない。[Xin](https://arxiv.org/abs/math/0409190v2) の留数変換と Rowland–Yassawi の有限オートマトンを用いる。以上は既知の入力を区別した草稿の主張であり、独立査読と包括的な先行性確認は残る。

### 全方向の平坦性と絶対 de Rham 比較（§§3.127–130、3.135–136）

[定理3.404](papers/sections/ams-mixed-simplices.tex) では二段の巡回分割で、微分した関手の出力と先頭が初めて合流する位置を指定する。一導分なら三角形のホモトピーまで指定でき、その四面体での交代和は鎖上で零。補助単位を先頭に持つ入力で二次の演算が零でも、先に微分した語の単位を除く二項は残る。[Sheridan Appendix B](https://arxiv.org/abs/1510.03795v3) の一関手の公式を合成するだけではこの補正は得られない。[定理3.405–系3.408](papers/sections/ams-mixed-cylinder.tex) は混合ラベルを一度同時に作れるとき、共通の鎖複体への写像柱により逆を含む任意の列を扱う。

[例3.409](papers/sections/ams-oc-neck.tex) は曲率零、円筒全体の二乗積分 $O(1/R)$ でも二枝の値が Hamiltonian の時間一の流れだけずれる局所例。穿孔の外での滑らかな収束だけから節点での照合を推論しない。全空間の双円板で標的方向二階、座標方向一階の評価を課す。これで相対延長とグラフの極限を扱える。[定理3.412](papers/sections/ams-oc-flags.tex) は一出力の比較で単体の変数を根だけに付ける。同じ積を全ラベルに要求しない。制限は一つの混合圏から取り、通常の帯と破断の貼合せ、標点・因子に関する仮定を維持する。異なる因子系の任意の選択を同時に実現したわけではない。

[定理3.423・系3.424](papers/sections/ams-flat-lift.tex) では $T_i=uD_i-I_{\partial_i\mu}$ を入力にできる。$ip,dh,hd$ の三ブロックで対角化し、可縮部に $-hS_1^2$ を入れてから有限共役で一次を戻す。単にコホモロジーの平坦接続を引き戻すだけだと、元の \(T_i\) と比較の \(K_i\) が残る保証はない。辺の一次の差が消せるのはコホモロジーの奇数部分が零だからで、三角形では偶数部分が残る。この差の除去と延長が成立する範囲を §3.140 で扱う。

[Dolgushev–Tamarkin–Tsygan §5, Proposition 2](https://arxiv.org/abs/0902.2202v2) は周期化後の高次作用からの超接続、[Antieau Remark 3.6, Theorem 3.7](https://arxiv.org/abs/2511.14731v1) は絶対周期巡回の濾過による一般論。[定理3.425](papers/sections/ams-absolute-rees.tex) の比較では普遍平滑開集合で、絶対 **de Rham** の基底形式を全て残す。$t=2$ の形式次数 $r$ の障害は相対次数 $3-r$ にある。$r=3$ だけに生じ得る $H^0$ 成分を、隣接する境界曲線の交点切断への制限のファイバーで除いた。最高次の絶対代表は二曲線の遷移関数の対数微分の積。$u$ を割らずに済む。乗法的な同定、標準的な絶対巡回濾過との全次数での比較、任意の導分の降下は別問題。

### 球面の標識と Hasse 係数の直接計算（§§3.121–126）

[定理3.396](papers/sections/ams-lift-tree.tex) の森の条件で十二個まで減らせるのは $z^2$ 係数が単元になる側。生成の下界は直和因子の追加を許さない。中央の八個を先に固定するとその Euler 階数は六なので、森の条件にはさらに六個が必要で、非連続十四個の例がある。中央の連続窓の最小長22と区別する。[定理3.398・補題3.399](papers/sections/ams-spherical-grid.tex) で球面の矩形と $B$ の標識を相互に移した。辺に沿って高さを取ると、双対成分の減少量の総和が入力数を抑える。辺を選び直しても全ファイバーの同型類は保たれる。

[定理3.400](papers/sections/ams-hasse-arity.tex) の標構付き問題で必要十分な最大入力数は $p\le37$ で $2p$、41 で 74、それ以降 86。重み40の係数はなく、36 の係数と四つの重み一を取れる。下界は全係数側の平滑な二点による。鏡の標構 $\Omega_W/\tau$ での Hasse 係数は一なので混同しない。[定理3.401](papers/sections/ams-hasse-square.tex) は標数二で球面四つの間の積を使う。一つの正方形の124個の次数の合う四入力成分について、関手の三入力による境界の双対を法二で消すと、閉じた三語の全巡回移動という証明書が取れる。検算はこの短い証明書を直接確認する。入力語の向きは dg と逆。標数三では四入力の基底変更が六入力の式に作用するので、同じ線型消去だけで済むとは限らない。

[命題3.402](papers/sections/ams-cap-normalization.tex) の最高点の定数円板では、長さ零の正の座標と $\sigma^\vee\sigma$ の評価の順が違うので trace は −1。従って八対象の汎関数にこの最高元を入れると $s=L(x_P)$ となる。[混合三角形](papers/sections/ams-cap-mixed.tex) の生成元を、既存の非反転の Morse 模型の球面の向きと照合する際に行列式の比較が要る。符号の省略を含む既知の複素数係数の記述だけから整数上の $s=-1$ を結論しない。

### 制限像、行列、一次元での整冪（§§3.131–134）

- [定理3.414・系3.415](papers/sections/ams-tate-kummer.tex) では $R=B_0^{\mathrm{perf}}$ の基底を変えず、中間の十列を $1+\mathrm{Mat}_{10}(I)$ で変更して共通符号まで Kummer 類に揃える。$I=\mathcal F^1\pi_0TC$ は平方零。$J=\mathcal F^2\pi_1TC$ の $J/pJ$ に第二外冪への全射、従って次元45の商がある。全次元を45と決めたわけではない。[BMS §§7–8](https://arxiv.org/abs/1802.03261v2) と [CMM Corollary 6.9](https://arxiv.org/abs/1803.10897v2) の射を照合した。結晶への写像で見える商と実際の TC の類を区別する。
- [定理3.416](papers/sections/ams-tate-finite-image.tex) で各指数 $u$ の第一成分の必要付値は $\max(0,n-\nu-\mu-2v_p(u))$、第二成分は $-p^\nu u h_u$。法 $p^2$ では $TP$ の $Q_i^p$ に非零の第二成分が現れる。有限係数の $\mathrm{can}$ の単射性は使えず、$\varphi$ と分担する。法二でも Moore スペクトルの積を仮定しない。混標数のスペクトルの分裂や $TC$ の単純なテンソル基底変更を意味しない。
- [定理3.417・命題3.418](papers/sections/ams-section-mf.tex) の $\mathbf F_{729}$ の元は三進桁表示。奇自己射の566列から階数475。$\lambda_1$ の接方向の一例で二次障害は432。十二組の6次行列と六組の22次行列の両積を検算した。六組の高次障害は §§3.145–146 で独立に取り直した。
- [定理3.419–系3.422](papers/sections/ams-line-power.tex) では [Xin §2, Lemma 2.3](https://arxiv.org/abs/math/0409238v1) の Gessel 分解を使い、両端のモニック剰余での法素数のスカラー条件に帰着した。純非分離の重根を先に捨てると最小冪を誤る。二つの列 $(2),(2)$ を同じ変数にするとブロックの根が合流する。独立変数を使う分類と特殊化後の例を分ける。一般の無限級数を入力として有限停止を主張していない。

### 任意基底の標識と、中央の向きの監査（§§3.137–139）

[定理3.428](papers/sections/ams-marked-arbitrary.tex) の要点は、特異な圏の自己同値の核に有限表示を要求しないこと。降ろすのは斉次座標変換の有限個の係数だけであり、任意に与えられた射をこれと照合する段階では、全捻りを与える局所化の随伴を移す。[Toën Theorem 7.2(1)](https://arxiv.org/abs/math/0408337v7) と [Keller §§2.1, 4.5–4.6](https://arxiv.org/abs/math/0601185) の導来加群圏・双加群の表示を適用する。基底変更する対象に余単位と三角恒等式を含める。幾何側は [Rizov の Notations, Definition 1.1.5, Theorems 3.1.1, 4.3.3](https://arxiv.org/abs/math/0506120v2) の基底の範囲と有限表示性を確認。古典的 fppf スタックの比較であり、任意基底での全ての無限積の基底変更を含まない。

[定理3.429](papers/sections/ams-grid-fibres.tex) の検査は各三角形を三つの始点から一周する必要がある。幾何ファイバーで自己 Hom の次数 0 と 2 が離れているため、非被約な局所環でも微分を消せる。一般には十二対象が厚く生成することを入力とする。平滑な場合には生成性も各幾何ファイバーで検査できる。スタック化前の表示で、左下の最高次 $T$ と全域木の十一辺の Picard 類を忘れない。各対象の直線による捻りを許すなら $T$ だけが残る。

[命題3.434](papers/sections/ams-sign-flag.tex) の $s=-\tau_0\tau_2\rho(C,e_P)\rho(e_P,P)$ は、非反転臨界点を増やした符号付き整数模型での条件付きの簡約。[Sheridan, pairs of pants](https://arxiv.org/abs/1012.3238v3) §4.7 は符号を省略し、Definition 5.2 は完全 Morse 関数を使う。Propositions 5.4–5.5, 5.10–5.13 の解析を使う際も Lemma 5.9 で新しい三入力まで消してはいけない。[同, big relative](https://arxiv.org/abs/2511.01656v1) Definition 2.10 の挿入順と §4.1 (21)、Appendix C.2 の標点順を区別する。二つの比較で同じ幾何的基底を使うまで $s=-1$ を無条件には結論できない。

### 高次比較、対と絶対杯積（§§3.140–143）

[定理3.435](papers/sections/ams-flat-diagrams.tex) の仮定の下では、高次の語を形式次数零、次に一次で修正して、全ての辺と三角形の一次項を同時に保てる。形式次数二で失敗する抽象例は四面体の境界で、たった一つの三角形の一次項を変数と微分方向が異なる $y\,dx$ にする。二形式の全三角形にわたる符号付き和を辺で変えることはできない。この例は巡回分割で得た実際の比較が失敗するという例ではない。

[補題3.438](papers/sections/ams-flat-pair.tex) の積は幾何側のテンソル積を移したもの。Mukai 座標で単位 $(1,0,1)$ のまま通常の杯積に合わせると、二乗の差は標数二でも残る。第三成分から第一成分を引く。福谷側の通常の杯積をそのまま水平に保つことはできない。単位類の像から積の保存だけを判定する最小数は八であり、全作用を決める十とは別である。[Antieau Theorem 1.1, §3](https://arxiv.org/abs/1808.05246v1) の乗法的濾過、[Sheridan §5.4](https://arxiv.org/abs/1510.03795v3) の対と接続の符号を照合した。後者の反線形な変数に注意する。[定理3.445](papers/sections/ams-flat-pair-bar.tex) で課す共役転置の条件は二入力である。

[定理3.446・系3.447](papers/sections/ams-absolute-cup.tex) で境界曲線への制限と楕円反転により、二入力の障害を $Q^r=\Omega^r\otimes F^{4-r}(V_0^{\otimes3})$ の対称な二次の類に帰着した。整数で $2e=\nabla h$。次は $h$ の三巡回和の法二の閉一形式を具体化して閉じた持上げを探す。曲線への制限では二形式そのものが零になるため、一変数試験の成功から普遍基底での消滅を推論できない。§3.148 の標数二の対の障害とは係数も複体も異なる。

### 小標数の最小部分圏と標数三の行列計算（§§3.144–146）

[定理3.448](papers/sections/ams-hasse-support.tex) の入力は標構を固定した全係数側の最小模型の制限。$X_{ij}=E_{5-i,1-j}$ で、下・上・両方を 1,2,3 とする。最大入力数 $2p$ のとき、標数二では 33,132 の平行移動、三では 333,1332,2331,11322 の平行移動が最小。包含順序で極大な失敗例は 40 と 16。検出する列の整数余核における位数は成功例でちょうど $p$、失敗例で一。整数消去後の行を追い、元の全行で再検査する。標数三では $B_4 g=-\mu^4$ を一度解き、$2L(\mu^6+[\mu^4,g]/2)$ を読む。六入力単独では一般の基底変更を扱えない。三で二の逆元を使い、三の逆元は使わない。これらの入力は有限個であり、Hasse 係数が一に規格化された鏡の特殊な標構での下界を述べていない。

[定理3.451](papers/sections/ams-mf-jets.tex) の六行列で $T^2=f$ に対して $W$ を $W+g$ に変えると、$T'^2=f-g$ なので障害の第一項は $+g$。共通次数付き自由項での行列問題に還元するのに必要な完全忠実性は閉点で使う。六曲線を分離する次数は $1,1,2,4,10,28$。行列式の 565 は $\mathbf F_{729}$ の三進符号であり、素体の整数ではない。十三曲線の検算と二十一変数の有限次数帰納を区別する。[定理3.454](papers/sections/ams-mf-conormal.tex) の $u(\delta)^3=-t^{-1}$ は 756 ラベルで検算。共通係数 $\kappa=\pm1$ は未確定。余法空間 $I/\mathfrak m I$ の表示を形式群の全障害級数に置き換えない。

### 標数 p の原始 TC と一文字ブロック（§§3.147–151）

[係数](papers/sections/ams-tate-coefficients.tex) では [BMS Proposition 8.4 の証明](https://arxiv.org/abs/1802.03261v2) と [CMM Proposition 2.26 の証明・(12)](https://arxiv.org/abs/1803.10897v2) を用いる。層上の消滅とアフィンの切断での消滅を分け、Laurent 指数には共通の下界を課す。$J/pJ$ の定数項は次元45、負の座標を持つ各 $p$ 非可除指数の成分は次元36。[二つの連結射](papers/sections/ams-tate-second.tex) は完全化上の基底を保ち、$c=\epsilon k,\ b=-\epsilon G_X^{-1}k^t$ に同時に揃う。第二の射の持上げはホモトピー類だけが一意。二で対まで揃える際の障害群の次元220の商は、障害類の値を計算したものではない。[原始 TC](papers/sections/ams-tate-primitive-tc.tex) は次数 −2 から 12 の外で零、全て無捩れ。法 p の次数零の定数成分は次元54、上の各負の指数では53。混標数での分裂を主張しない。

[特別な変数の判定](papers/sections/ams-singleton-rays.tex) は関係錐の原始端射線を列とする行列の一行を調べる。その行の非零成分が一個で $\ell$ 冪なら、それが $\ell$ 進での最小整冪。その他はどの正整数冪でも整にならない。[Beck–Haase–Sottile Theorem 7 と Lemma 8 の証明](https://arxiv.org/abs/math/0506466v4)、[Dupraz–Monin Lemma 2.6](https://arxiv.org/abs/2610.38674v1) の既知の母関数の分母と、[定理3.464](papers/sections/ams-singleton-limits.tex) の符号付き共通差分による傾きの判定を分ける。全ての一文字配置で傾きは零か一になるが、一般の有理関数での極限の一斉消滅の有限判定は未決である。

## 標識付きモジュライ比較の定式化と着手点

第一目標は標識付き圏と標識付き K3 のモジュライの整数上の比較、第二目標は整数係数の族としての HMS である。第一目標について、十二標識からの全 Morita 射の復元、arity 正規形による内在的対象の分類、全標数の Weierstrass 復元を合わせ、§3.137 により全スキームの fppf site 上で内在的な平滑圏モジュライと全 $H_{30}$ 豊富 $M$ 標識付き K3 モジュライの同値を得た。非被約・混標数基底、基底変換・降下と CY/Hodge 標構を含む古典的同値である。第二目標は、固定した鏡写像の完備モノイド環の平滑開集合上で整族 HMS の証明を得た。中央の次数付き lift を追跡して比較の選択への依存を判定し、有限個の細分で同時に比較を構成した。積分 trace を固定して Ω/τ_GP に規格化した族同値の総括は [定理3.192](papers/sections/ams-framed-integral-hms.tex#L297) にある。優先順位は `00_research_plan.md`、Cloud Codex の環境手順は `CODEX.md` を正本とする。

### M1・M3：十二標識と全Morita射の復元

普遍21係数空間を $S=\operatorname{Spec}\mathbf Z[\mathbf a]$、十次元三角群を $G$、$H=G\rtimes\mathbf G_m$、$S_{\rm sm}=D(F_{504})$ とする。幾何側の商 $[S_{\rm sm}/H]$ と標構付きの $[S_{\rm sm}/G]$ は M2 で全 $H_{30}$ 豊富 $M$ 標識付き K3 の対応するモジュライと同定する。一般基底の商は torsor と降下データを含む fppf 商スタックであり、単なる軌道集合で代用しない。

圏側では十二対象・冪等元・単位・次数零の binary 積を標識する。$B_{\mathbf Z}=\mathbf Z[A_6]\otimes\mathbf Z[A_2]$ は矩形道代数、$\mathcal A_{\mathbf Z}=B_{\mathbf Z}\oplus B_{\mathbf Z}^{\vee}[-2]$ は既存本文の規約である。$\mathbf Z[A_n]$ は一方向に向きを付けた Dynkin quiver の道代数で、本文の $S_{ij}$ では矢が $(i+1,j)\to(i,j)$、$(i,j+1)\to(i,j)$ となる。対象の個数や数値的 $K$ 類だけを標識する問題とは区別する。

| データ | 内在的な標識と現在の射程 |
| --- | --- |
| 圏と十二標識 | $D$ 線型 proper・idempotent complete な dg/安定圏と生成対象 $S_{ij}$、次数零の道代数 $B_D$ の標識。導来 Hom は次数0・2に集中し各 cohomology は有限射影。平滑 K3 比較では相対 smoothness も要求 |
| 射と二同型 | Morita 同値 $F$ と十二対象の比較同型で、指定 $B_D$ の矢と可換するもの。二同型は比較同型と可換する可逆自然変換。古典的射は二同型による同型類 |
| 内在的な列 | 固定 perfect $B_{\mathbf Z}$ 加群と圏内の評価写像から全正列 $(L_r,s_{r-1})$ を構成済み。係数族では $(M_r,w)$ と一致。M4 の全対象分類により、内在的条件を満たす全対象についても局所的にこの列へ同定される |
| CY 標構と直線 | 非退化な proper/right 射の類 $\operatorname{HH}_D(\mathcal P)_{hS^1}\to D[-2]$ を指定。保存 homotopy は追加しない。既存係数族間では原始類の保存が復元スカラー $t=1$ と一致。直線版では重み付きスカラーが残る |
| 基底変換と降下 | §3.137 で任意の基底変更との両立を用い、古典的 groupoid を fppf stack 化する。全対象の係数族への実現と射の完全忠実性から商スタック同値を得る。代数性・局所有限表示は有限型 Artin 商から従う |

**全係数の Hom と $B$ 関手。** $R_0=R_W/(w)$ の Cartier restriction と右随伴は perfect 対象を保存して特異圏へ降りる。安定化前の有限加群 $Q$ の非分裂 Postnikov 三角 $Q\to i^!i_*Q\to Q(1)[-1]$ と三因子の Hom 計算から、十二対象の Hom は全係数で次数0の $B_D$ と次数2の双対だけとなる。自己交差の分裂は使わない。$B_D\leftarrow\tau_{\le0}\operatorname{End}(\bigoplus S_{ij})\to\operatorname{End}(\bigoplus S_{ij})$ から、自然な完全関手 $I_{\mathcal P}:\operatorname{Perf}B_D\to\mathcal P$ を得る。証明は lem:marked-twelve-hom-all-bases、lem:marked-binary-induction。

**十二標識から全正列への構成。** 固定整数境界環 $R_0=\mathbf Z[x,y,z]/(z^2-y^3-x^7)$ について、$U_r=R_0(r)/R_0(r)_{\ge0}$ の安定化 $U_r[-1]$ を、三因子の tilting 同値で固定 perfect 加群 $P_r^\partial$ へ移す。三乗法行列と作用差の Koszul–Tate 分解が有限整数入力である。$2\le r\le43$ の加群階数は最大23、三因子 MF の全 rank は最大184。$C_r=I_{\mathcal P}(P_r^\partial)$ は係数族で $i_*\mathcal O_{V(w)}(r)$ に対応する。

最初の対象は四対象の二重 fiber で、正確な shift は $L_1\simeq S_{11}(-20)\simeq S_{11}(1)[-1]\simeq M_1$ である。以後、
\[
V_r=\mathrm R\operatorname{Hom}(C_r,L_{r-1}[1]),\qquad
L_r=\operatorname{fib}\bigl(C_r\otimes_D^{\mathrm L}V_r\xrightarrow{\mathrm{ev}}L_{r-1}[1]\bigr)
\]
と定める。係数族では $V_r\simeq D$ で、恒等写像の境界像が $M_{r-1}\xrightarrow w M_r\to C_r$ の拡大類の生成元となる。従って全 $r>0$ で $L_r\simeq M_r$、隣接射も $w$ である。中央 Artin の剛直性からの推定ではなく、全係数・任意 Noether 基底での普遍拡大の構成である。証明は thm:marked-twelve-flag-reconstruction、座標復元への適用は cor:marked-twelve-coordinate-reconstruction。

**四十三の通常 Hom 窓と四十二の Morita 窓。** $\mathcal H_{43}(W)$ では、隣接射の規格化と $w$ の非零因子性により、開始対象に依存しない重み42までの積を得る。生成元の重み1,6,14,21と関係の重み42を復元できる（thm:marked-finite-graded-reconstruction）。$N\le42$ の通常 Hom と合成には重み41以下しか現れず、全係数を検出できない。$\mathbf Q$ 上の $W_0$ と $W_0+w^{42}$ の例を含む限定的最小性は prop:marked-window-length-sharp。

全圏上の Morita 同値では四座標の Koszul 立方体の有限極限・余極限を使えるので、四十二個の連続 twist 上の自然同型を上下に全 twist へ延長できる。辺の augmentation/coaugmentation と負 Ext の消滅により coherence と一意性を確認する（prop:marked-window-twist-extension）。42対象を保存する Morita 同値からも座標同型を復元できる（cor:marked-forty-two-categorical-reconstruction）。**42の最小性は未主張**で、43の通常 Hom 最小性と矛盾しない。

**全関手の復元と二同型。** 全 twist の通常 Hom 圏を次数付き自由加群 $R_W(n)$ の圏と同定し、負 Ext 消滅によって自然変換を coherent に持ち上げる。導来加群圏の自由余完備化と sheafification の導来 localization を通じ、全 perfect 圏上の関手を復元する（prop:marked-all-twist-morita-rigidity）。従って42対象を保存する同値の自然同型類は $w$ 固定の次数付き座標同型と全単射で、核は零である（thm:marked-finite-morita-rigidity）。通常 Hom 上の恒等性だけから高次関手の恒等性を推論していない。十二標識からの列の構成と合わせた全比較は thm:marked-twelve-morita-full-faithfulness、内在的十二標識スタックへの完全忠実性は cor:marked-twelve-moduli-fully-faithful。

関手の自然自己同型は共通スカラー $D^\times$ であり、一つの標識対象上の比較を固定すると曖昧さは消える。同じ復元座標を持つ標識付き射の間には一意の二同型があり、像上の射と二同型は fppf 降下に両立する（cor:marked-finite-flag-descent）。全対象の本質的全射性は M4 で別に証明し、その実現の選択を貼り合わせる際にこの一意性を使う。

**CY のスカラー。** 復元環同型 $\theta_F:R_W\to R_{W'}$ の先頭係数を $(t^6,t^{14},t^{21})$、原始汎関数を $\vartheta_W$ とすると、
\[
\vartheta_{W'}\circ\operatorname{HH}(F)=t\vartheta_W,
\qquad F_*\vartheta_W=t^{-1}\vartheta_{W'}.
\]
従って原始 CY 類を固定する射はちょうど $t=1$、直線を保つ版は $H=G\rtimes\mathbf G_m$ に対応する（cor:marked-morita-cy-scalar）。幾何引戻しは $\mathcal X_{W'}\to\mathcal X_W$ の向きで、二形式の倍率は $t^{-1}$。正係数作用 $s$ とは $t=s^{-1}$ である。保存 homotopy を追加する高次問題とは区別する。

**対象の分類との接続。** proper/right CY 双対性から binary 代数を決定し、最小模型と全 arity の正規化によって係数族への実現を得る。M4 で全 CY 類まで規格化し、ここで得た射の復元と組み合わせる。MF の内部次数シフトと window 上の $\mathcal O(1)$ tensor は、自動的には同一視しない。

### M2：全標数の点復元と整数上の幾何的モジュライ同値

全 $S_{\rm sm}$ 上で境界は $O,E_0,\ldots,E_8$ の相対 Cartier 因子として標識され、主成分は $C=\operatorname{strict}(w=0)=E_4$ である。有限底上の族は切断付き一般 Weierstrass 平面三次曲線そのもので、任意標数で各有限ファイバーは幾何学的に整である。唯一の可約な垂直ファイバーは指定された無限遠であり、交点計算から
\[
H_n=nO+(2n+1)F-\rho,\qquad H_n^2=2n(n+1)-620,\qquad n\ge30
\]
は原始的な相対豊富因子となる。ordinary 条件や有限判別式の単純零点条件は不要である。任意 Noether 基底上の証明は lem:marked-finite-weierstrass、thm:marked-boundary-ample。

各境界成分の $h^0=1,h^1=h^2=0$ と perfect pushforward の基底変換から、相対 Picard 類だけで実際の有効因子を復元できる（cor:marked-boundary-recovery）。主成分以外を除いた $V$ と全境界を除いた $U$ に対し、
\[
\mathcal F_n\Gamma(U,\mathcal O_U)=\Gamma(V,\mathcal O_V(nC))
\]
は重み $(6,14,21)$ の次数濾過に一致する。境界 torus の次数一単項式 $m=z/(xy)$ と $q=w/m$ により初項を検出し、非零な冪零係数も消えない。Rees 環から斉次座標環を復元することで、全 $M$ 標識付き同型を三角座標変換として復元する。証明は lem:marked-boundary-pole-filtration、lem:marked-graded-triangular、thm:marked-k3-full-faithfulness。

引戻しの向きを $\gamma(W')=\lambda^{42}W$ とすると、先頭係数は
\[
a^7=b^3=c^2,\qquad \lambda=c/(ab),\qquad
(a,b,c)=(\lambda^6,\lambda^{14},\lambda^{21})
\]
となり、根の抽出や素数の除法を使わない。原始形式は $\phi_\gamma^*\Omega_{W'}=\lambda^{-1}\Omega_W$、順方向の直線作用は character $\lambda$。従って標構を固定する群は $G$、直線を保つ群は $G\rtimes\mathbf G_m$ である。
\[
[S_{\rm sm}/H]\longrightarrow\mathscr P_{M,H_{30}},\qquad
[S_{\rm sm}/G]\longrightarrow\mathscr P_{M,H_{30}}^\omega
\]
はいずれも完全忠実で、標構忘却の正方形は $2$-cartesian。全て fppf torsor の降下と両立する。

**全整数上の開埋込み。** 標的 $\mathscr P_{M,H_{30}}$ は全整数上滑らかな相対次元十の Deligne–Mumford スタックである。標識格子 $M$ の Gram 行列が unimodular なので、十個の Hodge Chern 類は標数二を含め線型独立であり、線束の延長を課す十方程式の微分が独立となる。偏極の平方 $H_{30}^2=1240$ を逆転しない。係数商も相対次元十で滑らかであり、上の完全忠実性が比較射を表現可能な monomorphism にする。同次元性から接写像が同型、局所有限表示と余接複体の判定から étale となるので開埋込みを得る。Hodge 標構版も $2$-cartesian 平方による基底変換で開埋込みである。証明は lem:marked-k3-stack-smooth、thm:marked-k3-open-immersion。

**豊富標識が強制する境界と楕円性。** 任意の代数閉体上の $H_{30}$ 豊富な標識に対し、$O,E_0,\ldots,E_8$ の各類は $D^2=-2$、$H_{30}D=1$ を満たす。Riemann–Roch と豊富性から各類は一意な滑らかな有理曲線である。$F$ は nef・原始・平方零で、$|F|$ は切断 $O$ を持つ種数一束を定める。他に可約ファイバーがあれば零切断と交わらない成分の $H_{30}$ 次数が零になるため、指定された $II^*$ ファイバー以外は整である。これらは perfect pushforward により Noether 基底の族でも復元できる（prop:marked-ample-forces-boundary）。quasi-elliptic なら既知の Euler 公式 $24=4+\sum_b(e(Y_b)-2)$ が成立するが、唯一の可約ファイバーの Euler 数は $2\cdot9-8=10$、他の整ファイバーは cuspidal で Euler 数2となり、右辺は12で矛盾する。これにより標数二・三も含め楕円性が従う（lem:marked-no-quasi-elliptic）。楕円束の wild conductor 項を quasi-elliptic の公式へ加算しない。

**一般 Weierstrass 模型。** $O^2=-2$ より基本線束は $\mathcal O_{\mathbf P^1}(2)$。$\mathcal E_n=\pi_*\mathcal O_Y(nO)$ と切断の法線束を用いる完全列から、極次数2・3の生成元 $y,z$ を全体で選ぶ。最高極係数の帰納により全 $\mathcal E_n$ を生成し、極次数6の関係から $\deg a_i\le2i$ の一般 Weierstrass 式を得る。平方完成や三次式の二次項の消去は不要である。有限底の全ファイバーは整なので $\mathcal O(3O)$ はそこで相対豊富であり、切断環の相対 Proj は元の $Y$ を回収する（lem:marked-global-weierstrass-model）。

**局所 $II^*$ 正規形の有限 jet による大域化。** $s=1/x$ とし、Tate 算法で局所係数の付値を $(1,2,3,4,5)$ 以上、最後だけ正確に5とする。局所の変換パラメータ $(r,\sigma,\tau)$ の次数4・2・6までを取り、$\mathcal O(4),\mathcal O(2),\mathcal O(6)$ の全体の切断へ延ばす。正規化後の式との相対変換では、$\delta\tau=\tau_0-\tau-\sigma(r_0-r)$ の交差項を含め、パラメータの付値が $(5,3,5)$ 以上となる。整数係数の変換公式による係数誤差は $(3,4,5,6,8)$ 以上なので、局所の必要付値と五次の非零係数が保たれる。従って全体で $\deg(a_1,a_2,a_3,a_4)\le(1,2,3,4)$、$a_6=cx^7+\sum_{j=0}^6a_{6,j}x^j$、$c\ne0$ を得る。$x'=cx,y'=c^2y,z'=c^3z$ によって $c=1$ にでき、根の抽出も二・三・七の除法も不要である（lem:marked-global-tate-normal-form）。形式級数そのものを大域的な座標変換へ延長したのではない。

**全幾何学的点の実現と全整数上の同値。** 上の式を重み $(1,6,14,21)$・次数42で斉次化すると $W\bmod w=z^2-y^3-x^7$、係数数は $2+3+4+5+7=21$ となる。有限底は元の滑らかな $Y$、既存の境界解消も境界に沿って滑らかなので $W\in D(F_{504})$。同じ楕円曲線の極小正則模型の一意性と拡大 $E_8$ グラフの自己同型の自明性により、元の標識付き $Y$ と同型となる（thm:marked-k3-geometric-surjectivity）。既にある開埋込みが全幾何学的点を含むため、Noether fppf site 上で
\[
[S_{\rm sm}/H]\simeq\mathscr P_{M,H_{30}},\qquad
[S_{\rm sm}/G]\simeq\mathscr P_{M,H_{30}}^\omega
\]
を得る（cor:marked-k3-integral-equivalence）。M4 と合わせ、内在的な平滑圏の直線版・CY 標構版も対応する K3 モジュライ全体と同値である。非被約・混標数基底の同値は全射な開埋込みから従い、体上の座標正規形をそのまま一般基底へ延長した推定には依存しない。

**一次資料と貢献の区別。** Rams–Schütt, *24 rational curves on K3 surfaces*, [arXiv:1907.04182v3](https://arxiv.org/abs/1907.04182v3), §5, p7, (5.7) とその直後の additive 性を確認した。全剰余標数の局所正規形は Tate, *Algorithm for determining the type of a singular fiber in an elliptic pencil*, [原紙PDF](https://wstein.org/Tables/antwerp/tate/tate.pdf), §8, pp51–52, Steps8–10、変換公式は §2, p38, (2.2) を確認した。一般 Weierstrass 構成の参照は Schütt–Shioda, *Elliptic surfaces*, [arXiv:0907.0298v3](https://arxiv.org/abs/0907.0298v3), §§4.8–4.10・12.7。この既知入力を固定した豊富標識へ適用し、有限 jet の大域化と既存の開埋込みを結ぶのが今回の比較であり、一般 Tate 算法や quasi-elliptic 分類の新規性を主張しない。対象は $H_{30}$ 豊富な固定標識に限定され、追加 RDP 解消で $H_{30}$ が nef にとどまる chamber は含まない。全基底への拡張は §3.137 を参照。

旧 thm:weierstrass-marked-open は $\mathbf Z[1/6]$ 上の $\operatorname{Disc}_{14}\ne0$ 開集合に関する開埋込み、lem:general-weierstrass-tangent-injection は旧全整数開集合の接単射である。全 $D(F_{504})$ と $H_{30}$ 豊富 K3 モジュライとの同値は ordinary 条件を外すが、整周期写像や Shimura 側の主張を自動的に同じ開集合へ広げない。標数二の $H'=H_{31}+F$、$(H')^2=1426$、almost self-dual $L_{713}$ と corrected Kim–Madapusi Pera 条件の射程も維持する。

**非被約 Weierstrass 同型の障害。** $D=\mathbf F_3[\epsilon]/(\epsilon^2)$、
$f=z^2-y^3-y-x^7$、$f'=f+\epsilon x^4$ はともに平滑開集合に属する。$y\mapsto y+\epsilon x^4$ は零切断付き一般 Weierstrass 模型の大域同型だが、$C$ に沿う極次数を14から24へ上げるので標識境界解消には持ち上がらない。さらに特別ファイバーとの同一視を恒等に固定した $M$ 標識付き一次変形として両解消は非同型である。三角群と正トーラスの接軌道は $x^6,1,x,x^2,y,z,yz,xyz,xz,x^2z,x^3z$ の線型包で、$x^4$ を含まない。全特殊ファイバー自己同型を割った非同型までは主張しない。証明は ex:marked-nilpotent-weierstrass。

**追加 RDP と豊富 chamber の障害。** 標数零の $z^2=y^3-3y+t^7+t^2+2$ は $(t,y,z)=(0,1,0)$ に $A_1$ を持つ。有限部分の追加解消曲線 $D$ は標識された境界曲線と交わらず、$FD=0$ なので $H_nD=0$ となる。固定境界解消の平滑開集合を超える拡張では、同じ $H_n$ を豊富とせず chamber を改める必要がある（rem:marked-extra-resolution-wall）。全係数スタックの Hodge 保存 DM 射に対する $385$ の指標障害（cor:global-hodge-dm-385）も残る。

### M4：全係数の正規形と内在的圏モジュライ同値

中央 Artin 比較 thm:ams-artin-groupoid-equivalence / thm:ams-scaled-artin-groupoid は、$F_{504}=0$ にある $E_{12}$ 中心への還元を固定する結果である。非形式基底への分類には、任意の形式級数を $t=1$ へ評価する方法を使わず、次の有限性と arity ごとの正規化を用いる。証明の正本は `papers/sections/marked-arity-normal-form.tex` と `papers/sections/marked-intrinsic-essential.tex`。

1. **実 MF 複体への移送。** 中央 Hom 複体 $C(W_0)^q$ は固定 cohomological degree ごとに有限個の重み付き多項式切片の和なので有限自由である。$w$ と第四外積生成元の補助重みを一とすると、係数 $c_\alpha$ の摂動演算子は補助重みを正の $w_\alpha$ だけ上げ、中央収縮 $h$ は保つ。従って $h\delta,\delta h$ は各 $q$ で冪零であり、HPL の逆元は有限和となる。係数の冪零性や完備化を仮定せず、任意可換環上の実際の $C(W(\mathbf c))$ へ移送できる。各 arity では有限個の tree の和である。次数零 $B$ の代表は摂動と可換し、既存の標識も保つ（lem:marked-degreewise-polynomial-transfer）。
2. **全 arity の最小正規形。** $\mathcal A_D=B_D\oplus B_D^\vee[-2]$ 上の指定 binary 積を持つ任意の strictly unital・$E_D$ 相対最小構造を考える。最低未一致重み $w$ の差は arity $2w+2$ の中央 Hochschild cocycle である。全基底の自然接比較で係数補正を選び、残る境界を arity $2w+1$ の gauge で消す。正斉次性により高重み係数は既に一致した部分を変えない。係数重みは42以下なので係数は有限段階で確定し、その後の差は gauge で除去される。無限合成も各 bar 長では有限で、linear part が恒等の実 $A_\infty$ 同型を得る（lem:marked-arity-correction、thm:marked-global-minimal-normal-form）。この代数的正規形は任意可換環上で成立する。
3. **内在的対象の最小模型と CY 類。** Noether 基底の proper 圏では、非退化な right CY pairing が次数二の Hom を $B_D^\vee$ と同定する。次数四が零なので双対部分の積は零で、binary 代数は $\mathcal A_D$ に決まる。$E_D$ 相対 semi-free dg 置換と射影 cohomology から単位を保つ最小模型を取り、上の正規形と実 MF 移送を適用する。実現後の全 cyclic 汎関数の次数二部分は $D\vartheta_W$ であり、指定非退化類は $a\vartheta_W$（$a\in D^\times$）となる。普遍多項式環上の trace の倍率は単元であり、中央で向きを合わせると恒等的に一になる。従って上の一次成分を固定した実現では $a=1$ となり、指定した全 right CY 類を保存する（lem:marked-intrinsic-binary-algebra、lem:marked-intrinsic-minimal-model、prop:marked-intrinsic-proper-realization）。strictly cyclic 最小模型は仮定していない。
4. **smoothness と判別式。** $F_{504}(\mathbf c)$ が単元なら境界解消 $Y_{\mathbf c}$ は平滑・固有であり、その Perf 圏は smooth である。逆に圏の smoothness を全幾何学的ファイバーへ移し、境界 McKay 同値と Orlov の scheme/Perf smooth-proper 判定を適用する。全幾何学的ファイバーが平滑なので判別式は全剰余体で非零、従って $D$ の単元となる。一般基底の scheme と圏の smoothness 判定を無条件に引用せず、体上の判定だけを使う（lem:marked-categorical-smooth-discriminant）。
5. **商スタック同値と降下。** 内在的 proper 圏の古典的 groupoid を fppf stack 化したものを $\mathscr D_B^{\rm fr/line}$、smooth 部分を $\mathscr C_B^{\rm fr/line}$ とする。対象の実現と M3 の全 Morita 射の復元を組み合わせ、§3.137 により全スキームの fppf site 上で
   \[
   [S/G]\simeq\mathscr D_B^{\rm fr},\qquad [S/H]\simeq\mathscr D_B^{\rm line},\qquad
   [S_{\rm sm}/G]\simeq\mathscr C_B^{\rm fr},\qquad [S_{\rm sm}/H]\simeq\mathscr C_B^{\rm line}
   \]
   を得る。標識と可換する二同型の一意性により局所実現を貼り合わせ、標構忘却は $2$-cartesian である。これらは全整数上滑らかな有限型 Artin 商の制限となり、相対次元は標構版11、直線版10である（thm:marked-intrinsic-moduli-equivalence）。M2 の全幾何学的点の実現と合わせ、平滑圏モジュライは全 $H_{30}$ 豊富標識付き K3 モジュライと同値となる（cor:marked-k3-integral-equivalence）。

体上の smooth-proper 判定の一次資料は Dmitri Orlov, *Smooth and proper noncommutative schemes and gluing of DG categories*, Adv. Math.302 (2016),59–105, [DOI](https://doi.org/10.1016/j.aim.2016.07.014), [arXiv:1402.7364v5](https://arxiv.org/abs/1402.7364), Proposition 3.31（PDF p24）。任意の体上の分離有限型 scheme を対象とする。整数係数の homotopy transfer は Markl, *Transferring A-infinity (strongly homotopy associative) structures*, [arXiv:math/0401007](https://arxiv.org/abs/math/0401007), Theorem 5 を用い、単位に対する収縮の正規化を本文で行う。

$m_D^N=0$ で選べる arity 上界 $84(N-1)+2$ は、非冪零基底の一様有限 arity 上界ではない。cyclic 代表の支持 $n$ 偶数、$2r\le n$、$n+2r\le84(N-1)$、$r\le21(N-1)$ も同じ Artin 条件の存在上界である。全係数の証明は各 arity の有限性だけを使い、これらを raw 代表の自動打切りとしない。非切断の導来変形問題には自由11方向の $HH^3$ が残り、古典的モジュライ同値をそのまま導来モジュライ同値と呼ばない。$HH^3\ne0$ だけで実際の障害写像の非零性を推定することも避ける。豊富性の chamber を変える幾何的比較、任意の幾何選択での中央ラベルの対応は別の残存課題である。

### 第二目標の整族比較と共通基底

[主稿 §§3.32–3.34](papers/sections/ams-novikov.tex) と [§§3.35–3.36 の周期規格化と共通基底](papers/sections/ams-novikov-period.tex) に証明がある。高さの順序は (a,b,c,g₀,…,g₆,d,e,h)。一変数の実例は λ=(11,7,11,8,2,1,1,2,4,7,6,6,9) で、F504 は T^4346 から係数 +1 で始まる。十独立方向の多変数例は `ex:ams-ten-rays`。正の評価は鏡写像の符号の選択に依存するが、判別式の初期係数はその符号に依存しない。

- **混標数の落とし穴**。Z((T)) の (T−p) は剰余体 Q_p をもつ極大点である（T=p での p 進評価、核は T−p による整除、T 逆転前の商は Z_p）。ここは係数の単なる mod p 特殊化では検出されない。幾何的平滑性では完備環の極大点を中心とする支配付値を使う。最小支持が一つの元の facet に限られるとき、法線方向の最初の追加項が積の項になる。標数 2,3 の一次従属を許したまま、特異点を除外できる。
- **生成性**。GHHPS [Proposition 3.5 と §3.4](https://arxiv.org/abs/2312.01949v3) の比較を三頂点逆転後に十二 MF の厚い閉包と同定する。Sheridan [Lemma 2.26](https://arxiv.org/abs/2511.01656v1) の体仮定に注意する。Theorems 5.8, 5.10 の鎖ホモトピーを使い、各対象に対し有限 bar 長で恒等射を分解する。正の一変数特殊化を使うのは原始元のスカラーの検出であり、任意加群の消滅判定には使わない。
- **周期と標識**。Ganatra–Sheridan [Corollaries 6.2, 6.5, Theorem 7.10](https://arxiv.org/abs/2511.04498v1) の幾何データは固定し、可変高さによる導分だけを変更する。v1 の式 (3) と §2.5 の量子積の符号は逆だが、三回微分の消滅は共通である。形式トーラスでの定数項による周期は特性零で計算し、比例係数と逆がともに整であることにより ±1 を得る。補正前の一つの絶対符号の数値は未計算である。十二対象は perfect 包絡で指定し、単独の Lagrangian としての実現は要しない。
- **共通基底**。体積形式の次数に移して単項式イデアルで通常の完備化を取る。正規化した方程式の判別式は abc で割れるため、境界解消が平滑な開集合では三頂点を逆転できる。十三方向 Nλ+eᵢ の指数行列の行列式は 1+N∑λᵢ であり、完備モノイド環から十三変数環への写像は単射である。標数零で得たスカラー等式の検出には十分であり、生成性は共通基底自身の上で証明する（`thm:ams-monoid-hms`）。
- **二十一と四十二の違い**。局所化後は Clifford 演算により K(j−21)≃K(j)[−1]。次数の若い部分からの普遍拡大が M₁,…,M₄₂ を復元し、十二標識と座標同型が従う。正規化十係数は c₄・c₆ により一致する。分数体に √−1 がないことを使う。十三係数の比は三次元トーラスの指標であり、個々の補正級数の一致は要しない。主稿 [§§3.37–3.38](papers/sections/ams-marked-continuation.tex)。
- **中央の四次積**。GP 中心では z² の係数は単元でない。全四十二の次数付き lift が中央で対応すれば、P₄₃=P₁[2] から P₁ への四つの矢の全順序の四次積の和は周期射の符号付き一倍となる（[GHHPS Lemma 3.4](https://arxiv.org/abs/2312.01949v3)）。唯一可能な三次関手成分は w,x,y から z へのものだが、残る z との外積が零。周期射と四矢の外積が同じ倍率で動くので次数二への作用が決まる。整数で符号を判定してから基底変換する。標数二単独では反転が trace を保存する。
- **継続**。同じ補助因子系の摂動変更には [PS Proposition 7.1 と §7.6](https://arxiv.org/abs/2203.15482v2) の二重化を使う。中央で指定した同型を同論文 Lemma 2.19 により持ち上げる。全 lift を保つ継続は十二標識を伴う Morita 射として一意になる。二十一個の条件だけを使うときは、必要に応じて楕円反転で補正する。別途選んだ open–closed 写像の相対符号は第一対象の中央の次数二で判定できる。生の filtered 関手の一意性は主張しない。
- **幾何的な移送**。[§3.41](papers/sections/ams-geometric-transport.tex) で PS §§7–9 の指定した継続を扱う。補助因子の変更は錐を固定した二重化の列。ポテンシャルの道は局所 Moser 埋込みを領域拡大と組み合わせ、小三角形ごとに終域を固定して完全同位を取る。ここで経路によらないのは中央の対象の同型類。両端で同じ埋め込み球面なら線型補間で各球面は完全なままであり、相交わる全ての球面を同一の Hamiltonian 同位で動かす必要はない。番号だけの一致、任意の次数シフトや一般の自己準同値には適用しない。同じ向きの規約での積分 trace には次の計算を用いる。
- **周期汎関数**。[§3.42](papers/sections/ams-framed-integral-hms.tex) の順序付きの式は CT(a₀ Dₓa₁ Dᵧa₂) を使う。積の微分と定数項の消滅で b と B の像をともに殺す。交代した Koszul 鎖の値は行列式一回分となる。逆極限後に局所化する順序が必要で、有限商で先に判別式を逆転すると零環になる。
- **B 側の向き**。第一対象は O(1)[1] に当たる。順序 w,x,y,z の最高外積から最初の divided power への係数が +1 の元を使う。中央で x を落とす面上の値は −1、連結像は −1/(wxyz) となり、奇数シフト後の Serre trace は +1。普遍多項式環の単元により一般の係数に移る。w が零因子になる中央で w の単射性を使わない。
- **A 側の相対符号**。[Sheridan v1](https://arxiv.org/abs/2511.01656v1) の Definition 4.11 の直前と Lemma 4.13 の証明は空の木の条件を内部標点全体に書いている。bulk で接触零・木なしを許す Definition 4.11 と §5.5 に従う。中央では相対交数と完全性で bubble を除く。内部標点付きの元のデータには最大原理を仮定できないので、二つのコピーと二入力の円板で領域内の cap へ移す。標識を保つ幾何的継続の trace の符号は揃う。正次数の OC 鎖写像自体の自然性は用いない。
- **補正と絶対符号**。A 側の積分 trace の定義を保つ。第一の lift の中央で上の生成元の像を評価した符号 s が負のときのみ、B 側で楕円反転を後置する。すると原始標構は Ω/τ_GP であり、同じ四十二球面の指定された継続では補正も共通となる。[§3.99](papers/sections/ams-sign-eight.tex) は 1,2,7,8,15,16,21,22 の八つで、四次積と二項積の比の交代和から標準生成元を復元する。[定理3.367](papers/sections/ams-sign-all-orders.tex) で連続二十一個の部分圏には全入力での反転を構成した。比較関手の一次成分の照合を省ける。被覆と両立する場合の短縮と cap の向きの課題は [§3.109](papers/sections/ams-sign-pearl.tex) にある。共通の奇数 shift は trace を反転する。
- **細分の壁**。[Sheridan Definition 3.39](https://arxiv.org/abs/1709.07874v2) の面の条件により、元の辺の十五の隣接対は同時に厳密支持される。最大錐が非単体的でも判別式の初期単項式が保たれる。高さ 10(λ−fₑ)+sfₑ（s=−1,0,1）で最大錐は 22,20,22 個。中央の四角形は {b,e,g₂,g₃} と {a,d,e,h}。有限個の錐の和で同時に比較を選ぶ [§3.40](papers/sections/ams-cone-descent.tex) と、独立な継続が中央ラベルを保つという条件は別である。

Hodge 理論は第一・第二目標の標識と規格化を精密化する入力として用いる。$M$ は階数10、原始 $T=M^\perp\subset H^2$ と mirror 側の $U\oplus M$ は階数12、全 Mukai 実現は階数24である。十二対象の個数や numerical $K_0$ と全 Mukai 格子を同一視せず、原始部分は指定 $K$ 類の実現の直交補として扱う。CY 類だけでこの部分は選べない。原始 Betti 格子は指定した多重円板上で得た。全整数 VSHS の大域的比較と Frobenius は未完であり、抽象的 Morita 不変性だけから原始規格化を保存する具体的比較が済んだとしない。

### 補助課題の再開先

以下は第一・第二目標に必要な場合、または独立した公表単位を整える場合に再開する。現行の有効な証明・入力は保持し、これらの未解決性を理由に整族 HMS の監査と貼り合わせを先延ばしにしない。

| 課題 | 具体的な着手点・留保 | 本ノートの再開先 |
| --- | --- | --- |
| 整 Hodge/Fourier 環の公表監査 | 既知 q 展開原理・Borcherds 積と本稿の整不変式/原始規格化の貢献を区別。必要なら重み4,10,12から比較 | 「全整数Hodge環とFourier整数格子」「原始determinant形式と既知のBorcherds積」 |
| Shimura 特殊ファイバーの全切断 | 整環の還元、Weierstrass 特殊切断、Shimura 特殊切断の比較射と像。全 W の DM 射を前提にしない | 「三つの整環と、確定した幾何学的定義」「wild降下と解消scheme」 |
| SO の重み252 | 特殊係数環の $g_{252}$ の $R/2$ への持上げと法4障害を二段階で判定。差の非零性も未決定 | 「標数二のSO全切断と法四の合同式」 |
| 楕円境界と K3 Siegel 作用素 | 原始平面で整切断の一致を証明。境界退化族の延長と特殊ファイバーの像を調べる | 「普遍楕円境界の全整数像・最小表示・頂点の深さ」 |
| A6 の公表・位相への作用 | 105元の Chern 多項式への翻訳、非分解元の Bockstein/Steenrod 作用。106/107/68は通常の graded 代数の最小数 | 「BPGL7/BPU7への具体的な系」「pure-gの全生成元と既知低次数計算の位置付け」 |
| 一般素数 | まず p5 で Sylow/normalizer、hsop、次数を検証。p3は別扱い。p7の添字置換は証明ではない | 「一般素数の作業定理候補」 |
| wild 部分の高さ・Frobenius | $f=u,g=t^7+\beta t$、$\beta\ne0$ の滑らかな K3 への étale $C_7$ 作用を確認し higher Hasse を計算。既知群分類との重複を確認 | 「wild曲線とK3のcrystallineな層」 |
| 全混合環の最小表示 | 必要時は最小170源・42関係、作用次数93・代数関係次数110、22留数持上げから再開 | 「今後の有限加群計算の留意点」 |

## 整Hodge環とA6不変式の構造・公表課題

### 既存公表成果と計算の役割

既存の幾何側の公表成果は、全整数のR_Z^Wによる整Hodge環の記述と、B=Z[1/6]上のR・W7のHodge環Cの間の基底変換差を、三方向の非持上げ、導手の有限代数、周期コホモロジー、正確な深さで説明することにある。C/Aを×7の標準完全三角の言葉で書き直すだけでは新しい成果にならない。乗法とfunctorialな比較、特にShimura特殊ファイバーの全Hodge環への比較が、この公表単位から伸びる未解決課題である。coarse Projが正規であることと、次数環・Hodge切断に障害が残ることを対にして説明する。

代数側はA6根格子のWeyl不変式、PGL7随伴商の基底変換、BPGL7/BPU7への具体化を独立した公表単位にできる。105/65という最小代数生成数と最高根次数55/110は対象そのものの構造を表し、170/166やBetti表は選んだパラメータ環上の構造を表す。後者を一般素数の機構として説明できれば価値が広がる。巨大な全関係係数を求めることを、これらの定理の公表条件にしない。

既存の係数計算は、完全性を保証する構造証明と明示的な代表の両方を備えた資産である。削除せず、具体的な作用・積・比較定理が要求する範囲で利用する。全混合環の最小表示という未解決問題は保持するが、未計算の係数があるという理由だけで最優先にはしない。

### BPGL7/BPU7への具体的な系

一次資料はVistoli [arXiv:math/0505052v2](https://arxiv.org/abs/math/0505052v2), Proposition3.1・Theorems3.2–3.4、Crowley–Gu [arXiv:2103.03523v4](https://arxiv.org/html/2103.03523v4), Theorem1.3、およびFeifei Fan, *A formula for the mod p cohomology of BPU(p)*, [arXiv:2503.23399v3](https://arxiv.org/html/2503.23399v3), 2025-11-17, Theorem1.3・§1のI_p,L_pの定義である。

本稿の一根係数c=7r_i−Σr_hは、Fanの通常の第一Chern類aとmod7でa=−cの関係にある。従ってL7=A_g[a]=A_g[c]=C_g。R^gの最小族をΔ,q1,…,q104、C_gの族をc,Δ,u1,…,u63と書くと、restriction kernelとtrace理想は

\[
 I_F=(q_1,\ldots,q_{104},7\Delta),\qquad
 I_{\rm tr}=(7,q_1,\ldots,q_{104}),\qquad
 (I_F+7R^g)/7R^g=\mathfrak f_g.
\]

I_Fは定数7を含まず、I_trは含む。Fanの「mod7 reduction」は多項式環内での像であり、I_F/7I_Fという抽象加群ではない。導手はC_gのイデアルでもあり、C_gへ延長しても増えない。

主稿 `subsec:pgl-bpu-applications` に全証明を置く。得られる最小数はCH_Bが106、H_Bが107、H_kが68、最高必要生成次数はChow55／cohom110、自然な最小族での最高必要関係次数はChow110／cohom220。追加変数を零にするretractionと非分解商が最小性・最高次数を保証する。全関係係数の展開は使わない。mod7の相対表示は

\[
 H^*(BPU(7);k)=
 \frac{C_g[r]\otimes\Lambda(s,t)}
 {(u_jr,u_js,u_jt,cs,ct,cr-st)},\qquad
 (\deg r,\deg s,\deg t)=(16,3,15).
\]

追加関係は最高cohom次数126で、C_gの必要次数220がretractionで残る。表示の追加192本を最小関係数とは呼ばない。68は通常のgraded代数の最小数であり、Fanの構成ではs=β(a)、t=P¹(s)、r=β(t)なのでunstable最小数は別問題である。次の計算候補は自然なChern多項式、非分解元へのBockstein・Steenrod作用。新しいperiod-index boundや自然な生成族の正準性はまだ得ていない。

### 全整数Hodge環とFourier整数格子

全Zの周期比較・有限生成・原始determinant形式は主稿§11に証明がある。一般Weierstrass三境界チャート、p2/p3の接写像、H′²=1426、修正済みKMのsmooth locus、全neat成分とGSpin/SO/full O⁺降下、Cliffordの中心characterを保持する。全境界の分類や任意の非被約基底でのmonomorphismは比較の前提ではない。旧A.12だけを使わず2020訂正も使う。

Fourier比較は主稿 `subsec:primitive-cusp-normalization`、`subsec:integral-fourier-valuation` で完了した。T=U(e,f)⊥L0、L0=U(u,v)⊥E8(-1)、正錐はu+vを含む成分、v(z)=f+z−(z,z)e/2を固定する。Eichler変換は整Spin元1−eaに持ち上がるので、最大levelの平行移動格子と双対指数格子はいずれもL0で、二で余分な指数は出ない。HMPではV=T(-1), ℓ=−e, ℓ*=f、指数α_HMP(−ξ)を使う。

代数的な原始frameはBetti表示でh_cusp=(2πi)v(z)。幾何的切断s=F_B v(z)^kの通常のFourier関数はF(s)=(2πi)^−k F_Bである。これはLie(Gm)の自明化に由来し、係数環のresidue frameやτ252の整数正規化を変更するものではない。

HMPの一次資料 [arXiv:1710.00347v2](https://arxiv.org/pdf/1710.00347) のPropositions4.6.1–4.6.3、Lemma5.4.4、Propositions8.2.1・8.2.3、Corollary8.2.4の証明、Lemma9.1.3と(9.1.7)直後の議論を確認した。自己双対性、pでhyperspecialなlevel、pで不分岐なcusp fieldにより、各成分で ord_eta(s)=min Fourier係数付値 が成立する。最大levelからの形式ではa∈Zhat×に対する全持上げの関数・frame・指数が一致し、追加の分数指数の係数は零となる。これで一つの原始cuspから全成分を検出できる。一般のneat levelの任意の一成分だけでよい、という主張ではない。

全pで幾何的格子と通常のFourier整数格子が両characterについて一致する。有理q展開原理の逆向きも使うため、最初から有理な幾何的切断だけに定義を制限していない。自明characterでは min Fourier v_p = min Weierstrass係数 v_p。det形式fτについてもτの垂直付値が零なので同じcontent比較が成り立つ。有限個の係数による明示的判定範囲や十一不変式の展開表は未計算である。

### 原始determinant形式と既知のBorcherds積

主稿 `cor:tau252-normalized-borcherds` により、E4²/Δ=q^−1+504+O(q)を入力とする既知の重み252・determinantのBorcherds積を、選んだWeyl chamberで先頭係数一に取ると、F(τ252)=Φ252となるようτの符号を選べる。q^ρの係数は一であり、単に係数全体の最大公約数が一という主張より強い。従ってF(s252)=4·3^20 Φ252、F(F504)=Φ252²である。

既知の存在とcharacterはDKW [arXiv:1707.05029v4](https://arxiv.org/pdf/1707.05029), Corollary5.3・Remark5.4、積と指数規約はHMP Theorem5.3.2・Proposition5.4.2による。DKW Remark5.4のq係数16404は定義E4²/Δと整合せず、正しくは73764である。E4=1+240Σσ3(n)q^nとΔ=qΠ(1−q^n)^24からの厳密計算では、指数−1,…,4の係数は1,504,73764,2695040,54755730,778640256。新スクリプト `scripts/verify_e12_fourier_cusp.py` はこの入力と整数Eichler/tube/Levi恒等式を検算する。直交保型形式の巨大Fourier表を生成したものではない。

### 標数二のSO全切断と法四の合同式

主稿 `subsec:so-two-character-normalization` が証明の正本。R=R_Z^W、τ=τ252、F=F504、C_char=R⊕Rτとする。SOの全幾何的切断環B_SOは、固定したframeでの古典的SO Fourier整数環でもあり、C_charの分数体内の正規化に等しい。2B_SO⊂C_charなので有限R加群で、差は二で消える。正確な記述は

\[
 B_{SO}=\{(a+b\tau)/2: a,b\in R,\ a^2-Fb^2\in4R\}.
\]

R/2↪S_Z^W/2は整域である。重みkではまずα_k(ā,b̄)=ā²−F̄b̄²の核L_kを求め、L_k上のβ_k=(a²−Fb²)/2 mod2の核を取れば(B_SO/C_char)_kを得る。βの加法性はR/2の被約性により交差項が消えることから従う。二・四の可除性は係数環内で調べてよい。k<252では一致、k=252では差は0またはF2。非零の必要十分条件はa∈R252でa²≡F mod4が解けることである。これは未計算であり、B_SO≠C_charともまだ断言しない。

標数二の係数環内ではF̄の一意な平方根g252が存在する。Δ̄_W(x)=E(x²)+xO(x²)、J=Res1,3(A1,A3)として

\[
 g_{252}=\operatorname{Res}_{6,6}(E,O)/J^{12}.
\]

この式は係数環上の多項式へ延長し、G_F2不変である。証明はRes(c4,c6)/2^12 mod2=u^4J^8、Disc14(Δ_W) mod2=u^12 Res(E,O)^2と係数環の正規性による。g252がR/2から来ること、そしてmod4の障害β252が消えることは別々の未解決条件である。ordinary係数商のBC2は楕円反転の慣性であり、orientationのC2とは同一視しない。

実行方針としてはR252階数257784、R504階数50696827の全行列を直ちに作らず、g252の明示式・合同式・幾何から持上げを調べる。特殊ファイバーの全Shimura Hodge切断への基底変換や全K3 locusは、Fourier比較とSO正規化のいずれからも自動的には従わない。

### 一般素数の作業定理候補

以下は**一般pでは証明未完成**の候補である。p7の本文の結果、Trungの既知定理、一般化の見通しを区別する。

pを奇素数、V=Z_(p)、k=F_p、D=Sym_V(A_(p−1))、R=D^S_p、A=R/pR、C=(D/pD)^S_p、δを根次数p(p−1)の通常の判別式とする。まず、transfer理想Iについて

\[
 R/I=k[\delta],\qquad H^q(S_p,D)=k[\delta](-s_q),\quad
 s_{2j}=p(j\bmod(p-1)),\quad s_{2j-1}=1+p((j-1)\bmod(p-1))
\]

という2(p−1)周期を目指す。剰余は最小非負剰余。巡回Sylow・単項式軌道・異なるSylow群の交叉・normalizerのcharacterに基づく証明はp7から一般化できる見込みがあるが、全文とcup作用の整合を再監査する。通常の判別式と巡回norm Nの対応にはδ=(−1)^((p+1)/2)N^(p−1)という単元が入り得る。p7の符号をそのまま移さない。

期待する正規化模型はC/A=k[δ](-1)、C=A[c]、導手f=I/pR、A/f=k[δ]、C/f=k[δ,c]/(c²)。Vistoli Proposition3.1のrestriction像やKemperの既知コホモロジーと重複を精査する。

p≥5、d=p−2、W=A/δAでは、下位局所コホモロジーが

\[
 H^0(W)=0,\quad H^1(W)=k(-1),\quad
 H^q(W)=k(-s_{q-1})\oplus k(-s_q)\quad(2\le q\le d-1)
\]

となることと、正次数イデアルによる消滅を先に示す。transferが正次数群コホモロジーを殺すことをCのČech transgressionへ移し、A⊂Cの一次元余核を使う。これが成立すれば、次数の単調性とTrung Theorem3.10からBuchsbaum性が従う。quasi-Buchsbaumだけで結論しない。

Hi∈Iから選ぶhsop(H1,…,Hd,δ)、P=k[H1,…,Hd,δ]、w_i=deg Hi、r=rank_P A=p(p−1)∏w_i/p!に対する作業公式は

\[
 \begin{aligned}
 \beta_0(A)&=r+2^d-d-1,&\quad
 \beta_i(A)&=\binom d{i+1}+2\sum_{j=i+2}^d\binom dj,\\
 \beta_0(C)&=r+2^d-2d,&
 \beta_i(C)&=2\sum_{j=i+2}^d\binom dj\qquad(i\ge1).
 \end{aligned}
\]

範囲外の二項係数は零。次数付き公式はℓ1(t)=t、ℓq(t)=t^s_(q−1)+t^s_qとe_j=e_j(t^w1,…,t^wd)を用い、β_i(A)=Σ_(q=1)^(d−1)ℓq e_(i+q)、Cではq=2からの和となる。β0はHilbert級数から回収する。

最高生成次数L=Σw_i+1+p(p−3)/2、第一関係最高次数L−1、reg A=reg C=−p(p−1)/2、P(-L)の直和因子が期待される。一根固定環がP_V上自由であることを示せば、R→E→R=p idから整の正Tor/Extがpで消え、整パラメータKoszul homologyの次元はh_i=Σ_(j=i+2)^d binom(d,j)（h0は商のtorsion）、最終整微分は基底変更で(Hi,p,0)ᵀとなる見込みである。代数関係商の高いp冪torsionを、このp消滅と混同しない。

一般hsopの抽象的存在と、最小次数・純冪先頭項・最小自由箱の構成は別問題にする。p11では高いtrace冪に混合項が現れ、p7の三角的な純冪合同の機械的な一般化はできない。

最初の有限検証はp5で行う。候補はTr(c2),Tr(c4),Tr(c4³),δ、次数(2,4,12,20)。三角性が成立すれば一根自由箱は80、r=16、予測Betti数A=(20,5,1)、C=(18,2)、最高生成/関係次数24/23、reg=−10、整Koszulのtorsion次元4,1である。**候補HSOPとこれらの値は今回未検算。** Vistoliのp5代数生成数9とは、異なる種類の生成数である。

p3は境界例で、Vistoliの完全表示からA,Cは二次元CM、パラメータ次数(2,6)上で共に階数2自由、reg A=−3、reg C=−5となる。p≥5の共通regularity式を適用しない。一般pの根格子不変式を、そのままe12のK3族とは同一視しない。

先行性確認はKemperの *Friends of permutation modules*、Hughes–Kemperのprime-order Sylow群の対称冪・コホモロジー、およびVistoli §§7,14を重点にする。Kemper Proposition3.7・Example3.8のCの深さ3、Trungの判定、Gotoの分類そのものは既知。一般化に反例が出た場合は成り立つ範囲と障害を定理化し、既知定理に含まれる場合はp7の具体的生成系・整torsion・位相応用へ焦点を戻す。最適hsopの未決定だけで構造定理の公表を待たせない。

### wild曲線とK3のcrystallineな層

Bin Wang–Zhiwei Zheng, *Finite Symplectic Automorphism Groups of K3 Surfaces in Characteristic Seven*, [arXiv:2610.25251v1](https://arxiv.org/abs/2610.25251), 2026-10-18, Theorem1.1・Proposition3.1を一次PDFで確認した。同定理はwild有限symplectic作用がある場合を、finite height6またはsupersingular σ≤3に制限する。全群分類の全証明を再検証したという意味ではない。

f=u、g=t7+βtのβ≠0部分にはresidueを保つétale C7のtranslationがある。滑らかな最小解消への作用を確認すれば上の結果が使え、finite heightならM⊂NSとρ≤22−2hからρ=10となる。β=0,u≠0のII*+2I7ではtrivial lattice U⊥E8(-1)⊥A6(-1)²がrank22・disc−49なので、supersingular K3の判別式公式との照合からσ1を得る短い補題が期待できる。本文で完成した主張にはまだしていない。RDP模型のα7作用は滑らかな解消には持ち上がらない。

研究目標は群の分類表の再取得ではなく、重み(28,36)の曲線上でheight6層・supersingular層の方程式を与え、Artin invariant、接触次数、conductorと慣性のC7→α7退化を比較すること。Hasse4b6はこの平面上恒等的に零なので、higher Hasseまたはformal Brauer群の計算が必要になる。

## 有限表示と生成元の現在の構造

### pure-gの最小百五生成元と停止上界44

pure-gの根差環をDg、一根固定環をEg=B[c1,…,c6]とすると、相対transferの商はR^g/Ig=F7[Δg]となる。C7の置換環を一つの和の関係で割り、Tate H0と正規化群F7×の作用を計算する。これが七行六列の多重対称式環からの全射を正当化する。一般の不変式functorの右完全性には依存しない。

有限生成の証明の最初の入力として、

\[
H=(\operatorname{tr}c_2,\operatorname{tr}c_4,
\operatorname{tr}c_6,\operatorname{tr}c_6^2,
\operatorname{tr}c_6^5,\Delta_g)
\]

を底の六パラメータに取る。根次数は(2,4,6,12,30,42)。標数7のweighted grevlexで先頭単項式はc1²,c2²,c3²,c4³,c5⁶,c6⁷、先頭係数は(1,1,2,6,1,6)となる。互いに素な先頭項と次数ごとのNakayamaにより、Eg⊗Z_(7)はZ_(7)[H]上、0≤e<(2,2,2,3,6,7)の単項式c^eを基底とする自由加群である。基底数1008、最大根次数75。全六パラメータの合同式と自由基底の証明は主稿 pure-g-trace-parameters、先頭項の完全な展開検算はverify_e12_trace_parameters.pyにある。

現行の有限生成系では、さらにtr(c2 c4),tr(c4²),tr(c4 c5),tr(c5²),tr(c4 c5²),tr(c5³),tr(c5²c6),tr(c6³),tr(c5²c6²),tr(c6⁴)を加え、十六不変式の正次数イデアルを使う。主稿の補題 `lem:pure-g-staircase` に明示した24式のGröbner基底から315個の標準単項式を得る。これは拡大した部分代数上の加群生成族であり、自由性は要求しない。最大根次数61、Σ(j−1)e_jの最大値50である。全16入力の正確な計算と276組全S-pair、315単項式の列挙は `verify_e12_trace_reduction.py` で再生成する。この24式は一根係数環のイデアルを表示し、R^gそのものの全関係式ではない。

315個から1,c1,c1c2,c2c3を除いた311個のtraceと、Δg、初期中心化元G2を合わせた313候補で全R^gを生成する。二つのtrace恒等式とG3,…,G7の復元式は主稿の定理 `thm:pure-g-reduced-trace-family` に置く。分母は2,3だけなのでB全体で成立し、Z_(7)と7を反転した側の比較に使える。この有限入力の最大保型重みは366である。以下の105生成元への縮小の全次数性を保証する。

ζ_i=7r_i+b6のmonic多項式はq(Z)=Z⁷+7G2Z⁵+…+7G6Z+G7である。c_(i,j)=7^(1−j)C_j(ζ_i)、q mod7=Z⁷+G7、全Newton和の七可除性により、7^(Σ(j−1)e_j−1)tr(c^e)∈A0^gとなる。Δgは7^35Δg∈A0^gを満たす。従って全候補がA49^gに入り、A49^g=R^g。tr(c5⁵c6⁶)の直接A0分母指数49は特殊化(G2,…,G7)=(0,0,0,1,0,1)で鋭いが、これは最小飽和停止段数の下界ではない。

Rydhの既知定理による独立な生成族Fβも保持する。添字はβ∈{0,…,6}^6\\{0}またはβ=7e_j、k=gcdβ、α=β/kとしてFβ=e_k(c_0^α,…,c_6^α)。verify_e12_pure_g_family.pyは添字・分母と必要な候補の厳密式を生成する。最小生成族と停止上界には、313候補を有限入力とする次の厳密計算を用いる。

全313候補をk[c1,…,c6]で正確に展開し、根次数1,…,61で低次数元の積の像と候補の階数を求める。各次数の全階数は∏_(j=2)^7(1−t^j)^(−1)と一致する。候補がこの範囲に全て収まることから、選択した105元は全R^g/7を生成し、非分解商の基底となる。形式単項式の順序と標準単項式の因子閉性を用いて積を列挙するため、冗長な積の省略にも証明がある。点への代入や有限窓の外挿ではない。完全な生成元表と各次数のQ次元は主稿 pure-g-minimal-generators、コードは `verify_e12_pure_g_minimal_generators.py`。

B上では101個のtraceにG2,Θ4=tr(c4)+3G4,Θ6=tr(c1c5)−25tr(c6),Δgを加える。Θ4,Θ6のmod7非分解類は元のtr(c4),tr(c6)の1倍・3倍であり、G3,…,G7をこの族から復元する五恒等式の分母は2,3だけである。これにより7局所と7を反転した側の生成性が同時に成立し、B上でも正確に105が最小生成元数となる。最高の非分解次数は根次数55、重み330で、tr(c5⁵c6⁵)が代表する。

105元の分母指数は最大44、Θ4,Θ6,Δgはそれぞれ2,4,35以下である。従ってA44^g=R^g、10≤停止段階≤44。313候補の分母指数49の鋭さは個々の中心化式の情報として保持するが、最小停止段階を意味しない。

さらに全313元がJstarの24式で剰余零となるので、Jstarは全正次数不変式のHilbertイデアルである。315標準単項式はその商の基底を与え、315はk[c]のR^g/7加群として、また一根環のZ_(7)上の最小生成数そのものである。B全体での最小加群生成数とは主張しない。純g不変係数を追加するだけで315を縮める方法はここで尽きる。この判定は同スクリプトの `--hilbert-ideal-only` で全105計算から独立に再生成できる。

### pure-g正規化の最小六十五生成元と導手

$A_g=R^g/7$、$C_g=(\operatorname{Sym}_kA_6)^{S_7}$、$c=c_1$とすると、$C_g=A_g[c]$、$C_g/A_g=k[\Delta_g][c]$であり、導手商は$A_g/\mathfrak f_g=k[\Delta_g]$、$C_g/\mathfrak f_g=k[\Delta_g,c]/(c^2)$となる。したがって

\[
H_{C_g}(t)=\prod_{j=2}^7(1-t^j)^{-1}+\frac{t}{1-t^{42}}.
\]

cは不変な非零因子なので、C_g/(c)はk[c2,…,c6]に正確に埋め込まれる。これは一般の特殊化像ではなく、cで割れた不変式の商も不変になることを使う剰余環である。既存313候補のc1=0での像のうち非零なものは204個。全候補の上限61まで、標準単項式と厳密な有限体行簡約により積の像と候補を処理し、各段階の階数を(1−t)H_Cgで照合すると、Δgと63traceがC_g/(c)の最小生成元になる。cを加えた65元がC_gの最小生成族で、全Q次数表と63traceの添字表は主稿 `thm:pure-g-normalization-minimal-generators` にある。最高根次数55・重み330は最適である。

63traceをu_jと書くと、導手はC_g上で(c²,u1,…,u63)、最小生成数64。A_g上では同じ導手の最小数が104であるため、係数環を必ず指定する。ファイバー積からA_g=k[Δg,c²,c³,u_j,cu_j]とも復元できるが、これは129候補であって最小族ではない。証明は `cor:pure-g-normalized-conductor-generators`、復元は `eq:pure-g-reconstruction-from-normalized-generators` を参照する。

65元表示の全関係は根次数110・保型重み660以下で生成でき、110の非分解関係が必須である。上界は1008/315留数源にcを加えても源次数69/55と関係次数91/93が増えないことから従う。下界は唯一の次数55変数だけを残すArtin商から得る。正規化で最小生成元数は105から65へ下がるが、最高生成次数55・必要最大関係次数110は下がらない。全定義関係の係数・最小関係本数は未計算。再現は `verify_e12_pure_g_normalization_generators.py`、全係数・全次数表のJSONは `--output` で再生成する。

### pure-gの低次数全関係と変形のtorsion

P=B[Y1,…,Y105]→R^gの核を$\mathcal J^g$、$Q(\mathcal J^g)=\mathcal J^g/(Y)\mathcal J^g$とする。根次数24以下の完全な下方閉窓で、全形式単項式の有理係数像、mod7の独立像、全低次数関係の倍数を計算した。$Q(\mathcal J^g)$のSmith型の総和は自由階数40と(B/7)^109⊕(B/49)^56⊕(B/343)^6である。Z_(7)上では、この窓に211個の最小関係代表を具体化した。同じ局所代表がB上の基底になるとは主張しない。証明・全次数表は主稿のpure-g関係節、再現は `verify_e12_pure_g_relations.py`。

mod7^6でのSmith消去は既知の有理階数に達するところまで行うので、有限精度の外挿ではない。根次数12以下では通常の整数Smith形式による別検算も行う。7を反転すると、五つの整復元式により105変数表示は六つの座標への多項式射影となり、7以外のtorsionはない。これがB上のSmith型を確定する。全関係商の有理階数は105−6=99である。

低い窓と独立に、根次数24未満の生成元と選択済みのH5=T(c6⁵)、H6=Δgを零にすると、六パラメータが全て零となり、残る59変数の商は非零Artin環になる。105元表示は標数7で最小なので、関係には一次項がなく、この商で非零な関係の根次数は48以上。高さ定理から関係の非分解方向は59以上であり、この次数範囲の有理自由部分は次数49,50,51,53,55の5方向だけだから、少なくとも54個の新しい7-primary torsion巡回因子が必要となる。低窓171方向とは次数が重ならず、全torsion方向は225以上、全関係数は99+225=324以上である。新しい54方向の指数、関係式の全係数・最小本数は決定していない。証明は主稿 `prop:pure-g-high-relations-obstruction`、有限入力の確認は `verify_e12_relation_obstructions.py`。

増大点でのcotangent complexの第一homologyは$Q(\mathcal J^g)$のtorsion部分に等しく、既知のSmith窓171方向と高次数の新54方向により少なくとも225方向を持つ。f係数を零にするretraction R→R^gと包含R^g→Rから、この第一homologyは全Rのものの直和因子になる。全RをN元で表示した関係商の有理階数はN−11なので、関係数はN−11+225=N+214以上、N≥222より少なくとも436となる。この下界は斉次生成元・斉次関係に限定しないが、両character環への拡張や全関係の決定は別問題である。

### pure-gの全関係次数110と有限な加群算法

固定105元のB上の関係イデアルは根次数110・保型重み660以下で生成され、次数110の非分解関係が必要なので最大次数は最適である。A_gの同じ表示にも成り立つ。これは全次数の構造証明であり、全関係の係数や最小本数の計算、Gröbner基底の次数上界ではない。根次数24以下のSmith窓を110まで外挿していない。

A_g=R^g/7、C_g=(Sym_k A6)^S7に対し、全正規化差のf次数零部分からC_g/A_g=k[Δg][c]、deg c=1、deg Δg=42を得る。SymondsのTheorem 0.1によりreg C_g≤0、差のregularityは1−42+1=−40なのでreg A_g≤0である。六パラメータP=k[H1,…,H6]の次数(2,4,6,12,30,42)はΣ(deg H_i−1)=90を満たす。同論文Proposition 1.2からP加群の第一関係は次数91以下となる。

J_g=λ(E_g)=I_gとtransfer商k[Δg]により、1と1008箱の留数がR^g_VをP_V加群として生成する。箱の最高次数75から留数の次数6を引き、生成次数は69以下である。十個の追加不変式の最大次数24について、その作用関係を課すと、十変数を加えた多項式環Q上の加群関係はmax(91,69+24)=93以下となる。最小斉次加群表示へのcancellationを経由して315留数の生成族へ変更しても、追加される自明な関係の次数は61−6=55以下なので93を保つ。

315留数と16係数を105生成元の同次多項式で復元する。Q加群関係と、各105生成元を各留数へ掛けた作用関係を課せば、全多項式を係数環上の線形結合へ帰納的に還元できる。後者の次数は55+55=110以下である。重み付きの同次代入は次数を増やさない。R^g_VのV-flatnessで関係核のmod7基底変換が正確となり、各次数NakayamaでVへ持ち上がる。7反転側の99関係は次数55以下なので、両局所化を比較して全B上へ下降する。証明は主稿の全関係次数上界節。

最適性は次の一変数商で分かる。根次数55の唯一の生成元T(c5⁵c6⁵)に対応する変数zだけを残し、他の104変数を零にする。六パラメータは全て55未満なのでこの商は非零Artin環であり、最小性から一次関係はない。全関係次数上界110により、像のイデアルは(z²)である。従って次数110の非分解関係が必要となる。その次数の有理自由関係は零なので、整関係商では7-primary torsionを与える。これは根次数48以上の下界の範囲に含まれるため、54へ別に加算しない。

六パラメータP上の1008箱に関する留数行列Λは標数7で全計算した。H_j(c)−X_jの六つの先頭項が互いに素な純冪なので、P係数で1008箱へ正確に除法できる。行列は1008×1008、非零多項式成分183582、係数単項式3009364、零列20、最大列項数28881である。全六パラメータの不変性、全Tr=Λm_c6、全Λ²=0を検査した。X=0でのrankは112、X=(1,2,3,4,5,6)でのrankは144であり、理論上界と合わせてgeneric rankは144。112は最小P生成数ではない。最小170源のP核は最小42元・最高次数68まで決定した。全表示が具体的な応用に必要になった場合には、十係数作用と315源への変更を93まで、代数作用関係を110まで求める。

101 trace生成元は全てλ(c6·入力)で、対応する入力は315 staircase内にある。V上ではG2=−H1/5、Θ4=148H2+(6/5)H1²−21λ(c1c3c6)、Θ6=λ(c1c5c6)−25H3、Δg=H6となるので、最初の写像には大きな消去は不要である。行列は `scripts/e12_pure_g_residue_matrix.py --output build/pure-g-residue-matrix.jsonl.gz` で再生成する。係数はF7[X1,…,X6]であり、V上の行列を計算した結果とは区別する。

`verify_e12_pure_g_relation_bound.py` は全1008/315添字、101trace入力、69/55/91/93/110の次数算術を確認する。P上の有理Hilbert分子は(1+t³+t⁶+t⁹)(Σ_(j=0)^5 t^(5j))(Σ_(j=0)^5 t^(7j))で、係数和144・最高次数69となる。この正係数分子から整環や特殊ファイバーのP上の自由性は推定しない。留数行列の全係数とP加群の全Betti多項式は決定した。十係数作用・代数関係の全係数は残る。91は構造的な事前上界として算法の完全性に使用できるが、最小170源の第一関係の正確な最高次数は68である。冗長な1009源に戻したときの自明な関係も69以下なので、作用上界93・代数関係上界110は変わらない。

### pure-gの最小P自由分解とBuchsbaum切断

P=k[H1,…,H6]上でA_g=R^g/7の最小生成数は170、最高根次数69・その次数一方向である。同じ169留数と単位はP_V上でも最小生成する。全1008列と次数69以下の全159 S-pairによる236ベクトルは像の切断Gröbner族であり、全像GBではない。全源の次数≤69により、この有限計算で全最小生成数が決まる。根拠と次数表は主稿 `thm:pure-g-minimal-P-generators` にある。

全最小自由分解は `thm:pure-g-minimal-module-resolution` により

| P加群 | 全Betti数 | 各項の最大根次数 | regularity |
| --- | --- | --- | --- |
| A_g | (170,42,22,7,1) | (69,68,62,61,55) | −21 |
| C_g | (166,32,12,2) | (69,68,62,61) | −21 |

である。P核の階数26と最小生成数42は別である。e_j(t)=e_j(t²,t⁴,t⁶,t¹²,t³⁰)と置くと、i≥1で

\[
\begin{aligned}
\beta_i^A(t)&=t e_{i+1}+(t+t^7)e_{i+2}+(t^7+t^8)e_{i+3}+(t^8+t^{14})e_{i+4},\\
\beta_i^C(t)&=(t+t^7)e_{i+2}+(t^7+t^8)e_{i+3}+(t^8+t^{14})e_{i+4}.
\end{aligned}
\]

第零項は170元の既知次数表とβ0(C)=β0(A)+t−t e1で与えられる。最後はP(-55)。次数69の源の座標には第一関係が入らないのでP(-69)が両環の直和因子となり、reg P=−90と合わせreg=−21が正確に従う。

構造証明の要点は、Δ=H6を非零因子として切ったW=A_g/ΔA_gのBuchsbaum性である。S=k[H1,…,H5]、n=S_+とすると、H^q_n(W)の長さはq=0,…,4で(0,1,2,2,2)。局所コホモロジーの各次数は本文 `lem:pure-g-discriminant-buchsbaum` の表を参照する。次数集合は∅,{1},{1,7},{7,8},{8,14}で、max N_q≤min N_(q+1)+1を満たす。Trung Theorem3.10はweighted gradingを許すため、nの消滅作用とこの条件から、170の計算を入力にせずBuchsbaum性が従う。I(W)=26とrank144からμ=170を理論的に回収する。既存の明示170元を使う数値等式μ−rank=I(W)とTheorem2.1・Corollary3.3による判定も独立な確認になる。quasi-Buchsbaum条件だけで推論しない。

完備化・代数閉包後にGotoの構造定理を適用すると、非次数付きではW≅S^115⊕Ω¹k⊕(Ω²k)²⊕(Ω³k)²⊕(Ω⁴k)²となる。正規化では0→W→W_C→k(-1)→0の唯一の非分裂方向がΩ¹kをSに置き換え、自由部分は116となる。この表示を元の次数付きP加群の直和分解とは主張しない。全次数付きBetti多項式はKoszul–Čech二重複体の負の全次数における次元一致から得る。

下位局所コホモロジーのP線形分裂には注意が要る。D_s=H¹_(Δ)(k[Δ])(-s)とすると短完全列の端は(D1,D7),(D7,D8),(D8,D14)。H_jの作用は商から部分加群へ向かうので必要剰余は36,41,36 mod42であり、パラメータ次数2,4,6,12,30には一致しない。D1→D7の次数6写像を反対向きの拡張に使ってはいけない。詳細は `prop:pure-g-deficiency-modules`。

一次資料はNgô Việt Trung, *Toward a theory of generalized Cohen–Macaulay modules*, Nagoya Math. J.102 (1986),1–49, [DOI](https://doi.org/10.1017/S0027763000000416), Lemma1.5・Theorems2.1,3.10・Corollary3.3・§3、およびGoto–Nishida, *Rings with only finitely many isomorphism classes of indecomposable maximal Buchsbaum modules*, J. Math. Soc. Japan40 (1988),501–518, [DOI](https://doi.org/10.2969/jmsj/04030501), Theorem(1.1)。後者の体の仮定は代数閉・標数≠2であり、そのため先に平坦基底変換する。一般分類を本研究の新規性に数えず、今回の具体的Betti多項式の網羅的な先行性確認は未完とする。

V-flatnessと次数付きNakayamaにより、R^g_Vの最小P_V自由分解も同じBetti数・同じ全次数分布を持つ（主稿 `cor:pure-g-integral-minimal-module-resolution`）。これは整微分係数の全計算とは区別する。最小性は(7,H)に関してであり、7の倍数の次数零成分を許す。正規化完全列のTor接続写像は全て単射となり、正のTorからt e_(i+1)に対応するKoszul部分が除かれる（`cor:pure-g-normalization-tor`）。

相対transferは任意のNに対して正のExt_(P_V)(R^g_V,N)も7で殺す。最終余核のmod7基底変換によりExt⁴_(P_V)(R^g_V,P_V)=P_V/(7,H1,…,H5)(55)であり、整分解の最後の微分は(H5,H4,H3,H2,H1,7,0)ᵀと正規化できる（`cor:pure-g-integral-resolution-tail`）。最後の自由項はP_V(-55)、その直前の次数は25,43,49,51,53,55,61。標数7では第六成分が消えるため、算術的な7が最後の微分に直接現れる。これは適切な基底での標準形であり、固定した全源に対する整微分行列を全展開したものではない。

### 整パラメータ商の全Smith指数とKoszul homology

V=Z_(7)、Q=R^g_V/(H)、F=E_g/(H)E_g≅V^1008とする。包含j:Q→Fと相対transfer t:F→Qの合成はtj=7id_Q。FがV-torsion-freeなのでtors Q=ker jであり、全torsionを7が殺す。既知の次数分布と標数零Hilbert分子の差から、Q≅V^144⊕(V/7)^26。全26因子の指数は1である。一般補題と証明は主稿 `lem:transfer-parameter-torsion`、全次数表は `cor:pure-g-parameter-quotient-torsion`。

さらにcoker j≅V^864⊕k^31、j mod7の階数113、核次元57=26+31。特殊化した留数行列L0の整Smith型は112単元・32個の7・864零である。jとtの逆順の合成jtをF全体で7idとしない。像の飽和に属するxだけについてjt(x)=7xを証明し、jt=L0 m_c6を用いる。整1008行列の全展開は行っておらず、指数はtransferによる構造証明、個数は有理階数144とmod7階数112・113から決まる。

正の整Koszul homologyもP_V自由な一根環を経由するtransferにより7で消える。mod7普遍係数列からその次元は(H1,H2,H3)=(16,6,1)、四次以上は零。H3はk(-55)、H2の次数は25,43,49,51,53,61、H1の次数は13,19,21,23,31,37,39,41,45,47,49,49,55,57,59,62。証明は `prop:pure-g-integral-parameter-homology`。26/31/32は異なる写像のtorsion数であり、P核の階数26や代数関係商の225方向以上のtorsionと混同しない。特に代数関係の高次数54方向の指数は依然として未決定である。

### pure-gの十二周期群コホモロジーと局所深さ

V=Z_(7)、Dg=Sym_V(A6⊗V)、k=F7とすると、全q>0で、R^g_V加群として

\[
H^q(S_7,D_g)=k[\Delta_g](-s_q),\qquad
s_{2j}=7(j\bmod6),\quad
s_{2j-1}=1+7((j-1)\bmod6)
\]

となる。剰余は0,…,5を取り、次数は根次数である。最初の十二項は(1,7,8,14,15,21,22,28,29,35,36,0)で、群次数に関して十二周期。R^g_Vの作用はtransfer商k[Δg]を経由する。

巡回置換環U=V[z0,…,z6]、c=Σz_i、N=∏z_iを用い、0→U(-1)→U→Dg→0とC7の周期分解を計算する。正規化群の持上げn_a(z_i)=Σ_(r=0)^(a−1) z_(ai+r)はn_a(c)=acを満たす。奇数次数の接続写像では始域にaのtwistが必要となり、characterは偶数次数a^(m−j)、奇数次数a^(m−j+1)である。これを落とすと奇数列が誤る。Nの次数7とΔg≡N⁶、正規化群不変部分、restriction/corestrictionから全次数式が従う。

Čech複体と群cochainの二重複体により、斉次原点のR^g_Vは次元7・深さ3、A_gは次元6・深さ2となる。R^g_Vの局所コホモロジーはi≤2で零、3≤i≤6ではH¹_(Δg)(k[Δg])(-s_(i−2))である。最高次i=7の表示は含めない。正規化C_g=(Dg/7)^S7の頂点の深さ3はKemperの既知結果に含まれる。全混合環の深さは、次節の非線形作用に対する全コホモロジーと直接の二重複体で別に決定する。

`verify_e12_pure_g_cohomology.py` は六つの正規化群持上げ、36合成、源のtwist、norm係数、十二周期characterを整数・有限体算術で検算する。無限cochain複体やspectral sequenceを形式検証した結果ではなく、全次数性と深さは主稿の構造証明による。

### 全混合環の十二周期と正規化の深さ

G=S7、D=V[d1,…,d6,a0,…,a4]、T=R/I、M=H¹(G,D)、𝓑=A/f=T/τとする。ρ_jをjの六を法とする最小非負剰余とすると、全q>0でR加群として

\[
\begin{aligned}
H^{2j-1}(G,D)&=M(-42\rho_{j-1}),\\
H^{2j}(G,D)&=
\begin{cases}
\mathscr B(-42\rho_j),&\rho_j\ne0,\\
T,&\rho_j=0.
\end{cases}
\end{aligned}
\]

shiftは保型重みで、f次数は変えない。12の倍数でだけΔ-torsion τが残り、他の正次数ではT0自由三方向となる。特にH²の基底重みは42,46,74。12の倍数の零化イデアルはI、他の正次数はJである。証明は主稿 `thm:mixed-all-group-cohomology`。

重要な入力は、E6⊗LのTateコホモロジーがq≢0 mod12では全て消えることである。Q[z]をx_i=z+d_iの置換環とし、v↦ρ(−z)vで係数Lの作用を自明化する。七で割れる位数の単項式安定群は全指数一致のS7だけで、残るTateはH*(S7,V)=k[υ,υ⁻¹]、deg υ=12から来る。monic norm剰余によりE6⊗Lへ移り、四次外冪のHermite分解では小さいf次数0,1,2だけが残る。P倍の適合とN↦aN、η↦a⁻¹ηが全次数のshiftを決める。奇数のR作用は純gのθとのcup積でMと一致し、偶数非12ではθ,a4θ,I32θが基底となり、Δ正則性がτを消して𝓑の正則表現を与える。単なるcharacterやHilbert級数の一致だけによる同定ではない。

Fq=Hq(G,D/7)には0→Hq(G,D)→Fq→H^(q+1)(G,D)→0がある。1≤q≤10では両端がT0自由三元なので、Fqは次数付きT0加群として自由六元になる。F1の基底重みは6,34,38,42,46,74。分裂をC加群としては主張せず、q=11では右端にTが現れるため同じ自由表示を外挿しない。f²Fq=0と(C/f²)_red=T0が、Cの点での局所化とT0の点での局所化・局所コホモロジー支持を対応させる。

Zの点z、h=dim O_(Z,z)に対し、RとCの係数環はそれぞれ次元10+h、9+hの正則半局所環となる。Čech–群cochainのspectral sequenceの正次数行は、必要な範囲ではp=h列だけにある。これからdepth R=h+2、depth C=h+2、非零因子7の商でdepth A=h+1。Z外では低い正次数群コホモロジーが消え、三環はCohen–Macaulayとなる。従って非CM部分は正確にZ、CM defectはR,Aが8、Cが7である。線形作用の深さ公式を非線形な基点変更に適用する必要はない。

頂点では自然な同型H^i(R)=H²_(P,Δ)(H^(i−3)(G,D))（4≤i≤11）、H^i(C)=H²_(P,Δ)(F_(i−3))（4≤i≤10）を得る。各々三個・六個の二変数最高局所コホモロジーのshiftであり、後者の直和分裂はT0加群としてのもの。既存のH²(M)→H⁴(R)の単射は同型で、三つの非零類の保型重みは−442,−414,−410である。H³(A)=H²(M)、i≥4ではH^i(A)=H^i(C)。最高次H¹²(R)、H¹¹(C)はこの表示に含めず、全cochain複体の形式検証を行った主張でもない。

### 二係数平面の全像と純冪パラメータ法の限界

標数七でc1=…=c4=0、c5=a、c6=bと置く二係数平面はg(t)=t⁷+at²+btに対応する。保型重みはdeg a=30、deg b=36。D=3a⁶b²−b⁷と置くとΔgの像はDであり、

\[
\sigma(R^g)=k[D]+a^6k[a,D]
 =k[a^6,a^7,a^8,a^9,a^{10},a^{11},D].
\]

根riでの中心化係数はaとzi=b+2ariだけになり、∏(Z−zi)=Z⁷+4a⁶Z²+D。そのNewton和はs5=a⁶、s0,…,s4,s6,s7=0、sm=−4a⁶s_(m−5)−Ds_(m−7)を満たす。全traceの像はちょうどa⁶k[a,D]であり、既存のtransfer商k[Δg]を使って全像が決まる。主稿 pure-g-plane-image に全次数の証明がある。

Xi↦a^(6+i)（0≤i≤5）、Z↦Dとすれば、全関係は1≤i≤j≤5に対する十五本

\[
X_iX_j=
\begin{cases}
X_0X_{i+j},&i+j\le5,\\
X_0^2X_{i+j-6},&i+j\ge6
\end{cases}
\]

である。k[X0,Z]上の標準形1,X1,…,X5のa指数が六を法として相異なるため、関係の完全性も分かる。この像の正規化はk[a,D]、導手はa⁶k[a,D]、差は⊕_(i=1)^5 k[D]a^i。これは特殊化の像の表示・正規化であり、R^g自身の全関係式やR^g/7の正規化差とは区別する。

さらに一係数軸c_j=a、他のc_i=0への全像は、j=1,…,5ではk+a^(q_j)k[a]、q=(2,2,2,3,6)、j=6ではk[a⁷]となる。軸上で中心化した単項式はa^u r^vに比例し、非零traceにはv≥jかつv≤(6−j)uが必要であることから最小指数が決まる。従って先頭項を各c_jの純冪にする六パラメータ法では指数(2,2,2,3,6,7)、箱数1008、最大根次数75が成分ごとの下界を達成する。c5の先頭冪を2,…,5へ下げる改良は不可能である。一方、多数の不変式を加えた先頭イデアルやtraceの線形関係による縮小は許され、現行の315単項式はこの方法で得られる。詳細は主稿 pure-g-axis-images / pure-g-parameter-optimality。

### 全混合環の有限なtrace源と一回飽和

各根riでgとfを中心化した係数をc_(i,j),u_(i,ℓ)と書く。一根環はE=B[c1,…,c6,u0,…,u4]。六つのpure-gパラメータとa4,K20,I32,N1=∏f′(ri),P=Res(f,g)を底にする197568元の自由箱も有効で、その証明は主稿 `lem:mixed-trace-box-basis` に保持する。

現行源にはpure-gの十六不変式とa4,K20,I32,J48,V76,X104,X132,Pを使う。(A,B,C,D,E)=(u4,u3,u2,u1,u0)と書くと、標数7で最初の五元のイデアルは(A,B²,C²−3BD,BCD,BD³)。X104の剰余は2CD⁴、続くX132の剰余は−3D⁶である。二重次数から根係数を含む補正項も消える。PはEについてmonicの七次だから、剰余単項式はB^ε C^η D^d E^e、0≤e≤6で、(ε,η)=(0,0),(0,1),(1,0),(1,1)に応じd≤5,3,2,0の98個でよい。主稿 `lem:mixed-f-staircase` に証明、`verify_e12_mixed_reduction.py` に全係数検算がある。

315個の根単項式との積30870個は、二十四不変式の部分代数上の加群生成候補となる。自由性は主張しない。二十四不変式、十一初期中心化元、定数1を除いた30869個のtraceにより30904候補ZνとA_tr=B[Zν]を定める。候補は添字付きで、重複・零も許す。

traceの底に対する線形性とtr(r)=7rから、B上で7R⊂A_tr⊂R。一根表示のgroupoidの射の環が7-torsion-freeなので、A_trの元がEで7によって割れる場合、その商も不変となる。従って

\[
R=(A_{\mathrm{tr}}\cap7E)/7.
\]

RはA_trの有限正規化で、導手は7Rを含む。これは既存の初期環A0からの多段階飽和とは別の源を用いる一回飽和である。多重対称式像A_ms自体もtrace像を含むため、同じ7R⊂A_msと一回飽和を満たす。

有限な核I7=ker(k[Yν]→E/7E)のイデアル生成式h1,…,hsを求めれば、任意の整係数持上げについてGi=htilde_i(Z)/7が整不変式となり、R=B[Zν,G1,…,Gs]を得る。証明は7r=F(Z)のmod7関係をΣq_i h_iと書くことだけで足り、720による平均化は不要である。有限な生成族・関係式への帰着と全生成の証明は主稿 mixed-one-step-saturation / mixed-finite-relation-liftsにある。全核I7の実リストは未計算。

### trace源による独立な644・88評価

trace源による独立な評価を先に記す。全根差に次数1、uℓに次数4−ℓを与える根次数dとf次数mに対し、保型重みは6d+4m。A_trの最大根次数100、最大重み644、全根座標での通常次数111である。全transfer評価の核はΔT0{1,a4,I32}であり、Kの30生成元のうちa4,K20,I32,J48,V76,X104,X132,Pは既にA_trから得られる。残る22方向を整に持ち上げればR=A_tr[Y1,…,Y22]となる。22個の式は下の留数公式で指定済みである。

ζ_i=7r_i+b6、F_i=7^(4−i)tilde a_i、U_ℓ(Z)=Σ_(i≥ℓ)binom(i,ℓ)F_i Z^(i−ℓ)とすると、u_(j,ℓ)=7^(−(4−ℓ))U_ℓ(ζ_j)。traceの直接分母指数はΣ(j−1)e_j+Σ(4−ℓ)ρ_ℓ−1≤50+39−1=88。22持上げの根次数は33以下なのでA33に入り、この方法でもA88=Rが従う。関係核I7へのDubé上界N=30904、D=2·6272^(2^(N+10))は、通常次数111のgraph idealから全関係核への有限算法を保証する独立な入力として保持する。巨大な全消去は未実行で、現行の608/83上界には使わない。

### 留数による明示持上げ・導手・生成重み608

λ(h)=[t^-1]h/gはmonic七次代数の留数汎関数であり、剰余多項式のt^6係数に等しい。解析的な無限遠点の留数とは符号が逆である。一根環Eの中心化係数にこれを適用すればλ(E)⊂Rとなり、R線形である。gのmonic逆数をη0=1、ηn=−Σ_(i=1)^min(7,n)b_(7−i)η_(n−i)で展開すれば、全係数を有限和から再生成できる。

22方向の代表はY_w=s[t^-1]f(t)^j f′(t)^k/g(t)である。指数・整数sの全表は主稿 `thm:twenty-two-explicit-residue-lifts` と `verify_e12_mixed_lifts_explicit.py` に置く。評価は−s∂⁶(E^jD^k)で、既存の30最小生成元のうち源の八方向を除く22元と係数規格化まで一致する。二重次数は(j+k,4j+3k−6)、重みは28j+22k−36。未指定の格子選択はなく、巨大な全展開を保存する必要もない。既存のΩ30,U58等とは同じtransfer類であって整多項式として同じとは限らない。

I=Tr(E)、J=λ(E)と置く。完全な留数双対性とTr(h)=λ(g′h)からI⊂J、discriminantのBezout恒等式からΔJ⊂Iとなる。全根合流ではkerπ=im∂⁶である。27個のK生成元とA²,AI,I²がこの像に入り、残るν^q,αν^q,ιν^qは根次数の上限から像にならない。従ってJ/I=Ann_T(Δ)であり、標数7の導手はf=J/7Rとなる。全次数の同定はtransfer構造を使い、有限な係数検算だけには依存しない。

315根単項式×98四次単項式の30870入力にλを適用する。根次数6未満の34個は零で、純g・根次数6の3個は定数である。残る30833個の正次数留数候補と、24パラメータ・11初期中心化元を合わせた30868添字付き候補が全Rを生成する。候補の重複や零をさらに除いた最小族とは主張しない。中心化後の留数は7^(6−s)倍されるため、重み最大608、直接A0分母指数最大83を得てA83=Rとなる。83は表示した源の直接分母として鋭いが、最小飽和停止段数の下界ではない。pure-gでは同じ留数評価が最高根次数55・重み330・分母44を構造的に回収する。再現は `verify_e12_residue_source.py`。


### 導手イデアルの最小生成数

A=R/7、f=Ann_A(C/A)=J/7Rとし、e=dim_k Q(A)と置く。導手有限商の余接空間と最小次数部分を比較すると、最小斉次イデアル生成数はμ_A(f)=e−1である。e≥222なのでμ_A(f)≥221。pure-gではe_g=105となりμ_(A_g)(f_g)=104である。一方、正規化C_g上では最小65生成元からμ_(C_g)(f_g)=64を得る。これらは全環の最小代数生成元数の値を新たに決定した主張ではない。

fの最小生成元をJへ同次に持ち上げ、7を加えると全B上でJを生成する。斉次原点m=(7,R_+)では0→k[7]→J/mJ→f/A_+f→0となるため、この族も最小である。従ってμ_R(J)=e≥222であり、全斉次生成数と頂点の局所最小数は一致する。pure-gではμ(J_g)=105。証明は主稿の導手生成数の節に置く。最小数の公式と、全混合環での具体的な最小族の取得を区別する。

### 全混合環の生成元数の下界と停止障害

全Rの重み84以下ではA7で全格子に到達し、非分解元商は自由11方向と7-primary torsion105方向を持つ。pure-gは重み144以下で46方向。この二つの窓の重複21方向を除くと141方向となる。上の二係数平面をさらにb=0へ制限した像はk+a⁶k[a]であり、その非分解元商はa⁶,…,a¹¹を基底に持つ。従ってΞ_i=tr(c5^i c6⁵)（0≤i≤5）は重み180,210,240,270,300,330で非零な非分解元を与える。

全Rの重み84以下の116方向のうち、pure-gは21方向である。従ってf次数正の95方向がある。これに全pure-gの105方向、およびKの最小30生成元のうち重み84を超える22方向を加える。三群は二重次数で互いに異なるので、105+95+22=222を得る。f=0のretractionが純g方向を保ち、全射Q(R)⊗k→Q(T)→Q(K)が最後の22方向を保証する。全ての重みは330以下であり、両character環の追加関係の重み504より小さいため、s252の方向を加えて223となる。個数の下界は非斉次生成系にも適用できるが、全Rの最小数の決定ではない。主稿 generator-lower-bound。既存の六方向と特殊化の全15関係は独立な説明として保持する。

H108=Σ(ri−rj)^6(ri−rk)^12とH144=Σ(ri−rj)^12(ri−rk)^12は、それぞれA9\\A8、A10\\A9に属する。非所属は係数[b3²b2²]、[b3b2⁴]だけで検出できる。pure-gの停止段数は10≤n≤44。H90,H108,H144の非分解元商での位数はいずれも49。重み36のTheta36は位数343であり、主稿 explicit-343-indecomposable に手計算の証明がある。この非分解商B⊕B/(343)自体はFan–Zha–Zhang–Zhongの既知結果に含まれる。

## 正規化差とtransfer商の低f次数

主稿 low-f-defect は全重みでM^[0]=k[Δg][c]、M^[1]=k[Δg][H34]、M^[2]=k[Δg][a4H34]を与える。I32=12a0a4−3a1a3+a2²に対しI32[c]=2[a4H34]。m0–2は自然なpolynomial/Tate計算とSym²(E4)の同変分裂による。

f次数3,4,5,6では、整SL2 tilting加群を使い全重みでM^[m]=0を証明する。完備DVRへの忠実平坦基底変換後、m≤6ではm!が単元なのでSym^m(Sym⁴)はtiltingである。各分解の最高ウェイトは6以上で、対応するT(n)はSteinberg加群T(6)を含むtensor積の直和因子になる。T(6)は既知のE6に対応し、残るSL2格子のunipotent旗により奇数Tateコホモロジーが消滅する。半線形作用を保った旗の議論、整分裂と標数7還元の区別、忠実平坦降下は主稿に置く。character恒等式を計算したことだけから整分裂を推定しない。

特にSym⁶(Sym⁴)はT(24)⊕T(20)⊕T(18)⊕T(16)⊕T(14)⊕2T(12)⊕2T(8)⊕T(6)となる。m≥7では対称化の分母に7が入るため、対称冪全体をtensor冪の直和因子とする議論は使えない。実際、Sym⁷(Sym⁴)全体はtiltingではない。

f次数7,8には、Cartanの積写像μ_m:Sym^m(Sym⁴L)→Sym^(4m)Lの核K_mだけを分離する。Hague–McNinchのgood-filtration部分群の定理によりSym^m(Sym⁴L)はgood filtrationを持ち、最高重みのHom全射とExt判定からK_mもgood filtrationを持つ。m=7では七個の全置換和による不変形式のradicalが五次元のFrobenius部分L(28)となる。これを割った自己双対加群の単純商L(26)は組成重複度一なので分裂し、核は自己双対となる。m=8では各重みblockのradicalが高々一次元であり、radicalのないblockでの超平面pairingはΣq_α⁻¹=(−1)^j binom(32,j)/8!の七進単元性から非退化となる。

この自己双対性とgood filtrationから、K7,K8は還元後も整持上げもtiltingである。階数は301,462、全直和因子の最高重みは六以上。従って核のH¹は消え、全根環の該当f次数のH¹はE28,E32のH¹へ単射となる。Nz=∏(z+d_i)によるmonic除法はE28=⊕_(j=0)^3 Nz^j E6⊕Nz⁴E0、E32=⊕_(j=0)^3 Nz^j E6⊕Nz⁴E4を与える。μ_m(P)=Nz⁴なので、既知のP[c]、P[H34]がそれぞれ自由生成元に写る。よって全重みで

\[
M^{[7]}=k[\Delta_g]\,P[c],\qquad
M^{[8]}=k[\Delta_g]\,P[H_{34}]
\]

であり、生成重みは202,230。七次核と整偏極はf次数48以下の独立な証明を与え、Hermite法は全次数の残余消滅を与える。証明は主稿 f-seven-defect / f-eight-defect、character・形式のブロック・逆Gram和の検算はverify_e12_f7.pyにある。

九次ではv_i=x^(4−i)y^iとしてv0⁷v1²−v0⁸v2が非零で、積写像の核とこの不変形式のradicalの両方に入る。両単項式の像はx³⁴y²である。これは同じ形式による自己双対性証明の障害であり、M^[9]に新残余があるという反例ではない。a0のmonic剰余条件と全f次数の上限も区別する。

transfer商TではT^[0]=k[Δg]、T^[1]=k[Δg]a4、T^[2]=k[Δg]I32⊕k a4²⊕k K20。最後の二方向はΔgで消える。m3,4,5,6の全transferは、それぞれk次元5,10,18,30、最大重み48,76,104,132であり、いずれもΔgで消える。全Hilbert多項式は主稿とverify_e12_tilting.pyに置く。H1の消滅はtransfer商の消滅を意味しない。

m3の代表はa4³,a4K20,Ω30,a4I32,J48で、重みは12,24,30,36,48。m4の重み58,76の二方向は低f次数の積の重み集合{16,28,34,40,52,64}に入らず、新しい混合方向が必要となる。これらを含む低f次数transferの代表と乗法の有限表示を、trace源とそのmod7関係の縮小に使う。

直接coactionの方法はm6の最大必要重み204で71702列を扱うため、全成分を保持する実装では資源不足になる。既存の有限窓の実装とm3–5の厳密検算は保持するが、m6の全消滅はこの大行列を計算済みという主張ではなく、上記の構造証明による。m7,8の結論もCartan核の構造に依存し、有限の重み窓の観察ではない。m≥9を扱う際も同じ大行列の単純な拡大を避ける。

### 七個ずつの整偏極と四十八次までの正規化差

m=7q+r、0≤q,r≤6に対し、対称代数のcomultiplicationと積の合成はm!/(7!^q r!)であり、七進単元である。従ってSym^m(Sym^4)は(Sym^7(Sym^4))^⊗q⊗Sym^r(Sym^4)の整同変直和因子となる。七次Cartan核はSteinberg加群を含むtensor積の整直和因子なので、任意の有限自由な有理表現とtensorした後も奇数Tateが消える。各Cartan商のmonic norm分解ではN^4E0だけが寄与し、M^[7q+r]=P^q M^[r]となる。証明は主稿の定理 `thm:defect-below-forty-nine`。

これにより九次は重み234のP[a4H34]だけ、十次から十三次は零であり、同じ周期形が48次まで続く。通常の九次Cartan核のtilting character展開にはT26の係数−1が現れるため、この核自体のtilting性を求める方法は成立しない。49次では通常の偏極係数に七が一つ現れる。これはその方法の境界であり、全次数のHermite法では制限にならない。`verify_e12_polarized_defect.py` が全偏極係数・境界・character・normの重みを厳密検算する。

同じ七次核のfiltration、monic normと整偏極の自然性から、0≤m<49で評価T^[m]→K_m=(Sym^m(Sym⁴)/7)^α7が全射となる。Steinberg因子の評価は同型で、短完全列ではH¹の消滅と不変部分の左完全性による図式追跡を使う。全次数の評価・核・判別式作用は後述のHermite法で決定する。証明は主稿 `cor:transfer-evaluation-below-forty-nine`。

### Hermite相互律による全次数の正規化差と導手

Raicu–Sam, arXiv:2106.04495v1, Theorem2.1(2.1a), Proposition2.4と基底変換の規約を確認した。Sym^m(Div⁴ L)⊗det⁶≅Λ⁴Sym^(m+3)Lを、基本対称式とVandermondeにより整係数で構成する。外冪次数4の階乗が7で可逆なので、monic norm分解のE6を含む全項は奇数Tateを持たず、評価は同型となる。残る項はm mod7が0,1,2の場合の低次数だけである。a_i→e_(4−i)(z1,…,z4)はf(t)→∏(t+z_j)、P→∏N(z_j)を与えるから、Hermite同型下のnorm移動は実際のP倍そのものである。これは整恒等式であり、先行する分解の非零因子性に依存しない。

従って全m=7q+rでM^[m]=P^q M^[r]、全M=T0[c]⊕T0[H34]⊕T0[a4H34]。Δ-primaryブロックは一つもない。C=A+Ac+AH34=A[c,H34]。導手f=Ann_A Mの商A/fはT0[α,ι]/(α²,αι,ι²)、C/fは1,α,ι,c,H,αHの6基底を持つ。9二次関係とsocle pairingは主稿 global-conductor-algebras。全ファイバーはHilbert(1,4,1)のArtin Gorenstein環で、A=C×_(C/f)(A/f)。

Mの非零重みは6,34,38+196q+252rである。gcd(196,252)=28から、d次Veroneseが正規となるのは4|dまたは7|dの場合に限り、Proj A=Proj Cは全域で正規である。graded coneとcoarse Projの違いをここで完全に説明できる。

全transfer評価ev:T→Kは全射、ker ev=ΔT=ΔT0{1,a4,I32}。全torsionはΔ一乗で消える。L0=k[a0⁷,α,ι]/(α²,αι,ι²)とすればT=K×_(L0)L0[Δ]=K[δ]/(δ kerπ)。この表示から評価の代数切断が得られる。Kの全Hilbert級数は主稿 alpha-seven-global-hilbert。Hermiteと導手の二本の新検算を厳密演算で実行した。全次数の主張は本文の構造証明に依存する。

### 全四次式α7不変式環の三十最小生成元

K=ker∂⊂k[A,B,C,D,E]、∂=4A∂B+3B∂C+2C∂D+D∂Eとする。Hermite法からH_K(t)=((1−t)^(−5)+(6+2t+6t²)/(1−t⁷))/7が全次数で成立する。f次数1,…,11の最小生成元数は1,2,2,2,4,4,5,4,3,2,1、合計30である。低f次数の15元にD⁷,E⁷と13個の∂⁶(E^jD^k)を加える。全指数・二重次数と重みは主稿 alpha-seven-thirty-generators。最高f次数11、根次数33、重み242。

証明ではm≤12の全微分核と全積を正確に求め、その先頭単項式から生成する代数を、A,B²,C²,D⁶,E⁷方向の34個の錐の和集合で記述する。錐の有限閉包と包除原理で得るHilbert級数は上の有理式と完全に一致する。従って先頭代数⊂in(生成代数)⊂in(K)のHilbert級数の比較から全生成性が従う。有限窓の一致だけではなく、全次数のHilbert級数が完全性を保証する。`verify_e12_alpha7_algebra.py` に有限証明書を置く。全定義関係は次の有限な加群表示から求める。

全正次数不変式のHilbertイデアルは(A,B²,C²−3BD,BCD,BD³,CD⁴,D⁶,E⁷)である。m1,…,11の全微分核がこのイデアルへ入り、商は12次以上で零だから全次数で完全である。商の長さ98・最高f次数11は厳密であり、根合流ファイバーで不変係数をさらに加えても縮小できない。これは混合一根環全体の最小加群生成数を決定する主張ではない。

### Kの最小328関係と完全な計算入力

P0=k[A,5K20,I32,2x132,E⁷]の五パラメータは先頭項A,B²,C²,D⁶,E⁷、二重次数(1,0),(2,2),(2,4),(6,18),(7,28)を持ち、代数的に独立である。34錐の先頭項を持つ不変式を、既存30生成元の単項式から追跡付き消去で構成する。同じ剰余類の錐の重なりは11組で、最大先頭項の相殺を帰納的に処理することで、この11関係が加群関係全体を生成すると証明できる。

四つのunit cancellationでBCD⁷,BD⁹,BCD⁹,BD¹¹を先頭項とする加群生成元を除く。残るP0加群の最小生成元は30個、一次syzygyは7個で、その二重次数は(7,11),(9,21),(10,25),(11,27),(11,29),(12,31),(13,35)。唯一の二次syzygyは次数(13,29)、係数(5q4,2q3²,5q1q3,5q2,q1²,0,0)である。全Hilbert公式との一致により、この自由複体の完全性と最小性を証明する。自由階数30,7,1、斉次原点でdepth K=3、次元5となる。加群生成元の全二重次数は主稿 `thm:alpha-seven-full-presentation`。

29個の非単位加群生成元の435積と7加群関係から、34代数生成元442関係の完全表示が得られる。元の最小30生成元へ全復元写像を用いて戻すと、437本の全定義関係、計3729単項式となる。f次数≤26、根次数≤72、保型重み≤536。この完全表示は最小化の有限入力として保持する。`verify_e12_alpha7_relations.py --output build/alpha7-relations.json` は全式・復元写像・自由分解を再生成し、独立な指数タプル演算で全437式の代入を検証する。

437式が全関係を生成するので、関係非分解商の可能な二重次数は全135個に限られる。その全次数で、30生成元のKoszul複体の第一homologyをKの34錐標準基底上で計算する。全30変数の形式単項式を列挙せず、437式から最小328関係を選べる。最大f次数22、根次数66、保型重み484。m-adic随伴次数環のHilbert関数の初項は(1,30,137)である。これは有限窓の外挿ではなく、完全入力からの全最小化である。再現は `verify_e12_alpha7_minimal_relations.py`、`--output`で全最小関係と二重次数別階数を再生成できる。代数の最小関係数328とP0加群のBetti数30,7,1を混同しない。

T=K[δ]/(δkerπ)では、Kの30生成元のうちA,I32,E⁷以外の27元とA²,AI32,I32²がkerπの最小30イデアル生成元となる。Kの最小328関係にそのδ倍30関係を加えた358本が、最小31生成元によるTの全最小関係である。最大関係重み494、m-adic随伴次数環のHilbert関数の初項は(1,31,141)。437式にδ倍30式を加えた467関係の完全表示も計算入力として保持する。δの二重次数は(0,42)、重み252。fiber productの完全列0→T→K⊕L0[δ]→L0→0から、斉次原点のdepth T=2、次元5である。全Tの最小表示と低f次数の切捨て表示を区別する。

### 根の合流によるtransferの低次数完全表示

全根差を零にする評価は、m3–6でT^[m]≅ker ∂|k[a0,…,a4]_m、∂=Σ(i+1)a_(i+1)∂/∂a_iを与える。右辺はα7不変部分である。E6⊗Lではρ(−z)による基底変更でS7作用を置換環と自明Lへ変え、Nzでのmonic剰余を取る。根差零ではNz=z⁷となり、同じ基底変更がα7正則表現の不変部分をL/7Lと同定する。この自然な評価同型をtilting直和因子へ降ろす。m0,1,2の評価核はΔ倍の既知三方向である（主稿 steinberg-transfer-evaluation / low-transfer-alpha-seven）。

f次数六以下へ切り捨て、Δを零とした環Kには、各f次数1,…,6で1,2,2,2,4,4個、合計15個の最小代数生成元がある。順にa4、K20,I32、Ω30,J48、U58,V76、x74,x86,x92,x104、x102,x114,x120,x132である。f次数六以下の関係は重み60,78,96の三本のみ：a³J−a²IK−K³−Ω²、a x74−JΩ+K U、a x92+I³−2J²−3K V。f次数七以上の単項式を零とする切捨て関係も含めて、これは完全表示である。全Tへの外挿はしない。

Δの作用を戻すとT_≤6=K[δ]/(δ a)（δ↦Δ）で、aはa4²,K20,a4I32,I32²,Ω30,J48,U58,V76と全xで生成するイデアルである。加群としてk[Δ]上の三つの自由方向1,a4,I32と、Δで消える65次元部分を持つ。全関係の証明は主稿 transfer-six-presentation / full-transfer-six-with-discriminant、有限体での全核・積の階数はverify_e12_transfer_low_degree.pyに置く。

U58,V76は共変式のtransvectantと七による一回の商から、それぞれ30項、39項の整数係数不変式として構成した。f係数だけの同二重次数の整不変式は存在せず、混合係数が不可欠である。xの8元は標数七の評価先で6〜12項の多項式として明示し、整不変式への持上げの存在は評価同型から証明する。このうちX104,X132はg²との微分公式で明示的に持ち上げた。式の定義と証明は主稿 `prop:explicit-transfer-x104-x132`、全284項・496項のB整性と不変性の検算は `verify_e12_transfer_lifts.py` に置く。残る6元も、現在は上記の22留数公式に含まれ、全係数がmonic逆数漸化式で指定されている。既存代表との整多項式としての一致は要求しない。

### 判別式上のtransfer代数と追加生成元

根と値による既存のKoszul/Tate表示の三列はf次数0,1,2 mod7に分かれ、Tの判別式局所化についても全微分が零になる。既知のa4,I32を基底として

\[
T[\Delta_g^{-1}]
 =T_0[\Delta_g^{-1}][\alpha,\iota]/(\alpha^2,\alpha\iota,\iota^2),
\qquad \alpha=a_4,\quad\iota=I_{32}
\]

を得る。平方零乗法はf次数と保型重みから決まる。M[Δg⁻¹]はこの階数3代数のT0[Δg⁻¹]双対を保型次数で38だけずらした加群と同型で、1∨,α∨,ι∨はそれぞれ[a4H34],[H34],[c]/2に対応する。二重次数で述べる場合はf次数も2だけずらす。

七行十一列の多重対称式像A_msは、全根が重なる標数7のf=a4t⁴へ制限するとk[a4⁷]となり、a4を含まない。判別式を反転してもそのTate H0像はf次数7の倍数に限られ、正確にT0[Δg⁻¹]となる。従って

\[
R[\Delta_g^{-1}]=A_{\mathrm{ms}}[\Delta_g^{-1}][a_4,I_{32}],
\qquad
(R/A_{\mathrm{ms}})[\Delta_g^{-1}]
 \simeq T_0[\Delta_g^{-1}](-4)\oplus T_0[\Delta_g^{-1}](-32).
\]

後者は加法的な商であり環の商ではない。A_msは全relative transferを含むので、T上の表示を持ち上げれば全Rの局所生成が従う。V=Z_(7)上のTate計算を、7R⊂A_msと七を反転した一致を用いてBへ降下する。

上の小さいtrace源A_trはP,Δg,a4,I32と全trace像を含む。よってA_tr[Δg⁻¹]=R[Δg⁻¹]で、R/A_trの支持はV(7,Δg)に含まれる。全transfer構造により、この有限加群はΔg一乗で消える。

## 三つの整環と、確定した幾何学的定義

R=S^Gaは、主稿§10のRDP WeierstrassスタックW=[U/(Ga⋊Gm)]のHodge切断環と同定できた。Uは非極小係数f=a(x-r)^4,g=(x-r)^6(x-v)の閉像を除いた開集合で、補集合の余次元は全幾何学的ファイバーで9。λ=(R²π_*O)∨を用い、πの普遍超曲面は重み付き射影のcoarse schemeとして扱う。

標数7で直接Hodge切断を取った環はC=(S/7)^Ga。A=R/7とは異なり、CはAの有限正規化である。これはHodge切断の基底変換の失敗として無条件に解釈できる。主稿§11では、Γ=O⁺(2U⊥E8(-1))の自明character、実際のHodge作用、正規トロイダル模型で定義する整保型環とRを同定した。周期引戻しの整Hodge比較を使い、有理定数倍で整構造を選ばない。det-characterも主稿§11でR[s252]/(s252²+3Δ504)として決定した。全Zでは一般Weierstrass不変式R_Z^Wとの同定と有限生成、τ252=s252/(4·3²⁰)による両character直和の記述まで証明した。Fourier規約と格子比較は主稿§11で確定した。特殊ファイバー上の切断・高次コホモロジー、p2のSO正規化の具体的な欠損の有無は別項目として残る。

## Hasse非持上げとコホモロジー

H¹(W,λᵏ)=B/(7)（k=6,34,38）を主稿§10で完全に計算した。重み6の正規化Ga-bar複体はBc→Bs、微分c↦7sである。H¹(U,O)=0は正則係数空間の余次元9の除去から従う。c=b6の接続像[s]が生成元で、次数付きコホモロジーにおいて7,a4,J12がこれを消す。

重み34・38ではZ_(7)上でbar cocycleを微分・積分してD:S_w→S_(w−6)の余核へ帰着し、整数Smith標準形の7部分を計算する。両H¹はB/(7)で、a4による乗法は同型。全体は7-primaryだが、Lie余核をB上でそのまま使うと偽の5-torsionが混入するので注意する。verify_e12_hodge_34_38.pyが二つの行列・標準形と明示的cocycleを再生成する。

一つの根を選ぶ有限平坦被覆によって、全kと1≤i≤7について7H^i(W,λ^k)=0を証明した。従って全H¹はC/Aに自然に等しく、49以上の位数の元はない。これは非分解元商Q(R)_20=B/(49)とは異なる現象である。全H¹加群は三自由方向で決定した。整Shimuraコンパクト化のコホモロジーへ移すには別途比較が必要。

被覆の具体式はT=S[r]/g(r)≅E[r]、E=B[u0..u4,v1..v6]で、Gaはrだけを平行移動する。E→[Spec S/Ga]は次数7の有限平坦被覆。群oidの矢の環はE[s]/(s7+v6s6+…+v1s)で、別の根へ原点を移す作用がtarget。根の変更のノルムから次数7の整関係も得られる。K3 locusへの制限では除去集合が余次元9なので、被覆側のH^iは1≤i≤7で零、trace∘unit=7が結論を与える。非極小係数を除く前の商では全i>0を7が消すが、Wのi≥8には同じ結論を主張しない。

## 正規化はHasse一元の添加ではない

主稿§7のH34（fg の x^6 の係数）は標数7で不変だが、全N≥0に対してP^N H34は持ち上がらない。さらにa=a4についてaH34は持ち上がらず、a²H34とcH34は明示的な整不変式へ持ち上がる。非持上げは特殊化と4個の係数関係で証明し、後二者の持上げは本文のΦ40,Φ42で与える。

c²,ac∈AなのでA[c]=A+AcかつaA[c]⊂A。一方aH34∉AであるためC≠A[c]。したがってC/Aは[c]だけで生成されない。H34の類はaに関してちょうど二段の零化を持つ。支持がV(a,J12)に入ることだけからこの厚みは分からない。

## 正規化差の支持と二変数加群

主稿§7でSupp(C/A)を正確に決定した。一根被覆の標数7部分でf=u,g=x7+βxとなる二次元平面Fの有限像をZとすると、Supp(C/A)=Z。Gaの非自明な安定化群はf=u,g=x7+βx+γの場合だけで、ker(s↦s7+βs)である。β≠0ならétaleな位数7群、β=0ならα7。

Zを避ける主開では一根被覆の有限平坦群oidが同値関係になり、Stacks Tag03BMにより商はアフィンで任意基底変換と可換する。その部分でRはB上滑らか。β≠0で[c]が消えないことから支持の逆包含が従う。この証明は全域coarse-space同定を要求しない。

wild locusの全点z∈Zに対し、h=dim O_(Z,z)（0≤h≤2）とすると、対応する局所環の(dim,depth)はRが(10+h,2+h)、Aが(9+h,1+h)、Cが(9+h,2+h)となる。CM defectはR,Aが8、Cが7。一般点ではRが次元10・深さ2、Aが次元9・深さ1、Cが次元9・深さ2、閉点ではR,Cの深さ4・Aの深さ3である。三環の非Cohen–Macaulay部分は正確にZ。全層の証明は上記の全群コホモロジーと直接のČech二重複体による。A,Rの特異部分も集合としてZであり、coarse Projの非正規性とは同一視しない。

P=Res(f,g)とΔg=Disc(g)はwild plane上でu7と−β7になる。T0=F7[P,Δg]は重み196,252の二変数多項式環で、C/Aはその上有限。さらにA,Cのwild planeへの像は正確にF7[u7,β7]である。β≠0上でv6=−βを添加し、f=u+εxの平行移動と、g=x7+βx+εx²の補正平行移動を使えば、制限のu,β両偏微分が消える。従ってZ=Spec T0、F→Zは次数49のFrobeniusである。

T0(-6)⊕T0(-34)⊕T0(-38)が[c],[H34],[a4H34]で単射に入る。前二者はwild stabilizer上のBocksteinの値s,usでも独立性が分かるが、第三方向はg=x7−v6x、x↦x+vのC7コホモロジーで検出する。z_i=v^i a_iとしてq1=Σz_i/(i+1)、q2=z4q1であり、二次部分の汎関数−[z2²]+3[z1z3]+[z0z4]が境界を消してq2に1を取る。H34には整持上げ3P34を用いる（Bで5を割らない）。

P=∏σ^j(z0)はz0についてmonic degree7なので、z0次数≤6のC7安定部分Vを用いてk[z0,…,z4]=k[P]⊗Vとなる。コホモロジーもk[P]上自由で、次数0,1,2の三方向はT0の非零元で消えない。z=a4として[c],[H34]が生成する部分加群は\(T_0[z](-6)/(z)\oplus T_0[z](-34)/(z^2)\)。二段目の支持もZ全体である。

一根表示は全重みでBockstein cocycleの群変数次数を6以下に抑える。p={I∈R: ρ_s(y)−y=Isとなるy∈Sがある}はイデアルで、pbar^6 C⊂A、sqrt(pbar)=I_A(Z)。slice u=y/Iでqを収縮しI^6で分母を払い、F7上で6!が可逆なことによる偏極を使う。明示的にa4^6 C,K20^6 C,J12 C⊂A。この一様評価自体はpの全生成系を与えない。導手fそのものは上記の留数像と有限商によって決定される。

### 判別式を可逆化した完全表示と大域的な直和分解

主稿§7の定理 discriminant-local-defect は、M[Δg⁻¹]が[c],[H34],[a4H34]を基底とするT0[Δg⁻¹]上の自由階数3加群であることを示す。一般階数も正確に3となった。根を順序付け、循環する差e_iと値y_i=f(X_i)の二つの置換表現から出発する。Σe_i=0を課し、Δgを反転した後、次数≤4の補間条件は二つの正則な一次式L0,L1となる。σL1=L1−e0L0という非自明な方程式加群の拡張を保持する。

二置換表現のTateコホモロジーはk[Ne,Ny][η±¹]。Σe_iを割ると奇数類χ=[e0]が生じ、二つの方程式のKoszul複体の三列はf次数0,1,2 mod7に分かれる。そのため全微分が零となる。既知三類の重み6,34,38とNeの重み42から自由基底を特定する。Δg−Ne⁶と正規化群の作用の差はtransferなので、コホモロジー上で厳密に零。C7からS7へのrestriction/corestrictionでT0へ降下する。接表現V5⊕V6への混合標数の線形化は用いない。

大域的には、全根環Dの定数係数u0についてP=∏f(d_i)が次数7のmonic多項式となる。u0次数≤6の部分VはS7安定なので、D=B[P]⊗V、M=k[P]⊗H¹(S7,V)と分解する。ΔgはVを保ち、後者のコホモロジーは有限次数付きk[Δg]加群。重みが非負で既知三類の重みが252未満であることとPIDの構造定理から、

M ≅ T0(-6) ⊕ T0(-34) ⊕ T0(-38) ⊕ ⨁_i T0/(Δg^{n_i})(-d_i)

を得る。最初の三因子は既知の類そのもので分裂し、PはMの非零因子。この予備的な分解の最後の直和は、Hermite法により零である。全Hilbert分子は正確にt⁶+t³⁴+t³⁸となる。α7安定化群に対応し得る残余ブロックは、Hermite法によって全て消えた。

## 7飽和の局所到達、大域的反例と再開点

主稿§8の11個の初期不変式A0から、K0=ker(A0/7→S/7)の全11生成関係を計算した。商の添加後、A1は15元で生成され、mod7像はk[a,h,ac,hc,c²,c³]、h=-3bc+2ad。

K1は9個の消去式と9個の二項式の像で生成される。4個の二項式の商は既にA1にある。14個の新しい商を加えたA2は20元で生成される。中間環自体の全関係式を先に決定する必要はなく、表示用多項式環→S/7の核を求め、そのA_n/7への像を取ればよい。

K20∈A2\A1。第二段階の像は六係数a=a4,b=a3,e=a2,c=b6,d=b5,E=b4のGa不変式環Dに入る。h=-3bc+2ad、κ=3b²-ae、τ=ec+3bd-aE、ν=3d²+4cEとすると、D=k[a,h,κ,τ,ν,c]/(h²+a²ν−3c²κ−3acτ)で、正規な五次元超曲面である。

A2の像はu=(a,h,κ,τ,ν)を用いてk[u,uc,c²,c³]となる。その正規化はDで、差は重み6のkcだけ、導手は正次数イデアルである。この中間像の簡潔さを全C/Aへ移してはいけない。

第三の核K2は8消去式・36単項式関係・2超曲面関係で生成される。36式の完全性は標準形で、2式の十分性は(f)D0∩T0=(f,cf)T0で証明。46式を7で割り、既存9式と消去可能8座標を整理するとA3は49元で生成される。最小性は主張しない。

像の分数体の超越次数は2→3→5→7。A3の二つの新しい独立元はω30=b³−4abe+8a²a1、γ36=c²b3−3cdE+2d³で、分数体はk(a,c,h,κ,ν,ω,γ)。全ての還元は上位八係数だけに依存する。従ってA2⊊A3⊊R。

全K3を計算せずに、第七段階までの像の分数体と二つのsliceでの到達を決定した。各係数の予算e(a_i)=4−i、e(b0)=7、e(b_j)=6−j（1≤j≤6）を用い、A_nのその係数への依存は7^{max(e−n,0)}で割れることを示す。n≤6ではmod7像にb0が現れないが、Rにはb0へ非自明に依存する整不変式がある。従って少なくとも7段階が必要である。

(ell,w)=(4a4,a3)または(J12,U18)、7U18=cJ12−6I18を用い、ell c−7w∈A0を保持する。x=−w/ellでf,gをrecenterし、分母を払ったΨ_i,Θ_jに対するexact恒等式は主稿§8にある。この式でA7[a4⁻¹]=R[a4⁻¹]、A7[J12⁻¹]=R[J12⁻¹]が得られる。Rの高さ一の点はa4またはJ12のどちらかを避けるため、正規性からRは両局所環の交叉となる。

n=0,…,7のmod7像の超越次数は2,3,5,7,9,10,10,11。第四段階はa0,b2、第五段階はb1、第七段階はb0を新たに捉える。第六段階は像の分数体が変わらないがA5⊊A6である。分数体の一致から環の一致を推論しない。大域的A7=Rは、以下の重み90の不変式によって否定された。

全混合環には明示的な30868候補の留数源があり、重み608・停止83が確定した。実用的な全表示には、留数の積と線形性、transferの最小358関係、導手f=λ(E)/7Rとμ(f)=e−1・μ(J)=e、七段階で得る局所環の交叉を用いる。全Rの生成元下界は222、N生成元に対する関係下界はN+214、特に436であり、最小生成系・全関係係数は未取得。pure-gは最小105元、正規化は最小65元・導手64元で、両環の最高生成根次数55・必要最大関係次数110は最適。全関係の計算は1008箱のP加群核≤91、十係数作用と315源への変更≤93、代数作用関係≤110を目標とし、正規化の129候補復元も使う。

verify_e12_saturation.pyが最初の二つの核を検証し、verify_e12_saturation_third.pyが第三の核を支える標準形の独立な消去比較、46個の商の整性、九つの既存商、49可除性、Ω30とΓ36を検算する。root atlasの検証コードは別に座標同型・群oid・rank7のtraceを確認する。verify_e12_saturation_slices.pyは係数の予算と二つのsliceの全recentring恒等式、a0,b2,b1,b0の出現を厳密検算する。

### 重み90の根の差の不変式

H90=Σ_{i,j,k}(ri−rj)³(ri−rk)¹²は整対称多項式かつ平行移動不変式。Newton和による根を使わない定義は主稿§8の式 H90-newton-sum にある。f次数零と平行移動次数≤15は下方閉なので、有限範囲の格子・積の計算がfull A_nのこの成分を正確に与える。各段階のpure-g重み90の階数は26、mod7核の次元は25,25,22,18,12,6,4,1,0（n=0,…,8）。A7はpure-g重み84以下、A8は重み90以下で飽和済みとなる。

A7のpure-g重み90の全ての元では[b4 b3³]が7で割れるが、H90の同じ係数は25203≡3 mod7。従ってH90∈A8\A7であり、R^g_90/(A7^g)_90=B/(7)を生成する。これはA7≠Rを証明する厳密な有限計算で、A10=Rは主張しない。二つのsliceでの七段階到達と交叉の式は引き続き正しい。

全ての低次数のpure-g不変式の積の格子を使うと、Q(R^g)_90=B/(49)⊕(B/7)²となり、H90の位数は49。f=0のretractionにより全Q(R)_90の直和因子である。verify_e12_saturation_windows.pyはこのH90の検証を保持し、H108・H144と重み144までの全Smith型へ拡張した。共通実装はe12_lattice.py。根の差の展開を大きなJSONとして保存する必要はない。

## Cone、商stack、coarse Proj

graded localizationの非正規性から次数零部分の非正規性は従わない。例としてA=F2[c4,c6,Δ]/(c4³−c6²)、重み(4,6,12)の正規化はF2[a,Δ]、deg a=2、c4=a²,c6=a³である。A[1/Δ]は非正規だが、両環の次数零部分はF2[a6/Δ]になる。

本研究のwild点f=1,g=x7+xでは非零係数の重みが28,36で、そこで非零となる斉次多項式の重みは4の倍数である。重み6のcをそのような斉次単元で次数零にすることはできない。既知の非正規性だけではcoarse Projへ降りない。

explore_e12_modular_dimensions.pyを重み140まで厳密実行した結果、dim(C/A)_w=1となるのは6,34,38だけで、その他は零だった。これは有限範囲の完全線形代数の結果であり、全Hilbert級数の公式ではない。全係数の重みは偶数なので奇数重みは自動的に零。

重み294未満ではD^[1],D^[7]の二つのcoaction係数の核が全Ga不変部分となる。D^[49]以後は重みから零で、間の作用素はdivided-power恒等式とLucas合同式から生成される。標数零のR_wの階数は既知の11変数環のHilbert係数であり、R_wはB上有限自由なのでdim A_wも同じ。コードはこの二つの次元を比較する。

全Mの重みは2 mod4であり、四次VeroneseはAとCで全域にわたり一致する。より一般にd次Veroneseが正規となるのは4|dまたは7|dの場合に限る。従ってcoarse Projは全域で正規である。証明は主稿 global-veronese-normality。

## 十次元整周期比較と全域の安定化群障害

D=disc(4f³+27g²)≠0では有限の特異楕円ファイバーが全てI1である。主稿§11の三つの明示的なLaurent chartは境界を定数A1,A2,A6族へのétale射として記述する。特にA6 chartはWX=V7とvの方程式で、境界でv微分が1。7を割る操作はない。三つの境界切断を爆発し、その後の唯一の特異切断を二回爆発すれば同時最小解消ができる。中心は平坦な切断でG不変なので、基底変換なしにG同変に実行できる。

この結果W_D自体に零切断とII*成分を持つ滑らかなK3族がある。H_n=nO+(2n+1)F−ρ（n≥30）は原始的な相対豊富因子でH_n²=2n(n+1)−620。特にH30²=1240、H32²=1492、最大公約数4なので、全奇素数でどちらかの次数は素になる。最高根の係数m_iに対しρの係数r_i≤23m_iなので、他の水平曲線CではH.C≥38F.C>0。格子類と平方1240は既知のE10 Weylベクトルであり、Shimada §3.1に同じベクトルがある。

W_Dの慣性はこの偏極K3への作用で忠実だから有限étale、従ってW_Dはsmooth DM。ただしf=1,g=x7+xはD≠0でwild Z/7安定化群を持ち、tameではない。この点での基底変換障害は、実際の滑らかなK3族を持つDMスタック上に残る。J12≠0との共通部分はtameで、標数7ではordinaryである。f=1,g=x7+x6+xがJD≠0を満たし、垂直一般点がこの開部分に入ることも確定。

f=1,g=x7のα7作用はRDP模型に存在するが滑らかなK3解消へは持ち上がらない。さらに同点のμ7、標数5のf=x3,g=x7でのμ5、標数11のf=x,g=x7でのμ11はHodge直線にcharacter1で作用する。全WからDMスタックへλ^mを引戻しとして持つ射には385|mが必要。この全域障害とD≠0のperiod構成は整合する。prime-to-p levelだけで非還元慣性を消せるとは考えない。

Mの標識付きK3モジュライP_(M,H)は、MのGram行列がunimodularなので十個のChern類のGr¹像が独立となり、相対次元10で滑らかである。W_D→P_(M,H)は充満忠実：Fから楕円束、O,E_iから零切断とII*境界を非被約基底でも復元する。P¹上の基本直線束O(2)の自己同型として倍率uは基底の単元であり、monic条件α7=u6からλ=u/αでα=λ6,u=λ7となる。従って同型は正確にGa⋊Gm。滑らかな同次元スタック間の単射射なので開埋込みとなる。

p≥5でp∤H²となるHを選び、N=H⊥∩M、L_d=N⊥Tを用いる。orientationとcompatibleなGSpin levelを先に選び、SO像のlevelを定める。MP arXiv:1301.6326v3 §3.7の有限étale GSpin→SO被覆と、HMP Prop6.6.1の有限なShimura射j:S(T)→S(L_d)を使う。既存の19次元周期写像gでjを引き戻し、標数零のsectionの閉包を取ると、正規なsource上の有限双有理空間なので同型。これで十次元periodが整延長する。接写像はgを通して単射、次元は同じ10なのでétale、複素TorelliとZariski主定理により開埋込み。標数7の大域Torelliは追加しない。

全群Γ=O⁺(T)について、GHSのKneser条件によりSO⁺(T)は二つの(-2)反射の積で生成され、整Clifford積でSpinへ持ち上がる。HMP Lemma9.1.3によりfull Clifford levelは連結。一つの反射rでΓ=SO⁺(T)⋊〈r〉とし、実際のHodge作用を使う。rank T=12ではdet(g)gの行列式はdet(g)のままであり、orientationをこの操作で除去してはならない。

正規トロイダル模型の幾何学的連結成分は、HMP Cor8.2.4の証明で特殊ファイバーが整となる。有限étale level被覆の各成分は連結なW_Dに全射なので、全target成分の垂直一般点へ到達する。標数零のHU比較で水平な極はなく、整Hodge比較とresidue生成元で残る垂直付値は係数のp進付値になる。全p≥5で交叉し、Mgeom(B)=Rを得る。有限群の位数では割らず、延長の一意性で不変性を保つ。境界を含むlevel変更は有限平坦と仮定せず、正規有限被覆の不変切断と付値で比較する。

一般のShimura埋込みを閉埋込みとは扱わず、Nの標識を忘れたspecial divisorの交叉とS(T)を混同しない。Picard数上昇点では異なる埋込みが出会い得る。コンパクト化の全H¹とRDPスタックWの全H¹を同定する定理は未取得である。

## determinant characterの算術的正規化

通常の多項式判別式の符号を固定してΔ504=Disc(4f³+27g²)/P³とする。HUの可除性と原始resultantに対するGaussの補題により、Δ504はZ係数の不変多項式。f=1,g=x7での値−2⁴⁰3³⁹7¹⁴と、標数7でのf=1,g=x7+xでの値2により全p≥5でprimitiveである。後者は導関数が次数13から7へ落ちるため、discriminantとresultantの式に27⁶を含める。

determinant直線εはSO→Oのorientation被覆の符号表現と、その正準平方自明化で定義する。MPの有理周期比較はその引戻しを実際のM⊥H²_et(1)のdeterminantと同定する。f=0,g=x7+1の有理K3はMを固定するμ42作用を持ち、rank T=φ(42)=12なのでTの特性多項式はΦ42。μ3に対して階数6のHermitian空間となり、Galois作用の行列式は線形・共役線形のいずれも1。従ってorientation torsorがsplitする。この点でΔ504は−3の平方類を持つため、有理det形式の平方をs252²=−3Δ504と固定できる。

全p≥5での原始性と既存の垂直付値比較からs252は整で垂直単元となり、det部分はR·s252。両character環はR[s252]/(s252²+3Δ504)となる。一般Weierstrass係数の全Zでは、τ252=s252/(4·3²⁰)、F504=−Δ504/(16·3³⁹)が全pでprimitiveとなり、det部分はR_Z^W·τ252である。Gauss付値はv2 Res(c4,c6)=12、v3 Res(c4,c6)=6。主稿 `thm:all-integer-determinant-generator` に証明を置く。これはcharacter別の直和環である。Fourier自明化と格子比較は主稿§11で確定し、p2のSO-oriented全切断環はこの環の有限正規化・法四の合同式として記述する。wild像上では−3Δ504=Δg²。従ってその二次拡大は被約な二成分を持ち、正規化はT0×T0、Δg≠0上では分裂、Δg=0上のファイバーが非被約になる。

## 文献と先行性

主稿の文献表に識別子と確認箇所を置く。Schütt–Shioda arXiv:0907.0298v3の極小Weierstrass理論・Table1・標準束公式、Martin arXiv:2004.07227v3 Cor1.1、Dolgachev–Keum arXiv:math/9812094 Examples5.8 7-(1)を確認した。DKには同じwildファイバー型の例があるが、本例との具体的同型や新規性を主張しない。

HLYY arXiv:1801.01189、Cao–Elmi–Movasati arXiv:2603.03055v2はHasse/period/CY modular formsの関連一次資料。後者の一般比較は予想であり、整直交保型環の一致を与えない。今回の不変式・Hodge環・支持・有限飽和・整保型環比較の網羅的先行性調査は未完了。

Stacks §39.23、Tags03BL,03BMの有限平坦群oidの軌道と有効商を一次資料で確認した。ShimadaのHessian由来Enriques曲面の論文§3.1で平方1240のWeylベクトルを確認し、格子類を既知として引用した。

Achter, Arithmetic occult period maps, Algebraic Geometry 7(5) (2020),581–606, DOI10.14231/AG-2020-021、arXiv1904.04288を確認した。Prop3.8の格子標識変形とLemma6.2の有理周期を使い、一般の忘却像が閉埋込みになるという形の主張には依存しない。GHS, Journal of Algebra322(2)(2009),463–478, DOI10.1016/j.jalgebra.2009.01.037、arXiv0810.1614のThm1.1/Cor1.2/Prop1.6で群を照合。HMP arXiv1710.00347v2のProp6.6.1、Cor8.2.4の証明、Remark8.2.5、Lemma9.1.3を一次資料で確認した。

pure-g部分R^gはSym_B(A6)^S7に等しい。A6はPGL7の極大トーラスの指標格子で、Chaput–Romagny arXiv0805.2140 Theorem3.3.3のChevalley同型によりO(pgl7)^PGL7とも同一視される。Vistoli arXivmath/0505052v2 Theorem3.2はこの環からCH*(BPGL7,C)⊗Bへのsplit injectionを構成し、§14 Lemma14.1は中心化と分母消去、Theorem14.2はp=3の完全表示を扱う。pure-gの問題そのものと方法を新しい一般原理とはしない。本稿の重みはChow次数の六倍。p=7はA6の通常のbad primeではなく、isogenyの指数を割る素数である。重み90の具体的結果の網羅的先行性は未確認。

Saito, Math. Res. Lett.19(2012), no.4,855–871、arXiv1110.1717v2 Theorem3.5は通常の射影空間内の偶数次元超曲面でdeterminantとsigned discriminantを比較する。ここでは背景として引用し、重み付きK3への直接適用はしていない。算術的な平方類を判定する必要性を共有するが、本稿ではμ42の有理点で計算する。

Rydh, A minimal set of generators for the ring of multisymmetric functions, Ann. Inst. Fourier57(6)(2007),1741–1769, arXiv0710.0470 Theorem7.19を有限生成族に適用した。Vaccarino, 同誌55(3)(2005),717–731, arXivmath/0405490v2 Theorem2の普遍関係式と、root-centered代入固有のkernelは区別する。Crowley–Gu, arXiv2103.03523v4(2025), Theorem1.3/Remark4.3.3はpure-gをBPU7のtorsion-freeコホモロジーおよびprimitive Chern類の環と同定する。これらは既知結果であり、今回の有限窓計算の新規性は網羅的には未確認。

Hague–McNinch, Some good-filtration subgroups of simple algebraic groups, J. Pure Appl. Algebra217(12) (2013),2400–2413、[arXiv1205.1719v2](https://arxiv.org/abs/1205.1719v2)、[DOI10.1016/j.jpaa.2013.04.005](https://doi.org/10.1016/j.jpaa.2013.04.005)のTheorem3.2.6、§4.1.1、Theorem4.1.2を確認した。標数七のSym⁴(k²)はrestricted simpleであり、SL5への最適SL2像はgood-filtration部分群なので、七次以上を含むSym^m(Sym⁴)のgood filtrationが得られる。この結論を対称冪全体のtilting性と混同しない。外冪がtensor冪の直和因子となるr≤5<7を用い、Theorem3.2.6からも同じ適用を確認できる。

Heidersdorf–Wenzl, Generalized negligible morphisms and their tensor ideals, Selecta Math.28 (2022), article31、[arXiv1912.09457v3](https://arxiv.org/abs/1912.09457)、[DOI10.1007/s00029-021-00749-9](https://doi.org/10.1007/s00029-021-00749-9)の§5.2のExt判定、§5.4–5.5、Lemmas5.2–5.3、Corollaries5.5,7.2を整tilting加群の存在・還元・tensor閉性に使う。特にLemma5.2は有限自由な完備DVR上の格子についてgood/Weyl filtrationとその還元の同値を与える。Doty–Henke, Decomposition of tensor products of modular irreducibles for SL2, Quart. J. Math.56(2) (2005),189–207、[arXivmath/0205186](https://arxiv.org/abs/math/0205186)、[DOI10.1093/qmath/hah027](https://doi.org/10.1093/qmath/hah027)のLemmas1.1,1.4をcharacterの決定に使う。一次資料の適用範囲を点検し、characterの等式と整格子の直和分裂を区別した。

Dubé, The structure of polynomial ideals and Gröbner bases, SIAM J. Comput.19(4) (1990),750–773、[DOI10.1137/0219053](https://doi.org/10.1137/0219053)、Corollary8.3, p.773の任意の体・任意の単項式順序の通常次数上界を、標数7のグラフイデアルに適用する。関係核I7の一般上界はこの既知定理と源の具体的次数から得るもので、消去算法の実行結果や新しい一般的次数評価ではない。現行の全R生成上界には、全transfer商・明示留数源・導手の同定を用いる。

Symonds, [On the Castelnuovo–Mumford regularity of rings of polynomial invariants](https://annals.math.princeton.edu/wp-content/uploads/annals-v174-n1-p14-p.pdf), Ann. of Math. (2) 174(1) (2011),499–517, DOI10.4007/annals.2011.174.1.14, Theorem0.1とProposition1.2を一次資料で確認した。任意標数の有限線形群不変式のreg≤0と重み付き多項式環上のsyzygy次数評価を使う。一般定理を新しいものとはせず、本稿の正規化差・1008/315留数源を組み合わせて根次数110へ適用する。

Gregor Kemper, with an appendix by Kay Magaard, [The Depth of Invariant Rings and Cohomology](https://www.math.cit.tum.de/fileadmin/w00ccg/algebra/people/kemper/kem.flat.pdf), J. Algebra 245(2) (2001),463–531, DOI10.1006/jabr.2001.8840, 著者版Theorem3.1、Propositions3.2,3.7、Example3.8を一次資料で確認した。pure-gの標数7の正規化C_gの深さ3はこの既知理論に含まれる。整Dgの全群コホモロジー、R^g_Vの深さ3、非正規A_gの深さ2を別々に扱う。

G. Ellingsrud and T. Skjelbred, [Profondeur d’anneaux d’invariants en caractéristique p](https://www.numdam.org/item/CM_1980__41_2_233_0.pdf), Compositio Math. 41(2) (1980),233–244, §2・Lemma2.1を一次資料で確認した。群cochainとČech二重複体の一般原理を全混合環のwild層の深さへ直接適用する。本稿ではE6因子の全Tate消滅とBockstein完全列から低い正次数コホモロジーを先に決定し、その後に同二重複体を適用して正規化Cの正確な深さも求める。

### 線形α7商としてのKと既知の特異点結果

代数閉包後のSpec Kは、長さ5の単一Jordan blockに対する線形α7商である。係数4,3,2,1は標数7で可逆なので、用いている導分は標準Jordan導分と線形共役になる。固定部分はA=B=C=D=0の直線で、余次元は4である。

Posva–Yasuda（付録L. Rösler）, [On linear α_p-quotients, arXiv:2603.07152v2](https://arxiv.org/abs/2603.07152v2), Theorem 4.3.3 / Remark 4.3.4を一次資料で確認した。同論文の記号ではdλ=4、D=5·4/2=10>7であり、terminal性が従う。また固定部分の余次元4から非Cohen–Macaulay性が従う。従って、本例のterminalかつ非Cohen–Macaulayという性質を新しい例の発見として扱わない。

Tonini–Yasuda, [Notes on the motivic McKay correspondence for the group scheme α_p, arXiv:1803.09558](https://arxiv.org/abs/1803.09558), Lemma 4.2により、この線形αp商のfactorial性も既知である。Posva, [On the singularities of quotients by 1-foliations, arXiv:2311.16694v5](https://arxiv.org/abs/2311.16694v5), Lemma 2.5.4（出版版Lemma 2.31）も一次資料で確認した。固定直線の一般点で正則係数環を局所化すると局所次元は4で、導分の値が生成するイデアルは極大イデアルにprimaryとなる。この補題から商の深さ2が従う。

一般点の局所次元4・深さ2と、頂点の局所次元5・深さ3を区別する。本稿の最小328関係、P0上の具体的な最小自由分解30,7,1、そこから得る頂点深さ3は、この既知の特異点の記述に接続する具体計算である。その網羅的先行性確認も未完了である。

## 標数2・3：ordinary係数商と整Hodgeへの接続

一般Weierstrass模型は主稿§9の二十一係数と十次元の変換群Gを使う。主稿 `prop:small-hasse-power-lifts`、`prop:small-ordinary-slices`、`cor:small-ordinary-coefficient-stacks`、`prop:small-ordinary-k3-open` に証明を置く。これらは具体的な係数計算と既知のWeierstrass・楕円曲面理論の適用であり、網羅的な先行性確認は未完。例の初出性を主張しない。

### 低重みの障害とordinary上の差

u=[x]A1, v=[x²]A2, h=[x³]A3, q=[x⁴]A4とすると、Ha2=u、Ha3=u²+v。整係数不変式の重み1,2は零なので大域的には双方とも持ち上がらない。U=[x⁴]c4=(u²+4v)²−24(uh+2q)は整不変式で、mod2はHa2⁴、mod3はHa3²。

V=[x³]c4、D=[x⁶]c6に対してI10=UD+1512Vも整不変式。x平行移動はV→V+4Ur、D→D−6048rだから二つの変化が相殺する。C4=U逆転後には−I10/U²がmod3のHa3を持ち上げる。mod2ではI10/U²=Ha2²となるが、Ha2自身は持ち上がらない。整環はtorsion-freeで有理化の全生成重みが偶数なので、Uを逆転しても奇重みは零である。この差は、p3における全ordinary基底変換の同型を証明したものではない。

### Hasse非零係数商の完全な正規形

p3では平方完成、A2の一次項の消去、A4の次数4,3,2の消去により、A1=A3=0、A2=αx²+γ、A4=d1x+d0、A6 monic7次へ一意に移る。α=Ha3は単元で、G商はk[α±1,γ,d1,d0,g0,…,g6]。これは十一変数Laurent環。Gm商は全重みが偶数であることからA10×Bμ2となり、μ2は線形還元的、Hodge characterはsign。

p2ではétale局所的にA1=ux、A2=b、A3=h、A4=d、A6 monic7次へ移る。途中にs1²+us1=mというétale二次方程式を使うが、二根は楕円反転σ→σ+ux、τ→τ+hで結ばれ、全正規形係数は一致する。従って係数は元の基底へ降下し、G商はΣ2×BC2、Σ2=Spec k[u±1,b,h,d,g0,…,g6]となる。uの重み1でGmを割るとA10×BC2。ここでC2は定数Z/2で、非被約なμ2ではない。残余はétaleだが線形還元的ではなく、Hodge直線には自明に作用する。

従って両者の粗係数商はA10でありながら、p2ではH^i(O)=k[A10]（全i>0）、p3では高次H^i(O)=0。この構造はnonemptyなK3主開集合へ制限しても残る。係数商の記述から全偏極K3 stackとの同値は結論しない。

### 非空ordinary K3開集合

通常の楕円判別式D_W(x)はp2,3で次数≤13、最高次係数はそれぞれHa2⁶、−Ha3³。Ha_p Res(D_W,D_W')≠0を課すと有限点に13個のI1、無限遠にII*があり、wild指数は1となる。正の基本線束O(2)、section、標準束公式により最小正則模型はK3。section・fiber・II*から原始なU⊥E8(-1)が得られる。

非空性を与える例はp2: z²+xyz+z=y³+x7（D_W=x13+x3+1）、p3: z²=y³+x²y²+y+x7（D_W=−x13+x4−1）。いずれもHa=1、D_W−xD_W'=±1。relative cubic HasseとR¹π_*O=O(-2)のČech計算により、K3上のFrobenius係数を直接得る。この証明は重み付きProjの全特異点がRDPであるという未確認の前提を置かない。

一次資料はTate, *Algorithm for determining the type of a singular fiber in an elliptic pencil*, LNM476 (1975), pp33–52。全剰余標数を扱うのは §8, pp51–52, Steps8–10 であり、座標変換は §2, p38, (2.2) を用いる（[原紙PDF](https://wstein.org/Tables/antwerp/tate/tate.pdf)、[p51](https://www.wstein.org/Tables/antwerp/tate/51.jpg)、[p52](https://www.wstein.org/Tables/antwerp/tate/52.jpg)）。標準束公式はBombieri–Mumford, *Enriques’ Classification of Surfaces in Char. p, II*, (1977), §1 Theorem2・Proposition3 p27、[著者PDF](https://www.dam.brown.edu/people/mumford/alg_geom/papers/1976d--EnrClass-II-NC.pdf)。後者の「wild multiple fiber」とSwan conductorによるwild additive reductionを混同しない。height1とF:H²(O)≠0の同値はvdGK Theorem5.1・Cor5.2で、§1の仮定p>0と§5本文を確認し、p2にも適用できる。

### 全Zの周期比較に使う入力と仮定

一様開集合はD=Disc14(D_W)≠0である。十四次普遍判別式を使い、最高係数が二・三で消える際にはDisc14|a14=0=a13²Disc13となる。単なる十四次resultantを可逆化して小標数の開集合を空にしない。このDは全pで非零であり、一般係数の三境界チャートは定数A6/A1/A2模型へ整数上étaleとなる。係数を含む追加項は境界原点で消え、v微分は1,−1,1。固定切断の爆発はG同変で、M標識とresidue Hodge frameを持つ滑らかなK3族が得られる。

p3はMPの奇標数理論に含まれる。p2ではH′=H31+F=31O+64F−ρ、H′²=1426=2·713、H′E_i=1を使う。L713はalmost self-dualでmaximal、H′のde Rham Chern類はFil²に入らないので偏極モジュライのsmooth locusに入る。MのGram行列がunimodularであるためM標識の変形は全標数でsmooth dim10である。

一次入力はDeligne（Illusie記）*Relèvement des surfaces K3 en caractéristique nulle*, LNM868 (1981),58–79, Prop1.1/Cor1.2/Prop1.5/§2.3–2.4 [一次PDF](https://publications.ias.edu/sites/default/files/Number36.pdf)、Kim–Madapusi Pera *2-adic integral canonical models*, Forum Math.Sigma4 (2016),e28 [DOI](https://doi.org/10.1017/fms.2016.23) Appendix A.5/A.12、および必須の2020訂正 [DOI](https://doi.org/10.1017/fms.2020.2) Lemma1.11と修正A.12である。旧A.12のde Rham原始性の誤りは訂正文で修復されている。

接写像は一般の一次Weierstrass変換の次数を直接制限する。p2はA1の一次係数u、p3は平方完成後のA2の二次係数Ha3が単元なので、r≤2,s≤1,q≤3となる。monic条件7α=6ηは全標数でα=6ℓ,η=7ℓと解ける。HMP6.6.1の有限射を引き戻したグラフ閉包と正規性により因子分解を延長し、両側smooth dim10と接写像の単射からétale性を得る。p2のN=H′⊥∩Mが自己双対とは主張しない。

全level成分の検出はGHS Thm1.1/Cor1.2/Prop1.6の反射対生成とHMP9.1.3のfull-level連結性、有限étale source被覆の全射性、HMP8.2.4証明/8.2.5の特殊fiber既約性を用いる。各成分の垂直一般点に到達するので、水平正則性が既知の有理形式は係数Gauss付値だけで整性を判定できる。主稿 `thm:all-integer-trivial-hodge-ring` に全証明を置く。全非ordinary境界の分類はこのH⁰比較の前提ではない。

偶rankのSOは二次形式q(v)=(v,v)/2とDickson invariantで扱う。Conrad *Reductive group schemes*, Appendix C CorC.3.2 [著者PDF](https://math.stanford.edu/~conrad/papers/luminysga3.pdf) を参照。向きの定数Z/2被覆は、sign直線がmod2で自明になることによって消えない。±固有部分への1/2射影を使わず、各characterを等化子として降下する。両character直和がSO-oriented全切断を尽くすかは別問題。

Madapusi *Connected components of special cycles on Shimura varieties*, [arXiv2505.02084](https://arxiv.org/abs/2505.02084), Manuscripta Math.177 (2026),article56, [DOI](https://doi.org/10.1007/s00229-026-01736-0), ThmAは全p,dの原始偏極K3特殊fiberの幾何既約性を与える。この入力は今回の全Z切断環比較には必要ないが、全K3 locusを調べる後続課題の資料として保持する。

### 整不変式の完全な飽和記述と有限生成

主稿 `prop:all-integer-seed-saturation` はN=6048、D=[x⁶]c6による十一seed P_i=N^(4−i)[x^i]c4(x+D/N)、Q_j=N^(7−j)[x^j]c6(x+D/N)を与え、R_Z^W=S_Z^W∩Z[1/42][P_i,Q_j]を証明する。各重みはseed単項式の展開列格子の整数飽和で計算できる。coactionのtorsion-freenessとGauss DVRの補題は有限生成を仮定しない。

有限生成は主稿 `lem:integral-clifford-hodge-power`、`thm:all-integer-finite-generation`。HMP6.1.3/8.1.2によりfull Clifford H=C(T)はperfect交代形式を持ち、similitude直線はLie(Gm)として自明化される。F=λH、rankF=2048、ef+fe=1からλ⊗(H/F)=Fを得て、λ²⁰⁴⁸≅(detF)²=ω_KS²となる。二で割らない。Madapusi Pera *Toroidal compactifications…*, Ann.Sci.ENS52 (2019),393–514, [arXiv1211.1731v6](https://arxiv.org/abs/1211.1731), Def5.1.1/Thm5.2.11(2)により正冪がminimal上のample束の引戻しとなり、各剰余次数のcoherent pushforwardから有限生成する。有限deck群不変式は平均化を使わず有限生成。

有限生成からA_(n+1)=A_n[(A_n∩42S)/42]は停止し、整数消去による全有限表示算法が得られる。既存B生成族を分母払いして6飽和から始める別法もある。停止段数・生成重みの明示上界や全最小表示は未計算。正に次数付けられたunipotent群というだけでGrosshans有限生成を適用する議論は使わない。

主稿 `thm:integral-z-lowweight` は重み20以下の完全整数格子を与える。Q20=Z/(2¹²3⁵7²)、K20=(3V²−8UW)/64。古典c4,c6,D_W係数の不変式は重み12でZU³⊕Z(6K12)に過ぎず、全格子に指数6で入る。分母なし恒等式とunimodularな係数小行列を本文に置き、コードのみへの依存を避けた。`scripts/verify_e12_integral_z.py` はこれらの式・飽和証明書・Smith形とdeterminantの二例を厳密に検算する。

### 保持する未解決点

上のopenは楕円であり準楕円ではない。短い式の単純なmod2還元は楕円判別式が恒等的に零となり、mod3還元は楕円であり得てもHa3=0でordinaryを含まない。準楕円とさらに悪い退化は別に判定する。Lang, *Quasi-elliptic surfaces in characteristic three*, Ann. Sci. ENS12 (1979), pp473–500, Propositions1.1–1.2 p475、[一次PDF](https://www.numdam.org/article/ASENS_1979_4_12_4_473_0.pdf) を参照する。

一様Disc14開集合の同時解消・M標識、全Zの整保型環比較・有限生成は証明した。幾何側では M2 により商 $[D(F_{504})/(G\rtimes\mathbf G_m)]$ が非ordinary点を含む全 $H_{30}$ 豊富 M 標識 K3 スタックと同定され、Hodge標構付きでは $[D(F_{504})/G]$ となる。この豊富 chamber には quasi-elliptic 束はない。追加 RDP 解消や別 chamber を含む全 K3 locus、全特殊ファイバー切断と正規化差は別の未完問題である。p2の奇重み障害はordinary上でも残り、p7と同じbirationalな正規化の図式を最初から仮定しない。既存の小標数の式は `verify_e12_hasse.py` にあり、全座標変換でのc4/c6/Δ恒等式、C4/I10、一般判別式の最高次係数、二例の平方因子なし・Tateへの付値入力・Hasse=1を厳密検算した。sliceの降下とK3の幾何は本文の証明による。

## HMSとの比較

### 既知定理と現在の研究固有の課題

Lekili–Perutz, [Arithmetic mirror symmetry for the 2-torus, arXiv:1211.4632v1](https://arxiv.org/abs/1211.4632), Theorem Aは相対Fukaya圏とTate曲線のperfect圏をZ[[q]]上で比較する。本研究が目指す全整数族の比較の実例だが、E12にそのまま適用する定理ではない。

Lekili–Ueda, [arXiv:1806.04345v5](https://arxiv.org/abs/1806.04345), Theorem 1.6・Example 2.2・§3.5は、E12の正重み変形とA∞構造のモジュライを結ぶ。同論文§1.8の一般設定は代数閉標数零体。整数候補は B_Z=Z[A6]⊗Z[A2]⊗Z[A1]（階数63）、A_Z=B_Z⊕B_Z^∨[-2]（階数126、十二標識冪等元）である。整数上で定義できることと整モジュライ定理は別であり、標数零のJacobi代数を全Z上へ転用しない。

GHHPS, [arXiv:2312.01949v3](https://arxiv.org/abs/2312.01949), Advances in Mathematics 481 (2025),110535, DOI [10.1016/j.aim.2025.110535](https://doi.org/10.1016/j.aim.2025.110535)：
Proposition 3.5はR_B=Z[[N^P]]からR_A=Z[[NE_A]]への整形式mirror mapと指定curved filtered部分圏の比較を与える。Theorem Cの全圏生成性はNovikov体への特殊化後の結果。E12の既存MPCS証明書は22錐、体積分布1が8、2が8、3が6で、lcm=6。従って標数7を含む標数≠2,3のstack版HMSが既知定理から従う。このlcmは正規化体積のものであり、有理heightの分母ではない。選んだchamberの条件であり、2,3が全chamberで除外されるとは主張しない。

Theorem B の引用は定理の主張と v3 の座標代入を分け、GS の接続について上記の監査を参照する。Ganatra–Sheridan, [The cyclic open–closed map and variations of Hodge structures, arXiv:2511.04498v1](https://arxiv.org/abs/2511.04498), Introduction・Theorems 1.13,1.15–1.17・Remark 1.18・§1.5、およびSheridan, [arXiv:2511.01656v1](https://arxiv.org/abs/2511.01656)がFukaya側の入力を与え、Tu, [A remark on the B-model Comparison of Hodge structures, arXiv:2404.13805v1](https://arxiv.org/abs/2404.13805), Theorem 0.1・Remark 0.3がB側の比較を与える。E12は通常のGreene–Plesserデータでembeddednessを満たし、MPCSは計算証明書で確認、複素K3はc1=0でsemipositive。smallなHodge鏡写像とhypergeometric平坦座標の同定を利用できる。Tuが保つのはrational structureで、全整数の原始格子ではない。big B-modelとの全比較はGS25 §1.5末尾の未完部分を保つ。これらの定理記述・適用条件を一次資料で確認したが、新論文全証明の独立再構成ではない。

K=ker(Z^P→Z³) は階数10。$K_+=\sum_p K_p$。GHHPS arXiv v3 §3.5 末尾の代入の向きには注意が要る。$q^u=b^u\prod\phi_p(b)^{u_p}$ は B 係数から平坦座標を作る。HMS の $\Psi^*$ はこの逆であり、$q_p=\psi_p(0)r_p$ とする。旧稿の同一変数での積の等式は撤回した。$g_0g_2/g_1^2$ では $G_1$ の補正項は順に −1 と +1 である。v3 §1.1 の符号を使い、付録 C の Lemma C.2 の重複符号、Corollary C.5 で落ちた負成分の項を [§3.56](papers/sections/ams-actual-gkz.tex) で直接処理した。個別の超幾何補正の整性と十三個の HMS 係数の一意性は別問題である。Appendix A・Remark A.7 は同変版の整数 versality を証明していない。

### 整保型形式を既知のmirror mapで評価する具体的な橋

主稿§3の補題・系（ams-gp-weierstrass-bridge / ams-integral-modular-evaluation）は十三係数を a,b,c,g0,…,g6,d,e,h とし、三Fermat係数a,b,cを逆転して根不要の座標変換を与える。α=a⁻³b⁻²c⁻¹、β=a⁻⁷b⁻⁵c⁻²、γ=a⁻¹¹b⁻⁷c⁻³、κ=(αβγ)⁻¹。式をκ倍すると三Fermat係数と−wxyzの係数が規格化され、Jacobianとの相殺によりresidueも符号を含めて一致する。

G_j=a^(21−3j)b^(14−2j)c^(6−j)g_j（0≤j≤6）、D0=a¹⁴b⁹c⁴d、E0=a⁷b⁴c²e、H0=a¹⁰b⁷c³h はすべて多項式である。K=ker(Z^13→Z³)の非負monoidはN10であり、これらがその自由monomial座標になる。理由は、a,b,cに対応する三点が標準基底、残りの十点が全て非正座標なので、後者の指数を選ぶと前三点の指数が一意に非負に決まること。

Weierstrassへの代入はA1=−x、A2=−E0、A3=H0、A4=D0、A6=x7−Σ(-1)^jG_j x^j。従ってθはR_Z^WからZ[K≥0]へ入り、既知のclosed mirror mapと合成してev:R_Z^W→Z[[K_+]]を得る。GHHPSのΨの全十三座標の一意性は不要で、閉部分への制限がHodge平坦座標によって特徴付けられる。主稿 `prop:ams-evaluation-kernel-faithful` はker θ=(C4−1)、その商のZ平坦性、重みを記録したf_k↦t^k ev(f_k)の単射性を証明する。Z[1/42]上では商が十変数多項式環になる。整数上への核の下降にはC4−1倍写像の各mod pでの単射性を使い、mirror mapの単射性には強凸錐上の正の整数heightと先頭単項式を用いる。任意の基底変換後の単射性・像の全表示は主張しない。

基本周期τ_GPの全十変数の階乗式は主稿§3。一次係数は[G6]=60、[G5]=27720、[E0]=360360。これは既知のGHHPS周期の書換えである。`prop:ams-period-normalized-evaluation` によりΩ̂=Ω/τ_GPのframeではf_kの係数はτ_GP^k θ(f_k)となる。τは整数級数の単元なので全素数で整、重み付き評価も単射。[§§3.54–3.55](papers/sections/ams-direct-tube.tex) が原始 cusp の frame・単周格子を決める。体積の誤差を微分せず、正実球面の積分を区間で積分して二次係数を消す。定理3.228 は閉変数の Fourier 展開を与える。楕円境界への不可能な単項式代入を行わない。

### 普遍楕円境界の全整数像・最小表示・頂点の深さ

G6=tのみを残すと、(ξ,η,ζ)=(r,r²Y,r³Z)のblow-up chartで Z²−YZ=Y³+r−t、例外曲線はE_t: Z²−YZ=Y³−t。c4=1、c6=−1+864t、Δ=t(1−432t)、Ω=dr/r∧dY/(2Z−Y)。このsliceは非RDP境界であり、滑らかなK3族ではない。基本周期はvarpi=Σ(6n)!/((3n)!(2n)!n!)t^n。PF方程式 t(1−432t)varpi″+(1−864t)varpi′−60varpi=0 からRamanujan系を導くと、整数尖点変数 q_E=t+312t²+107604t³+39073568t⁴+… に対して E4=varpi⁴、E6=(1−864t)varpi⁶、Δ=t(1−432t)varpi¹²を全係数で証明できる。q_Eと合成逆の整性はu(q)=Δ/E4³∈q+q²Z[[q]]の合成逆から従う。古典的微分関係はZagier, Elliptic Modular Forms and Their Applications (2008), Proposition15, equation(54), p49による（主稿書誌参照）。

普遍slice A_i=a_i x^i (i=1,2,3,4), A6=x7+a6x6 は楕円Weierstrass座標群Hを保ち、res_ell:R_Z^W→E_Z=Z[u,v,δ]/(u³−v²−1728δ) を与える。u=c4,v=c6,δ=Δ、q評価では(u,v,δ)↦(E4,−E6,Δ)であり、一変数境界評価bはこの合成に等しい。全整数像は

\[
 A_{\mathrm{ell}}=B_0\oplus v(u,5\delta,\delta^2)B_0,
 \qquad B_0=\mathbf Z[u,\delta].
\]

余核はZ{6}⊕(Z/5){18}のみ。D=Z[1/42]ではHU Cor3.2の既知の中心化係数から像D[u,v²,uv,5v³,v⁵]を計算できる。既存のU,I10,K12,K18がu,uv,−δ,−5vδへ写るので、δ²の局所化持上げの分母と5のBézoutで全Zへ降ろせる。重み30の明示持上げL30^ellも主稿にある。M=6048を用いる整数中心化不変式Q30はv⁵へ写り、5·597197−1728²=1でvδ²を持ち上げる。全係数の証明は `thm:ams-integral-elliptic-image`、持上げは `eq:ams-elliptic-weight30-lift`。

正規化はE_Z、導手は(u,5δ,δ²)E_Z。Projは両環ともP¹_Zであり、十二次VeroneseがZ[u³,δ]となる。p≠5でA_ell/p→E_Z/pは単射、余核Fp{6}。p5では核F5{18}、余核F5{6}⊕F5{18}で、核は5vδ mod5A_ell、平方零かつ正次数idealで消える。2,3での格子余核にtorsionがないことと、特殊fiberの全形式・Hasse新生は別である。

主稿 `prop:ams-elliptic-nine-relations` は最小5生成元・9定義関係を与える。h=u³−1728δ、α=uv、β=5vδ、γ=vδ²とすると、生成元(u,δ,α,β,γ)の重みは(4,12,10,18,30)。三つの線形関係は5δα=uβ、δ²α=uγ、δβ=5γ、六つの二次関係はα²=hu²、αβ=5huδ、αγ=huδ²、β²=25hδ²、βγ=5hδ³、γ²=hδ⁴である。最初の三つはJ=(u,5δ,δ²)の全syzygyを与え、後六つでv因子の個数を一以下に還元することで完全性が従う。正次数idealをaとすると

\[
 a/a^2\simeq\mathbf Z\{4\}\oplus\mathbf Z\{10\}
 \oplus\mathbf Z\{12\}\oplus\mathbf Z\{18\}
 \oplus(\mathbf Z/5)\{30\}.
\]

五生成元はgraded Z代数として最小であり、九関係も(5,u,δ,α,β,γ)で局所化して最小である。重み30の非分解Z/5は、重み18の正規化余核や特殊fiberのnilradicalとは別の対象である。

主稿 `cor:ams-elliptic-local-cohomology` はconeの深さを完全に記述する。b=(u,δ)A_ellとすると√b=√a、H⁰_b(A_ell)=0、H¹_b(A_ell)=v(B0/J)、H²_b(A_ell)=H²_b(E_Z)、i>2でHⁱ_b=0である。H¹のgraded Z加群はZ{6}⊕(Z/5){18}だが、δ[v]=[vδ]、u[v]=5[vδ]=δ[vδ]=0なので、二次数をB0加群として直和分裂してはいけない。整数coneの頂点m_p=(p)+aは次元3、深さはp≠5で2、p5で1。頂点の一般点aは次元2・深さ1で、非CM locusは正確にV(a)=Spec Zとなる。特殊fiberの頂点は次元2で、深さはp≠5で1、p5で0。p5のH⁰はβ mod5で生成される平方零の埋込点、H¹はv F5[u,δ]/(u,δ²)である。証明は正規化との差の短完全列と局所コホモロジー・深さ補題により、巨大なGröbner計算を要しない。

重み18のF=aE4³E6+bE6Δに対して像の条件はb≡0 mod5、同値に[q]F≡[q⁰]F mod5である。重み6と18以外は全ての古典整数格子へ全射。HU, arXiv1406.0332v2 Corollary3.2, eq.(3.8)の複素境界パラメータを新規性には数えず、全Z像・導手・持上げとの比較を区別する。全次数証明と今回の独立点検はあるが、網羅的な新規性確認は未完。

K_+での単純な境界特殊化は存在しない。v=G5²/G4=a³b²g5²/g4∈K_g4、w=G4G6/G5²=g4g6/g5²∈K_g5は非零元でvw=G6。augmentation idealを(t)へ送りG6↦tとすれば、tは(t²)にも属することになり矛盾する。[定理3.261](papers/sections/ams-siegel.tex) では九変数の商を残し、その一変数部分環で比較する。これで b は整切断に対する Siegel 作用素となる。

### 二つの形式中心と接複体

GHHPSの中心は積の単項式 −wxyz、LUのE12中心は z²−y³−x7 である。13−3=10というトーラス商の次元、十一変数のHodge cone、二つの完備局所環を同一視しない。主稿§3のGreene–Plesser–Weierstrass比較では三頂点係数を逆転した座標同型を用いる。係数式の多項式延長と、族同型の延長は異なる。residue形式の一致から原始cuspの指数格子・monodromy・Betti尺度までの一致を自動推論しない。

主稿の命題「E12中心の係数商の接複体」は、RDP開部分を取る前の全21係数・10次元座標群の商について、十一自由方向と [Z --2→ Z] 六個（重み1,3,7,9,15,21）、[Z --3→ Z] 三個（重み2,8,14）、[Z --7→ Z] 一個（重み6）の直和を与える。微分 δF=2z(σy+τ)−3y²ρ−7x6r から証明し、符号・重み・gaugeの独立点検を行った。

LU (4.12)直後（arXiv1806.04345v5, p32）はHochschild内部次数が幾何重みのn−1倍と明記する。E12ではn−1=2なので係数重みwは内部次数−2w。A_Zがcohomological degree0,2だけにあるため、非零なμ^dはd偶数、非零gauge f^dはd奇数であり、s·μ^d=s^((d−2)/2)μ^d、s·f^d=s^((d−1)/2)f^d が全Zで定義できる。LU(1.15)の作用はs=t²による引戻しであり、係数重みと換算せず比較した奇偶不一致は算術的障害ではない。標数2でも平方根の選択や2の逆転は不要。主稿 `lem:ams-effective-geometric-grading` を参照。

整数Hochschild cochainの全負内部次数を主稿 `thm:ams-hh-all-negative-internal` で決定した。Guccione–Guccione, arXiv math/0408389 Theorem3.2とIntroduction p2の任意基礎環への拡張により、m=w+1個のDB因子を持つsectorをCone(1−(−1)^(m−1)ρ)[m−1]で記述する。C_mによる平均化はしない。有限gap複体の初期値n6,m1…6とn2,m1…2は整数±1消去で確定し、Groth–Šťovíček, [arXiv1409.5003v1](https://arxiv.org/abs/1409.5003) Cor5.20/Rem5.21、Thm7.7/Rem7.8の整数Serre周期 S^(n+1)=[n−1]を使って全mの自由homologyを得る。双加群同型にしてからtraceを取り、周期から回転の同変性を推定しない。

p=3,7について h_p(m)=m−1−2 floor(m/p)+1_(p|m)、rankはp|mならp−1、他は1。全冪supertrace(ρ_m^k)=χ(D_(n,gcd(m,k)))を固定basisのKoszul符号から証明する。tensor後の回転characterはΦ_g、g=gcd(m,21)。q=h3+h7−m+1に対して、cochainは次数[q,q+1]でg1/m奇なら零微分、g1/m偶なら×2、g3または7/m奇なら×g、残りは可縮。素数または単元の行列式だけでSmith形が決まり、整数cyclotomic格子の共役分類は不要である。

HH²の自由重みは4,10,12,16,18,22,24,28,30,36,42、2捩れは1,3,7,9,15,21、3捩れは2,8,14、7捩れは6。q≥m/21−1によりm≤63の式の検査で全HH²が尽くされる。HH¹_<0は整数上零。自由な十一重みにはHH³=Zもあり、他の負内部次数の整数HH³は零。任意基底環への二項模型の基底変換も有効だが、HH³そのものの単純tensorは全基底変換ではない。再現資産は `scripts/verify_e12_hh_sectors.py` と `certificates/ams_hh_sectors.json`。

全係数接複体との一致はτ≤0(CC(A)_{<0}[2])との自然な整数擬同型として、切断加群による比較で証明した。HH¹=ker(d:C¹→C²)/dC⁰なので、homotopyを割る前のraw gauge stabilizerとは区別する。HH³非零から障害写像非零は導かないが、CC[2]のH¹が非零なので、滑らかな古典的係数商の非切断導来変形問題との同値は成立しない。古典的切断とhomotopy gauge groupoidの全Artin比較は成立した。導来的比較には追加の幾何的構造を指定する。全G⋊Gmの普遍strict dg作用、Gm同変な形式groupoid比較、weighted stackの普遍Perf window、原始dualizing/Serre直線に加え、全係数族のproper/right S¹不変functionalを構成した。全係数の境界解消とのPerf比較と原始right CY classの保存も得た。固定した原始Serre traceのright cyclic liftは一意である。非形式最小A∞分類は M4 の arity 正規形で証明し、strict cyclic最小模型、内部特異点の追加解消、次数付きliftを固定できない領域間の比較は別の課題として残す。

### 切断加群の全Noether基底への拡張、自然接比較とArtin復元

証明の正本は主稿 `subsec:ams-tangent-reconstruction` と全Artin復元の節。十二対象から一変数factorizationのconeを取り、6a+14b+21cの42剰余と[2]=(42)によって剰余体安定化の全次数シフトを得る。Tate分解のdivided power filtrationは係数一で消去される。MFから完全複体への関手はBergh–Jorgensen [arXiv:1509.04204](https://arxiv.org/abs/1509.04204), Theorem3.4、完全複体のstable圏から特異圏への完全忠実性はChen [arXiv:0709.1762](https://arxiv.org/abs/0709.1762), Theorem2.1を使う。後者をabelian category gr Rとgraded projectivesに直接適用するので、DのGorenstein性は不要である。両一次資料を確認した。全特異圏への本質的全射性は使わない。

任意のNoether可換Dと全21係数についてR=D[x0,x,y,z]/(W)、M_j=R(j)≥0、T_j=R(j)/M_jとする。各M_jは十二対象の三角閉包に属し、全Homは次で尽くされる。

| q | Hom(M_i,M_j[q]) |
| --- | --- |
| 0 | R_(j−i) |
| 2 | Hom_D(R_(i−j),D) |
| その他 | 0 |

負次数のRは零。作用差Koszul分解によるExt_R³(T_j,R)=T_j^∨と二段階のVerdier直交性が証明の入力である。Wのzについてのmonic性からMF cokernelはD-flatで、有限D-Tor振幅の部分圏における基底変更と両立する。degree-zeroのHomは乗法の制限なので、合成は通常の積になる。

中央恒等へ還元されるperfect圏同値があれば、Ext¹=0によるsmall extension帰納でM_jの像を標準的なM′_jへ同定できる。x0矢を保存するように単元調整した後、同じf∈R_nを異なる始点で見た像はx0の非零因子性により一致し、局所化前のgraded環同型R≅R′を得る。End(M_j)=Dなので調整の残りは共通スカラーだけとなり、復元写像は選択に依存せず自然同型と合成に両立する。x0=1への局所化は重み付き次数filtrationも保存する。strict G作用を復元すると元の座標変換そのものになり、homotopy zigzagに不変なため、座標作用の忠実性を与える。

一次自明なアフィン式の変分は(f,f_x,f_y,f_z)に入る。f=z²−y³−x⁷のTjurina idealは標数≠2,3,7で(x⁶,y²,z)、標数2で(x⁶,y²,z²)、標数3で(x⁶,y³,z)、標数7で(x⁷,y²,z)。21係数単項式の非零独立類は11/17/14/12で、消える部分は座標群の微分と一致する。既存HH二項模型と合わせ、自然接比較の全標数同型と全Zの切断擬同型を得る。重み6も単元であるが、固定されたgap証明書の基底に対する具体的scalarは未計算である。有限入力は `verify_e12_tangent_reconstruction.py` の全18符号付きcone・42残余・Q/F2/F3/F5/F7/F11のTjurina検算で再現する。これは構造証明の形式検証ではない。

一般に復元されるgraded座標変換の先頭係数a,b,cはa^7=b^3=c^2を満たし、t=c/(ab)により(a,b,c)=(t^6,t^14,t^21)となる。対角Gmと三角群Gの積を認識でき、下記の同変比較では正係数作用sに対してt=s⁻¹となる。原始adjunction/Serre直線のcharacterは比較済みだが、原始Betti格子・cuspのモノドロミー・VSHSの同定は別問題である。

### 普遍21係数族のweighted stackとPerf window

主稿 `thm:ams-relative-perfect-window` は、任意のNoether可換Dと全21係数に対してPerf C(W)≃Perf X_Wを与える。X_W=[(Spec Rから頂点を除いた部分)/Gm]はweighted Proj **stack**であり、coarse schemeではない。係数の冪零性・中央への還元・DのGorenstein性は不要で、普遍基底Z[21係数]も含む。基底変換と座標作用に両立する。この対象範囲を全DsgやDbcohへ拡張したとは主張しない。

証明のwindowはDb(gr R)内でM_j（j>0）が生成する部分圏である。既存の二段階Verdier直交性から、特異圏への局所化はこのwindowで完全忠実となる。他方、四座標のČech計算はH³_m(R)_d=Hom_D(R_(−d),D)、他の局所コホモロジー零を与える。R(j)からM_jを切り出すと、局所コホモロジーはH¹=T_jとH³=H³_m(R)(j)だけになり、ともに厳密に負の内部次数に支持される。M_iの非負生成自由分解からRHom(M_i,RΓ_m M_j)=0となり、sheafification M_j↦O(j)は全Homで実際の擬同型を与える。抽象的なrankの一致から同値を推論していない。

MF側の生成ではT_1=D(1)を起点とし、T_jの部分加群(T_j)_(≥−j+1)と商D(j)を使って全正twistを取り出す。[2]=(42)で全twistへ延ばす。各S_ijはP/(x0,x^i,y^j,z)のTate安定化であり、この有限D自由加群の次数filtrationによりwindowへ入る。lowest-degree部分を部分加群と取り違えない。stack側では標準開集合がaffine graded quotientで、次数零への射影が完全なので有限Čechが使える。全O(n)がD_qcを検出し、四座標Koszul複体でO(1),…,O(42)だけから全twistを生成する。RΓが直和と可換するためperfect=compactとなり、全Perfの生成性を得る。

一般論の一次資料はHall–Rydh, *Perfect complexes on algebraic stacks*, Compositio Math.153 (2017),2318–2367, [DOI 10.1112/S0010437X17007394](https://doi.org/10.1112/S0010437X17007394), [arXiv:1405.1887v3](https://arxiv.org/abs/1405.1887v3), Lemma4.4・Remark4.6。適用条件である有限コホモロジー次元とcompact性は本例のČech複体で直接確認する。標数2,3,7でもGmの不変部分は次数零成分への完全な射影であり、μ_pのétale性を必要としない。coarse ProjではO(n)が一般に直線束にならないことにも注意する。

### 全整数の境界McKayと全係数の相対Perf比較

主稿 `thm:ams-boundary-resolution-morita` は、全21係数・任意Noether可換基底DでPerf X_W≃Perf Y_Wを与える。Y_Wはweighted coarse空間のA1/A2/A6境界だけを解消した模型で、有限部分の特異点は変更しない。従って既存の十二MFのPerf windowと合わせてPerf C(W)≃Perf Y_Wとなる。係数の冪零性、Dの正則性、2・3・7の可逆性は仮定しない。構造層を構造層へ送り、RΓ(O)の同定は共通のcoarse空間を通じた標準同定である。任意の導来基底変換に両立する。

三境界の強いétale表示は `lem:ams-integral-boundary-quotient` にある。yz chartではm=z/y、v=z²/y³、xy chartではm=y/x²、v=y³/x⁷、xz chartではm=z/x³、v=z²/x⁷を取る。mの重みは7,2,3で、m=1のfppf切片に残るμ_nは二変数へ重み(1,−1)で作用する。残るvの偏微分は境界で1,−1,1となる。方程式自体が不変多項式なので、sliceとcoarseのCartesianなétale表示を得る。非étaleなμ_nの線形化やμ_n-torsorのsmoothnessは仮定しない。境界だけの解消は全係数上で存在し、三つの切断と残余切断を点爆発してG⋊Gm同変に構成する。

局所入力 `lem:ams-integral-cyclic-tilting` は、ab=c^nのtoric解消でL_0=O,…,L_(n−1)を作り、RΓ(L_i^∨⊗L_j)=D[x,y]_(j−i)[0]を整数単項式のČech計算で示す。chartの区間上の付値の傾きは隣接する二整数なので単調となり、全高次コホモロジーが消える。生成性は整数上でVan den Berghの判定により確認し、一般Dへはaffine基底変換とcompact generatorの検出性で移す。非正則D上の大域次元を有限と仮定しない。cluster核は各chartでmonicな三関係を持つ階数nの自由代数で、character部分がL_jになる。

大域化にはP=⊕_(j=0)^6 O(j)と代数層Acal=p_*End(P)を用いる。この添字はn=2,3,7の全characterを含む。普遍整域上でp_*O(j)のfull transformを取ると直線束Ltilde_jとなり、T=⊕Ltilde_jは同じAcalをendomorphism代数層に持つ。単位・余単位はcoarseのétale局所で判定できるため、相対Morita同値が貼り合わさる。非被約基底へ移った後にtorsion商やreflexive hullを取り直さず、普遍束と評価全射を引き戻す。

Van den Bergh, *Three-dimensional flops and non-commutative rings*, [arXiv:math/0207170](https://arxiv.org/abs/math/0207170), §2・§3を一次本文で確認した。§2はschemeが明示なしにはk-schemeでないことを規約としており、§3.1の射はNoether scheme間のprojective射、Rf_*O=O、fiber次元高々一を仮定する。Proposition3.2.7・Corollary3.2.8の生成束判定と導来Moritaを本例に適用する。一般的なtilting/McKay法自体を新規性と数えず、本稿の整数単項式模型・全係数basechange・原始CY保存との比較を区別する。LiedtkeのTheorem7.1は体上の完全忠実性と左随伴を与えるが、今回の全整数・任意基底変換同値をその文言だけから導いていない。

### 最大の平滑K3開集合と臨界判別因子

普遍係数環をAとし、x0=1の方程式fに対しQ=A[x,y,z]/(f,fx,fy,fz)を取る。主稿 `prop:ams-maximal-smooth-open` と `prop:ams-critical-discriminant-normalization` により、Qは有限A代数で、同時に整数上の二十変数多項式環である。有限性は中心での明示表示

\[
Q/(21係数)Q=\mathbf Z[x,y,z]/(2z,3y^2,7x^6,x^7,y^3,z^2)
\]

と正重み帰納による。自由12方向と7捩れ2方向、3捩れ6方向、2捩れ12方向に分かれ、重み65以下の32単項式が全係数でA生成元になる。32を非次数付き最小生成数としない。`cor:ams-total-tjurina-bounds` は任意の係数の全affine Tjurina長さを、標数2/3/7/その他で24/18/14/12以下とする。中心z²−y³−x⁷で等号となる。Fを含むTjurina代数の主張であり、偏微分だけによるMilnor代数の全整数有限性ではない。

多項式環の表示は、fxからa_(6,1)、fyからa_(4,0)、fzからa_(3,0)、最後にfからa_(6,0)を係数±1で消去して得る。従ってA→Qの核は高さ一の素イデアル(δcrit)で、δcritは原始既約多項式である。有理数体上でf=z²−y³−x⁷+7x+3y−8の臨界ファイバーは(1,1,0)の被約長さ一なので、有限射Spec Q→V(δcrit)は双有理であり、Qの正規性から正規化射となる。

主稿 `cor:critical-discriminant-504` により、臨界因子の式は既存の原始不変式F504とδcrit=±F504で一致する。従って境界だけを解消したYが滑らかとなる最大開集合は正確にU_sm=D(F504)である。元のDisc14(Δ_W)≠0はこれより小さい。例えばZ[1/42]上のz²−y³−x⁷−1はaffine smoothであるが、楕円判別多項式−432(x⁷+1)²のDisc14は零となる。F504=0上で追加RDPを持つ係数の最小解消がK3となる可能性と、その同時解消は別問題であり、本定理は全K3 locusの分類ではない。

Hashimoto–Ueda, *The ring of modular forms for the even unimodular lattice of signature (2,10)*, [arXiv:1406.0332v2](https://arxiv.org/abs/1406.0332v2), §6・Lemma6.1・式(6.7)を一次本文で確認した。複素短Weierstrass族ではDisc14(4f³+27g²)の因子を、追加A1を生む因子とRes(f,g)³に分け、後者の一般点は曲面が滑らかなtypeII fiberである。本稿ではこの既知の水平判別因子に、全Zの原始F504、臨界incidenceの多項式正規化、全小標数の平滑性判定を接続した。複素因子の存在や重み504そのものを新規性と数えない。

### 境界被覆の微分形式と整数の指数

主稿 `rem:ams-boundary-residue-index` と `rem:ams-mckay-form-normalization` の規約では、ab=c^nのcoarseの原始形式da∧dc/aをa=u^n,c=utへ引き戻すとn du∧dtとなる。μ7のsliceでは通常のprojective residueの引戻しも7 dw∧dx/(∂vΨ7)であり、μ2/μ3でも二・三の因子が現れる。標数がnを割ると通常のKähler微分の引戻しは零となり得るが、原始dualizing/Serre classの消失ではない。整数上でnを割ってcoverのdu∧dtに合わせず、coarseの原始dualizing module、toric解消、構造層のH²の共通規格化を通して比較する。

`prop:ams-boundary-primitive-dualizing` により、全係数のYは相対Gorensteinであり、原始residue Ω_Yが相対双対化層を自明化する。η=da∧dc/aに対する比Ω/ηは、n=7,2,3のchartでそれぞれ(∂vΨ7)⁻¹、v³(∂vΨ2)⁻¹、−v²(∂vΨ3)⁻¹という整数単元である。toric座標ではη=dp_i∧dq_iなので例外曲線上でも生成元となる。これらの式と共通coarse上の双対性から、原始Čech生成元ξへのSerre traceの値一が保たれる。相対双対化層と指定した生成元は任意基底変換に両立する。

### 原始dualizing/Serre直線と形式traceの正規化

主稿 `prop:ams-projective-primitive-trace` の規格化は、H²(X_W,O)の生成元ξ_Wが連結写像でH⁴_m(P(−42))の[(x0xyz)⁻¹]へ移ることと、∫ξ_W=1である。Ext¹_P(R,P(−42))=Rのadjunction生成元Ω_Wとの対も1となり、2,3,7,42の因子を含まない。全Homの対はR_nとHom_D(R_n,D)の評価対から始め、cone・shift・直和因子によって全Perfへ延ばす。これにより[2]がrelative Serre functorとなり、全Hom複体はD-perfectである。

中央のA=B⊕DB[−2]のbinary積にはτ(b,f)=f(1)という原始symmetric traceがある。Perf windowから移したSerre traceとの差はu(c)τで、connectedなincidence代数Bの中心が基礎環だけであることからu(c)は単元となる。普遍nilpotent係数環Z[c]/(c)^Nでの同変性からu(sc)=u(c)となり、全係数の正重みはu(c)=u(0)を強制する。中央の向き・dual-pathの符号を一度選んでu(0)=1とすれば、全形式族のcohomology traceは厳密にτと一致する。これは全μ^dが選んだpairingに関してstrictly cyclicであることを意味しない。

正係数作用はW_sc=W_c(sx0,x,y,z)=s^42W_c(x0,s⁻⁶x,s⁻¹⁴y,s⁻²¹z)であり、φ_s:X_c→X_sc、(x,y,z)↦(s⁶x,s¹⁴y,s²¹z)はφ_s*Ω_sc=s⁻¹Ω_cを満たす。従って引戻しの逆によるHodge/trace直線の順方向の同変ファイバー作用はcharacter+1である。圏のr_sはB上1・DB[−2]上s⁻¹で、τ_target∘r_s=s⁻¹τ_source、trace functionalの共変移送τ↦τ∘r_s⁻¹はcharacter+1となる。三角群GはJacobian・方程式倍率とも1なのでframeを厳密に保つ。x0固定の環写像γW=t^42W′の規約ではΩ_W↦t⁻¹Ω_W′であり、正係数作用にはt=s⁻¹が対応する。

小標数のstacky境界では通常の2形式の式をそのまま全点での非消失frameとせず、相対adjunction直線として解釈する。x0=1上ではRes(dx∧dy∧dz/f)であり、x0が非零因子なのでcharacter等式は全体へ延長する。同時crepant K3解消とRρ_*O=Oが既に構成された開集合では、この線はK3のH⁰(ω)に一致する。中央E12点をRDP/K3模型とは仮定しない。

### 全係数族のproper/right cyclic functional

主稿 `thm:ams-integral-right-cy` は、全Noether基底・全21係数で原始Serre traceをS¹同変射 θ_W:HH_D(Perf X_W)→D[−2]へ持ち上げる。右辺の円周作用はtrivialで、同値な定式化はHH_D(Perf X_W)_(hS¹)→D[−2]である。dg Morita同値を通じてPerf C(W)へ移る。HKR、Hodge–de Rham退化、基底の正則性、2・3・7の可逆性は不要である。

構成は `lem:ams-affine-mixed-trace` と `prop:ams-stack-mixed-trace` にある。D-flat可換環A上のbounded finite-projective complexesに対し、bar length零でsupertrace、他の長さで零とすると、graded commutatorの相殺とBのlength増加からmixed-complex射HH_D(Perf A)→Aを得る。四座標を逆転したaffine atlasの神経A_•へpullbackしてhomotopy coherentにtotalizeし、HH_D(Perf X_W)→Tot HH_D(Perf A_•)→Tot A_•≃RΓ(O)を作る。HHのstack descent同値や、HHとtotalizationの交換を主張していない。原始積分I_W:RΓ(O)→D[−2]を合成すると、下にあるtraceは既存のevaluation/Serre traceそのものなので非退化となる。

任意基底変換では、HHの導来Morita基底変換と自然比較 (Tot A_•)⊗^L_D D′→Tot(A_•⊗D′)を用いる。後者が同値となるのは、本例のRΓ(O)が有界D-flatな有限Čech模型を持つためであり、tensorと無限totalizationの一般的な交換則ではない。非有界MF Homの項別flat性をK-flat性と同一視しない。

`prop:ams-cyclic-trace-character` により、全functionalがGでは不変、正係数作用sではθ_(s⋆W)∘HH(F_s)=s⁻¹θ_Wとなる。I_WはH²への値で一意に決まり、負次数のmapping cohomologyも零なので、この式はcohomology traceだけの等式ではない。形式最小模型のbinary traceはτと一致する。canonical classを固定した形式groupoidは `cor:ams-cyclic-framed-formal-comparison` でG-only比較へ戻る。指定したclassを保存する条件であり、保存homotopyを新たなデータに加える高次moduli問題とは区別する。原始Serre traceを固定したright cyclic liftの一意性は、次の最高次数論証で別に示す。

`cor:ams-finite-cyclic-artin` はm^N=0の正重みhomogeneous最小模型で、canonical functionalの有限support代表を与える。nをnormalized Hochschild bar length、rをordinary cyclic chains C_HH[u⁻¹]のu⁻ʳ指数（|u|=2）とすると、非零成分はn偶数、2r≤n、n+2r≤84(N−1)に限られる。従ってr≤21(N−1)であり、中央ではn=r=0のτだけが残る。semi-freeなcyclic模型のfiltration ℓ=n+2rと重みを用いた存在上界であり、任意の代表の自動打切り、最適上界、全higher係数の計算ではない。

次に、strictly cyclicな最小A∞模型への整数strictificationをこの有限窓から調べる余地がある。最小非零重みと小標数のgauge補正を先に調べ、平均化・次数による除算が必要なら、その障害を抽出する。strongなproper/right構造と境界解消へのCY保存比較に加え、下記のU_sm上のsmooth/left構造もあるため、strict化をHodge比較の一律の前提にはしない。現在の第一目標は本ノート冒頭の非形式モジュライ比較である。U_sm上のGauss–Manin、原始Betti格子、Frobeniusは、標識と規格化を精密化する関連課題として保持する。非形式A∞分類は未完である。

`prop:ams-proper-surface-cyclic-uniqueness` は平坦固有scheme Y/Dのfiber次元が二以下ならHH_D(Perf Y)∈D^{≤2}、H²HH=H²(Y,O)を与える。局所Hochschild層は非正次数にあり、有限Čech模型と固有射のcohomological dimension二から最高次数を決める。滑らかさは不要で、下方向へ非有界なHHも許す。`lem:ams-top-cyclic-uniqueness` によりhomotopy orbitsの正のcellは上限を二以上下げるため、HH_(hS¹)→D[−2]の類はH²HHへの値で一意に決まり、mapping spaceもdiscreteである。無限積と基底変換の交換やHodge–de Rham退化を使わない。

全係数の境界解消Morita同値はOをOへ送り、共通coarse上のRΓ(O)と原始生成元ξを保つ。構造層のendomorphismをHHのbar length零へ入れる射は最高次数で同型なので、`cor:ams-mckay-cyclic-preservation` により原始right cyclic classも保存される。従って原始Serre traceを固定したright CY liftは全係数で一意である。これは本圏とこの次数のfunctionalに対する主張で、一般のCY liftの一意性やstrict cyclic最小模型の一意性へ拡張しない。

先行研究では、Keller, *On the cyclic homology of ringed spaces and schemes*, [arXiv:math/9802007v2](https://arxiv.org/abs/math/9802007v2), §4.2がperfect複体からsheafified mixed complexへのtraceを構成する。同節は体上のringed spaceを扱うので、整数stackへの同値として直接引用しない。Keller, *On differential graded categories*, ICM 2006, [author PDF](https://www.imj-prg.fr/wp-content/uploads/2020/prix/keller2006.pdf), §2.1・§5.3/Theorem5.2(a),(b)は任意可換基礎環上のmixed-complex/Morita不変性を与える。同論文の[2021訂正](https://webusers.imj-prg.fr/~bernhard.keller/publ/KellerCorrDGCategories.pdf)も確認した。§2.3のgraded自然性の符号とLemma3.10後の逆命題に関する訂正であり、ここで用いる§5.3の主張への訂正ではない。局所supertraceやMorita不変性自体を本研究の新規性と数えない。

Zhihang Chen–Junwu Tu, *On a theorem of Keller over a base ring*, [arXiv:2511.09264v1](https://arxiv.org/abs/2511.09264v1), Theorems1.2・4.7はquasi-compact separated schemeを任意の可換基礎環上で扱い、derived/Shukla Hochschild・cyclic比較とmixed traceの可逆性を示す。構造層・dg圏のflatnessがない場合にsemi-free分解が必要な点も明記される。対象はschemeであり、本稿の慣性を持つweighted stackへ直接適用しない。本稿はatlasから必要な射だけを作り、原始積分・非退化性・全係数同変性をE12族で具体化している。一般的な整数traceの新規性を主張せず、この具体化の網羅的先行性確認も未完である。

### 平滑K3開集合の原始smooth/left CY構造

主稿 `thm:boundary-smooth-left-cy` は、U_sm=D(F504)上の任意Noether基底Dで、原始二形式Ω_Wに一意なnegative-cyclic lift η_W:D[2]→HH_D(Perf Y_W)^(hS¹)を与える。原始二形式を固定した持上げ空間は可縮であり、η_Wは非退化なleft 2-CY構造となる。Dの正則性や標数零は不要である。Morita同値によりweighted stackと十二MFのperfect圏にも移る。全係数で成立するproper/right構造と、平滑開集合に制限したこのsmooth/left構造を区別する。

入力は `lem:ams-smooth-surface-hh-edges` と `lem:ams-bottom-circle-lift` である。相対対角の二元Koszul分解からHHの振幅[-2,2]、H⁻²HH=H⁰(ω)、H²HH=H²(O)を得る。最下端の同定は最高外積から作り、dx∧dyはbar類1[x|y]−1[y|x]に対応する。素朴な逆方向の微分形式写像はこれを2dx∧dyへ送るため、整数上の逆同型には使わない。Map(D[2],HH)の正次数homotopy群は零なので離散であり、連結なS¹の作用から原始二形式の持上げは一意となる。HKRの分裂、Hodge–de Rham退化、階乗による除算は必要ない。

逆双対化bimoduleは対角kernel Δ_*ω⁻¹[-2]で、Ω_Wに対応するΔ_*ω⁻¹[-2]→Δ_*O[-2]が同型であることから非退化性が従う。smooth/proper双対性で得るright traceはa↦Tr(aΩ_W)となり、ξ_Wに値一を与える。最高次数でのright classの一意性により、これは既存の原始cyclic functionalと一致する。基底変換後のη_Wの最下端類は引き戻したΩ_Wなので、新しい基底上の持上げの一意性から指定した類の自然性が従う。negative-cyclic複体全体と任意基底変換が交換するという主張は用いない。

Brav–Dyckerhoff, *Relative Calabi–Yau structures*, [arXiv:1606.00619v1](https://arxiv.org/abs/1606.00619v1), §5.2冒頭は標数零の体上のseparated finite-type schemeを仮定する。Lemma5.11・Proposition5.12（印刷p.22）はCohen–Macaulay/Gorenstein schemeのCoh(X)に関するtop Hochschild classのnegative-cyclic liftとleft CY構造を扱う。整数基底・慣性を持つweighted stack・Perfのright cyclic functionalへ直接適用しない。特に対角閉埋込みのsheaf上の完全忠実性を使う証明は、そのままstackへ移せない。本稿のright functionalは上記の独立したatlas/Čech構成による。left構造はU_sm上の滑らかなK3 schemeの対角Koszul計算から作り、Morita同値で移す。同論文(3.7)・Theorem3.1の評価によるleft/right比較は、導来tensor–Hom随伴とperfect bimoduleの双対を任意可換環上で確認して用いる。一般的な構成原理を新規性とせず、原始整数規格化、指定した類の基底変換、既存のright構造との一致を本稿の具体化として区別する。

整数strictificationへの一般的な障害として、可換形式環Z[[x,y]]上の閉二形式 ω=(1+xy)dx∧dy を保持する。係数1+xyは単元なのでωは非退化である。しかしd(a dx+b dy)のxy dx∧dy係数は2b_(2,1)−2a_(1,2)で必ず偶数となり、ωの係数1とは一致しない。従ってωは整数上で非exactである。標準形dx∧dy=d(xdy)の任意の整数形式座標変換による引戻しはexactなので、ωを標準形へ送る整数formal Darboux変換は存在しない。これは一般的な整数Darboux法の失敗を直接示す例であり、E12の非可換strict cyclic模型の不存在を示すものではない。標数零のDarboux/strictification結果を整数へ適用する際には、次数による除算やPoincaré補題の使用箇所を個別に確認する。

strictificationの先行結果として、Cho–Lee, [arXiv:1002.3653v2](https://arxiv.org/abs/1002.3653v2), §2.1は標数零の体を明示的に仮定し、Theorem1.2と§9.4が関連する。Chuang–Lazarev, [arXiv:0810.2393v3](https://arxiv.org/abs/0810.2393v3), §1.1も標数零を仮定し、§1.2・§2のcyclic transferはcompatible Hodge decompositionを入力とする。本稿の原始right CY構造の存在だけから、これらの仮定や整数上のcyclic収縮が満たされるとはしない。

### 中央形式変形の全Artin homotopy groupoid

主稿 `thm:ams-artin-groupoid-equivalence` が扱うのは、任意のArtin局所Z代数D上の次の二つのgroupoidである。幾何側は中央で零となる21係数と、剰余体上恒等となるG(D)の座標変換。圏側は固定したA_Dのbinary product・十二冪等元・strict unitを保つ正重み最小A∞構造と、f1=id・higher成分が極大ideal値のgaugeを、同じ相対条件のnormalized bar homotopyで割った射である。この二つは同値であり、単なる対象のversalityから射の完全忠実性へ進んだ。

証明は既存の自然HH²/HH¹比較とsmall extension帰納による。完全なtensor barを用い、augmentationを仮定せずTaylor成分へunit正規化を課す。mixed coderivationのcoreを持ち上げ、終点をarity帰納で動かすことで、還元がhomotopicでしか一致しないgaugeの代表を一致させる。HH²は係数差を、HH¹は残る射の差を座標変換で消す。strict dg群作用をtransferした射はhomotopy類上で合成を保ち、正重みと補助gradingからf1=idとなる。忠実性には上の選択非依存なgraded復元を使う。詳細な符号・homotopyの持上げは主稿に置き、ここでは証明を重複しない。

m_D^N=0なら、普遍係数の重み上限42とμ^dの係数重み(d−2)/2から、係数族で選ぶ代表の演算はarity≤84(N−1)+2に限られる。gaugeの有限arity評価は本系の主張に含めない。この主張は任意のraw gaugeのTaylor成分が同じ次数で自動消滅するという意味ではない。全higher transfer係数の列挙を前提にせず、Gm同変性と上記の原始Serre trace比較も証明できる。

主稿 `prop:ams-equivariant-minimal-comparison` により、この同値は正係数重みGm作用と両立する。`thm:ams-scaled-artin-groupoid` の射は(σ,s)、s∈D×任意、σ∈G(D)は剰余体上恒等、W′=σ(s⋆W)である。圏側の射はF1=r_s、higher成分は極大ideal値で、同じnormalized homotopy zigzagで割る。合成は(τ,t)∘(σ,s)=(τ α_t(σ),ts)。従ってscaleを含めた古典的形式groupoidも同値となる。これは全Artin上の同変比較であり、非形式の最小A∞分類、raw gauge、非切断derived moduliの同値ではない。自由11重みのHH³は残る。全Dsg/Dbcoh、内部特異点の追加解消、非標識の継続の一意性・Frobeniusの比較も未完。境界解消のPerf圏との比較は上記の別定理で得ている。一般transfer・完全分解・変形帰納の既知方法とE12での具体的成果を区別し、網羅的新規性確認と形式証明器による検証は未実施。

非形式化では、係数c_wをt^w c_wへ置き換えるRees族の形式級数を t=1 へ評価するだけでは不十分である。固定arityの積の転送係数が多項式であることと、非冪零係数上のI_W/P_W・homotopyの各成分の有限性を区別する。M4 の lem:marked-degreewise-polynomial-transfer は各 cohomological degree の有限補助重みから実 MF 複体への移送を与え、thm:marked-global-minimal-normal-form は全基底の接比較による arity ごとの係数補正と gauge 持上げで非形式分類を証明する。普遍dg族のPerf同値やRees族の存在だけで分類を推定する経路を用いていない。

### 中心のwild有限慣性と接Lie代数の限界

主稿 `prop:ams-central-wild-stabilizers` は、中央f=z²−y³−x⁷のG-stabilizerを全係数idealと群法から決定する。x↦x+r、y↦y+ρ(x)、z↦z+σ(x)y+τ(x)、deg(ρ,σ,τ)≤(2,1,3)と書く。

| 標数 | 中心stabilizerの座標環または群 | 長さ・Lie次元・高さ |
| --- | --- | --- |
| 2 | k[σ0,σ1,τ0,τ1,τ2,τ3]/(σ0⁴,σ1⁴,τ0²,τ1²,τ2²,τ3⁴) | 512・6・2 |
| 3 | k[ρ0,ρ1,ρ2]/(ρ0³,ρ1³,ρ2⁹) | 81・3・2 |
| 7 | α7 | 7・1・1 |
| その他 | 自明群 | 1・0 |

標数2ではρ0=σ0²、ρ1=0、ρ2=σ1²、r=τ3²。標数3ではσ=τ=0、r=−ρ2³。標数2・3の群は非可換だが、Lie代数はそれぞれzに依存しない係数の∂z、yに依存しない係数の∂yであり、bracketは零となる。上の座標環をα4³×α2³またはα9×α3²という群の直積表示に読み替えてはいけない。非可換性を検出する冪零係数環上の点と完全な合成式は主稿に保持する。

`verify_e12_central_stabilizers.py` は21係数idealと簡約表示の両包含・Gröbner基底、標準単項式の長さ、接行列、Frobeniusの高さ、非可換な点、Lie bracketを検算する。標数5・11の自明性の検算を他の全標数へ外挿せず、一般の場合は2,3,7の可逆性による構造証明を使う。有限群schemeの計算とA∞ groupoid比較の証明は別の検証である。具体的な実行・組版状態はREADMEを参照する。

### 整数matrix factorization・一次比較・全座標群のdg降下

主稿 `subsec:ams-natural-integral-comparison` に全証明を置く。重み(1,6,14,21)の(x0,x,y,z)に対しW0=z²−y³−x7、普遍族をW=W0+x0Vと書く。全21係数の重みが正なのでVは整数多項式である。E_ij=K(x^i,−x^(7−i))⊗K(y^j,−y^(3−j))⊗K(z,z)（i1…6,j1…2）とS_ij=E_ij⊗K(x0,V)を構成し、Clifford関係からD²=W idを全Zで得る。各S_ijの全rankは16。

中央ではHom(E,E)=B、Hom(E,E(1))=DB[−1]、B=Z[A6]⊗Z[A2]。一変数stable Homの指数区間とmodulo7,3,2の合同条件により、twist0では全指数0・cohomological degree0、twist1では全指数−1・degree1だけが残る。逆向き奇数cycleと自然な商写像のpairingが係数1であるため、双加群も通常のDBである。End(S0)=Cのcohomologyは積を含めてA=B⊕DB[−2]になる。

補助重みaux(x0)=aux(ε0)=1、aux(ι0)=−1を固定すると、H^r(C_a)はr=−2a以外で零。C_pur=⊕a τ≤−2a C_aはstrict unitと標識冪等元を保つdg部分代数であり、C←C_pur→Aは整数dg擬同型のzigzagとなる。中央formalityの証明に平均化や分母は不要。

係数変分φ=x0Vφにκ(φ)=ad(Vφ ε0)を対応させる。座標ベクトル場v=x0Σb_a∂aについてQ_v=Σb_a∂aD0、h_v=−Q_v ε0、γ(v)=−v−ad(h_v)とすると、dκ=0、dγ(v)=κ(vW0)。periodic gradingではh_vの(2,−42)を[2]=(42)で(0,0)と同定する。これは全Zの具体的なchain map [Lie G→L_W]→CC(C)[2]である。補助重み・冪等元を保つ強い収縮で一次摂動とgaugeを移すとCC(A)[2]への導来射を得る。κ/γをC_purへ単に制限するわけではない。固定重みwでは移送後のarityが2w+2/2w+1に限られる。

主稿 `prop:ams-strict-integral-coordinate-lift` で全10次元座標群Gのstrict dg持上げを証明した。各対象についてa=(x^i,y^j,z)、b=(−x^(7−i),−y^(3−j),z)と書く。σ∈Gはx0を固定しmod x0で恒等なので、A_σ=(σa−a)/x0、B_σ=(σb−b)/x0は整数多項式である。Q_σ=Σ(A_σ,ν ι_ν+B_σ,ν ε_ν)、N_σ=Q_σ ε0、T_σ=1+N_σと置くと、N_σ²=0、T_σ⁻¹=1−N_σであり、

\[
 \sigma(D(W))=T_\sigma D(\sigma W)T_\sigma^{-1},\qquad
 T_{\sigma\tau}=T_\sigma\sigma(T_\tau)
               =\sigma(T_\tau)T_\sigma.
\]

従ってF_σ(f)=T_σ⁻¹σ(f)T_σは普遍21係数族の半線形dg同型で、積・単位・十二標識冪等元を保ち、F_σF_τ=F_(στ)が厳密に成り立つ。block diagonal行列でoff-diagonal Homも同時に扱うので、個々の対象の持上げに留まらない。二や階乗の除算はなく任意基底で成立し、dg模型の群降下を与える。σ=1+tv、t²=0ではT_σ=1−th_v、F_σ=id−tγ(v)となるので、一次座標比較を積分する。最小模型への移送はhomotopy類上で群法則を保ち、全Artinの形式変形groupoid比較へ接続する。全higher成分の列挙・全higher coherenceの具体的表示は別課題である。weighted stackとの相対Perf window・生成性に加えて、境界解消のPerf圏との同値も上記で確定した。全特異圏とDbcohや内部特異点をさらに解消した圏との同値は主張しない。

重み6ではφ6=−x0^6x^6、v6=x0^6∂xでdγ(v6)=7κ(φ6)。恒等式単独では非零性は従わないが、次の切断加群の論証から、重み6も他の全接方向も自然な比較射が同型と分かった。全Noether基底のweighted stack Perfの生成、Gm同変比較、原始dualizing/Serre線の一致とproper/right S¹不変traceは確定した。境界解消のPerf圏との同定と原始right CY保存も成立した。strict cyclic最小模型、全VSHS・整数Betti格子の比較は別の課題である。

`scripts/verify_e12_central_mf.py` はPython標準ライブラリと既存HH検証器のunit reductionを使い、十二対象間の144組・twist0,1の直接MF Hom行列を次数−1…2で生成する。twist0のH0合計rank63とH1零、twist1のH0零とH1合計rank63、最大chain rank50、係数絶対値≤1を厳密検算した。48個の16×16 Clifford恒等式も検算。全次数消滅と積・formality・κ/γの証明は本文による。独立再実行もPASSした。

一次比較の全係数恒等式は `python scripts/verify_e12_ks_map.py` で再現する。十二対象のD²=W0 id、21係数方向×12対象の252恒等式、10座標方向×12対象の120恒等式をSymPyの整数多項式演算で検算する。有限座標変換についても独立な一般記号を使い、逆行列・共役・両順序のcocycleを普遍整数多項式恒等式として検算し、全てPASSした。基底環や座標変換を有限個選んだ標本計算ではない。κのHH類の非零性、transfer係数、最小模型のcoherenceはこの検算に含まれず、全群への適用は上のClifford恒等式・差分のcocycle・gradingの構造証明による。

Koszul factorizationの外積・縮約表示と基本行操作はJacob Rasmussen, *Some differentials on Khovanov–Rozansky homology*, Geometry & Topology 19 (2015), 3031–3104, [doi:10.2140/gt.2015.19.3031](https://doi.org/10.2140/gt.2015.19.3031), §3.3, Definition3.7とp3050冒頭の番号のない基底変換の段落にある。一次本文を確認した。基本操作そのものを新規性とせず、本稿の全十次元群への適用、任意基底での周期的gradingと厳密cocycleを直接証明した。具体的な公式・応用の網羅的新規性確認は未完である。

形式族の移送にはMarkl, [arXiv math/0401007v3](https://arxiv.org/abs/math/0401007v3), Introduction/Theorem5/§5–6を使える。同論文の一般transferはnon-unitalなので、pi=id、hi=ph=h²=0、h(e_i)=0を満たす強いE-relative収縮でunitを含むtreeが消えることを直接用いる。m進摂動は収束し、移ったμ1は零、μ2は中央の積、μdの係数重みは(d−2)/2となる。dg模型で得たstrict群作用をI_W,P_Wで移すと、最小模型のhomotopy類上で合成を保つ。正の普遍係数・群パラメータの重みからlinear partは恒等であり、中央ではhigher成分と相対homotopyが消える。全Artin比較で必要なこの存在・合成の証明と、全higher tree係数の列挙・全higher coherenceの具体的計算は区別する。

Ueda, [Hyperplane sections and stable derived categories, arXiv1207.1167v2](https://arxiv.org/abs/1207.1167v2), Theorem1.1はW−W0∈(x0²)を仮定する。全21係数族には重み1のA1,1 x0xyzがあるため、そのまま適用しない。中央の直接Hom計算と形式摂動はこの制約を分けて扱う。相対Orlovの次の一次資料はBurke–Stevenson, [The derived category of a graded Gorenstein ring, arXiv1507.00830v1](https://arxiv.org/abs/1507.00830v1), Introduction/§6。degree-zero ringが一般noetherian・finite global dimensionの場合を扱うことを本文で確認した。同文献のGorenstein/χ条件や全Dbcohへの適用を、本稿の非正則基底へ無条件に拡張しない。現在のPerf window同値は、Tate分解・二段階直交性・直接Čech計算による独立の証明であり、同文献の全特異圏比較を依存結果には含めない。

### 重み六の検出を小さい部分圏へ移す際の障害

主稿 `prop:ams-weight-six-rectangle-vanishing` により、空でない任意のI⊂{1,…,6}、J⊂{1,2}に対し、真の長方形I×Jのfull部分圏ではHH²内部−12が任意の可換基礎環上で零になる。I,Jが連続した区間である必要はない。incidence algebraのcornerはB_(r,s)=Z[A_r]⊗Z[A_s]、dualのcornerはD B_(r,s)なので、同じgap計算を使える。m=7でのD_(n,7)のhomology次数はn=1,…,6の順に(0,2,4,4,4,5)、階数は(1,1,1,1,1,6)。r<6では二項微分0、r=6では×7で、配置次数は[h_r+h_s−6,h_r+h_s−5]である。r3,4,5・s2では[0,1]、r6・s1では[−1,0]に置かれ、HH²へ達するのは全6×2の[1,2]だけである。

小さい新初期値D3,3、D4,2、D5,1のchain rankは(3,18,24,8)、(4,12,7)、(5,4)、単位消去数は26,11,4。整数Serre周期でm7へ移し、階数一の七乗が恒等の整数回転は+1であることを使う。`python scripts/verify_e12_hh_sectors.py --rectangles` がこれらと既存R7のSmith形、全12種類の長方形を再検算する。有限入力の厳密計算と、Serre周期・部分圏への制限の構造証明を区別する。

どちらかの軸の添字を丸ごと欠く任意のfull部分圏は真の長方形に含まれるので、κ(φ6)の制限も零になる。全てのx添字とy添字を含む非長方形部分集合については未判定。r3,4,5・s2ではHH¹内部−12がZなので、零制限を与える零ホモトピーの一意性も得られない。単一対象への縮約を全十二対象の比較の代替にしない。

Jack Smith, *Superfiltered A∞-deformations of the exterior algebra, and local mirror symmetry*, J. London Math. Soc. 105 (2022), 2203–2248, [doi:10.1112/jlms.12559](https://doi.org/10.1112/jlms.12559), [arXiv:1910.01096v3](https://arxiv.org/html/1910.01096v3), Theorem5.4・Theorem5.9・Remark1.26は、任意可換基底環・孤立性仮定なしで、superfiltered exterior変形のcompleted Hochschild cohomologyをbounding cochain評価とKoszul模型へ同定する。一次本文を確認した。gradingを忘れたstabilized residue objectには有用だが、有限graded十二対象のHHへ戻る射や単射性は同定理の内容ではない。一般のdg functorにHochschild cohomologyの共変性を仮定してはいけない。全grading twist・orbitの復元を使うなら、自然な比較類と零ホモトピーを運ぶ具体的な構成が必要であり、42による平均化は標数7では使えない。

もう一つの十分条件は、十二対象から生成されるperfect twisted complex Tでφ6 id_TがH² End(T)に非零と示すことである。κは符号を除いてこのnullary curvature類とHochschild同境界になる。ただしHH類が全対象への作用で検出されるとは仮定しない。単純tensor Koszul対象ではx-factorのx^min(i,7−i)が既にnullhomotopicなので、x6を含むφ6は零となる。x0-factorだけをK(x0^N,0)へ変更する方法も検出にならない。直接の十二対象の循環traceを第一候補とし、対象検出を試す場合は混合したtwisted complexとその生成性を明示する。

### wild降下と解消scheme

C/Aは個々のK3圏のHochschild torsionではなく、Weierstrassモジュライ上のH¹(W,λ^k)[7]によるHodge切断の基底変換障害である。鏡側の候補は変形モジュライ上の線束とその導来大域切断の比較。重み6,34,38、T0加群構造、wild locus上の支持を再現するのが成功条件となる。β≠0のwild平面の慣性C7はétaleなので、Lie代数や接Hochschild群だけでは見えない。全G⋊Gmのdg作用、中央形式近傍の同変最小A∞ groupoid比較、weighted stackの普遍Perf windowと原始Serre/Hodge直線の比較は成立した。境界解消へのPerfと原始right CYの移送も成立したが、鏡側の全変形モジュライ上の導来大域切断との比較は未完である。E12中心のα7とβ≠0でのétale C7を同一視せず、局所HH²のZ/7から大域C/Aの重み6,34,38・T0作用を推定しない。

標数7の境界A6点は、z/y=1の切片とy微分=1から [Spf k[[w,x]]/μ7]、作用は重み(1,6)となる。μ7は非被約だが対角化可能・線形簡約的であり、モジュライのC7/α7慣性とは区別する。Liedtke [arXiv:2207.06286v2](https://arxiv.org/abs/2207.06286) §7 Theorem7.1は有限線形簡約的群schemeの二次元商と最小解消の間の完全忠実関手・左随伴を与える。Introduction1.9(3)のequivalenceという記述だけから本質的全射性を引用せず、定理本文の射程を使う。本稿では上記の整数強étale chart、tilting束と大域代数層により、全係数での本質的全射性・族上の適合まで別途証明した。境界のμ7は線形簡約的であるため、全係数のモジュライ慣性がwildであることからこの境界Morita比較の失敗を推論しない。

全ZのJacobi商Z[x,y,z]/(7x6,3y2,2z)を標数零の12次元Jacobi代数として扱わない。p2,p3のHasse係数はweighted Proj schemeのH²(O)に対して証明した。ordinary開集合では楕円曲面からK3の高さを直接確認済み。一般のweighted Proj模型の公式から高さを解釈する際には、正規性・有理特異点・K3解消の仮定を確認する。

### pure-gの全生成元と既知低次数計算の位置付け

Vistoli [arXiv:math/0505052v2](https://arxiv.org/abs/math/0505052v2) §14末尾（PDF p.49）はp=5で9生成元、Chow次数2,3,4,5,6,7,9,12,20を記載する。p=3のみが既知としない。Crowley–Gu Remark4.3.3の正準な最小生成族の構成問題に対し、本稿の105元は一つの具体的最小族であり、正準性を証明したものではない。

Fan–Zha–Zhang–Zhong, [Cohomology of BPU_n and rings of invariants of Weyl groups, arXiv:2407.16297v5](https://arxiv.org/abs/2407.16297v5), 2025-06-27, Introduction, Theorem1.2, §4のe_iの定義, Corollary4.7を一次資料で確認した。コホモロジー次数12までのtorsion-free環を計算し、n7では非分解商の根次数6にZ⊕Z/343が現れる。2,3を反転すれば本稿Q(R^g)_36=B⊕B/(343)となるので、この現象を新規性には数えない。本稿のTheta36と同論文のα6の完全な係数正規化の比較は未実施。

同論文Introductionの「n≥5で生成元・関係式表示が未知」は全表示についてであり、Vistoliのp5生成元の記載と矛盾しない。本稿のp7・B上の105最小生成元、最高根次数55は調べた一次資料には見当たらない。根次数55はコホモロジー次数110・保型重み330。網羅的な新規性確認は残り、Z全体の105生成元まで主張しない。

## 今後の有限加群計算の留意点

Δg≠0上の自由基底は、接表現を用いず根と値の正確なKoszul表示から得た。接表現V5⊕V6へ混合標数の有限群作用を線形化する比較は依然として未確立であり、β=0でこの方法を根拠なく使わない。

正規化差とcoarse Projの問題はHermite法で解決した。全Rの表示が幾何・位相の具体的な用途に必要になったときは、明示済みの22留数持上げ、K/Tの全表示、留数イデアルの積とsyzygyを用いて生成族・関係式を縮小する。純冪HSOP法の限界は一係数軸で確定しているため、traceの線形性・乗法・特殊化の像を併用する。

Elmer arXiv:1503.07797v3 Theorem1.4に記載されたAlmkvist–Fossumの対称冪の周期性はArtin–Schreier制限の独立な理解に使える。全次数の整比較には本稿のHermite法を用い、この周期性だけから混合標数での比較を推定しない。

小さい追加探索では、既存のcoaction計算をf総次数で分割して重み142,144の欠損が零であることも観察した。これは重み140までの既存結果を理論へ外挿する根拠ではない。必要なら既存スクリプトで再生成できるため、重複する探索実装は収録しない。

## 比較・計算を使う際の検証条件

以下は作業対象を選んだときに読む現在の検証条件である。証明・数値の詳細は表の参照先を正本とする。研究の優先順位は冒頭の第一・第二目標に従い、ここに列挙した全項目の再検証を毎回の開始条件にしない。

| 対象 | 保持する条件・区別 | 本ノートの参照先 |
| --- | --- | --- |
| 整 Hodge 環 | 複素保型環、短 Weierstrass の $B=\mathbf Z[1/6]$ 環、全整数の $R_{\mathbf Z}^W$、特殊ファイバーの全切断を分ける。full $O^+$ の実際の Hodge 作用、全 neat 成分、GSpin/SO の降下を保持。平均化や偶数 rank の determinant twist で代用しない | 「全整数Hodge環とFourier整数格子」「全Zの周期比較に使う入力と仮定」 |
| Fourier・原始規格化 | $T=U(e,f)\perp L_0$、正錐、$v(z)=f+z-(z,z)e/2$、指数格子 $L_0$、frame $(2\pi i)v(z)$、HMP の $V=T(-1),\ell=-e,\ell^*=f,\alpha(-\xi)$ を保つ。最大 level の全持上げを比較し、任意の一成分だけで全成分を検出したとしない | 「全整数Hodge環とFourier整数格子」 |
| determinant・SO | $\tau_{252}=s_{252}/(4\cdot3^{20})$、$F_{504}=-\Delta_{504}/(16\cdot3^{39})$ と平方自明化を保持。二 character 直和と SO 全環、特殊係数環の平方根と $R/2$ からの持上げ、法2と法4障害を分ける | 「標数二のSO全切断と法四の合同式」 |
| 特殊ファイバー | $C/A=T_0(-6)\oplus T_0(-34)\oplus T_0(-38)$ は大域切断の差。Hasse 一元の添加や一つの圏の HH torsion としない。$7H^i=0$ の W 上の範囲は $1\le i\le7$。代数非分解商の49/343 torsionとは別 | 「Hasse非持上げとコホモロジー」「wild降下と解消scheme」 |
| 商と慣性 | graded cone、$\mathbf G_m$ 商スタック、coarse Proj、解消 K3 を区別。$\operatorname{Proj}A=\operatorname{Proj}C$ は正規。p2 ordinary の定数 étale $C_2$ と $\mu_2$、orientation の $C_2$ を混同しない。p3 の $\mathrm{Ha}_3$ 局所持上げから全基底変換同型を推定しない | 「Cone、商stack、coarse Proj」「標数2・3：ordinary係数商と整Hodgeへの接続」 |
| 標識付き幾何 | 全 D(F504) の係数商と全 H30 豊富 M 標識 K3 は §3.137 により全スキームの fppf site 上で同値。quasi-elliptic の除外、局所 II* 正規形の有限 jet による大域化と点実現を用いる。冪零な高次数 Weierstrass 同型の持上げは仮定しない。追加 RDP では H_nD=0 であり豊富標的の外 | 「M2：全標数の点復元と整数上の幾何的モジュライ同値」 |
| 十二標識と Morita 復元 | 十二 B 標識から全正列を構成し、全 Morita 射と座標同型を完全比較。核は零、CY 固定は t=1。43 は通常 Hom 方式の最小値、42 は全圏 Morita の十分値で最小性未主張。対象分類は M4 の独立した証明と結ぶ | 「M1・M3：十二標識と全Morita射の復元」 |
| 内在的対象と非形式化 | 各次数の有限補助重みで実 MF へ移送し、arity 帰納で全最小構造を分類。proper 圏全体は S の商、smooth 部分は D(F504) の商。全基底の古典的同値であり、derived moduli・strict cyclic 模型とは区別 | 「M4：全係数の正規形と内在的圏モジュライ同値」 |
| 圏と基底変換 | Perf window は全 Dsg/Dbcoh・未解消 coarse の Perf の同定ではない。任意導来基底変換は有限 D-Tor 振幅・有界 D-flat Čech 模型で扱い、非有界 MF Hom の項別自由性だけから K-flat 性を推定しない | 「普遍21係数族のweighted stackとPerf window」 |
| 整数 McKay | $\mu_2,\mu_3,\mu_7$ の chart は coarse の étale 射による Cartesian 引戻し。有限群の平均化や n の除算を使わない。full transform は普遍整域上で作って引き戻し、非被約基底で torsion 商/reflexive hull を取り直さない。相対生成束を通常の大域 tilting 束としない | 「全整数の境界McKayと全係数の相対Perf比較」 |
| CY 構造 | 全係数の proper/right functional と $D(F_{504})$ 上の smooth/left class、指定類と全 cyclic 複体の基底変換を分ける。Serre trace は原始 $H^2(O)$ 生成元への値1。cover で現れる n 因子によって原始形式を除算しない | 「境界被覆の微分形式と整数の指数」「全係数族のproper/right cyclic functional」「平滑K3開集合の原始smooth/left CY構造」 |
| 重みと尺度 | 幾何重み w の Hochschild 内部次数は $-2w$。最小演算/gauge の作用は $s^{(d-2)/2}/s^{(d-1)/2}$。正係数作用 s と $x_0$ 固定の復元 scalar は $t=s^{-1}$。引戻しの $s^{-1}$ と共変直線の character $+1$ を区別し、原始 CY 標構保存で $s=1$ とする | 「中央形式変形の全Artin homotopy groupoid」「原始dualizing/Serre直線と形式traceの正規化」 |
| 自然比較と群 | 全十次元座標群の strict dg 作用と最小模型の homotopy 類上の作用を区別。非対角 Hom の source/target、degree/twist、両順序の cocycle、一次化 $\mathrm{id}-t\gamma$ を保つ。中心 p2/p3 の長さ512/81の高さ2非可換群と可換 Lie 代数、p7の $\alpha_7$ と平滑 wild の étale $C_7$ を区別 | 「整数matrix factorization・一次比較・全座標群のdg降下」「中心のwild有限慣性と接Lie代数の限界」 |
| 重み六の検出 | 自然比較類の単元性と具体的 gap 基底の scalar は別。真の長方形の内部−12の $HH^2$ 消滅を、両軸の全添字を含む非長方形へ広げない。一般の dg functor に HH cohomology の共変性を仮定しない | 「重み六の検出を小さい部分圏へ移す際の障害」 |
| 判別因子 | $Q\simeq\mathbf Z[20\text{変数}]$、32単項式生成、$\delta_{\rm crit}=\pm F_{504}$ は整数上の結果。32を自由 rank/最小数としない。正規化と特殊化の可換性や、追加 RDP を解消する全 K3 locus を主張しない。Tjurina 長さ24/18/14/12と Milnor 代数を区別 | 「最大の平滑K3開集合と臨界判別因子」 |
| 不変式・有限計算 | 105/65 は代数生成数、315 は一根環の局所加群生成数、1008 は自由箱、170/166 と Betti 表は選んだ P 上の値。24式は Hilbert ideal。30868・608・83は上界、222・436は下界、関係次数110は GB 上界ではない | 「有限表示と生成元の現在の構造」「検証と未実施事項」 |
| 導手・位相 | 留数は monic 代数の完全双対性による $[t^{-1}]h/g$。解析的無限遠留数の符号、I=Tr(E)、J=λ(E)、加法商を区別。Fan の第一 Chern 類は一根係数の−c。restriction kernel、その mod7 像、抽象加群の還元を区別し、106/107/68を全Zや unstable の最小数としない | 「導手イデアルの最小生成数」「BPGL7/BPU7への具体的な系」 |
| 楕円境界 | 全整数像 $B_0\oplus c_6(c_4,5\Delta,\Delta^2)B_0$、最小5元9関係は境界像の結果。余核の graded Z 加群分解と乗法、重み18の平方零核と重み30の非分解 Z/5、指定平面での Siegel 作用素への適用と、整退化族への延長を分ける | 「普遍楕円境界の全整数像・最小表示・頂点の深さ」 |
| 再現と既知手法 | 必要な既存スクリプトを選ぶ。有限窓・全次数証明・生成側計算・独立再読込を分け、像の切断 GB を全 GB と呼ばない。1772有限 Čech 複体等の McKay 検算も大域同値の形式証明ではない。一般 trace/transfer/McKay/Hermite/Buchsbaum/q 展開の方法と本研究の具体的比較を分ける | 「検証と未実施事項」、README、`requirements-codex.txt` |

## 検証と未実施事項

全係数の実MF移送、arity正規形、内在的proper/smooth圏の分類、K3モジュライへの開埋込みを現行本文へ統合した。実MF移送と内在的分類について、各次数の有限性、補助重みの符号、arity帰納、最小模型、全CY類の規格化、幾何学的ファイバー上のsmooth-proper判定を担当間で相互に論理点検した。十二標識からの全正列、Koszul立方体、全 twist からの Morita 関手の剛性は既存の入力として保持する。固定境界加群の乗法行列、Clifford演算、Koszul恒等式の有限検算はこれらの構造証明を支える入力であり、全モジュライ同値の計算的証明や形式証明器の検証ではない。実際の論理点検・検算・組版・保存の確認状態はREADMEを正本とする。

切断加群、graded復元の選択独立性、homotopyの持上げとgroupoid比較、全Noether基底のPerf window・42直線束の生成、原始Serre trace、Gm作用と尺度の逆関係には独立の論理点検がある。全族right CY構造についても、局所supertrace、atlasのcoherent cone、基底変換、Serre非退化性との一致を点検した。整数強étale境界chart、全係数の境界解消、臨界代数の有限性・多項式表示と正規化、原始微分形式の指数も直接の論理点検を経た。tilting・Morita・right cyclic一意性の証明は主稿にあり、有限恒等式の検算、組版、保存とは別に扱う。これらは形式証明器による検証ではない。中心wild慣性の係数ideal・群法の有限検算と、既存cone・Tjurina検算は構造証明を支える別の確認であり、実行・組版・GitHub反映の成否はREADMEにまとめる。一般的なtrace・transfer・完全分解を新規性に数えず、具体的E12比較・全Artin分類・中心群の網羅的先行性確認は未完である。

現行の正規化65元は `verify_e12_pure_g_normalization_generators.py` の全313候補・根次数61までの実行で確認した。独立再実行は6.869秒でPASSし、全係数JSONのSHA-256も一致した（値・再生成コマンドはREADME）。`verify_e12_relation_obstructions.py` と `verify_e12_pure_g_relation_bound.py` も独立にPASSした。前者が確かめるのは59変数商・有理tail5・新54torsion方向・324/436・次数110の障害の有限入力であり、高さ・flatness・cotangent retractionは本文の証明である。混合環の十二周期とC深さ・局所コホモロジーは構造証明を独立点検したもので、新たな巨大cochain計算ではない。組版・参照・表示の確認状態はREADMEにまとめる。

留数行列の全構築と六パラメータ不変性・全Tr恒等式・全λ²検査は383.23秒でPASSした。全コードを独立に点検し、保存行列を再読込した独立検証も55.049秒でPASSした。後者ではSHA-256一致、全1008列のλ²（504直接積とc1可換性）、統計、rank112/144を照合した。ファイルは再生成可能なJSONL.gzであり、コマンドとhashはREADMEを参照する。これはP核や最小生成数の計算完了ではない。

既存の有限生成源を支える四検算は実行済みである。`verify_e12_trace_reduction.py` は全16入力からの24式Gröbner基底、全276 S-pair、315標準単項式と313候補、初期中心化元・traceの七つの恒等式、49分母の鋭さを確認する。`verify_e12_transfer_lifts.py` はX104,X132の全係数の整性・不変性・二重次数・評価と一根先頭項を確認する。`verify_e12_mixed_reduction.py` は根係数を保持したイデアル簡約、98個のf単項式、30870加群候補・30904源候補、三種類の次数と88分母を確認する。`verify_e12_polarized_defect.py` は全m<49の偏極係数、49次の境界、低対称冪のcharacter、normの重み、九次Cartan核の非tilting characterを確認する。

全次数の加群・代数生成性は本文の次数帰納法、Nakayamaとtransfer商に依存し、全正規化差と評価全射性はHermite・norm分解とTateコホモロジーの構造証明に依存する。有限計算だけから全次数へ外挿していない。HM13とHW22の適用条件も一次資料で再確認し、characterの等式だけから整直和分裂を推定していない。

既存のpure-g根次数24まで・混合重み84までの全格子とSmith型、f次数3–5の必要な全coaction範囲、二係数平面の15関係と全105 S-pair、K7/K8のGram行列、低次数transferの全核・積・三関係、幾何・determinant・周期・Hasseの検証資産は保持する。これらの大窓や旧検算の全再実行は今回行っていない。新しい検算が呼び出す共通計算部分と、独立した旧スクリプト全体の再実行は区別する。

`verify_e12_alpha7_minimal_relations.py` は437関係の全135候補二重次数からKoszul第一homologyを求め、最小328/358関係・kerπ最小30・m-adic Hilbert初項を確認する。独立再実行は約7.0秒でPASS。`verify_e12_pure_g_relation_bound.py` は1008/315の全添字と91/93/110の次数算術、`verify_e12_pure_g_cohomology.py` は正規化群の持上げ・36合成・norm係数・十二周期characterを検算し、いずれも約0.35秒でPASSした。後二者の全次数性、regularity、深さ、Bへの下降は主稿の証明に依存する。

完全な入力表示と留数・低次数関係商の検算は `verify_e12_mixed_lifts_explicit.py`（22整数留数式・漸化式・評価・kerπ=im∂⁶）、`verify_e12_residue_source.py`（留数双対性・trace・30868候補・608/83）、`verify_e12_alpha7_relations.py`（全437関係・全代入・最小加群分解・Tの467関係）、`verify_e12_pure_g_relations.py`（根次数24以下の全関係・Smith型・211局所代表）である。これらもコード点検と独立再実行でPASSした証明資産として保持する。22持上げは全係数を漸化式で指定するが、巨大な全展開を一括微分したとは主張しない。

全Hermite・導手・30/105生成元の既存四検算と再現資産も保持する。純g105元の根次数61までの完全実行は前版で約526秒、315 Hilbertイデアルの軽量モードも別実行でPASSしている。これと今回の根次数24以下の関係イデアル計算は異なる検証である。

R・R^g・C_gの全定義関係の係数と最小関係本数、全Rの最小生成系とeの値、最小飽和停止段数、高次数54torsion方向の指数、網羅的新規性調査は未完了。K/Tの最小328/358関係、pure-g正規化65元・導手64元、最適関係次数110、全混合環の十二周期・Cを含む全層の深さ・非CM locus・最高次を除く頂点局所コホモロジーは確定した。22留数持上げ、全正規化差、導手商、全Veroneseとcoarse Projの正規性も保持する。形式証明器とVS Code UIは未使用。留数行列の全係数とgeneric rank144、P核の最小42元、全自由分解のBetti数(170,42,22,7,1)と全微分係数を確定した。C_gのBetti数(166,32,12,2)、両環のreg=−21、整パラメータ商の26因子の指数一も証明した。十係数作用・代数関係の全係数は残る。組版・GitHub反映の状態はREADMEを参照する。
