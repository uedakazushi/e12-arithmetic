# 現行研究方針

2026-12-14 / v0.67

## 入口・正本・選択した目標

本研究の正本は [e12-arithmetic の main](https://github.com/uedakazushi/e12-arithmetic/tree/main)、全研究の入口は [research-hub](https://github.com/uedakazushi/research-hub)。再開時は本方針と [AGENTS.md](AGENTS.md) を読み、下の公表単位から必要な原稿・ノートへ進む。[技術案内](research/technical-guide.md) は A–G の到達点、注意事項の所在、再現コマンドをまとめる。全資料の通読は不要である。

最終的な目標は、`M=U⊕E8(−1)` 標識付き K3 を原型として、Hodge 理論・算術幾何・整保型形式の圏論的起源を明らかにすることである。**当面は三本の主要論文の論理と先行研究上の位置を固め、読者が個別に評価できる形で公表する。** 大きな総合稿を拡張し続けることより、全整数のモジュライ比較、整 Hodge/Fourier 環と wild 還元、整相対 HMS の三つの中心結果を検証可能にすることを優先する。

## 公表単位と達成基準

| 原稿 | 中心結果と射程 | 公表判断に必要な残作業 |
| --- | --- | --- |
| [e12-arithmetic.tex](papers/e12-arithmetic.tex)（主稿） | 十二 B 標識付き proper CY 圏の古典的 fppf モジュライを全係数族から復元し、全 Morita 射と降下を比較する。smooth 部分は H30 が豊富な M 標識付き K3 と全スキーム上で同値 | arity 正規形・実 MF 移送・全 Morita 射の剛性・非 Noether 降下・K3 の本質的全射性を、定理の仮定から監査する。標数零の既知結果との差を Introduction で明示する |
| [integral-orthogonal-forms.tex](papers/integral-orthogonal-forms.tex) | 全整数の粗空間、CY/Hodge/Fourier 整格子と原始 determinant 形式、標数2の SO 切断欠損、標数7の全重み欠損と第四 Veronese、一節点の局所比較 | 粗商から整格子・wild 差までの独立した算術核を整備済み。原始 cusp/frame、全垂直成分の検出、整模型の引用仮定、全次数 Hermite 論証、一節点の幾何入力の独立監査を進める |
| [arithmetic-hms.tex](papers/arithmetic-hms.tex) | 指定 Novikov 局所化・相対幾何・正の MC データでの整全圏 HMS。全素数の共通領域、相対生成性、基底変更、CY 規格化、ordinary な算術的帰結 | 一般環の有限 bar 生成と Cardy/OC の鎖、補助単位と原始性、非平坦基底変更の新対象条件を独立に点検する。GS 接続比較を使う範囲を CY 規格化に限定して表示する |
| [mirror-map-integrality.tex](papers/mirror-map-integrality.tex) | 正規化定数項の整性と、非 Fano の逆・有限判定・分母増大・最小冪の傾きに関する追加結果 | Tang 草稿等との定理ごとの差分を確認し、独自の中心定理を確定してから独立公表を判断する。重複する核心だけを新規性に数えない |
| [e12-research-volume.tex](papers/e12-research-volume.tex) | 三本の主結果に収めない有効な算術的実現・不変式・明示式・証明の参照先 | 技術的成果を保持し、論文との依存・参照を揃える。総合稿全体の追加拡張や一括投稿は当面の目標にしない |

粗モジュライと整保型形式を別々の独立稿に分けると、全整数の幾何入力と Fourier 格子の依存が重複するため、一つの算術稿に統合する。証明の共通部分は同じ節ソースを用い、内容の有用性を保つ。主稿の命名のために独立した HMS や算術稿を無理に統合しない。

## 現在の主張の状態

三本の中心結果と A–G の多数の実現には**本文の証明がある**。これは今回全てを再証明したこと、形式証明器で確認したこと、網羅的な新規性調査、外部査読の完了を意味しない。局所的な点検と有限検算は [研究ノート](01_research_notes.md) に対象を記し、今回の組版・検算・保存は [README の確認状態](README.md#確認状態) にまとめる。追加仮定を伴う結果は以下のように限定する。

- 主稿は古典的 fppf スタックと H30 豊富な chamber を扱う。全 derived moduli、全 chamber、nef 標識への拡張は含まない。43 項の通常 Hom 復元、十一項の厚い生成、十二 B 標識を使う全射復元は異なる主張である。
- 算術稿の `Spec R`、半安定直線版の `Proj R`、smooth 部分 `D_+(F504)` を区別する。不安定集合は `V(R_+S)`（S は係数環）。全整数の整格子の同定から、任意の非平坦基底変更後の全切断環の同定は出ない。
- 標数2では `B_SO/C_char=Ann(κ(g))(-252)`。κ が零なら欠損は `R/2(-252)` であり、欠損が零になるのではない。κ の大域消滅、最初の欠損の重み252は未決である。標数7の `C7/A7=T0(-6)⊕T0(-34)⊕T0(-38)` は全次数の構造証明による。全欠損重みが 2 mod 4 なので `A7^(4)=C7^(4)` と Proj の一致を得る。
- 原始化は `τ252=s252/(4·3^20)`、`F504=−Δ504/(16·3^39)`、算術 determinant 平方類は `−3Δ504`。標数2の向き被覆、法4合同、一節点の持上げ因子を複素の因子比較だけから結論しない。一節点の圏論的解釈には滑らか固有な同時解消と代数化を明示的に用いる。
- HMS は固定相対全圏の比較である。GHHPS Prop. 3.5 の整数部分圏と体上の Theorem C を分ける。本例の最小公倍数は6なので標数7は既知の体上 HMS の射程にある。新規性候補は一般環での相対生成、2・3を含む共通領域、CY 規格化とその算術的帰結に絞る。
- HMS 公表稿の全正標数ファイバーは ordinary。総合稿の全係数 K3 側の高さ層・超特異部分や、絶対 TC⁻/TP 比較を同じ定理に含めない。Novikov 基底への有限体特殊化は自動ではない。

## 公表主定理からの依存表

| 監査対象 | 最初に読む証明 | 確認する接続点 |
| --- | --- | --- |
| 内在的な圏の分類と射 | [marked-morita-rigidity](papers/sections/marked-morita-rigidity.tex)、[marked-integral-deformations](papers/sections/marked-integral-deformations.tex)、[marked-twelve-flag](papers/sections/marked-twelve-flag.tex) | 形式中心から実族への移送、全 arity、標識と CY スカラー、矢の完全忠実性 |
| 全スキームと K3 の本質的像 | [marked-k3-moduli](papers/sections/marked-k3-moduli.tex)、[marked-k3-essential-image](papers/sections/marked-k3-essential-image.tex)、[marked-arbitrary](papers/sections/ams-marked-arbitrary.tex) | Noether 基底での構成と非 Noether 降下、全標数の幾何点、豊富性、準楕円の場合 |
| 粗商と整 Fourier 格子 | [modular-quotient](papers/sections/modular-quotient.tex)、[modular-fourier](papers/sections/modular-fourier.tex)、[wild-integral](papers/sections/wild-integral.tex) | 作用射の有限性・収縮・半安定性、原始 cusp/frame、Gauss 付値と全垂直成分、KM A.6 と自己双対拡大上の A.5/HMP |
| wild 還元と局所幾何 | [wild-orientation](papers/sections/wild-orientation.tex)、[wild-seven](papers/sections/wild-seven.tex)、[wild-nodal](papers/sections/wild-nodal.tex) | κ と欠損の区別、Hermite/norm/resultant の全次数整両立、形式 A1 と同時解消の入力 |
| 整 HMS と生成 | [arithmetic-hms-category](papers/sections/arithmetic-hms-category.tex)、[generation](papers/sections/arithmetic-hms-generation.tex)、[full](papers/sections/arithmetic-hms-full.tex)、[basechange](papers/sections/arithmetic-hms-basechange.tex) | 部分圏から相対全圏、Cardy の空語、有限 bar、正の挿入と完備化、任意基底変更と新対象 |
| 周期・CY と算術的帰結 | [arithmetic-hms-period](papers/sections/arithmetic-hms-period.tex)、[arithmetic](papers/sections/arithmetic-hms-arithmetic.tex) | GS 接続の外部入力、先頭符号と逆鏡写像、形式群と全正標数の ordinary 性、原始射影 |

## 優先する追加作業

1. **三本の主定理の証明経路を閉じる。** 上表の境界部分を優先して、主張・仮定・入力定理・証明箇所を突き合わせる。穴が見つかった場合は局所修復または正確な条件付き定理への変更を行い、要約と依存先も更新する。巨大な全テスト実行で証明監査を代用しない。
2. **算術稿の全整数比較を独立に監査する。** 粗商、全垂直成分、原始 cusp/frame、判別因子を共有節に整備した。次はその論証を入力の適用条件から点検し、標数2と7の差までの依存を閉じる。既知の複素 Proj・標数零圏モジュライ・一般論と、本研究の具体的な整数比較を分ける。
3. **鏡写像短稿の独自部分を確定する。** Tang 草稿と Bleau–Sheridan、Adolphson–Sperber 等の一次資料を定理ごとに比較する。非 Fano 条件の必要十分性、有限判定、分母増大・最小冪・有理傾きのどれが独立の中心になるかを決める。証明を失わず、重複部分の役割を変更する。
4. **公表用の読者導線を完成する。** 三本の Introduction、仮定、定理、証明、companion 入力、文献を対応させ、対象稿の組版と参照を確認する。著者表示・謝辞・投稿先・公開時期は著者の判断事項として残す。未投稿・外部査読前であることを維持する。

## A–G の継続方針と停止条件

A は上記の既存成果監査・公表、B は整 cyclic/接続、C は原始階数12、D は Hasse/形式 Brauer/高さ、E は TC⁻・TP/Frobenius、F は整数周期/Fourier、G は Borcherds/special cycles である。各分野には既に多数の成果があり、[技術案内の到達点と差分](research/technical-guide.md#ag-status) からノートと証明へ進む。A 以外の追加探索は、三本の公表に必要な穴の修復、または著者が選んだ具体的課題に限って再開する。

長期的に価値が高いのは、**既存の原始結晶・対・Frobenius の主張を監査した上で、固定素数・明示基底における全十二成分の法 pⁿ の出力を、A 側の有限演算から直接計算すること**である。結晶の存在を新しい目標として立て直さない。幾何側で復元した曲面や既知の Frobenius 行列を計算入力に使う比較、有限長 Witt による傾き一未満の実現、全十二成分の直接計算の差を明示する。完全な標数 p 基底・非完全基底・混標数と `can` の逆の定義域も課題の一部である。

大域的 κ の消滅、全 Shimura 特殊ファイバーの全切断、全境界周期射、大域的 Borcherds 積の圏構成、全不変式環の最小表示、高次障害の網羅計算は、独立した再開理由がなければ停止を保つ。既存の有効な証明・反例・計算資産は削除しない。

## 一般原則と保存許可

ここからは本研究固有の次課題とは別の共通運用である。数学的重要性、新規性、理解、応用、正確性、実現可能性を総合し、現在有効な方針へ書き換える。証明済み・追加仮定付き・未完成・予想・有限観察を分け、本文の証明、今回の監査、有限検算、形式証明、外部査読の状態を混同しない。公表稿は原則日本語 LuaLaTeX とし、重要な先行研究の一次資料・仮定・引用箇所を確認する。

現行研究一式は方針・ノート・公表稿と必要な再現資産からなる。有効な成果を統合し、日誌・旧版・重複証明を蓄積しない。再取得困難な例、反例、障害、入力、証明書は保持する。誤りは依存先と要約にも反映する。主原稿は `papers/e12-arithmetic.tex` とし、新規整備時は hub の論文テンプレートと組版設定を参照する。

本 repo は GitHub の main を正本とし、研究の区切りで承諾なしに通常コミット・push を行う。長時間作業は15〜30分を目安に保存し、並行変更を保持する。force push と GitHub Actions の追加・起動は行わない。PDF・中間物・キャッシュは原則追跡しない。GitHub 段階では Library への定常二重保存は不要で、push 不能時の緊急保存または別途指定に用いる。GitHub 管理前の新研究は区切りごとに現行 bundle を Library に保存する。既存 Library ファイルの削除は明示指示を要する。

区切りではまず本 repo を保存し、次に hub の最新内容を確認して該当項目を更新する。主要到達点、確実性、核心、次の一手、関係、正本、実際の確認日を反映し、他研究と並行変更を保持する。repo 保存と hub 更新は別に確認し、失敗時は未反映内容と理由を報告する。参照・必要な組版と計算・再現手順を確認し、生成・証明監査・計算・組版・表示・保存の実際の状態だけを報告する。詳しい実行規則は [AGENTS.md](AGENTS.md) にある。
