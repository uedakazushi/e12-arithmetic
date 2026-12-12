# 現行研究方針

2026-12-12 / v0.32

## 入口・正本・選択した目標

最初に本方針と [AGENTS.md](AGENTS.md) を読む。正本は [uedakazushi/e12-arithmetic](https://github.com/uedakazushi/e12-arithmetic) の main、主原稿は [papers/e12-arithmetic.tex](papers/e12-arithmetic.tex)。詳細は [研究ノート](01_research_notes.md) の「標識付きモジュライ比較の定式化と着手点」と、そこが指定する本文を必要な範囲で読む。Cloud Codex の環境・起動手順は [CODEX.md](CODEX.md)。公開研究草稿・未投稿であり、網羅的新規性確認は未完である。

**第一目標は、標識付き圏のモジュライと、標識付き K3 曲面のモジュライを整数上で比較すること。第二目標は、整数係数の族としての HMS を構成すること。** この順序を研究の優先順位とし、Hodge 実現の一般論、Frobenius、巨大な不変式表示を第一目標の先行必須課題へ置き換えない。

十二生成対象・次数零の矩形道代数 $B$・次数0,2の有限射影 Hom・非退化な proper/right CY 類で内在的に定義した圏を、全21係数族の商スタックで分類した。CY 標構版は $[S/G]$、直線版は $[S/(G\rtimes\mathbf G_m)]$ と同値であり、圏が smooth である条件はちょうど $F_{504}$ の可逆性である。比較は Noether fppf site 上で対象・全 Morita 射・基底変換・降下を含む。さらに平滑部分から $H_{30}$ が豊富な原始 $M$ 標識付き K3 モジュライへの射は、全整数上の開埋込みである。従って内在的な平滑圏モジュライを K3 モジュライの開部分と同定できた。次の核心はこの開部分が標的全体かという幾何的本質的全射性であり、全代数閉体上の点の分類へ帰着した。整族 HMS は別に未完である。

元の整 Hodge 環、wild 基底変換、A6 不変式の有効な成果・証明・計算資産は現行原稿とノートに保持する。全混合環の最小表示、全特殊ファイバー切断環、原始整数 Hodge 実現も残る。開部分との比較同値を、全 $M$ 偏極 K3 の分類や第二目標の完成とは扱わない。

## 第一目標：整数上の標識付きモジュライ比較

### 達成基準と現在の射程

対象と射を独立に定義した圏側の古典的モジュライスタックを、Noether fppf site 上で標識付き K3 スタックの開部分と比較する段階は証明した。全 $H_{30}$ 豊富標識付き K3 への本質的全射性を次の達成基準とする。全可換基底の内在的定義までの拡張は、有限表示・極限との両立を別途示して行う。

- K3 側では $M=U\oplus E_8(-1)$、$H_n=nO+(2n+1)F-\rho$（$n\ge30$）を用いる。固定境界解消の平滑開集合 $S_{\rm sm}=D(F_{504})$ 全体で、標識は原始的、$H_n$ は相対豊富である。任意の $H_{30}$ 豊富標識からも十境界曲線・切断付き種数一束・他の全ファイバーの整性が従う。$M$ の unimodularity による標的の全整数上の滑らかさと、幾何的完全忠実性から比較射の開埋込みを証明した。全像分類は未完であり、追加 RDP の解消では $H_n$ が豊富でない例がある。
- 圏側では十二対象・冪等元・単位・次数零の矩形道代数 $B$ を標識する。proper/right CY 双対性が binary 代数を $B\oplus B^\vee[-2]$ と同定し、最小模型・arity ごとの正規化・実 MF 複体への有限摂動移送が、内在的な全対象を係数族として実現する。係数族の像を定義として本質的全射性を自明化していない。十二標識からの全正列と全 Morita 射の復元により、対象・射・降下を含む同値を得た。
- CY 標構を固定した proper 圏の商は $[S/G]$、CY 直線版は $[S/(G\rtimes\mathbf G_m)]$ であり、smooth 部分は $S_{\rm sm}$ への制限である。標構忘却の正方形は $2$-cartesian。幾何側の Hodge 標構とも一致し、原始類を固定する射は復元スカラー $t=1$ に対応する。商によって全整数上滑らかな有限型 Artin スタックを得るが、内在的定義との同値を主張する site は Noether 基底である。
- 中央 Artin 形式比較、非形式の古典的スタック比較、非切断の導来変形問題を区別する。$E_{12}$ 中心は $F_{504}=0$ にある。非形式化では任意形式級数を評価せず、各 cohomological degree の有限補助重みと各 arity の有限計算を用いる。自由な $HH^3$ 方向と、strictly cyclic な整数最小模型の問題は残る。

### 次の Cloud Codex タスク：幾何的開部分の全体性

研究ノートの「M2：全平滑開集合の標識と幾何的開埋込み」と「M4：全係数の正規形と内在的圏モジュライ同値」、本文 `marked-k3-essential-image.tex` を読む。任意の代数閉体上の $H_{30}$ 豊富な $M$ 標識付き K3 に対し、豊富標識が強制する境界と種数一束から、重み $(1,6,14,21)$・次数42の係数族を復元する。開埋込みが既にあるため、全幾何学的点での実現が示せれば非被約・混標数基底の族の同値も従う。

まず種数一束が楕円的となる条件を調べ、標数二・三の quasi-elliptic の可能性を扱う。境界の極の濾過から必要な切断環の生成元と関係を得る方法、または各標数の一般 Weierstrass 正規形から重み付き模型を回収する方法で、一つの限定定理または具体的な補集合を決定する。通常の Weierstrass 同型が標識境界の同型へ持ち上がるとは仮定しない。

| 課題 | 現在の到達点 | 残る終了条件 |
| --- | --- | --- |
| M1 | 十二 $B$ 標識の内在的定義、全正列の構成、CY による binary 積の決定、proper 圏の全対象分類 | Noether site では完了。全非 Noether 基底の内在的定義との比較は別途 |
| M2 | 全 $D(F_{504})$ の原始標識・相対豊富性、全整数上の開埋込み、豊富標識からの境界復元 | 開部分が全 $H_{30}$ 豊富標識付き K3 を尽くすか。全幾何学的点の正規形、とくに標数二・三 |
| M3 | 十二標識付き全 Morita 射の座標復元、核の消滅、CY スカラー、一意な二同型と fppf 降下 | Noether site の古典的同値では完了。保存 homotopy を追加する高次モジュライは含めない |
| M4 | 各 cohomological degree の有限摂動移送、全可換環上の arity 正規形、Noether 基底の内在的スタック同値、smoothness と $F_{504}$ の同値 | 古典的非形式比較は完了。derived moduli、全基底の内在的定義への拡張は別途 |

四十三の最小性は「連続する切断加群の通常 Hom と合成だけ」に限る。全圏の Morita 同値では四十二対象から Koszul 立方体で全 twist へ延長できるが、四十二の最小性は未主張である。十二標識からの列の構成には全圏の評価写像と有限 fiber を使う。特異中心の $\alpha_7$・標数 $2,3$ の慣性と、平滑 wild 部分の étale $C_7$ を区別する。全係数の proper 圏スタックと平滑 K3 部分を分け、全係数スタックから DM への Hodge 保存射にある $385$ の指標障害を消したとしない。

## 第二目標：整数係数の族としての HMS

第一目標の比較を用い、実際の relative Fukaya 圏と $\operatorname{Perf}(Y_{\Psi(q)})$ を、原始 CY 類・指定標識・基底変換を保つ族として比較する。B 側の MF/stack/解消間の Morita 同値と、A–B の HMS を区別する。

最初は **一つの明示的なエネルギー完備 Novikov 領域**を選び、$\mathbf Z[1/6]$ 係数で相対生成性を証明する。GHHPS の GP 中心 $-x_0xyz$ と $E_{12}$ 中心は異なり、現行の族同型は三頂点係数 $a,b,c$ の逆転を要する。$abc$ が単元になる基底と完備化の順序を先に指定し、全形式環上の同型を推定しない。

| 課題 | 内容 | 終了条件 |
| --- | --- | --- |
| H1 | 係数環・chamber・三頂点の局所化・対象の曲率/包絡を固定する | GHHPS Proposition 3.5 と現行 B 側比較が同じ基底で合成できる |
| H2 | 指定 Fukaya 部分圏の relative split-generation | 整 open–closed で単位を係数 $1$ で回収する計算と相対生成定理、または相対対角の生成証明 |
| H3 | 全圏の族同値と原始 CY 保存 | 体ごとの生成性からの飛躍を避け、選んだ整数係数基底上の定理を証明する |
| H4 | 標数 $2,3$ と領域間の貼り合わせへ拡張する | 必要な模型変更・障害・成立範囲を決定する |

GHHPS Theorem C は本例の $\mathrm{lcm}=6$ により標数 $7$ を既に含む体上 HMS であり、それ自体を新定理にしない。原始 Betti 格子・全整数 VSHS・Frobenius・境界モノドロミーは、M/H 各段階で必要となる構造を個別に比較する。strictly cyclic な整数最小模型を、全作業の未証明の前提にしない。

## 利用する現行成果と証明の所在

以下は現行原稿に証明がある入力であり、この方針改訂による全証明の再検証を意味しない。有限検算・組版・保存の実行状態は `README.md` を正本とする。e14/k3-modular の未公表成果には依存しない。

| 入力 | 本文の再開先 | 使用時の限界 |
| --- | --- | --- |
| 自然接比較と全 Artin homotopy groupoid 同値 | `thm:ams-natural-tangent-isomorphism`、`thm:ams-artin-groupoid-equivalence`、`thm:ams-scaled-artin-groupoid` | 中央形式近傍、指定積・単位・冪等元・homotopy 商。非形式化は次行の独立した arity 論証を用いる |
| 全係数の実 MF 移送・大域最小正規形 | `lem:marked-degreewise-polynomial-transfer`、`thm:marked-global-minimal-normal-form` | 全可換環。各次数・各 arity ごとの有限性であり、一様有限 arity や任意形式級数の評価は主張しない |
| 内在的 proper/smooth 圏の全対象分類 | `prop:marked-intrinsic-proper-realization`、`lem:marked-categorical-smooth-discriminant`、`thm:marked-intrinsic-moduli-equivalence` | Noether fppf site、原始 right CY 類全体と十二 $B$ 標識を保存。strict cyclic 模型や derived moduli の比較ではない |
| 全 Noether 基底・全21係数の Perf window と境界 McKay | `thm:ams-relative-perfect-window`、`thm:ams-boundary-resolution-morita` | 内部特異点は解消しない。全特異圏・全 Dbcoh の同値ではない |
| 原始 CY 類・平滑開集合 | `thm:ams-integral-right-cy`、`cor:ams-mckay-cyclic-preservation`、`thm:boundary-smooth-left-cy`、`cor:critical-discriminant-504` | $D(F_{504})$ 上で left/right、全係数では right。指定類の基底変換と全 negative-cyclic 複体の基底変換を区別 |
| 全平滑開集合の標識・幾何的開埋込み | `thm:marked-boundary-ample`、`thm:marked-k3-full-faithfulness`、`thm:marked-k3-open-immersion`、`cor:marked-geometric-surjectivity-reduction` | 全整数、非被約基底を含む。全像分類は各代数閉体上の点の実現に帰着し、まだ未証明 |
| 有限窓の座標復元 | `thm:marked-finite-graded-reconstruction`、`cor:marked-finite-categorical-reconstruction`、`prop:marked-window-length-sharp` | 通常 Hom と全圏同値を区別。43 の下限は連続通常 Hom 窓についてのみ |
| 十二標識からの全正列 | `lem:marked-twelve-hom-all-bases`、`thm:marked-twelve-flag-reconstruction` | 全係数・Noether 基底。内在的列の構成と全対象分類は別の論証で結ぶ |
| 全 Morita 射の復元・CY 比較 | `thm:marked-twelve-morita-full-faithfulness`、`thm:marked-finite-morita-rigidity`、`cor:marked-morita-cy-scalar` | 全圏・全 twist の高次情報を用いる。43 通常 Hom 最小性、42 Morita 十分性、十二標識を区別 |
| 既存の整周期比較 | `thm:weierstrass-marked-open`、`thm:integral-ten-dimensional-period` | 旧 $\mathscr W_D$ 上の周期比較と、全 $D(F_{504})$ の K3 モジュライへの開埋込みを区別。Shimura 側の射程を自動的に拡張しない |
| 整 Hodge/Fourier 環、wild 欠損、A6 応用 | 主稿§7–11、ノートの対応する節 | 全特殊ファイバー切断の比較・SO 重み252の差・一般素数への拡張・最小全表示は未完 |

## 公表と補助課題

第一目標の比較定理、第二目標の整族 HMS は、証明できた成立範囲ごとに公表単位を判断する。主原稿 `papers/e12-arithmetic.tex` に有効な証明を保持し、未完成の目標を完成論文として扱わない。独立稿を作る際は内容を表す名前を付け、役割と正本を README と本方針に明記し、本文を複製しない。

既存の二公表単位「整 K3 Hodge 環・wild 基底変換・導手」と「A6 整不変式・正規化・Buchsbaum 構造・BPGL/BPU 応用」は保持する。新規性・一次文献・証明の監査は継続し、誤りが見つかれば第一・第二目標への依存も更新する。詳細な留保課題はノートの「補助課題の再開先」に置く。全混合環の巨大な最小表示、一般素数の大量列挙、Frobenius の一般理論へ自動的に主課題を切り替えない。

## 一般原則と保存許可

数学的重要性、新規性、理解、応用、正確性、実現可能性を総合して方針を更新する。変更時は現在有効な理由と元目標の解決部分・残存部分を整理し、時系列の作業日誌を蓄積しない。

証明済み、仮定付き、未完成、予想、計算的観察を区別する。仮定・出典・証明の所在を明記し、誤りの依存先も訂正する。原稿の証明、今回の論理点検、計算、形式証明は別々に報告する。公表前に一次資料と先行性を徹底確認する。

方針・ノート・本文と必要な再現資産だけから再開できる現行一式を維持する。有効な証明や再取得困難な着想は保持し、旧版・重複・ログ・キャッシュ・組版中間物を混ぜない。日本語LuaLaTeXで成果の論理順に構成する。

本研究はGitHub管理段階にあり、mainを正本とする。Libraryへの定常的な二重保存・ZIP作成は行わず、push不能時の緊急保存または別途依頼時だけ用いる。通常コミットとmainへのpushは承諾不要、長時間作業は15〜30分ごとに保存。他者の変更を保持しforce push・GitHub Actionsを行わない。PDFはGit追跡しない。既存保存物は明示指示なしに削除しない。

区切りには先に研究資料を保存し、その内容でresearch-hubの到達点・確実性・核心・次の一手・依存・正本・確認日を更新する。他研究と並行変更を保持する。研究保存・組版・計算・hub反映をそれぞれ確認し、未実施事項を明示する。
