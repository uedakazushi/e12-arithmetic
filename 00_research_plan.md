# 現行研究方針

2026-12-13 / v0.56

## 入口・正本・選択した目標

最初に本方針と [AGENTS.md](AGENTS.md) を読む。正本は [uedakazushi/e12-arithmetic](https://github.com/uedakazushi/e12-arithmetic) の main、主原稿は [papers/e12-arithmetic.tex](papers/e12-arithmetic.tex)。詳細は [研究ノート](01_research_notes.md) の「標識付きモジュライ比較の定式化と着手点」と、そこが指定する本文を必要な範囲で読む。Cloud Codex の環境・起動手順は [CODEX.md](CODEX.md)。公開研究草稿・未投稿であり、網羅的新規性確認は未完である。

**第一目標は、標識付き圏のモジュライと、標識付き K3 曲面のモジュライを整数上で比較すること。第二目標は、整数係数の族としての HMS を構成すること。** **第三目標は、全素数における算術的 Hodge 理論としての鏡映対称性。第四目標は、整保型形式論の圏論的・シンプレクティックな構成。** 四目標を以下の A–G に具体化する。既存二目標の公表前監査 A と新研究 B を最優先とし、独立に進められる C・D・F の限定問題も並行して進める。新目標を既存定理の不要な先行条件にしない。

十二生成対象・次数零の矩形道代数 $B$・次数0,2の有限射影 Hom・非退化な proper/right CY 類で内在的に定義した圏を、全21係数族の商スタックで分類した。CY 標構版は $[S/G]$、直線版は $[S/(G\rtimes\mathbf G_m)]$ と同値であり、圏が smooth である条件はちょうど $F_{504}$ の可逆性である。さらに任意の $H_{30}$ 豊富な原始 $M$ 標識付き K3 を全標数でこの係数族から復元した。従って [定理3.428](papers/sections/ams-marked-arbitrary.tex) により全スキームの fppf site 上で
\[
\mathscr C_B^{\mathrm{line}}\simeq[S_{\mathrm{sm}}/(G\rtimes\mathbf G_m)]\simeq\mathscr P_{M,H_{30}},\qquad
\mathscr C_B^{\mathrm{fr}}\simeq[S_{\mathrm{sm}}/G]\simeq\mathscr P_{M,H_{30}}^\omega
\]
を得た。比較は全整数上で対象・全 Morita 射・基底変換・降下・原始 CY/Hodge 標構を含み、非被約基底と混標数基底も対象とする。第一目標はこの正確な対象と site について到達基準を満たした。第二目標についても、鏡写像を固定した完備モノイド環の平滑開集合全体で、全素数を残す整族 HMS の証明を本文に加えた。

元の整 Hodge 環、wild 基底変換、A6 不変式の有効な成果・証明・計算資産は現行原稿とノートに保持する。全混合環の最小表示、全特殊ファイバー切断環、原始整数 Hodge 実現も残る。今回の同値は $H_{30}$ が豊富な固定標識についてのものであり、任意の chamber、nef にとどまる追加 RDP 解消を含めない。

## 統合長期計画 A–G（ユーザー指定）

最終目標は $M=U\oplus E_8(-1)$ 標識付き K3 の自己鏡映的な族を原型として、Hodge 理論・算術幾何・整保型形式論の圏論的起源を明らかにすること。A は既存成果の監査と公表準備、B–G は部分結果を含む継続課題である。単に既存の Morita 不変性を適用した比較と、A-model 内在的な構成・計算を区別する。

| 課題 | 達成基準と最初の着手点 |
| --- | --- |
| A. 既存の整数 HMS・モジュライ同値の監査と公表 | 第一・第二目標の仮定・全射性・全 Morita 射・arity 正規形・整数相対生成性・Cardy・cap の正則性と符号・原始 CY 類・基底変換を一次資料と独立論証で監査する。誤りなら依存先も修正。既存の整 Hodge/Fourier 環の成果も公表単位として維持し、最小表示の完成を公表の条件にしない。 |
| B. 整数 cyclic homology と Gauss–Manin 接続 | 指定相対圏の Hochschild/negative/periodic cyclic 複体、Getzler 接続、対、Hodge filtration と幾何側の de Rham 比較を鎖レベルで定式化する。十二対象模型・順序付き周期汎関数から具体的な係数を計算し、整数性・完備化・分母・小標数の障害を特定。まず証明可能な局所化や各素数での比較を確立し、全整数への拡張の必要条件を明示する。 |
| C. 原始階数12の Hodge 実現 | 全 Mukai 実現（階数24）から、標識の $U$ と $M$ に対応する代数的部分の直交補を、十二対象・CY 類・対から内在的に復元する。階数12の格子・対・Hodge filtration・接続・monodromy を比較する。半直交分解を仮定せず、Betti・de Rham・crystalline 格子と積分構造の相違を管理する。 |
| D. 全素数の Hasse 不変量・形式 Brauer 群 | 明示的 K3 模型の定数項・形式群対数係数・Hasse–Witt をまず計算し、A-infinity 演算から直接得られる公式との一致を証明する。p=2,3,7 を別々に扱い、p-typical 形式群・Dwork 型合同式・高さ層（有限高さは M 標識により高々6）を調べる。超特異性・Artin invariant は追加の格子情報を含む別段階。 |
| E. TC^-・TP による Frobenius 比較 | 相対 topological Hochschild/cyclotomic 実現と p 完備化、Nygaard filtration、Frobenius、必要なら Breuil–Kisin/prismatic 比較を定式化する。適切な基底・特殊化・比較定理の仮定を明記し、鏡側の演算から Frobenius を直接記述する。有限体模型を構成できる場合はゼータ関数も比較する。 |
| F. 整数周期展開と保型 Fourier 展開 | CY 直線とその次数付き切断環を圏のモジュライから構成し、既存の整 Hodge/Fourier 環との同定を検証する。原始 cusp・指数格子・frame・鏡写像・周期規格化を揃え、Fukaya 側の展開と Fourier 展開の一致を証明する。SO の法4問題、楕円境界制限と Siegel 作用素、wild p=7 は有力な限定課題。Novikov 変数と Fourier 変数を無条件に同一視しない。 |
| G. Borcherds 積・special cycles の圏論的説明 | まず重み252の原始 Borcherds 形式と圏の smoothness 判別式の既存比較を出発点に、積の因子・指数・反射・monodromy を球面対象や壁越えから説明する。指定された Mukai 類の対象の実現・安定性・変形と Noether–Lefschetz/special cycles を比較し、可能なら整 cycle の生成級数の保型性や reduced K3/BPS 理論へ進む。単なる根の存在や形式的積表示だけを達成としない。 |

研究順序は A と B を優先し、C・D・F の独立な部分を並行可能とする。E は B–D で得た実現と適切な p-adic 基底を使い、G は C・F の標識と周期比較を使う。これは公表を遅らせる直列の必須条件ではない。毎回、最も価値の高い証明可能な限定命題、再現可能な計算、または本質的な反例・障害を一つ以上得る。形式的な計画の反復や巨大な計算の無目的な実行で終えない。

Novikov 基底では全単項式を逆転しているので、任意の有限体点や q=0 への特殊化を仮定しない。算術特殊化・整数格子・Frobenius の定義域を最初に確認する。各実現の成立域を下表で区別する。大域的自己鏡映、非切断 derived moduli、Kuga–Satake、K3 のスペクトル理論は A–G を基盤とする探索的な将来課題であり、当面の必須条件ではない。

### 算術的実現の到達点と次の判定

| 課題 | 主稿に統合した到達点 | 次の研究 |
| --- | --- | --- |
| A | 補題3.132、命題3.147 と補助単位の核を訂正。[角領域](papers/sections/ams-angular-faces.tex)を訂正。先頭を含む誤った子を二文字で検出し、[§3.82](papers/sections/ams-oc-scalar.tex) の三式を正の微小角の通過数で証明。[§3.67](papers/sections/ams-morse-divisor.tex) で相対摂動と帯・Morse 端を扱い、[§3.77](papers/sections/ams-cardy-ordinary.tex) で一出力を閉じる区間族、第二因子の縮約、二出力間の挿入、Sheridan v1 の次数線・対称標点の商を明示。[§3.99](papers/sections/ams-sign-eight.tex) は中央の八対象で積の比から反転を検出。継続には連続二十二個で足り、二十一個では四入力まで反転が残る。[定理3.367](papers/sections/ams-sign-all-orders.tex) でその長さでは全入力にわたる反転も構成。連続窓の最小数は22。[§3.109](papers/sections/ams-sign-pearl.tex) で被覆と両立する模型の実評価を計算。[定理3.396–系3.397](papers/sections/ams-lift-tree.tex) で非連続十四個に短縮。[定理3.398](papers/sections/ams-spherical-grid.tex) は矢の指定のない十二の球面標識でもモジュライ同値を与える。[命題3.402](papers/sections/ams-cap-normalization.tex) は指定した長さ零の座標で最高点の cap を −1 と計算。[定理3.428](papers/sections/ams-marked-arbitrary.tex) は非 Noether も含め全スキーム上に標識付き射と古典的モジュライ同値を延長。[命題3.434](papers/sections/ams-sign-flag.tex) は向きを定数解二つと流線二本に帰着する条件付きの式。[定理3.466](papers/sections/ams-arbitrary-perf.tex) で全基底の直接の Perf 比較、[定理3.473](papers/sections/ams-boundary-ring.tex) で内部特異点を許す全係数の幾何的同値を得た。[系3.481](papers/sections/ams-sign-stabilization.tex) は安定化と一つの円錐曲線と二直線を使う条件付き符号。[定理3.509・系3.510–511](papers/sections/ams-boundary-cox.tex) は標識格子の相対 Cox 環を全係数で十三生成元一関係式にし、全境界因子のコホモロジーの非平坦基底変更を証明。[§3.182](papers/sections/ams-mixed-finite.tex) で重み零の帯を局所化し、四次和の移送を混合五入力の関係の一係数に絞った。[命題3.560](papers/sections/ams-mixed-five-boundary.tex) で通常の端の仮定の下、泡・正則性・長さ零の節を扱い、[補題3.561](papers/sections/ams-mixed-actions.tex) で正次数の積に必要な交互語を限定。[命題3.584](papers/sections/ams-mixed-closure.tex) で端を閉じる順と出力換算の符号が相殺。[命題3.585](papers/sections/ams-mixed-downstairs.tex) と [補題3.586](papers/sections/ams-mixed-relations.tex) で左作用の同時正則性と代表の変更に必要な境界関係を特定。[負の端の面積公式](papers/sections/ams-cap-mixed.tex) を訂正し、収束後の評価を確認。[命題3.604](papers/sections/ams-mixed-cover.tex) と [系3.607](papers/sections/ams-mixed-comparison.tex) で同じ球面・被覆・次数原点での中央比較を示す。[§§3.230–233](papers/sections/ams-mixed-weighted-sign.tex) で外部弦ごとの摂動を訂正。通常の整数 Floer 理論と明記した規約の下、同じ球面・被覆・枝・次数原点で補正前の $s=-1$ を得た。[§§3.241–245](papers/sections/ams-pants-reindex.tex) で番号付き正則被覆を一意化し、独立に選んだ許容グラフ間で trace を保つ完全同位と継続を構成。初期番号と次数の差は内部 twist の冪。全二十一係数で正の球面 twist の積に同定。 | 公表用に cap の符号・正則性と通常の埋め込みの接合を独立に監査。次数付き初期番号を変えたときの継続の合成整合性を鎖で書き、標識付きスタックの比較の降下と照合。 |
| B | [定理3.270](papers/sections/ams-pd-words.tex) は全有限 PD 次数の語による平行移動と高次合成、[定理3.274](papers/sections/ams-pd-crystal.tex) は全素数のコホモロジー上の収束と結晶比較。[定理3.300](papers/sections/ams-oc-words.tex) は通常の OC・対・因子作用と十二標識から局所化上の水平な負巡回比較を全二十四列で構成。未補正の計数との一致は [定理3.305](papers/sections/ams-oc-surface.tex) の曲面経由のほか、[定理3.324](papers/sections/ams-oc-sublevel.tex) で準位集合に適合する通常の Morse 出力で得る。通常の円板の解析と向き、因子作用、巡回の対を仮定する。[§3.95](papers/sections/ams-oc-insertion.tex) の整数の挿入ホモトピー、[§3.96](papers/sections/ams-oc-all-extension.tex) の同じ積での継続、[§3.97](papers/sections/ams-oc-all-crossing.tex) の頂点と出力合流を経て、[定理3.348](papers/sections/ams-oc-five.tex) は通常の擬同型・対と通常の円板の解析・向きから接続と巡回の対の両方を導く。[§3.110](papers/sections/ams-mixed-higher.tex) で高次関手の接続ホモトピー、[§3.111](papers/sections/ams-oc-doubling.tex) で積を変える一出力の二重化を構成。[命題3.379](papers/sections/ams-oc-transport.tex) で水平等長写像の差を二定数に帰着し、[定理3.382](papers/sections/ams-oc-detector.tex) で指定した幾何的継続を十個の単位と一つの積分で判定。[§§3.127–128](papers/sections/ams-mixed-simplices.tex) は一導分での合成と逆、[§§3.129–130](papers/sections/ams-oc-neck.tex) は内部節点での照合と一出力の多重比較を扱う。[定理3.423・系3.424](papers/sections/ams-flat-lift.tex) は全方向の一次項を固定した負巡回の平坦な超接続、[定理3.425](papers/sections/ams-absolute-rees.tex) は普遍平滑族で全基底形式を含む絶対 de Rham との比較。[定理3.435・例3.437](papers/sections/ams-flat-diagrams.tex) は全方向で二段の指定値を同時に延ばせる条件と、抽象的な反例。[§§3.141–142](papers/sections/ams-flat-pair-bar.tex) で積と対の高次の式を得た。[定理3.446・系3.447](papers/sections/ams-absolute-cup.tex) は絶対杯積の差を二で消える原始三重テンソルの二形式に絞り、滑らかな相対曲線基底では整数上で消す。[定理3.482–483・系3.484–486](papers/sections/ams-cup-hasse.tex) は普遍的な差の位数がちょうど二と示す。標数二で全方向を残した Higgs 特殊化の障害は Hasse 係数であり、通常点では二方向に限っても比較の取り替えで除けない。[定理3.487–系3.492](papers/sections/ams-absolute-koszul.tex) は高次比較を有限段にし、滑らかなアフィン相対曲線では整係数、滑らかなアフィン基底の相対次元二までは二を逆転すると全段を構成。[定理3.513](papers/sections/ams-higgs-family.tex) は非被約基底を含めて Higgs 特殊化の差を決定。[定理3.514・命題3.515](papers/sections/ams-higgs-triangular.tex) は Hasse 係数を使って局所的に厳密に結合的な積を構成し、三を逆転したとき二方向で三入力まで比較。[定理3.516](papers/sections/ams-higgs-commutativity.tex) は導来圏内で積を保つ厳密可換模型の存在を法二の Hasse 係数の消滅で特徴付ける。[定理3.523](papers/sections/ams-higgs-four.tex) は u=0、全方向の基底二形式までの補正積から整数上で全入力を比較。[定理3.524・3.526](papers/sections/ams-higgs-shuffle.tex) は十方向で全形式を残す三入力の障害を法三の直線に帰着。[定理3.545](papers/sections/ams-higgs-third-hasse.tex) で $o_3(I)=H_3[z]$。[定理3.551](papers/sections/ams-higgs-third-model.tex) は二・三入力を補正し、整数上で全恒等式を満たす始域と三入力までの比較を構成。[系3.555](papers/sections/ams-higgs-cyclic-four.tex) で十方向・三形式までの全入力比較は法二の一つの障害に帰着。[定理3.577](papers/sections/ams-higgs-four-model.tex) で三入力の代表を選び全入力に延長。[定理3.582](papers/sections/ams-higgs-four-scalar.tex) で元の代表の障害は $\epsilon H_2^2$。[定理3.592](papers/sections/ams-higgs-all-forms.tex) は $u=0$ の全形式で三入力までを指定し、四形式以上の補正を用いて十二入力までの積で比較。[命題3.593](papers/sections/ams-higgs-four-term.tex) に四入力の式。[系3.598](papers/sections/ams-rees-diagonal.tex) は法 $u$ で消え法 $u^2$ で位数二の例。[定理3.602](papers/sections/ams-rees-transfer.tex) は積の補正を許し幾何側から負巡回変数の全次数へ移送。[球面の格子](papers/sections/ams-sphere-lattice.tex) と [八項の式](papers/sections/ams-higgs-four-eight.tex) から [定理3.618・系3.619](papers/sections/ams-sphere-epsilon.tex) で $\epsilon=0$。$u=0$ では Hasse 補正後の二・三入力を保ち全形式で全入力に延長できる。補題3.597 の対称性の推論を訂正。[定理3.620–系3.622](papers/sections/ams-rees-two-directions.tex) は標数二の Hasse 零点も通る二変数で法 $u^2$ の非消滅を示す。[定理3.645](papers/sections/ams-rees-surface-criterion.tex) は標数二の Hasse 零上の指定二方向で、単位・積を保つ法 $u^2$ の厳密可換化を曲率の二係数で判定。[定理3.648–系3.651](papers/sections/ams-sphere-four-residual.tex) は法 $u$ の四形式で正規化後の原始四入力の位数が四を割り、指定した混標数の族で四に達することを示す。 | 五文字の位数四の成分を標構・双曲基底と三入力の変更下で追跡し、Fukaya 演算からの検出式を求める。正の $u$ 次数の補正と対、六入力への影響を計算。 |
| C | 十二標識の整射影、対と接続、[定理3.221](papers/sections/ams-direct-tube.tex) の Betti 格子と単周に加え、[定理3.285](papers/sections/ams-cyclotomic.tex) で三つの TC 群から原始 p 進格子を取り出し、[§3.85](papers/sections/ams-cyclotomic-pairing.tex) で評価対を同定。[§3.89](papers/sections/ams-tate-words.tex) で固定格子の巡回像を構造定数の微分で求めた。[定理3.352](papers/sections/ams-tate-scale.tex) は原始射影を比較する周期変数を全桁で規格化。[系3.383](papers/sections/ams-oc-detector.tex) は族の自己同値の混合複体上の像を決定。直交群が作用するのは A の M 直交補で B の標識側。[系3.424](papers/sections/ams-flat-lift.tex) は全基底形式を含む複体で水平な原始冪等元を構成。[定理3.429・系3.430](papers/sections/ams-grid-fibres.tex) は番号のない十二対象の幾何ファイバーの二項積から標識と CY 直線を復元し、大域的な係数表示への Pic の障害も決定。[定理3.443](papers/sections/ams-flat-pair.tex) の積の保存の判定には単位像八個が最小。[系3.475](papers/sections/ams-boundary-ring.tex) は特異点をまたいで境界の十二類を K 群の直和因子として決定。[定理3.535・3.538](papers/sections/ams-categorical-cox.tex) は標識格子の Cox 環を十二標識から作り、任意の有限次数集合を平行移動後に全通常 Hom の図式として実現。[定理3.573](papers/sections/ams-cox-lines.tex) は十曲線の直線束化と構造層ツイストから原始射影を整数上で復元。[定理3.576](papers/sections/ams-cox-fibres.tex) は幾何点で指定の十二直線束を実現する族を分類。[命題3.590](papers/sections/ams-cox-triple.tex) は三叉点から全標数で三入力の非消滅を示す。[定理3.591](papers/sections/ams-cox-recognition.tex) は幾何点での同値を有限個の錐と合成の判定に置換。[§3.225](papers/sections/ams-cox-betti.tex) では一つの自己同値で原始射影を計算。複素十三係数族の十二周回で全単周像を生成し、水平切断と対から整格子を回収。[§§3.235–236](papers/sections/ams-node-kernel.tex) で原始根の反射は滑らかな複素ファイバーの自己同値では実現不能。一方で節点の二つの同時解消間に標識を保つ核を構成し、整単周を計算。[定理3.660](papers/sections/ams-pants-twist-order.tex) は内部 twist と $w$ 倍を十二標識で表す。[§§3.248–250](papers/sections/ams-root-arrangement.tex) は一つの内部 A 型点で順序付き根の交換を核で実現。 | 消滅球面での位相と向きを固定し、隣接交換の核に対応する Fukaya 関手と鎖上の braid 関係を求める。 |
| D | [定理3.252](papers/sections/ams-height-rank.tex) の階数計算から [定理3.276](papers/sections/ams-height-local.tex) の超特異点の完備局所方程式へ進み、六本で全 p 倍係数のイデアルを得た。標数2に超特異点はなく、[§3.84](papers/sections/ams-supersingular-special.tex) の同時持上げでは標数7の Artin 不変量5の例で横断長16・2・1。[定理3.334](papers/sections/ams-artin-fitting.tex) は Artin 不変量の閉条件に Fitting 構造を使い、枝数と生成点の長さを計算。同じ標数7の例で指定なしの長さ13。[定理3.359–360](papers/sections/ams-radical-modules.tex) は σ≥3 で六球面加群により非被約超特異部分を復元し、全 σ で飽和公式を与える。[定理3.363](papers/sections/ams-module-jets.tex) は加群模型の指定の下で有限次数を A∞ 演算から計算。[§§3.116–117](papers/sections/ams-section-modules.tex) は有限体上の指定極小模型から球面加群を構成。方程式経由の変形側は入力数86で足りる。[定理3.390・系3.391](papers/sections/ams-three-sections.tex) は標数3で一成分と六切断の接触次数を決定。[定理3.400](papers/sections/ams-hasse-arity.tex) は全係数側の標構付き Hasse 係数に必要十分な入力数を全素数で決定。[定理3.401](papers/sections/ams-hasse-square.tex) は標数2で四球面の四入力積十二項から直接読む式。[定理3.448](papers/sections/ams-hasse-support.tex) は標数3の六入力の直接式と、標数2・3で入力数を2p以下にしたときの全ての最小部分集合を与える。[定理3.451](papers/sections/ams-mf-jets.tex) は標数3の六行列で十三曲線の最初の障害または28次までを再現。[系3.484](papers/sections/ams-cup-hasse.tex) で球面の四入力から標数二の絶対杯積の障害を検出し、[定理3.495](papers/sections/ams-mf-signed.tex) で標数三の行列の符号と三次までを決定した。[定理3.517](papers/sections/ams-cup-restriction.tex) により標数二の通常点では残した方向の像が全等方のときに限り補正前の差が消える。双対数環では四入力から冪零の障害を検出。[§§3.176–178](papers/sections/ams-cup-minor-derivative.tex) は非被約な方向と混標数の精度を扱う。[定理3.527](papers/sections/ams-hasse-eight.tex) は標数二の Hasse 零上で第二係数に八入力が必要十分であることを示し、六球面からの直接式を与える。[定理3.562](papers/sections/ams-hasse-sixteen.tex) は $U=V=0$ 上の第三係数に十六入力が必要十分と示す。法三の三入力障害は六球面で計算でき、[定理3.549](papers/sections/ams-higgs-third-jets.tex) は非被約な方向でも判定。[定理3.587](papers/sections/ams-hasse-eighteen.tex) は法三で $H_3=0$ のとき $V_3=-a^2-c$ を与える。最大入力数十八が必要十分。[定理3.608](papers/sections/ams-hasse-kappa.tex) で $\kappa=1$。極小の台は八頂点43個で [標数五の十入力](papers/sections/ams-hasse-five.tex) と共通。[定理3.599](papers/sections/ams-frobenius-jet.tex) は全素数で対・接続・標構と Hasse の二階までの変形から de Rham Frobenius を計算。[定理3.633・系3.636](papers/sections/ams-hasse-fortysix.tex) は標数三で第三係数に四十六入力が必要十分と示す。除けるのは四隅の一頂点まで。高さ四以上の特異部分は被約で Artin 不変量三の幾何点を与える。[定理3.643](papers/sections/ams-curvature-height.tex) は全素数で普遍接続の曲率行列から逐次零点上の全高さ係数と微分を算出。[定理3.661](papers/sections/ams-hasse-split.tex) で分裂を取り直して標数三の四定数を決定。[定理3.663](papers/sections/ams-hasse-second.tex) は第二係数の最大入力数を全素数で86以下とし、多くの素数で最小性を示す。 | 残る127以上の素数の下界を判定し、標数二の十六入力を検出する小さい台を探す。接続行列に必要な入力数を直接評価。 |
| E | [定理3.265](papers/sections/ams-crystalline-frobenius.tex) の幾何的行列、[§3.75](papers/sections/ams-nygaard.tex) の相対 Nygaard、[§3.76](papers/sections/ams-cyclotomic.tex) の標数 p の完全環上の絶対 TC⁻・TP と cyclotomic 分解。次数 −2 で整結晶作用、残余円周の n 段で法 pⁿ の出力を得る。[系3.327](papers/sections/ams-tate-words.tex) の法 p の相対鎖の演算は完全化前に降下。[§3.90](papers/sections/ams-tate-lift.tex) で Witt 持上げから円周同変射を作り、[系3.330とその後](papers/sections/ams-tate-all.tex) で全ての有限 p 冪位数の Tate 構成と対を比較。[§3.100](papers/sections/ams-tate-scale.tex) は全素数で d=1。[定理3.355](papers/sections/ams-tate-pv.tex) と [系3.357](papers/sections/ams-tate-dr.tex) は奇素数の完全体上の指定 K3 で二つの自然比較とホモトピー圏で照合。[定理3.384・系3.385–386](papers/sections/ams-tate-descent.tex) は非完全な閉変数基底の二つの非分裂拡大と完全化への制限像を計算。第一の十成分を対数微分で検出。[定理3.414・系3.415](papers/sections/ams-tate-kummer.tex) は中間基底の変更後に TC₁ の Kummer 類と同定し、選択の曖昧さを検出。[定理3.416](papers/sections/ams-tate-finite-image.tex) は TP と TC⁻ の偶数次の制限像を全ての法 pⁿ で決定。[定理3.457](papers/sections/ams-tate-second.tex) で二つの連結射を Kummer 類で同時に記述。[定理3.460](papers/sections/ams-tate-primitive-tc.tex) は標数 p の非完全な閉変数基底の原始 TC を全次数で記述。[定理3.497–500](papers/sections/ams-tate-obstruction-full.tex) は標数二の対の障害群全体、有限エタール局所での消滅、反復体による判定と整係数の核を与える。[定理3.601](papers/sections/ams-frobenius-jet.tex) は普遍係数の $p$ 進完備化で任意の Frobenius 持上げに対する原始結晶の整除と逆 Cartier の比較。[命題3.611の後](papers/sections/ams-cox-betti.tex) に完全な標数 $p$ 基底の cyclotomic 射影。 | 元の閉変数基底の対の障害を反復体に移して計算する。結晶側の整除と混標数の Nygaard の比較では $\mathrm{can}$ の逆の定義域を検査。 |
| F | [定理3.224・3.228](papers/sections/ams-flat-fourier.tex) で周期と十変数の整数 Fourier 展開を同定。GHHPS v3 (1–3) は先頭符号を揃えて逆代入。[定理3.261](papers/sections/ams-siegel.tex) で原始平面の Siegel 作用素と普遍楕円制限を同定。[§3.106](papers/sections/ams-carry-slope.tex) は一般配置の切断を整にする最小冪に対し、閉路の平均重みから分数の傾きと周期項を検出する。[定理3.392](papers/sections/ams-rational-slopes.tex) は固定素数で任意の真分数の傾きを実現。[定理3.393・系3.395](papers/sections/ams-singleton-decision.tex) は二つの一文字ブロックの有限判定と、一般の推定値との隔たりを示す。[定理3.419–系3.422](papers/sections/ams-line-power.tex) は一次元の任意のブロック分けで有理関数の最小冪を有限判定。[定理3.462](papers/sections/ams-singleton-rays.tex) は一文字ブロックだけなら任意次元で特別な変数の最小整冪を原始射線で判定。[定理3.464](papers/sections/ams-singleton-limits.tex) は同じ配置で任意の対数の傾きを零か一に限定。[定理3.501–系3.502](papers/sections/ams-singleton-walls.tex) で非単体的な関係錐でも全て一文字の場合の特別な変数の任意の積を有限判定。[定理3.508](papers/sections/ams-line-blocks.tex) で直線上の連続列に拡張。[定理3.541・系3.542–543](papers/sections/ams-true-blocks.tex) は比を含む真の補正にも拡張。差分の共通次数を η に訂正し、閾値の定数に反映。[定理11.56–命題11.59](papers/sections/ams-so-ordinary.tex) で SO の法四障害の消滅と重み300の非零の差、閉変数での混合切断を得た。[命題11.62](papers/sections/ams-so-288.tex) で $\bar U^9g_{252}$ の持上げを構成。[命題11.66–67](papers/sections/ams-so-284.tex) は284以上の全偶数重みで非零の差と、平方根を Hasse の二乗だけでは生成できない重み28の例を与える。[定理11.68–70・命題11.71](papers/sections/ams-so-stabilizers.tex) で全係数上の向き被覆を正規化し、重み252の持上げの障害が全幾何点の安定化群への制限で消えると示す。[§§11.22–24](papers/sections/ams-so-norm-support.tex) は有限平坦な二つの切断を用い、SO の導手の支持を判別式上の次元五以下に限定。 | この支持で重み252の大域的な持上げと最初の欠損（252以上284以下）を調べる。系3.256 の直接計数、境界への延長、Tang 草稿との重複を除いた公表単位を検討。 |
| G | [定理3.262](papers/sections/ams-siegel.tex) は二つの Fourier–Jacobi 係数を支持と反射から復元。[定理3.267](papers/sections/ams-special.tex) は局所枝の方程式を形式 Brauer 群の乗法で与え、球面対象の加群演算で持上げを検出する。[§3.91](papers/sections/ams-special-excess.tex) は同時持上げの局所 Koszul ホモロジーを計算。障害の独立な枝で過剰法束の重みと整交叉類の消去整数を得た。[命題3.358](papers/sections/ams-small-excess.tex) で標数3・7の精密交叉類の支持と消滅範囲を決め、[§3.104](papers/sections/ams-branch-rank.tex) で指定枝に必要な加群数を評価。[定理3.381](papers/sections/ams-root-twists.tex) は指定十二球面から全ての根を領域内部で実現し、幾何と圏の同じ語の作用を照合。[定理3.417・命題3.418](papers/sections/ams-section-mf.tex) は標数3の球面加群に十八組の行列を与え、一つの二次障害を計算。[定理3.454](papers/sections/ams-mf-conormal.tex) で標数3の一例の根基類全体の一次障害を有限体の三乗の反復で表示。[定理3.495–496](papers/sections/ams-partial-radical.tex) は標数三で共通符号を決定し、奇標数で独立な根基類の部分交叉を計算。[定理11.61](papers/sections/ams-so-critical-two.tex) は標数二で被約判別因子の絶対既約性と臨界点環の導分による正規化を与える。[定理11.63–64](papers/sections/ams-so-normalization.tex) で正規化の加群表示、特異軌跡と非 Cohen–Macaulay 部分、Hasse 零への制限を計算。[命題3.637・定理3.638](papers/sections/ams-node-kernel.tex) で一節点での球面対象の持上げ因子を全剰余標数で $\tau_{252}$ の零因子と同定。[定理11.69](papers/sections/ams-so-orientation-conductors.tex) で接錐の退化と第二の臨界点を導手から分離。[§§3.248–250](papers/sections/ams-root-arrangement.tex) は全標数で一つの内部 A 型点の階数を十以下とし、標数三で十を実現。順序付き根の差で球面対象の同時持上げと交叉の過剰を計算。 | 複数の特異点を持つ場合の符号と貼合せ、直交 Shimura 模型への写像、根以外の special cycles と Borcherds 指数を調べる。 |

**公表単位を分ける。** [独立短稿](papers/mirror-map-integrality.tex) は [§§3.58–3.62](papers/sections/ams-ct-integral.tex)、[§§3.78–3.79](papers/sections/ams-denominator.tex)、[§3.86](papers/sections/ams-carry-graph.tex)、[§3.93](papers/sections/ams-carry-finite.tex)、[§3.94](papers/sections/ams-carry-window.tex)、[§§3.106–107](papers/sections/ams-carry-half.tex)、[§§3.119–120](papers/sections/ams-rational-slopes.tex)、[§3.134](papers/sections/ams-line-power.tex)、[§§3.150–151](papers/sections/ams-singleton-rays.tex)、[§§3.168–170](papers/sections/ams-singleton-walls.tex)、[§3.185](papers/sections/ams-true-blocks.tex) の証明を共有する。Bleau–Sheridan A(1)・B、Adolphson–Sperber 6.3 の証明、A(2) の成立範囲と一般の反例を提示。さらに内部格子点ごとの判定を用い、一成分の非整性を十分大きい全素数へ伝える。特別な変数の符号を原典と照合した。全特別変数による指数 −1 と Fano 条件の特徴付け、最初の非整次数・分母の増大を加えた。桁上がりのグラフで固定素数での全対数に関する整性を有限判定し、個々の対数での最初の非整次数を表示した。全閉路の重みが非負なら個々の有理関数でも整性と最小の正整数冪が有限決定できる。固定素数での Lucas 合同との相違を次元の閾値で示した。負閉路を許す有限精度の検査と全ての有理数の傾き（零と一の間）の厳密例を得た。一次元、全て一文字、または各ブロックが直線上の連続列なら傾きは零と一に限られる。Tang との重複は下の「公表と補助課題」を参照。次は全例での停止判定と、独立した短稿の追加結果の査読を進める。短稿に HMS と GS の入力は要らない。A–G の達成基準は維持する。

## 第一目標：整数上の標識付きモジュライ比較

### 達成基準と現在の射程

対象と射を独立に定義した圏側の古典的モジュライスタックと、全 $H_{30}$ 豊富標識付き K3 スタックの同値を全スキームの fppf site 上で証明した。全可換環への拡張は圏側では普遍係数の局所化の随伴を移し、幾何側では有限型のアトラスから降ろす。第二目標の完備モノイド環とその局所化は Noether なのでこの比較定理を適用できる。

[§§3.152–154](papers/sections/ams-singular-marked.tex) ではさらに proper 圏全体に幾何的標的を与えた。幾何学的ファイバーが整な Gorenstein 曲面で標準束自明、構造層の一次コホモロジー零、$H_{30}$ 豊富な $M$ 標識を持つ固有平坦有限表示族を使う。十曲線と極の二つの次数で切断環を直接復元する。内部の孤立超曲面特異点は解消せずに残す。

- K3 側では $M=U\oplus E_8(-1)$、$H_n=nO+(2n+1)F-\rho$（$n\ge30$）を用いる。任意の $H_{30}$ 豊富標識から十境界曲線・切断付き種数一束・指定ファイバー以外の整性が従う。quasi-elliptic なら Euler 公式が $24=12$ を与えるため除外される。Tate の $II^*$ 正規形を $\mathcal O(4),\mathcal O(2),\mathcal O(6)$ の有限 jet で大域化し、係数次数 $(1,2,3,4,7)$ と七次先頭係数の非零性を得る。根抽出なしの正規化と極小正則模型の一意性により全幾何学的点を復元した。既存の全整数上の開埋込みと合わせて全基底の同値を得る。追加 RDP の解消では $H_n$ が豊富でない例があり、これは今回の標的に含まれない。
- 圏側では十二対象・冪等元・単位・次数零の矩形道代数 $B$ を標識する。proper/right CY 双対性が binary 代数を $B\oplus B^\vee[-2]$ と同定し、最小模型・arity ごとの正規化・実 MF 複体への有限摂動移送が、内在的な全対象を係数族として実現する。係数族の像を定義として本質的全射性を自明化していない。十二標識からの全正列と全 Morita 射の復元により、対象・射・降下を含む同値を得た。
- CY 標構を固定した proper 圏の商は $[S/G]$、CY 直線版は $[S/(G\rtimes\mathbf G_m)]$ であり、smooth 部分は $S_{\rm sm}$ への制限である。標構忘却の正方形は $2$-cartesian。幾何側の Hodge 標構とも一致し、原始類を固定する射は復元スカラー $t=1$ に対応する。商によって全整数上滑らかな有限型 Artin スタックを得る。非 Noether 基底上の重み付きスタックとの直接の Perf 比較には依存しない。
- 中央 Artin 形式比較、非形式の古典的スタック比較、非切断の導来変形問題を区別する。$E_{12}$ 中心は $F_{504}=0$ にある。非形式化では任意形式級数を評価せず、各 cohomological degree の有限補助重みと各 arity の有限計算を用いる。自由な $HH^3$ 方向と、strictly cyclic な整数最小模型の問題は残る。

### 次の研究課題

**現在は A の整族 HMS 公表前監査と B の整数 Hodge 実現を優先する。** [整族 HMS](papers/sections/ams-novikov.tex) と [周期規格化・共通基底](papers/sections/ams-novikov-period.tex) に加え、[中央の次数付き lift と比較の剛性](papers/sections/ams-marked-continuation.tex)、[錐をまたぐ同時構成](papers/sections/ams-cone-descent.tex)、[幾何データの移送](papers/sections/ams-geometric-transport.tex)、[原始標構を保つ整族同値](papers/sections/ams-framed-integral-hms.tex#L297) を参照する。一次資料に基づく継続の仮定、向きと標識の比較、先行性を監査する。第一目標の公表前監査も継続する。

| 課題 | 現在の到達点 | 残る終了条件 |
| --- | --- | --- |
| M1 | 十二 $B$ 標識の内在的定義、全正列の構成、CY による binary 積の決定、proper 圏の全対象分類 | 全基底の古典的スタックで完了。単一の大域表示には系3.430に注意 |
| M2 | 豊富標識からの境界復元、quasi-elliptic 除外、全標数の正規形、全幾何学的点の実現、全整数上の幾何的同値 | 全基底で完了。別 chamber・nef 標識への拡張は別問題 |
| M3 | 十二標識付き全 Morita 射の座標復元、核の消滅、CY スカラー、一意な二同型と fppf 降下 | 全基底の古典的同値では完了。保存 homotopy を追加する高次モジュライは含めない |
| M4 | 各 cohomological degree の有限摂動移送、全可換環上の arity 正規形、任意基底の内在的スタック同値、smoothness と $F_{504}$ の同値 | 古典的非形式比較は完了。非切断の derived moduli は別途 |
| M5 | 内部特異点を残す全係数の proper 標識比較と任意基底の Perf 比較 | 定理3.466・3.473。平滑部分には二通りの証明がある。別の豊富錐・追加解消は含めない |
| M6 | 十曲線の全多重次数での切断環、基底変更、次数保存同型 | 定理3.509 と系3.510–511。標識格子に限定。標数零の特異中心は注意3.512で Hausen–Süß と照合 |
| M7 | 十二標識からの Cox 成分の圏内実現 | §§3.183–184。平行移動後の通常 Hom。対象を直線束と仮定しない |
| M8 | 順序のない十二直線束による生成と商の比較 | §§3.198–201、3.212–214。二項積だけの判定には反例。生成性の下で有限個の錐と合成による判定 |

四十三の最小性は「連続する切断加群の通常 Hom と合成だけ」に限る。全圏の Morita 同値では四十二対象から Koszul 立方体で全 twist へ延長できるが、四十二の最小性は未主張である。十二標識からの列の構成には全圏の評価写像と有限 fiber を使う。特異中心の $\alpha_7$・標数 $2,3$ の慣性と、平滑 wild 部分の étale $C_7$ を区別する。全係数の proper 圏スタックと平滑 K3 部分を分け、全係数スタックから DM への Hodge 保存射にある $385$ の指標障害を消したとしない。

## 第二目標：整数係数の族としての HMS

第一目標の比較を用い、実際の relative Fukaya 圏と $\operatorname{Perf}(Y_{\Psi(q)})$ を、原始 CY 類・指定標識・基底変換を保つ族として比較する。B 側の MF/stack/解消間の Morita 同値と、A–B の HMS を区別する。

原稿に証明がある範囲は次の通り。選んだ相対模型は補集合で完全なコンパクト brane と正の bounding cochain の全体を使う。十二標識は指定 lift の perfect 包絡に構成する。

| 課題 | 到達した範囲 | 本文 |
| --- | --- | --- |
| H1 | 一変数の高さ (11,7,11,8,2,1,1,2,4,7,6,6,9) と同錐内の多変数。Z[[q₁,…,qᵣ]] 上で非曲率化後に積を逆転。十方向の指数行列の行列式は1 | `ex:ams-ten-rays`, `prop:ams-novikov-subcategory` |
| H2 | 両端の原始元で OC 単位を回収し、各 Yoneda 加群を有限 bar 加群の直和因子にする。OC は全次数で擬同型 | `prop:ams-novikov-unit`, `cor:ams-novikov-oc`, `lem:ams-integral-bar-generation` |
| H3 | 指定した相対圏全体の perfect 包絡と Perf(Y) の族同値。右 CY は積分 OC の一意な円周不変 lift。補正前の Hodge 標構は ±Ω/τ_GP（定理3.632 の規約では負） | `thm:ams-integral-family-hms`, `prop:ams-novikov-cy-normalization` |
| H4 | 同一領域で標数 2,3 も含む。F504 の初期形は十単項式の積の二乗。既存標識の導来基底変換と正の完備係数変更に両立 | `prop:ams-all-prime-smooth`, `cor:ams-novikov-leading` |
| H5 | 固定した鏡写像と幾何データに対する完備モノイド環の平滑開集合全体。F504 の逆転が三頂点の逆転も与え、上の正の多変数族を共通の同値から得る | `thm:ams-monoid-hms` |
| H6 | 中央で二十一の次数付き lift が対応すれば正規化十係数が一致し、十二標識を復元できる。関手は恒等または楕円反転に限られ、trace を揃えた同定は三重交叉でも整合する | `thm:ams-lift-rigidity`、`thm:ams-independent-comparisons`、`cor:ams-trace-cocycle` |
| H7 | 連続二十二の中央ラベルを保つ継続では四次積から反転を排除。異なる積分 trace の相対符号を中央の第一対象で判定 | `lem:ams-quartic-orientation`、`thm:ams-full-lift-continuation`、`cor:ams-central-trace-test`、`cor:ams-twenty-two-lifts` |
| H8 | 全単項式の局所化と判別式開集合の一致。有限個の MPCS 細分で一つの比較を選べる。二つの四角形を経る具体例 | `thm:ams-full-monomial-open`、`cor:ams-finite-cones`、`ex:ams-two-quadrilaterals` |
| H9 | 固定した対・錐・次数での PS の二重化と局所 Moser 移送は中央の対象の同型類上で道に依存しない。両端で四十二の共通の次数付き球面を使えば補助因子や相対 Kähler 形式を変えても H7 が適用できる | `lem:ams-central-geometric-transport`、`thm:ams-common-spheres` |
| H10 | 順序付き定数項が整数上で周期の直和因子を与える。完全 Tate 分解と Čech 連結写像で第一対象の符号を指定。共通の球面を使う幾何的継続は同じ規約で積分 trace を保つ | `prop:ams-integral-period-summand`、`lem:ams-tate-cech-sign`、`lem:ams-central-cap` |
| H11 | 積分 trace を固定し、必要なときだけ楕円反転を後置して Ω/τ_GP に一致する原始標構付き同値。正の係数変更と標識付きの貼り合わせを含む | `thm:ams-framed-integral-hms`、式 (3.66) |

**到達判定**。指定した相対圏と全単項式の局所化上では、標識、相対生成性、原始 CY 類、基底変換を備えた整族 HMS の証明を原稿に統合した。補正の選択は整数上で行う。標数二では trace だけで反転を検出できない。

**次の公表前監査**では、上記 A に加え、Sheridan v1 の Definition 4.11 と直前の記述の違い、相対類零での cap の端の符号と正則性を再点検する。定理3.632 の検証に、命題3.349 の二十四項と一つの cap を同じ基底で計数する別法も使える。比較関手の一次成分を別に求めず、法3の値で判定できる。独立な正則被覆からの比較には定理3.652–3.656 の初期番号と次数の条件を課す。

GHHPS Theorem C は標数 7 を既に含む。今回の族比較に使うのは同論文の Proposition 3.5 と §3.4 の指定部分圏、PS の相対圏、Sheridan の整数 Cardy ホモトピーと Ganatra–Sheridan の対・接続である。全形式中心、非切断 derived moduli、拡大した絶対 Fukaya 圏、大域的な全整数 VSHS・cyclotomic Frobenius を結論に含めない。原始 Betti 格子の比較は定理3.221 の領域で得た。

## 利用する現行成果と証明の所在

以下は現行原稿に証明がある入力であり、この方針改訂による全証明の再検証を意味しない。有限検算・組版・保存の実行状態は `README.md` を正本とする。e14/k3-modular の未公表成果には依存しない。

| 入力 | 本文の再開先 | 使用時の限界 |
| --- | --- | --- |
| 自然接比較と全 Artin homotopy groupoid 同値 | `thm:ams-natural-tangent-isomorphism`、`thm:ams-artin-groupoid-equivalence`、`thm:ams-scaled-artin-groupoid` | 中央形式近傍、指定積・単位・冪等元・homotopy 商。非形式化は次行の独立した arity 論証を用いる |
| 全係数の実 MF 移送・大域最小正規形 | `lem:marked-degreewise-polynomial-transfer`、`thm:marked-global-minimal-normal-form` | 全可換環。各次数・各 arity ごとの有限性であり、一様有限 arity や任意形式級数の評価は主張しない |
| 内在的 proper/smooth 圏の全対象分類 | `prop:marked-intrinsic-proper-realization`、`lem:marked-categorical-smooth-discriminant`、`thm:marked-intrinsic-moduli-equivalence` | Noether fppf site、原始 right CY 類全体と十二 $B$ 標識を保存。strict cyclic 模型や derived moduli の比較ではない |
| 古典的標識比較の全基底への拡張 | 定理3.428–3.429、系3.430–431 | 普遍双加群の随伴から全 Morita 射を比較。球面のファイバー判定で生成性も局所化できるのは平滑な場合 |
| 全 Noether 基底・全21係数の Perf window と境界 McKay | `thm:ams-relative-perfect-window`、`thm:ams-boundary-resolution-morita` | 内部特異点は解消しない。全特異圏・全 Dbcoh の同値ではない |
| 原始 CY 類・平滑開集合 | `thm:ams-integral-right-cy`、`cor:ams-mckay-cyclic-preservation`、`thm:boundary-smooth-left-cy`、`cor:critical-discriminant-504` | $D(F_{504})$ 上で left/right、全係数では right。指定類の基底変換と全 negative-cyclic 複体の基底変換を区別 |
| 全標数の標識付き K3 復元・モジュライ同値 | `lem:marked-no-quasi-elliptic`、`lem:marked-global-tate-normal-form`、`thm:marked-k3-geometric-surjectivity`、`cor:marked-k3-integral-equivalence` | $H_{30}$ 豊富な固定標識、Noether fppf site、全整数。点での復元を既存の開埋込みと組み合わせ、非被約・混標数基底も含む |
| 有限窓の座標復元 | `thm:marked-finite-graded-reconstruction`、`cor:marked-finite-categorical-reconstruction`、`prop:marked-window-length-sharp` | 通常 Hom と全圏同値を区別。43 の下限は連続通常 Hom 窓についてのみ |
| 十二標識からの全正列 | `lem:marked-twelve-hom-all-bases`、`thm:marked-twelve-flag-reconstruction` | 全係数・Noether 基底。内在的列の構成と全対象分類は別の論証で結ぶ |
| 全 Morita 射の復元・CY 比較 | `thm:marked-twelve-morita-full-faithfulness`、`thm:marked-finite-morita-rigidity`、`cor:marked-morita-cy-scalar` | 全圏・全 twist の高次情報を用いる。43 通常 Hom 最小性、42 Morita 十分性、十二標識を区別 |
| 既存の整周期比較 | `thm:weierstrass-marked-open`、`thm:integral-ten-dimensional-period` | 旧 $\mathscr W_D$ 上の周期比較と、全 $D(F_{504})$ の K3 モジュライへの開埋込みを区別。Shimura 側の射程を自動的に拡張しない |
| 整 Hodge/Fourier 環、wild 欠損、A6 応用 | 主稿§7–11、ノートの対応する節 | 全特殊ファイバー切断の比較・SO 重み252の差・一般素数への拡張・最小全表示は未完 |

## 公表と補助課題

**鏡写像短稿の先行性と公表判断。** [Qiyue Tang, aiXiv:2611.00016v2](https://aixiv.online/abs/2611.00016)（v1 2026-11-01、v2 2026-11-17）の本文を確認した。Theorems 1.1, 3.4、Lemma 4.1、§5 は正規化 Cartier の核心、Bleau–Sheridan A(1)・B、A(2)の反例、一ブロックの非負性と重なる。査読済みとは扱わず、著者の優先権を主張しない旨と数学的な重複の存在を区別する。これらだけを本研究固有の新規性とせず、反射的な和での非負性、非Fanoの場合の必要十分条件、有限判定、分母・最小整冪の増大について差分を監査する。Adolphson–Sperber 6.3への明示的適用も、核心定理との依存を明示する。詳細な対照と確認範囲は [研究ノート](01_research_notes.md#鏡写像短稿の先行性と独立な貢献候補)。

第一目標の比較定理、第二目標の整族 HMS は、証明できた成立範囲ごとに公表単位を判断する。主原稿 `papers/e12-arithmetic.tex` に有効な証明を保持し、未完成の目標を完成論文として扱わない。独立稿を作る際は内容を表す名前を付け、役割と正本を README と本方針に明記し、本文を複製しない。

既存の二公表単位「整 K3 Hodge 環・wild 基底変換・導手」と「A6 整不変式・正規化・Buchsbaum 構造・BPGL/BPU 応用」は保持する。新規性・一次文献・証明の監査は継続し、誤りが見つかれば第一・第二目標への依存も更新する。詳細な留保課題はノートの「補助課題の再開先」に置く。全混合環の巨大な最小表示、一般素数の大量列挙、Frobenius の一般理論へ自動的に主課題を切り替えない。

## 一般原則と保存許可

数学的重要性、新規性、理解、応用、正確性、実現可能性を総合して方針を更新する。変更時は現在有効な理由と元目標の解決部分・残存部分を整理し、時系列の作業日誌を蓄積しない。

証明済み、仮定付き、未完成、予想、計算的観察を区別する。仮定・出典・証明の所在を明記し、誤りの依存先も訂正する。原稿の証明、今回の論理点検、計算、形式証明は別々に報告する。公表前に一次資料と先行性を徹底確認する。

方針・ノート・本文と必要な再現資産だけから再開できる現行一式を維持する。有効な証明や再取得困難な着想は保持し、旧版・重複・ログ・キャッシュ・組版中間物を混ぜない。日本語LuaLaTeXで成果の論理順に構成する。

本研究はGitHub管理段階にあり、mainを正本とする。Libraryへの定常的な二重保存・ZIP作成は行わず、push不能時の緊急保存または別途依頼時だけ用いる。通常コミットとmainへのpushは承諾不要、長時間作業は15〜30分ごとに保存。他者の変更を保持しforce push・GitHub Actionsを行わない。PDFはGit追跡しない。既存保存物は明示指示なしに削除しない。

区切りには先に研究資料を保存し、その内容でresearch-hubの到達点・確実性・核心・次の一手・依存・正本・確認日を更新する。他研究と並行変更を保持する。研究保存・組版・計算・hub反映をそれぞれ確認し、未実施事項を明示する。
