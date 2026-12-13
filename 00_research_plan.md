# 現行研究方針

2026-12-14 / v0.66

## 入口・正本・選択した目標

最初に本方針と [AGENTS.md](AGENTS.md) を読む。正本は [uedakazushi/e12-arithmetic](https://github.com/uedakazushi/e12-arithmetic) の main。主原稿 `papers/e12-arithmetic.tex` は十二標識のモジュライ比較である。現在の指定課題は独立稿 [全整数上の直交保型形式と K3 モジュライの wild 還元](papers/integral-orthogonal-forms.tex)。[粗モジュライ稿](papers/categorical-modular-forms.tex) と [HMS 稿](papers/arithmetic-hms.tex) も保持する。各稿は公表判断用の研究草稿・未投稿である。

**現在の到達目標は、全整数の保型形式格子から標数2・7の切断と向き付けの差を説明する一編を仕上げることである。** 全整数の粗空間と Proj の比較を既存到達点とし、原始 determinant 形式、持上げ障害の零化イデアル、標数7の三生成方向と射影化を中心に据える。構造的証明で大きな計算証明書への依存を減らし、全次数の主張と有限検算を分ける。

重み252の持上げ、全特殊ファイバーの Shimura 切断環、全境界周期射、最小生成表示、A–G の追加探索は今回の完成条件にしない。全 proper スタック、半安定直線版、平滑部分、アフィン錐と粗 Proj を区別する。

十二生成対象・次数零の矩形道代数 $B$・次数0,2の有限射影 Hom・非退化な proper/right CY 類で内在的に定義した圏を、全21係数族の商スタックで分類した。CY 標構版は $[S/G]$、直線版は $[S/(G\rtimes\mathbf G_m)]$ と同値であり、圏が smooth である条件はちょうど $F_{504}$ の可逆性である。さらに任意の $H_{30}$ 豊富な原始 $M$ 標識付き K3 を全標数でこの係数族から復元した。主稿では臨界代数から平滑開を直接定義し、保型判別式との同定を使わない。従って [主稿定理9.3](papers/sections/ams-marked-arbitrary.tex) により全スキームの fppf site 上で
\[
\mathscr C_B^{\mathrm{line}}\simeq[S_{\mathrm{sm}}/(G\rtimes\mathbf G_m)]\simeq\mathscr P_{M,H_{30}},\qquad
\mathscr C_B^{\mathrm{fr}}\simeq[S_{\mathrm{sm}}/G]\simeq\mathscr P_{M,H_{30}}^\omega
\]
を得た。比較は全整数上で対象・全 Morita 射・基底変換・降下・原始 CY/Hodge 標構を含み、非被約基底と混標数基底も対象とする。第一目標はこの正確な対象と site について到達基準を満たした。第二目標は独立した HMS 稿に構成した。同稿では全単項式を逆転した明示的な基底を採り、保型判別式との比較を使わず平滑性を証明する。総合研究稿のより広い比較の記述は詳細参照として保持する。

元の整 Hodge 環、wild 基底変換、A6 不変式の有効な成果・証明・計算資産は現行原稿とノートに保持する。全混合環の最小表示、全特殊ファイバー切断環、原始整数 Hodge 実現も残る。今回の同値は $H_{30}$ が豊富な固定標識についてのものであり、任意の chamber、nef にとどまる追加 RDP 解消を含めない。

## 直交保型形式と wild 還元

[独立稿](papers/integral-orthogonal-forms.tex) v0.1 は main `f010613` を起点として、以下をまとめる。

| 内容 | 証明・入力 | 現在の状態 |
| --- | --- | --- |
| 整格子と原始形式 | [wild-integral.tex](papers/sections/wild-integral.tex)：全垂直成分、Gauss 付値、算術 determinant 平方類、2・3の resultant | 幾何入力を伴論文に依存。付値比較・原始化は本文で証明 |
| SO と二指標の差 | [wild-orientation.tex](papers/sections/wild-orientation.tex)：法4合同、trace–norm、Bockstein、ordinary 正規形 | `B_SO/C_char=Ann(κ(g))(-252)`。ordinary で持上げ、欠損非零。κ の大域消滅は未決 |
| 標数7の全重み | [wild-seven.tex](papers/sections/wild-seven.tex)：全根表示、Tate、整 Hermite | `C7/A7=T0(-6)⊕T0(-34)⊕T0(-38)`。第四 Veronese と Proj は一致し、Proj は正規 |
| 一節点の原始因子 | [wild-nodal.tex](papers/sections/wild-nodal.tex)：二次環、混標数2、Artin 基底 | 同時解消の存在・代数化を入力として球面対象の持上げイデアル `(τ252)` を得る |

**公表の中心と停止点。** 既知の複素保型形式環や重み252の Borcherds 積の存在を新規成果とせず、整格子と wild な降下の精密化を主題にする。非 seminormal な標数7のアフィン錐が同じ正規な Proj を持つ点、標数2で持上げ障害の消滅と指標欠損の出現が対応する点を強調する。序論の二定理、全成分の周期入力、Hermite の全次数証明、同時解消入力を著者・専門家の点検に供する。第一欠損重み252や巨大な最小表示の新探索を公表の前提にしない。有限検算・組版・保存は README を正本とする。

## カテゴリー的保型形式と粗モジュライ

[新稿](papers/categorical-modular-forms.tex) v0.1 の主定理は、`R=Λ^G=⊕H⁰(λ_CY^k)=M_geom(Z)=M_Fourier(Z)` と、標構版の粗空間 `Spec R`、半安定直線版の粗空間 `Proj R` である。`R` は正規・平坦・有限表示、`Proj R` は正規・平坦・射影的。平滑な圏の粗空間は `D_+(F504)`。2・3・7を逆転すれば既知の十一重みの射影空間になる。

| 内容 | 証明と依存 | 射程 |
| --- | --- | --- |
| 全整数の粗商 | [modular-quotient.tex](papers/sections/modular-quotient.tex)：中心の有限安定化群、次数付き有限生成、Keel–Mori、収縮のアフィン性、μd 局所商 | 全整数。群の簡約性・有限平坦慣性を仮定しない |
| 圏の切断環 | 新稿第2節と主稿 Theorem 1.1 / Theorem 9.3 | 十二 B 標識・right CY・古典的 fppf スタック |
| 原始 Fourier 整格子 | [modular-fourier.tex](papers/sections/modular-fourier.tex)：全垂直成分、Gauss 付値、原始 cusp frame、全 cusp lift | 2・3を含む。全境界の period map ではない |
| 基底変換の差 | 新稿の重み六の cobar 計算 | 平坦基底変換は可換。標数7で新切断が生じる |

**主張の状態。** 新稿に証明を記した。商の新しい論証と文献の仮定は独立に点検した。圏の全復元と小標数の局所解消には既存 companion の証明を使い、それらの全依存を今回再証明したものではない。本文と整 Fourier 比較で引用する KM Appendix A.5 の仮定を訂正し、SO 有限射を A.6、Hodge 線の比較を自己双対な共通拡大から得る。計算・組版・保存の確認状態は README を正本とする。

**次の一手。** 新稿主定理、粗商の証明、算術入力の正確な射程を著者の公表判断に供する。標数零のカテゴリー的解釈は Lekili–Ueda、複素 Proj は Brieskorn/Looijenga の既知結果として扱う。全整数の粗商と原始 Fourier 格子の差分を公表の中心とし、独立した専門家の点検を残す。

## 算術HMS稿の依存と次の着手

公表用の独立稿は [arithmetic-hms.tex](papers/arithmetic-hms.tex)。主結果は同稿の三つの序論定理であり、総合研究稿の番号をそのまま公表定理の番号として使わない。

| 主張 | 本文・直接の入力 | 射程と確認の要点 |
| --- | --- | --- |
| 全素数の平滑な共通基底 | [幾何と境界入力](papers/sections/arithmetic-hms-geometry.tex)、[直接平滑性](papers/sections/arithmetic-hms-smooth.tex) | $A=\mathbb Z[[\mathrm{NE}]][(\prod r_p)^{-1}]$。pair-support、順序群値の付値、積項の微分で全幾何点を扱う。$F_{504}$ の初期形や保型形式環は不使用。指定開集合の平滑性を示し、平滑部分全体との一致は要求しない |
| 全圏比較と整数上の生成 | [部分圏](papers/sections/arithmetic-hms-category.tex)、[有限 bar 判定](papers/sections/arithmetic-hms-generation.tex)、[全圏と OC](papers/sections/arithmetic-hms-full.tex) | GHHPS Prop. 3.5・§3.4 の固定した形式比較、PS の相対圏、Sheridan の単位・Cardy、GS の対、モジュライ稿 v0.63 の境界/window 比較を使う。原始両端のスカラーから単位を得て、基底環上の有限 bar で生成する |
| 任意の導来基底変更と新対象 | [基底変更](papers/sections/arithmetic-hms-basechange.tex) | 逆双加群の基底変更には Noether 性・平坦性は不要。新しい正の bounding cochain には完備環、有限射影 Hom 模型、収束と同じ鎖ホモトピーを指定する。正の挿入を局所化後に取り直さない |
| 周期による原始 CY 規格化 | [周期](papers/sections/arithmetic-hms-period.tex) | GS Theorem 7.10 の接続比較を外部入力として $\theta_A\leftrightarrow\tau^{-1}\theta_W$ を得る。符号補正は整数上で一度行う。生成性にはこの接続比較を使わない |
| 形式 Brauer 群と原始射影 | [算術的帰結](papers/sections/arithmetic-hms-arithmetic.tex)、共有する [形式群の証明](papers/sections/ams-formal-brauer.tex) | $E(t)=\exp(\ell(t)/\tau)$ の整性を普遍係数で示してから鏡代入。全正標数ファイバーは ordinary。十二標識の Euler 行列から円周同変な原始分裂を得るが、全結晶や cyclotomic Frobenius の比較は主張しない |

**確認状態。** 上の主張には本文の証明がある。今回の重点点検は、直接平滑性の零座標・高階付値、生成性の有限性と係数環、非平坦基底変更、形式群の整性帰納と一次文献の適用条件である。`verify_e12_novikov.py`、`verify_e12_framed_hms.py`、`verify_e12_formal_brauer.py`、`verify_e12_primitive.py` の四本は今回の有限検算を通過した。これは外部解析全体の独立再証明、形式証明、外部査読を意味しない。組版の最終頁数・警告・保存の状態は [README](README.md) で別に報告する。

**HMS 稿の次の着手。** 同稿を著者の公表判断に供する。特に主定理1.1の固定データと相対対象、第3節の解析的入力、第6節の接続比較、companion の引用先を確認する。最終組版・参照と主要四検算は通過済みであり、具体的な欠落が見つかった箇所を絞って修復する。解析的入力の全再構成や他の算術枝を公表準備の完了条件として追加しない。

## 公表主定理からの依存表

番号はこの表では [主稿](papers/e12-arithmetic.tex) のもの。定理1.1 は [定理9.3](papers/sections/ams-marked-arbitrary.tex) と系8.9、標構忘却の比較で閉じる。比較するのは全スキーム上の古典的 fppf スタックである。射は十二個の指定同型と可換な二同型で割る。点の集合や非切断の導来スタックには置き換えない。

| 主張 | 直接の依存と仮定 | 一次資料と確認した箇所 |
| --- | --- | --- |
| 内在的定義と全対象の実現 | §1.1、[7.6–7.10](papers/sections/marked-intrinsic-essential.tex)。十二対象が厚く生成し、次数零の矩形代数を固定。次数零・二の有限射影性と完全な二項トレースから自明拡大を得る | [2.10–2.14](papers/sections/marked-integral-deformations.tex) は Guccione–Guccione Thm. 3.2、Groth–Šťovíček Cor. 5.20、Thm. 7.7 と有限鎖計算。Markl Thm. 5 に相対単位の確認を加える |
| 非完備基底上の正規形 | [7.1–7.4](papers/sections/marked-arity-normal-form.tex)。各次数で有限な収縮、二重数上の座標復元、2.10–2.11 と全射性。重みごとに一つの入力数を直す | 標識付き模型の射を先に復元する。普遍係数への形式級数の代入や、dg 比較と転送共鎖の等号を仮定しない |
| 全 Morita 射の一意復元 | [6.8](papers/sections/marked-twelve-flag.tex) → 6.1 → [6.11](papers/sections/marked-koszul-extension.tex) → [6.14–6.20](papers/sections/marked-morita-rigidity.tex) → 9.1–9.2。負次数消滅で比較同型を持ち上げ、全捻りから関手を決定 | Toën Thm. 7.2(1)、Keller Thms. 4.5–4.6、Hall–Rydh Thm. 2.6。非平坦変更では局所化の随伴を双加群として移す |
| 標構と平滑性 | [3.4–3.10](papers/sections/ams-perfect-window.tex)、[3.14](papers/sections/ams-cyclic-trace.tex)、[4.4–4.16](papers/sections/ams-integral-mckay.tex)、7.9、9.2。境界だけを解消。平滑開は有限臨界代数の台の補集合 | 3.3 の次数付き計算は [切断加群](papers/sections/ams-tangent.tex) で Chen Thm. 2.1 を使用。Toën 8.9–8.11 は平坦な積、Orlov Prop. 3.31 は体上のみ。標構固定は $t=1$、直線版は単元倍の商 |
| 幾何側の全同型と全標数の像 | [5.2](papers/sections/marked-boundary.tex)、[5.5–5.7](papers/sections/marked-k3-moduli.tex)、[8.1–8.9](papers/sections/marked-k3-essential-image.tex)。極の濾過、単模格子、開埋込み、準楕円の排除、切断環、極小式、有限 jet | Rizov 3.1.1, 4.3.3、Deligne 1.1–1.5、Rams–Schütt §5、Liu–Tong Thm. 4.1、Tate §2, §8。対角射を有限型アトラスで降下。豊富性と標識を逐点的に保つ条件は必須 |

**公表判断。** 主定理の上記依存を本文・一次資料で点検し、必要な局所補足を統合した。具体的な先行結果との差、検算の範囲と未実施の確認は [公表監査](01_research_notes.md#公表主稿の証明と先行研究) にまとめた。整数 HMS、保型判別式との同定、十一連続捻りによる判定、平方負六の自然変換は依存に入らない。モジュライ稿は著者による公表判断の対象として保持する。別稿の HMS に必要な境界/window 入力は引用先を明示し、モジュライ比較そのものの結論と HMS の解析的入力を混同しない。

以下の長期計画・研究記録で特記のない番号は [総合研究稿](papers/e12-research-volume.tex) のもの。主稿の定理9.3 と総合研究稿の定理3.428 は同一の証明を共有する。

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

下表の各課題は長期的な参照先である。公表準備中に自動実行する列はない。

Novikov 基底では全単項式を逆転しているので、任意の有限体点や q=0 への特殊化を仮定しない。算術特殊化・整数格子・Frobenius の定義域を最初に確認する。各実現の成立域を下表で区別する。大域的自己鏡映、非切断 derived moduli、Kuga–Satake、K3 のスペクトル理論は A–G を基盤とする探索的な将来課題であり、当面の必須条件ではない。

### 算術的実現の到達点と次の判定

| 課題 | 総合研究稿に収めた到達点 | 将来の再開候補（停止中） |
| --- | --- | --- |
| A | 補題3.132、命題3.147 と補助単位の核を訂正。[角領域](papers/sections/ams-angular-faces.tex)を訂正。先頭を含む誤った子を二文字で検出し、[§3.82](papers/sections/ams-oc-scalar.tex) の三式を正の微小角の通過数で証明。[§3.67](papers/sections/ams-morse-divisor.tex) で相対摂動と帯・Morse 端を扱い、[§3.77](papers/sections/ams-cardy-ordinary.tex) で一出力を閉じる区間族、第二因子の縮約、二出力間の挿入、Sheridan v1 の次数線・対称標点の商を明示。[§3.99](papers/sections/ams-sign-eight.tex) は中央の八対象で積の比から反転を検出。継続には連続二十二個で足り、二十一個では四入力まで反転が残る。[定理3.367](papers/sections/ams-sign-all-orders.tex) でその長さでは全入力にわたる反転も構成。連続窓の最小数は22。[§3.109](papers/sections/ams-sign-pearl.tex) で被覆と両立する模型の実評価を計算。[定理3.396–系3.397](papers/sections/ams-lift-tree.tex) で非連続十四個に短縮。[定理3.398](papers/sections/ams-spherical-grid.tex) は矢の指定のない十二の球面標識でもモジュライ同値を与える。[命題3.402](papers/sections/ams-cap-normalization.tex) は指定した長さ零の座標で最高点の cap を −1 と計算。[定理3.428](papers/sections/ams-marked-arbitrary.tex) は非 Noether も含め全スキーム上に標識付き射と古典的モジュライ同値を延長。[命題3.434](papers/sections/ams-sign-flag.tex) は向きを定数解二つと流線二本に帰着する条件付きの式。[定理3.466](papers/sections/ams-arbitrary-perf.tex) で全基底の直接の Perf 比較、[定理3.473](papers/sections/ams-boundary-ring.tex) で内部特異点を許す全係数の幾何的同値を得た。[系3.481](papers/sections/ams-sign-stabilization.tex) は安定化と一つの円錐曲線と二直線を使う条件付き符号。[定理3.509・系3.510–511](papers/sections/ams-boundary-cox.tex) は標識格子の相対 Cox 環を全係数で十三生成元一関係式にし、全境界因子のコホモロジーの非平坦基底変更を証明。[§3.182](papers/sections/ams-mixed-finite.tex) で重み零の帯を局所化し、四次和の移送を混合五入力の関係の一係数に絞った。[命題3.560](papers/sections/ams-mixed-five-boundary.tex) で通常の端の仮定の下、泡・正則性・長さ零の節を扱い、[補題3.561](papers/sections/ams-mixed-actions.tex) で正次数の積に必要な交互語を限定。[命題3.584](papers/sections/ams-mixed-closure.tex) で端を閉じる順と出力換算の符号が相殺。[命題3.585](papers/sections/ams-mixed-downstairs.tex) と [補題3.586](papers/sections/ams-mixed-relations.tex) で左作用の同時正則性と代表の変更に必要な境界関係を特定。[負の端の面積公式](papers/sections/ams-cap-mixed.tex) を訂正し、収束後の評価を確認。[命題3.604](papers/sections/ams-mixed-cover.tex) と [系3.607](papers/sections/ams-mixed-comparison.tex) で同じ球面・被覆・次数原点での中央比較を示す。[§§3.230–233](papers/sections/ams-mixed-weighted-sign.tex) で外部弦ごとの摂動を訂正。通常の整数 Floer 理論と明記した規約の下、同じ球面・被覆・枝・次数原点で補正前の $s=-1$ を得た。[§§3.241–245](papers/sections/ams-pants-reindex.tex) で番号付き正則被覆を一意化し、独立に選んだ許容グラフ間で trace を保つ完全同位と継続を構成。初期番号と次数の差は内部 twist の冪。全二十一係数で正の球面 twist の積に同定。[§§3.255–259](papers/sections/ams-cap-tame-strip.tex) は通常端で自己共役性を使った誤りを訂正。tame な帯の逆と接合、自由出力の中央 trace と共通拡大圏での全長の合成ホモトピーを与えた。[§§3.266–270](papers/sections/ams-cap-circle.tex) は切れ目を使い、中央の通常の語で $t_k b=-t_{k-1}B_C$ を全次数で解く。異なる共通圏での比較と、正の挿入後に収縮を取り直す理由を与えた。[定理3.744・系3.746](papers/sections/ams-cardy-unit.tex) は正の相対類を含む空語の Cardy から可逆元を消去して原始性と有限 bar 生成を得る。[定理3.748・命題3.752](papers/sections/ams-eleven-window.tex) は全係数で十一項の厚い生成と比較前に残る直線束を決定。[定理3.771–系3.774](papers/sections/ams-action-stokes.tex) は Sheridan v1 §5.5 の二枝を出力に合わせ、正の相対類を含む通常の全語で積・加群公式と HH 単位を照合。[定理3.775–776](papers/sections/ams-ten-orthogonal.tex) で厚い生成は各幾何点、Morita 判定は平滑開全体で一様に十一が最小。[§§3.307–311](papers/sections/ams-action-diagram.tex) で共有端と積・作用の両ホモトピーを比較。Morse 複体の変更での障害を局所化後の指定部分圏で消去。[§§3.315–316](papers/sections/ams-ten-square.tex) で十項だけを固定したときの非分離性を証明。[定理3.818](papers/sections/ams-action-integral.tex) で通常の語の二式に対し、共通の直接評価を通る一標点の比較で両障害を局所化前から同時に消去。[命題3.821](papers/sections/ams-action-obstruction-test.tex) で比較を指定した場合を判定。 | 因子系を変える忘却との両立、次数 −2 の原像の選択差、定理3.632 の絶対符号と公表用の仮定を監査する。 |
| B | [定理3.270](papers/sections/ams-pd-words.tex) は全有限 PD 次数の語による平行移動と高次合成、[定理3.274](papers/sections/ams-pd-crystal.tex) は全素数のコホモロジー上の収束と結晶比較。[定理3.300](papers/sections/ams-oc-words.tex) は通常の OC・対・因子作用と十二標識から局所化上の水平な負巡回比較を全二十四列で構成。未補正の計数との一致は [定理3.305](papers/sections/ams-oc-surface.tex) の曲面経由のほか、[定理3.324](papers/sections/ams-oc-sublevel.tex) で準位集合に適合する通常の Morse 出力で得る。通常の円板の解析と向き、因子作用、巡回の対を仮定する。[§3.95](papers/sections/ams-oc-insertion.tex) の整数の挿入ホモトピー、[§3.96](papers/sections/ams-oc-all-extension.tex) の同じ積での継続、[§3.97](papers/sections/ams-oc-all-crossing.tex) の頂点と出力合流を経て、[定理3.348](papers/sections/ams-oc-five.tex) は通常の擬同型・対と通常の円板の解析・向きから接続と巡回の対の両方を導く。[§3.110](papers/sections/ams-mixed-higher.tex) で高次関手の接続ホモトピー、[§3.111](papers/sections/ams-oc-doubling.tex) で積を変える一出力の二重化を構成。[命題3.379](papers/sections/ams-oc-transport.tex) で水平等長写像の差を二定数に帰着し、[定理3.382](papers/sections/ams-oc-detector.tex) で指定した幾何的継続を十個の単位と一つの積分で判定。[§§3.127–128](papers/sections/ams-mixed-simplices.tex) は一導分での合成と逆、[§§3.129–130](papers/sections/ams-oc-neck.tex) は内部節点での照合と一出力の多重比較を扱う。[定理3.423・系3.424](papers/sections/ams-flat-lift.tex) は全方向の一次項を固定した負巡回の平坦な超接続、[定理3.425](papers/sections/ams-absolute-rees.tex) は普遍平滑族で全基底形式を含む絶対 de Rham との比較。[定理3.435・例3.437](papers/sections/ams-flat-diagrams.tex) は全方向で二段の指定値を同時に延ばせる条件と、抽象的な反例。[§§3.141–142](papers/sections/ams-flat-pair-bar.tex) で積と対の高次の式を得た。[定理3.446・系3.447](papers/sections/ams-absolute-cup.tex) は絶対杯積の差を二で消える原始三重テンソルの二形式に絞り、滑らかな相対曲線基底では整数上で消す。[定理3.482–483・系3.484–486](papers/sections/ams-cup-hasse.tex) は普遍的な差の位数がちょうど二と示す。標数二で全方向を残した Higgs 特殊化の障害は Hasse 係数であり、通常点では二方向に限っても比較の取り替えで除けない。[定理3.487–系3.492](papers/sections/ams-absolute-koszul.tex) は高次比較を有限段にし、滑らかなアフィン相対曲線では整係数、滑らかなアフィン基底の相対次元二までは二を逆転すると全段を構成。[定理3.513](papers/sections/ams-higgs-family.tex) は非被約基底を含めて Higgs 特殊化の差を決定。[定理3.514・命題3.515](papers/sections/ams-higgs-triangular.tex) は Hasse 係数を使って局所的に厳密に結合的な積を構成し、三を逆転したとき二方向で三入力まで比較。[定理3.516](papers/sections/ams-higgs-commutativity.tex) は導来圏内で積を保つ厳密可換模型の存在を法二の Hasse 係数の消滅で特徴付ける。[定理3.523](papers/sections/ams-higgs-four.tex) は u=0、全方向の基底二形式までの補正積から整数上で全入力を比較。[定理3.524・3.526](papers/sections/ams-higgs-shuffle.tex) は十方向で全形式を残す三入力の障害を法三の直線に帰着。[定理3.545](papers/sections/ams-higgs-third-hasse.tex) で $o_3(I)=H_3[z]$。[定理3.551](papers/sections/ams-higgs-third-model.tex) は二・三入力を補正し、整数上で全恒等式を満たす始域と三入力までの比較を構成。[系3.555](papers/sections/ams-higgs-cyclic-four.tex) で十方向・三形式までの全入力比較は法二の一つの障害に帰着。[定理3.577](papers/sections/ams-higgs-four-model.tex) で三入力の代表を選び全入力に延長。[定理3.582](papers/sections/ams-higgs-four-scalar.tex) で元の代表の障害は $\epsilon H_2^2$。[定理3.592](papers/sections/ams-higgs-all-forms.tex) は $u=0$ の全形式で三入力までを指定し、四形式以上の補正を用いて十二入力までの積で比較。[命題3.593](papers/sections/ams-higgs-four-term.tex) に四入力の式。[系3.598](papers/sections/ams-rees-diagonal.tex) は法 $u$ で消え法 $u^2$ で位数二の例。[定理3.602](papers/sections/ams-rees-transfer.tex) は積の補正を許し幾何側から負巡回変数の全次数へ移送。[球面の格子](papers/sections/ams-sphere-lattice.tex) と [八項の式](papers/sections/ams-higgs-four-eight.tex) から [定理3.618・系3.619](papers/sections/ams-sphere-epsilon.tex) で $\epsilon=0$。$u=0$ では Hasse 補正後の二・三入力を保ち全形式で全入力に延長できる。補題3.597 の対称性の推論を訂正。[定理3.620–系3.622](papers/sections/ams-rees-two-directions.tex) は標数二の Hasse 零点も通る二変数で法 $u^2$ の非消滅を示す。[定理3.645](papers/sections/ams-rees-surface-criterion.tex) は標数二の Hasse 零上の指定二方向で、単位・積を保つ法 $u^2$ の厳密可換化を曲率の二係数で判定。[定理3.648–系3.651](papers/sections/ams-sphere-four-residual.tex) は法 $u$ の四形式で正規化後の原始四入力の位数が四を割り、指定した混標数の族で四に達することを示す。[定理3.673–系3.676](papers/sections/ams-metric-connection.tex) は原始周期群の接続、対と標構を最大86入力で計算。[定理3.677–系3.683](papers/sections/ams-higgs-five-hasse.tex) では五文字の補正の倍の座標と法二の四入力検出値が $H_2^3$。[§§3.263–265](papers/sections/ams-cyclic-pole.tex) は全係数上の左類の最小分母、奇素数冪での判定と鎖長上界。[§§3.271–272](papers/sections/ams-higgs-five-zero.tex) は比較の変更の像と Hasse 零上の二捩れを決定。[§§3.276–277](papers/sections/ams-cyclic-numerator.tex) は法 $p^s$ の全分子と最初の相殺を判定。[定理3.753–754](papers/sections/ams-higgs-six-three.tex) は $u=0$ で六文字の選択独立性と $2[Y]=0$。[§§3.289–290](papers/sections/ams-higgs-five-square.tex) は五文字の値の六方向での検査と核の階数44の商。[§3.293](papers/sections/ams-cyclic-blind.tex) と [§3.303](papers/sections/ams-cyclic-even-second.tex) で、制限した族の延長イデアルが全精度で一致しても高さが異なる。[§§3.300–301](papers/sections/ams-higgs-five-pairs.tex) は六文字を三文字の反復に、五文字の検査を二入力の原像に帰着。[§3.312](papers/sections/ams-higgs-five-vanish.tex) で Hasse 零上の階数44の商への像が消滅し二双曲対ごとの四入力比較を得た。[§3.313](papers/sections/ams-higgs-six-determinant.tex) は六文字の四形式を階数45の部分の40個に絞る。[定理3.822](papers/sections/ams-higgs-five-edges.tex) で六方向を法二で消し、高さ三以上で五文字全体を消去。定理3.804 の基底変更を訂正。[§3.325](papers/sections/ams-higgs-six-coordinates.tex) で六文字に残る法二の901座標を得た。 | $u=0$、法 $J^5$ で高さ二の二つのスカラーを法四と法二で求める。六文字の $\epsilon_4$ と20個の四形式、正の $u$ 次数の対と接続を調べる。 |
| C | 十二標識の整射影、対と接続、[定理3.221](papers/sections/ams-direct-tube.tex) の Betti 格子と単周に加え、[定理3.285](papers/sections/ams-cyclotomic.tex) で三つの TC 群から原始 p 進格子を取り出し、[§3.85](papers/sections/ams-cyclotomic-pairing.tex) で評価対を同定。[§3.89](papers/sections/ams-tate-words.tex) で固定格子の巡回像を構造定数の微分で求めた。[定理3.352](papers/sections/ams-tate-scale.tex) は原始射影を比較する周期変数を全桁で規格化。[系3.383](papers/sections/ams-oc-detector.tex) は族の自己同値の混合複体上の像を決定。直交群が作用するのは A の M 直交補で B の標識側。[系3.424](papers/sections/ams-flat-lift.tex) は全基底形式を含む複体で水平な原始冪等元を構成。[定理3.429・系3.430](papers/sections/ams-grid-fibres.tex) は番号のない十二対象の幾何ファイバーの二項積から標識と CY 直線を復元し、大域的な係数表示への Pic の障害も決定。[定理3.443](papers/sections/ams-flat-pair.tex) の積の保存の判定には単位像八個が最小。[系3.475](papers/sections/ams-boundary-ring.tex) は特異点をまたいで境界の十二類を K 群の直和因子として決定。[定理3.535・3.538](papers/sections/ams-categorical-cox.tex) は標識格子の Cox 環を十二標識から作り、任意の有限次数集合を平行移動後に全通常 Hom の図式として実現。[定理3.573](papers/sections/ams-cox-lines.tex) は十曲線の直線束化と構造層ツイストから原始射影を整数上で復元。[定理3.576](papers/sections/ams-cox-fibres.tex) は幾何点で指定の十二直線束を実現する族を分類。[命題3.590](papers/sections/ams-cox-triple.tex) は三叉点から全標数で三入力の非消滅を示す。[定理3.591](papers/sections/ams-cox-recognition.tex) は幾何点での同値を有限個の錐と合成の判定に置換。[§3.225](papers/sections/ams-cox-betti.tex) では一つの自己同値で原始射影を計算。複素十三係数族の十二周回で全単周像を生成し、水平切断と対から整格子を回収。[§§3.235–236](papers/sections/ams-node-kernel.tex) で原始根の反射は滑らかな複素ファイバーの自己同値では実現不能。一方で節点の二つの同時解消間に標識を保つ核を構成し、整単周を計算。[定理3.660](papers/sections/ams-pants-twist-order.tex) は内部 twist と $w$ 倍を十二標識で表す。[§§3.248–250](papers/sections/ams-root-arrangement.tex) は一つの内部 A 型点で順序付き根の交換を核で実現。[定理3.673](papers/sections/ams-critical-metric.tex) で二十一方向の計量の主小行列式と原始判別式を同定。標構と対を含む接続の上界86は全標数で最小。[§3.265](papers/sections/ams-cyclic-weight.tex) は標準模型で負巡回類とその二回までの共変微分から原始十二本の鎖を各有限段で構成する。[定理3.737](papers/sections/ams-cyclic-hasse.tex) で節点の二重被覆上の原始接続と対から消滅周期の奇数次を計算し、法 $p^2$ の相殺を正規化。[§3.292](papers/sections/ams-cyclic-second.tex) で原始対の奇数次の微分から、奇素数で Hasse 零上の第二係数を得る。[系3.777](papers/sections/ams-ten-orthogonal.tex) で平方 $-6$ の特別因子を十標識の直交補で検出。[定理3.785](papers/sections/ams-cyclic-suspension.tex) で原始接続と対を補助節点の二方向に沿って計算し、消滅周期から対数の全係数を得た。[定理3.827](papers/sections/ams-koszul-moments.tex) で三本の射の冪の四項積と CY trace により、周期の二方向の全係数を計算。 | 捻りの四項積を元の球面上の語で短く表し、Gauss–Manin 接続の鎖と比較する。ツイストの語の Betti 単周を同定する。 |
| D | [定理3.252](papers/sections/ams-height-rank.tex) の階数計算から [定理3.276](papers/sections/ams-height-local.tex) の超特異点の完備局所方程式へ進み、六本で全 p 倍係数のイデアルを得た。標数2に超特異点はなく、[§3.84](papers/sections/ams-supersingular-special.tex) の同時持上げでは標数7の Artin 不変量5の例で横断長16・2・1。[定理3.334](papers/sections/ams-artin-fitting.tex) は Artin 不変量の閉条件に Fitting 構造を使い、枝数と生成点の長さを計算。同じ標数7の例で指定なしの長さ13。[定理3.359–360](papers/sections/ams-radical-modules.tex) は σ≥3 で六球面加群により非被約超特異部分を復元し、全 σ で飽和公式を与える。[定理3.363](papers/sections/ams-module-jets.tex) は加群模型の指定の下で有限次数を A∞ 演算から計算。[§§3.116–117](papers/sections/ams-section-modules.tex) は有限体上の指定極小模型から球面加群を構成。方程式経由の変形側は入力数86で足りる。[定理3.390・系3.391](papers/sections/ams-three-sections.tex) は標数3で一成分と六切断の接触次数を決定。[定理3.400](papers/sections/ams-hasse-arity.tex) は全係数側の標構付き Hasse 係数に必要十分な入力数を全素数で決定。[定理3.401](papers/sections/ams-hasse-square.tex) は標数2で四球面の四入力積十二項から直接読む式。[定理3.448](papers/sections/ams-hasse-support.tex) は標数3の六入力の直接式と、標数2・3で入力数を2p以下にしたときの全ての最小部分集合を与える。[定理3.451](papers/sections/ams-mf-jets.tex) は標数3の六行列で十三曲線の最初の障害または28次までを再現。[系3.484](papers/sections/ams-cup-hasse.tex) で球面の四入力から標数二の絶対杯積の障害を検出し、[定理3.495](papers/sections/ams-mf-signed.tex) で標数三の行列の符号と三次までを決定した。[定理3.517](papers/sections/ams-cup-restriction.tex) により標数二の通常点では残した方向の像が全等方のときに限り補正前の差が消える。双対数環では四入力から冪零の障害を検出。[§§3.176–178](papers/sections/ams-cup-minor-derivative.tex) は非被約な方向と混標数の精度を扱う。[定理3.527](papers/sections/ams-hasse-eight.tex) は標数二の Hasse 零上で第二係数に八入力が必要十分であることを示し、六球面からの直接式を与える。[定理3.562](papers/sections/ams-hasse-sixteen.tex) は $U=V=0$ 上の第三係数に十六入力が必要十分と示す。法三の三入力障害は六球面で計算でき、[定理3.549](papers/sections/ams-higgs-third-jets.tex) は非被約な方向でも判定。[定理3.587](papers/sections/ams-hasse-eighteen.tex) は法三で $H_3=0$ のとき $V_3=-a^2-c$ を与える。最大入力数十八が必要十分。[定理3.608](papers/sections/ams-hasse-kappa.tex) で $\kappa=1$。極小の台は八頂点43個で [標数五の十入力](papers/sections/ams-hasse-five.tex) と共通。[定理3.599](papers/sections/ams-frobenius-jet.tex) は全素数で対・接続・標構と Hasse の二階までの変形から de Rham Frobenius を計算。[定理3.633・系3.636](papers/sections/ams-hasse-fortysix.tex) は標数三で第三係数に四十六入力が必要十分と示す。除けるのは四隅の一頂点まで。高さ四以上の特異部分は被約で Artin 不変量三の幾何点を与える。[定理3.643](papers/sections/ams-curvature-height.tex) は全素数で普遍接続の曲率行列から逐次零点上の全高さ係数と微分を算出。[定理3.661](papers/sections/ams-hasse-split.tex) で分裂を取り直して標数三の四定数を決定。[定理3.663](papers/sections/ams-hasse-second.tex) は第二係数の最大入力数を全素数で86以下とし、多くの素数で最小性を示す。[系3.676](papers/sections/ams-metric-connection.tex) は全高さの反復に86入力を与える。[定理3.692・3.697](papers/sections/ams-second-projection.tex) で第二係数の入力数の最小性を全素数で確定。所定範囲では一般の Hasse 方程式の根を第二係数が全て区別。[§3.273](papers/sections/ams-height-arity.tex) は幾何点の高さの最小入力数を標数二で46、奇標数で86と決定。通常性は全素数で Hasse 値と同数。[§3.264](papers/sections/ams-cyclic-node.tex) では節点で負巡回延長の障害に Hasse 値が現れる。[系3.738](papers/sections/ams-cyclic-hasse.tex) は奇素数で普遍模型の法 $p^2$ の負巡回延長と原始対から全 Hasse 多項式を復元。[定理3.760](papers/sections/ams-sixth-ternary.tex) で標数三、高さ六以上の第六係数の零判定は74入力が必要十分。[定理3.762](papers/sections/ams-cyclic-second.tex) は法 $p^2$ の誤差を $pH_p$ でくくり第二係数を一意に復元。[系3.784](papers/sections/ams-cyclic-even-second.tex) では二進の例を周期の微分で分離。[定理3.782](papers/sections/ams-third-septic.tex) は $p\le43$ または $p\equiv2\bmod3$ で第三係数と高さ四以上の判定の下界を決定。[§§3.304–306](papers/sections/ams-cyclic-typical.tex) で全係数模型の消滅周期から整数上の群則、素数冪の再帰と非被約基底上の高さ係数を復元。標数二の六段は一次と三次の取出しで足りる。[§3.314](papers/sections/ams-third-axis.tex) で第三係数の入力数の下限を拡張。[定理3.828–829](papers/sections/ams-koszul-witt.tex) で三つの部分群を使い整数座標と有限長 Witt 加法、先行条件の下で各高さ係数を直接構成。[定理3.830](papers/sections/ams-third-four.tex) で高さ三以上の平滑幾何点の第三係数と高さ四以上の判定の最小入力数を全素数で決定。 | 直接求めた Witt 成分を先行イデアル上で微分し、接続での余法線と照合する。位数四の固定部分での下界を再監査し、第四係数の最適入力数へ進む。 |
| E | [定理3.265](papers/sections/ams-crystalline-frobenius.tex) の幾何的行列、[§3.75](papers/sections/ams-nygaard.tex) の相対 Nygaard、[§3.76](papers/sections/ams-cyclotomic.tex) の標数 p の完全環上の絶対 TC⁻・TP と cyclotomic 分解。次数 −2 で整結晶作用、残余円周の n 段で法 pⁿ の出力を得る。[系3.327](papers/sections/ams-tate-words.tex) の法 p の相対鎖の演算は完全化前に降下。[§3.90](papers/sections/ams-tate-lift.tex) で Witt 持上げから円周同変射を作り、[系3.330とその後](papers/sections/ams-tate-all.tex) で全ての有限 p 冪位数の Tate 構成と対を比較。[§3.100](papers/sections/ams-tate-scale.tex) は全素数で d=1。[定理3.355](papers/sections/ams-tate-pv.tex) と [系3.357](papers/sections/ams-tate-dr.tex) は奇素数の完全体上の指定 K3 で二つの自然比較とホモトピー圏で照合。[定理3.384・系3.385–386](papers/sections/ams-tate-descent.tex) は非完全な閉変数基底の二つの非分裂拡大と完全化への制限像を計算。第一の十成分を対数微分で検出。[定理3.414・系3.415](papers/sections/ams-tate-kummer.tex) は中間基底の変更後に TC₁ の Kummer 類と同定し、選択の曖昧さを検出。[定理3.416](papers/sections/ams-tate-finite-image.tex) は TP と TC⁻ の偶数次の制限像を全ての法 pⁿ で決定。[定理3.457](papers/sections/ams-tate-second.tex) で二つの連結射を Kummer 類で同時に記述。[定理3.460](papers/sections/ams-tate-primitive-tc.tex) は標数 p の非完全な閉変数基底の原始 TC を全次数で記述。[定理3.497–500](papers/sections/ams-tate-obstruction-full.tex) は標数二の対の障害群全体、有限エタール局所での消滅、反復体による判定と整係数の核を与える。[定理3.601](papers/sections/ams-frobenius-jet.tex) は普遍係数の $p$ 進完備化で任意の Frobenius 持上げに対する原始結晶の整除と逆 Cartier の比較。[命題3.611の後](papers/sections/ams-cox-betti.tex) に完全な標数 $p$ 基底の cyclotomic 射影。[定理3.829](papers/sections/ams-koszul-witt.tex) で標数 $p$ の $H^2(W_m\mathcal O)$ に $F,V$ を Hom の冪で記述。 | 有限長の Witt 表示から結晶側の傾き一未満への比較を具体化する。混標数での Nygaard と cyclotomic 比較では基底と $\mathrm{can}$ の逆の定義域を検査。 |
| F | [定理3.224・3.228](papers/sections/ams-flat-fourier.tex) で周期と十変数の整数 Fourier 展開を同定。GHHPS v3 (1–3) は先頭符号を揃えて逆代入。[定理3.261](papers/sections/ams-siegel.tex) で原始平面の Siegel 作用素と普遍楕円制限を同定。[§3.106](papers/sections/ams-carry-slope.tex) は一般配置の切断を整にする最小冪に対し、閉路の平均重みから分数の傾きと周期項を検出する。[定理3.392](papers/sections/ams-rational-slopes.tex) は固定素数で任意の真分数の傾きを実現。[定理3.393・系3.395](papers/sections/ams-singleton-decision.tex) は二つの一文字ブロックの有限判定と、一般の推定値との隔たりを示す。[定理3.419–系3.422](papers/sections/ams-line-power.tex) は一次元の任意のブロック分けで有理関数の最小冪を有限判定。[定理3.462](papers/sections/ams-singleton-rays.tex) は一文字ブロックだけなら任意次元で特別な変数の最小整冪を原始射線で判定。[定理3.464](papers/sections/ams-singleton-limits.tex) は同じ配置で任意の対数の傾きを零か一に限定。[定理3.501–系3.502](papers/sections/ams-singleton-walls.tex) で非単体的な関係錐でも全て一文字の場合の特別な変数の任意の積を有限判定。[定理3.508](papers/sections/ams-line-blocks.tex) で直線上の連続列に拡張。[定理3.541・系3.542–543](papers/sections/ams-true-blocks.tex) は比を含む真の補正にも拡張。差分の共通次数を η に訂正し、閾値の定数に反映。[定理11.56–命題11.59](papers/sections/ams-so-ordinary.tex) で SO の法四障害の消滅と重み300の非零の差、閉変数での混合切断を得た。[命題11.62](papers/sections/ams-so-288.tex) で $\bar U^9g_{252}$ の持上げを構成。[命題11.66–67](papers/sections/ams-so-284.tex) は284以上の全偶数重みで非零の差と、平方根を Hasse の二乗だけでは生成できない重み28の例を与える。[定理11.68–70・命題11.71](papers/sections/ams-so-stabilizers.tex) で全係数上の向き被覆を正規化し、重み252の持上げの障害が全幾何点の安定化群への制限で消えると示す。[§§11.22–24](papers/sections/ams-so-norm-support.tex) は有限平坦な二つの切断を用い、SO の導手の支持を判別式上の次元五以下に限定。[定理11.79–命題11.83](papers/sections/ams-so-constant-line.tex) は非零の $x$ 平行移動を持つ場所で局所持上げを証明し、支持を二つの部分に限定。[§11.28](papers/sections/ams-so-nodal-inertia.tex) は十二節点の初期式と非被約慣性上のコサイクルの消滅を計算し、法四の補正の八次項を強制する。[§§11.29–31](papers/sections/ams-so-sixty-four.tex) は大域で法512、$Z_0$ の生成点の完備切片で法64に帰着。四乗の制約と位数四での局所持上げを証明。[定理11.93・命題11.94](papers/sections/ams-so-finite-jets.tex) は生成点で法128と $\mathfrak a^{2352}$ による有限判定、指定横断直線ごとの局所持上げを与える。[定理11.95](papers/sections/ams-so-hyperplane.tex) で一般の五変数の超平面に共通の持上げ。[定理11.96](papers/sections/ams-so-transfer-obstruction.tex) で六変数の特定の移送法の障害。[§11.37](papers/sections/ams-so-arc-algebra.tex) で重み96までの生成代数の制限像を計算。整数不変式環は重み119以下では生成されない。 | 重み120・144・228・240・252で必要な単項式の有無から SO の法四の問題を調べる。Fourier 係数の直接計数と短稿の先行性も監査する。 |
| G | [定理3.262](papers/sections/ams-siegel.tex) は二つの Fourier–Jacobi 係数を支持と反射から復元。[定理3.267](papers/sections/ams-special.tex) は局所枝の方程式を形式 Brauer 群の乗法で与え、球面対象の加群演算で持上げを検出する。[§3.91](papers/sections/ams-special-excess.tex) は同時持上げの局所 Koszul ホモロジーを計算。障害の独立な枝で過剰法束の重みと整交叉類の消去整数を得た。[命題3.358](papers/sections/ams-small-excess.tex) で標数3・7の精密交叉類の支持と消滅範囲を決め、[§3.104](papers/sections/ams-branch-rank.tex) で指定枝に必要な加群数を評価。[定理3.381](papers/sections/ams-root-twists.tex) は指定十二球面から全ての根を領域内部で実現し、幾何と圏の同じ語の作用を照合。[定理3.417・命題3.418](papers/sections/ams-section-mf.tex) は標数3の球面加群に十八組の行列を与え、一つの二次障害を計算。[定理3.454](papers/sections/ams-mf-conormal.tex) で標数3の一例の根基類全体の一次障害を有限体の三乗の反復で表示。[定理3.495–496](papers/sections/ams-partial-radical.tex) は標数三で共通符号を決定し、奇標数で独立な根基類の部分交叉を計算。[定理11.61](papers/sections/ams-so-critical-two.tex) は標数二で被約判別因子の絶対既約性と臨界点環の導分による正規化を与える。[定理11.63–64](papers/sections/ams-so-normalization.tex) で正規化の加群表示、特異軌跡と非 Cohen–Macaulay 部分、Hasse 零への制限を計算。[命題3.637・定理3.638](papers/sections/ams-node-kernel.tex) で一節点での球面対象の持上げ因子を全剰余標数で $\tau_{252}$ の零因子と同定。[定理11.69](papers/sections/ams-so-orientation-conductors.tex) で接錐の退化と第二の臨界点を導手から分離。[§§3.248–250](papers/sections/ams-root-arrangement.tex) は全標数で一つの内部 A 型点の階数を十以下とし、標数三で十を実現。順序付き根の差で球面対象の同時持上げと交叉の過剰を計算。[定理3.698–系3.703](papers/sections/ams-root-several.tex) は複数の内部 A 型点で同時変形の例外六配置を決定。標数五、七、十一で全単純根の交叉イデアルが剰余標数を含む例を計算。[§§3.274–275](papers/sections/ams-root-exceptional.tex) で全六配置の全交叉の多重度と、標数二・三の部分交叉および球面格子の飽和指数を得た。[系3.777](papers/sections/ams-ten-orthogonal.tex) は十項に直交する仮想階数二の球面対象、その一回のツイスト、平方 $-6$ の類の持上げの枝を Artin 環上で同定。[§§3.315–316](papers/sections/ams-ten-square.tex) で偶数冪が混標数の全変形に延びること、二乗と恒等の自然変換から枝を復元できること、四乗以後の基底変更での跳びを示した。[§§3.330–334](papers/sections/ams-ten-global.tex) で十標識を保つ自己同値空間上の因子と、二つのツイストの語のうち全変形に延びる部分群を決定。特定の素数で因子の重複度と高さを比較。 | 回転の残る素数、独立な複数の切断の交叉、自由基底が残る条件のシンプレクティックな解釈と Borcherds 指数との対応を調べる。 |

**公表単位を分ける。** [独立短稿](papers/mirror-map-integrality.tex) は [§§3.58–3.62](papers/sections/ams-ct-integral.tex)、[§§3.78–3.79](papers/sections/ams-denominator.tex)、[§3.86](papers/sections/ams-carry-graph.tex)、[§3.93](papers/sections/ams-carry-finite.tex)、[§3.94](papers/sections/ams-carry-window.tex)、[§§3.106–107](papers/sections/ams-carry-half.tex)、[§§3.119–120](papers/sections/ams-rational-slopes.tex)、[§3.134](papers/sections/ams-line-power.tex)、[§§3.150–151](papers/sections/ams-singleton-rays.tex)、[§§3.168–170](papers/sections/ams-singleton-walls.tex)、[§3.185](papers/sections/ams-true-blocks.tex) の証明を共有する。Bleau–Sheridan A(1)・B、Adolphson–Sperber 6.3 の証明、A(2) の成立範囲と一般の反例を提示。さらに内部格子点ごとの判定を用い、一成分の非整性を十分大きい全素数へ伝える。特別な変数の符号を原典と照合した。全特別変数による指数 −1 と Fano 条件の特徴付け、最初の非整次数・分母の増大を加えた。桁上がりのグラフで固定素数での全対数に関する整性を有限判定し、個々の対数での最初の非整次数を表示した。全閉路の重みが非負なら個々の有理関数でも整性と最小の正整数冪が有限決定できる。固定素数での Lucas 合同との相違を次元の閾値で示した。負閉路を許す有限精度の検査と全ての有理数の傾き（零と一の間）の厳密例を得た。一次元、全て一文字、または各ブロックが直線上の連続列なら傾きは零と一に限られる。Tang との重複は下の「公表と補助課題」を参照。次は全例での停止判定と、独立した短稿の追加結果の査読を進める。短稿に HMS と GS の入力は要らない。A–G の達成基準は維持する。

## 第一目標：整数上の標識付きモジュライ比較

### 達成基準と現在の射程

対象と射を独立に定義した圏側の古典的モジュライスタックと、全 $H_{30}$ 豊富標識付き K3 スタックの同値を全スキームの fppf site 上で証明した。全可換環への拡張は圏側では普遍係数の局所化の随伴を移し、幾何側では有限型のアトラスから降ろす。第二目標の完備モノイド環とその局所化は Noether なのでこの比較定理を適用できる。

[§§3.152–154](papers/sections/ams-singular-marked.tex) ではさらに proper 圏全体に幾何的標的を与えた。幾何学的ファイバーが整な Gorenstein 曲面で標準束自明、構造層の一次コホモロジー零、$H_{30}$ 豊富な $M$ 標識を持つ固有平坦有限表示族を使う。十曲線と極の二つの次数で切断環を直接復元する。内部の孤立超曲面特異点は解消せずに残す。

- K3 側では $M=U\oplus E_8(-1)$、$H_n=nO+(2n+1)F-\rho$（$n\ge30$）を用いる。任意の $H_{30}$ 豊富標識から十境界曲線・切断付き種数一束・指定ファイバー以外の整性が従う。quasi-elliptic なら Euler 公式が $24=12$ を与えるため除外される。Tate の $II^*$ 正規形を $\mathcal O(4),\mathcal O(2),\mathcal O(6)$ の有限 jet で大域化し、係数次数 $(1,2,3,4,7)$ と七次先頭係数の非零性を得る。根抽出なしの正規化と極小正則模型の一意性により全幾何学的点を復元した。既存の全整数上の開埋込みと合わせて全基底の同値を得る。追加 RDP の解消では $H_n$ が豊富でない例があり、これは今回の標的に含まれない。
- 圏側では十二対象・冪等元・単位・次数零の矩形道代数 $B$ を標識する。proper/right CY 双対性が binary 代数を $B\oplus B^\vee[-2]$ と同定し、最小模型・arity ごとの正規化・実 MF 複体への有限摂動移送が、内在的な全対象を係数族として実現する。係数族の像を定義として本質的全射性を自明化していない。十二標識からの全正列と全 Morita 射の復元により、対象・射・降下を含む同値を得た。
- CY 標構を固定した proper 圏の商は $[S/G]$、CY 直線版は $[S/(G\rtimes\mathbf G_m)]$ であり、smooth 部分は $S_{\rm sm}$ への制限である。標構忘却の正方形は $2$-cartesian。幾何側の Hodge 標構とも一致し、原始類を固定する射は復元スカラー $t=1$ に対応する。商によって全整数上滑らかな有限型 Artin スタックを得る。非 Noether 基底上の重み付きスタックとの直接の Perf 比較には依存しない。
- 中央 Artin 形式比較、非形式の古典的スタック比較、非切断の導来変形問題を区別する。$E_{12}$ 中心は $F_{504}=0$ にある。非形式化では任意形式級数を評価せず、各 cohomological degree の有限補助重みと各 arity の有限計算を用いる。自由な $HH^3$ 方向と、strictly cyclic な整数最小模型の問題は残る。

### 主稿の範囲と総合研究稿に残す帰結

主稿で用いたのは下表の M1–M4 である。M5–M8、十一連続捻りの判定（総合研究稿の定理3.748）、十項の反例、平方負六の因子と自然変換の計算は別の帰結として保持する。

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

四十三の最小性は「連続する切断加群の通常 Hom と合成だけ」に限る。全圏の Morita 同値では四十二対象から Koszul 立方体で全 twist へ延長できる。直和因子を許せば十一連続捻りが全係数での厚い生成の最小長となる。厚い生成の最小性は各幾何点で、同値判定の最小性は平滑開全体で一様に成立する。非連続な標識を許す場合は未決。十二標識からの列の構成には全圏の評価写像と有限 fiber を使う。特異中心の $\alpha_7$・標数 $2,3$ の慣性と、平滑 wild 部分の étale $C_7$ を区別する。全係数の proper 圏スタックと平滑 K3 部分を分け、全係数スタックから DM への Hodge 保存射にある $385$ の指標障害を消したとしない。

## 整数係数の族としての HMS（総合研究稿の詳細参照）

第一目標の比較を用い、実際の relative Fukaya 圏と $\operatorname{Perf}(Y_{\Psi(q)})$ を、原始 CY 類・指定標識・基底変換を保つ族として比較する。B 側の MF/stack/解消間の Morita 同値と、A–B の HMS を区別する。

独立 HMS 稿の現在の主張と依存は上の表を正本とする。次の表は総合研究稿に証明がある関連結果の詳細参照であり、全項目を新稿の必須入力にしない。選んだ相対模型は補集合で完全なコンパクト brane と正の bounding cochain の全体を使い、十二標識は指定 lift の perfect 包絡に構成する。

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
| H10 | 順序付き定数項が整数上で周期の直和因子を与える。完全 Tate 分解と Čech 連結写像で第一対象の符号を指定。共通の球面を使う幾何的継続は同じ規約で積分 trace を保つ | `prop:ams-integral-period-summand`、`lem:ams-tate-cech-sign`、`lem:ams-central-cap`、`thm:ams-cap-free`、`thm:ams-cap-transport` |
| H11 | 積分 trace を固定し、必要なときだけ楕円反転を後置して Ω/τ_GP に一致する原始標構付き同値。正の係数変更と標識付きの貼り合わせを含む | `thm:ams-framed-integral-hms`、式 (3.66) |

**到達判定**。指定した相対圏と全単項式の局所化上では、標識、相対生成性、原始 CY 類、基底変換を備えた整族 HMS の証明を原稿に統合した。補正の選択は整数上で行う。標数二では trace だけで反転を検出できない。

**解析的入力の扱い。** 通常端で tame 性から自己共役性を導いた議論の訂正と、[命題3.817](papers/sections/ams-action-exterior.tex) の外部二辺に関する限定的な点検を保持する。その結果は [研究ノート](01_research_notes.md#整数-hms-公表前点検-外部二辺の比較) の対象範囲に限る。独立稿では外部の相対圏・単位・Cardy・対・接続の各定理を明示して用い、既存解析全体を再証明したとはしない。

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
| 整 Hodge/Fourier 環、wild 欠損、A6 応用 | 総合研究稿§7–11、ノートの対応する節 | 全特殊ファイバー切断の比較・SO 重み252の差・一般素数への拡張・最小全表示は未完 |

## 公表と補助課題

**鏡写像短稿の先行性と公表判断。** [Qiyue Tang, aiXiv:2611.00016v2](https://aixiv.online/abs/2611.00016)（v1 2026-11-01、v2 2026-11-17）の本文を確認した。Theorems 1.1, 3.4、Lemma 4.1、§5 は正規化 Cartier の核心、Bleau–Sheridan A(1)・B、A(2)の反例、一ブロックの非負性と重なる。査読済みとは扱わず、著者の優先権を主張しない旨と数学的な重複の存在を区別する。これらだけを本研究固有の新規性とせず、反射的な和での非負性、非Fanoの場合の必要十分条件、有限判定、分母・最小整冪の増大について差分を監査する。Adolphson–Sperber 6.3への明示的適用も、核心定理との依存を明示する。詳細な対照と確認範囲は [研究ノート](01_research_notes.md#鏡写像短稿の先行性と独立な貢献候補)。

[主稿](papers/e12-arithmetic.tex) は十二対象のモジュライ比較として保持し、[arithmetic HMS 稿](papers/arithmetic-hms.tex) を独立した公表単位とする。[総合研究稿](papers/e12-research-volume.tex) は関連する整数 HMS・算術・保型形式・不変式の有効な成果と証明の参照先であり、共通の証明は同じ節ソースを使う。[鏡写像短稿](papers/mirror-map-integrality.tex) も保持するが、今回の HMS 執筆を理由に他稿の全面改稿や新しい拡張探索を行わない。

**球面ツイストの二乗の先行性。** Huybrechts–Thomas に加え、[Toda, arXiv:math/0603050v1, §4](https://arxiv.org/abs/math/0603050v1) は一次障害が零の曲線族を同節の仮定 $(\star)$ の下で扱う。一次障害の非消滅を不要にすることだけを新規性とはせず、多変数・混標数の構成、非平坦基底変更での導来 Hom と通常射、合成イデアルを具体的な差分として監査する。詳細はノートの「平方負六の枝の自然変換、第三係数と五変数での持上げ」を参照する。

既存の二公表単位「整 K3 Hodge 環・wild 基底変換・導手」と「A6 整不変式・正規化・Buchsbaum 構造・BPGL/BPU 応用」は保持する。新規性・一次文献・証明の監査は継続し、誤りが見つかれば第一・第二目標への依存も更新する。詳細な留保課題はノートの「補助課題の再開先」に置く。全混合環の巨大な最小表示、一般素数の大量列挙、Frobenius の一般理論へ自動的に主課題を切り替えない。

## 一般原則と保存許可

数学的重要性、新規性、理解、応用、正確性、実現可能性を総合して方針を更新する。変更時は現在有効な理由と元目標の解決部分・残存部分を整理し、時系列の作業日誌を蓄積しない。

証明済み、仮定付き、未完成、予想、計算的観察を区別する。仮定・出典・証明の所在を明記し、誤りの依存先も訂正する。原稿の証明、今回の論理点検、計算、形式証明は別々に報告する。公表前に一次資料と先行性を徹底確認する。

方針・ノート・本文と必要な再現資産だけから再開できる現行一式を維持する。有効な証明や再取得困難な着想は保持し、旧版・重複・ログ・キャッシュ・組版中間物を混ぜない。日本語LuaLaTeXで成果の論理順に構成する。

本研究はGitHub管理段階にあり、mainを正本とする。Libraryへの定常的な二重保存・ZIP作成は行わず、push不能時の緊急保存または別途依頼時だけ用いる。通常コミットとmainへのpushは承諾不要、長時間作業は15〜30分ごとに保存。他者の変更を保持しforce push・GitHub Actionsを行わない。PDFはGit追跡しない。既存保存物は明示指示なしに削除しない。

区切りには先に研究資料を保存し、その内容でresearch-hubの到達点・確実性・核心・次の一手・依存・正本・確認日を更新する。他研究と並行変更を保持する。研究保存・組版・計算・hub反映をそれぞれ確認し、未実施事項を明示する。
