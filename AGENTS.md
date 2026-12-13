# 研究リポジトリの作業指示

2026-12-14 / v0.67

## 再開の入口と現在の優先順位

全研究の入口は [research-hub](https://github.com/uedakazushi/research-hub)。本研究の正本は [e12-arithmetic の main](https://github.com/uedakazushi/e12-arithmetic/tree/main) である。再開時は hub の該当項目、本ファイル、[現行研究方針](00_research_plan.md) を読む。詳細は着手課題に対応する [研究ノート](01_research_notes.md)、[技術案内](research/technical-guide.md)、原稿だけを参照し、全資料の通読や全検算の実行を開始条件にしない。

**現在は三本の主要論文の証明監査・再編・公表準備を優先する。** 主たる公表稿は `papers/e12-arithmetic.tex`（整数上の標識付き圏モジュライ）。`papers/integral-orthogonal-forms.tex` は粗モジュライ・整 Hodge/Fourier 環・wild 還元を一つの論理にまとめ、`papers/arithmetic-hms.tex` は指定相対族の整 HMS を扱う。鏡写像短稿は先行研究との差分を再評価する。総合研究稿は有効な詳細成果と証明の参照先として保持する。

既存の A–G の算術的実現を未着手に戻さない。原始階数12の結晶・対・Frobenius、TC⁻/TP、Witt 実現には既に本文の主張があり、次は仮定・証明依存の監査と直接計算の差分の特定である。新しい枝や大計算を自動的に追加しない。大域的 κ、全 Shimura 特殊ファイバーの切断環、全境界周期射、Borcherds 積の大域的圏構成は三本の公表条件に含めない。

## 本研究で必ず保つ区別

- 十二 B 標識付き proper 圏の古典的 fppf スタック、smooth 部分、半安定直線版の粗空間を区別する。主稿の幾何側は H30 が豊富な M 標識付き K3 であり、他の chamber・nef 標識・非切断 derived moduli を含めない。全 Morita 射の復元と非 Noether 基底への降下は、それぞれ本文の証明を用いる。
- `M=U⊕E8(−1)` は階数10、原始部分は階数12、全 Mukai 実現は階数24。原始部分は対の直交因子であり、K3 圏の半直交分解を仮定しない。形式 Rees 級数を `t=1` で評価するだけでは非形式比較にならない。
- 整 HMS は局所化した Novikov 基底、固定した相対幾何・対象と正の Maurer–Cartan データ上の主張である。GHHPS の整数部分圏比較、一般環での有限 bar 生成、非平坦基底変更後に許す新対象を分ける。GS の接続比較は CY 規格化の入力であり、全圏の生成性の入力ではない。
- right CY functional、left negative-cyclic class、strict cyclic 模型を区別する。指定 CY 類の基底変更は負巡回複体全体の基底変更同型ではない。通常の円板の解析・向き、鎖の恒等式、実際の計数による比較を同じ確認としない。
- 整 Hodge/Fourier 環、指標別格子の直和 `C_char`、SO の全切断環 `B_SO`、還元後の全切断環は別である。`B_SO/C_char=Ann(κ(g))(-252)` なので、κ の消滅は欠損の消滅を意味しない。標数7のアフィン環の非正規性と `A7^(4)=C7^(4)` による Proj の一致は両立する。
- 係数上の二次代数の基底変換と粗商の非平坦基底変換を同一視しない。一節点の形式計算には滑らか固有な同時解消の存在・代数化という幾何入力が別にある。KM Appendix A.6 の SO 埋込みと、自己双対な共通拡大上での A.5・HMP の Hodge 比較を分け、2020年訂正を参照する。
- 各算術実現の基底、完備化、局所化、Frobenius と `can` の定義域を明記する。Novikov 単項式を反転した基底に、任意の有限体点や `q=0` を仮定しない。全ての有限精度で得る出力と、一つの有限鎖模型で全 cyclotomic 構造を計算することを区別する。

細部は [比較・計算を使う際の検証条件](01_research_notes.md#validation-conditions) と現行定理を参照する。節番号だけを頼りに仮定を省略しない。

## 共通の研究・執筆原則

1. 数学的重要性、新規性、理解の深化、応用可能性、正確性、実現可能性から研究全体の価値を最大化する。方針は現在の目標、達成基準、主要到達点、核心、次の具体的な着手へ書き換える。研究固有の計画と一般原則・保存許可を分ける。
2. 本文に証明があること、今回の論理点検、有限検算、形式証明、外部査読を区別する。追加仮定付き、証明未完成、予想、計算的観察を明記し、主要主張の仮定・依存・証明の所在を示す。新規性未確認の成果を確定的新規性として宣伝しない。
3. 公表稿では重要な既知結果と書誌情報を一次資料で照合し、Introduction に既存結果との具体的な差分を書く。他研究から使う定理も仮定と出典を記す。未確認の文献内容を推測しない。
4. 別指定がなければ日本語 LuaLaTeX で書き、writable box は使わない。新規整備時は hub の [paper-template.tex](https://github.com/uedakazushi/research-hub/blob/main/papers/paper-template.tex) と [papers/README.md](https://github.com/uedakazushi/research-hub/blob/main/papers/README.md) を参照する。主原稿 `papers/e12-arithmetic.tex` は本文のある論文とし、索引で代用しない。
5. 有効な成果と十分な証明を現行論文に統合し、ノートには論文外の着想・例・反例・本質的障害・再取得困難な情報を保持する。旧会話、日誌、版ごとの追記、重複原稿、更新履歴を蓄積しない。軽量化を理由に数学的内容や検証可能性を失わない。
6. 誤りが判明したら依存先、本文、要約、方針、hub を訂正し、有用な反例や障害をノートに残す。主稿の改名・統合時は input、文献、分割原稿の root、README、方針、ビルド・エディタ設定を揃える。

## 保存許可と再現

- 現行資料だけで再開できるよう、必要なソース、入力、証明書、文献情報、依存関係、再現手順を保持する。元資料だけの有用な内容を移行・検証前に失わない。日付・版、ファイル名、参照、記法、主張の状態を整合させる。
- 研究の区切りでは追加承諾なしに通常コミットと `main` への push を行う。長時間作業は15〜30分を目安に保存する。他者の変更と最新 main を保持し、force push、GitHub Actions の追加・起動は行わない。指定公開範囲とアクセス制御を守る。
- GitHub 管理中は Library への定常的な二重保存や ZIP 作成は不要。push 不能時は成果を緊急保存し、未反映内容と理由を報告する。別途保存指定には従い、既存 Library ファイルを明示指示なしに削除しない。GitHub 管理開始前の新研究は、区切りごとに現行 bundle を承諾なしで Library に保存する。
- LuaLaTeX・latexmk と VS Code LaTeX Workshop の有効な既存設定を保持する。hub の [.latexmkrc](https://github.com/uedakazushi/research-hub/blob/main/.latexmkrc)、[settings.json](https://github.com/uedakazushi/research-hub/blob/main/.vscode/settings.json)、[extensions.json](https://github.com/uedakazushi/research-hub/blob/main/.vscode/extensions.json) を参照し、PDF と SyncTeX の出力を `build/` に揃える。program magic comment によるレシピ迂回にも注意する。
- 変更が影響する主張に必要な組版・検算・参照確認だけを選ぶ。生成、論理点検、計算、組版、表示確認、設定検査、VS Code UI 操作、GitHub 反映を別々に報告する。PDF・中間生成物・キャッシュ・旧版 ZIP は原則 Git 追跡しない。環境と手順は [CODEX.md](CODEX.md)、詳細な検査射程は [技術案内](research/technical-guide.md) を参照する。

## 研究の区切りで hub を更新する

まず本 repo の原稿・ノート・方針・README を保存する。その内容に基づき、research-hub の最新資料と適用指示を読み、該当項目の主要到達点、主張の確実性、未解決の核心、次の一手、依存関係、正本・再開先、実際の資料確認日を更新する。詳細 todo・証明・作業履歴は重複させず、実質的な変化がなければ日付だけ更新しない。他研究と並行変更を保持し、通常コミットで hub の main に反映する。本 repo の保存と hub 更新を別々に確認し、hub 更新不能時も研究成果を保存した上で未反映項目と理由を報告する。

共通原則の参照先は [CHATGPT_CUSTOM_INSTRUCTIONS.md](https://github.com/uedakazushi/research-hub/blob/main/CHATGPT_CUSTOM_INSTRUCTIONS.md)。実行に必要な規則は本ファイルにも記した。hub に接続できない場合も既存資料に基づく作業と保存を進め、未確認情報は推測しない。
