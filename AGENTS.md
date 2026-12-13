# 研究リポジトリの作業指示

2026-12-13 / v0.50

## ユーザー指定の優先順位

1. **第一目標：標識付き圏のモジュライと、標識付きK3曲面のモジュライを整数上で比較する。** 非形式の古典的モジュライについて、標識・射とその同一視・基底変換・降下を定義し、比較関手の充満忠実性と本質的全射性を証明する。
2. **第二目標：整数係数の族としてのHMS。** 正確に指定したNovikov領域で、Fukaya側の相対生成性と原始CY構造を保つ全圏比較を証明する。
3. 第一目標は、固定したH30豊富標識と全スキームの古典的 fppf siteについて比較同値を証明済みである。第二目標は固定した鏡写像について、完備モノイド環の平滑開集合上で全素数を残す族同値の証明がある。既存の整族HMSの公表監査は課題Aとして継続する。原始標構を保つ同値を定理3.192にまとめた。公表前には共通の球面を使う継続、中央の積分traceと向きの証明を監査し、補正前の符号の数値を調べる。Hodge実現、Frobenius、巨大な不変式表示、一般素数への拡張を、依存理由なく先行必須課題へ置き換えない。既存の有効な成果は保持する。

4. **第三目標：全素数の算術的Hodge鏡映対称性。第四目標：整保型形式論の圏論的・シンプレクティックな構成。** [研究方針のA–G](00_research_plan.md#統合長期計画-agユーザー指定) を研究目標とする。A（監査・公表）とB（整数cyclic homology・接続）を優先し、C（原始階数12）、D（Hasse・形式Brauer群）、F（整数周期・Fourier）の独立部分を並行する。E（TC^-・TP/Frobenius）とG（Borcherds積・special cycles）は必要な入力を確立して進める。既存定理と新目標を区別し、具体的な証明・計算・障害を得る。詳細の正本は研究方針。

Cloud Codexでの環境設定・研究開始文は [CODEX.md](CODEX.md)。数学的な着手点と達成基準の正本は [研究方針](00_research_plan.md)。Noether基底の内在的な圏モジュライとH30豊富な標識付きK3の全整数上の同値を入力とする。quasi-elliptic除外と有限jetによる全標数のWeierstrass復元は `marked-k3-essential-image.tex` に証明がある。第二目標の再開先は `ams-novikov.tex` 、`ams-novikov-period.tex`、`ams-marked-continuation.tex`、`ams-cone-descent.tex`、`ams-geometric-transport.tex`、`ams-framed-integral-hms.tex`。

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

## 本研究の必須区別

- 詳細な算術的規格化・仮定・検算の射程は [研究ノート](01_research_notes.md) の課題別注意と現行定理を参照する。writable boxは使わない。公開研究草稿・未投稿で、網羅的新規性確認は未完。
- 中央Artin比較のE12中心は `F504=0` の特異中心である。非形式比較には別の証明を与えた。各cohomological degreeの補助重みの有限性による非完備transfer、arity帰納、既存の全Morita射の復元と降下を組み合わせ、Noether fppf site上の内在的分類を得る。全基底への延長は定理3.428を使う。形式Rees級数のt=1への評価を証明の代用にしない。
- 古典的係数商、homotopy gauge groupoid、非切断derived moduliを区別する。自由なHH³方向を消したことにせず、HH³非零だけで障害写像の非零性も断定しない。
- 圏側は普遍MF族の像を定義とせず、必要な実対象・矢・十二冪等元・単位・固定積を内在的に指定する。Mukai格子の標識だけで自己同値の核を除いたとしない。CY frameを固定するGの商と、CY直線を扱うG⋊Gmの商を区別する。
- M=U⊕E8(-1)はrank10、M⊥⊂H²はrank12、全Mukai実現はrank24。原始部分は実現の直交補であり、K3圏の半直交分解を仮定しない。
- 全21係数・任意可換基底のMF／weighted stack／境界解消YのPerf比較は、非形式の圏モジュライ分類とは別。Yの内部特異点は残り得る。D(F504)上のM標識・H_nの相対豊富性・幾何側完全忠実性は、境界曲線と極の濾過から直接証明した。内部RDPを追加解消する族へのH_nの豊富性や、一般Weierstrass同型の境界解消への持上げは自動ではない。
- 十二対象と次数零の道代数Bの標識から、固定境界加群と普遍拡大で全正切断加群列を構成できる。十二B標識付きMorita射は座標同型から完全に復元され、核は零である。内在的なproper圏は全係数族から来て、smoothnessはF504の可逆性と同値である。全標数の幾何学的点の実現と既存の開埋込みにより、smooth部分はH30豊富な標識付きK3全体と全スキームの fppf site 上で同値である。§3.137 の随伴の基底変更は非Noether基底での直接の Perf window を要しない。別chamber・nef標識は含めない。CY標構の固定は復元スカラーt=1に対応する。43は通常Homと合成だけを使う連続列の最小長、42は全圏のMorita同値に対する十分長であり、その最小性は主張しない。
- 自己同型はLie代数だけでなく群関手で比較する。特異中心のα7、p2/p3の非可換有限群scheme、平滑部分のétale C7は別。全WからDMへのHodge保存射には385の指標障害があり、平滑部分の比較と境界の延長を分ける。
- proper/right CY functional、smooth/left negative-cyclic class、strict cyclic最小模型を区別する。指定CY類の基底変換はnegative-cyclic複体全体の基底変換同型ではない。
- GHHPS Proposition 3.5の整数形式部分圏比較とTheorem Cの体上生成性を区別する。本例のlcmは6で標数7は既知HMSの射程に入る。GPの積単項式中心とE12中心は異なり、三頂点係数の可逆化を明示する。指定した局所化上の整族比較では、Cardyと有限bar分解から相対生成性を得た。二十一の中央ラベルでの反転を除く一致、四十二ラベルでの反転の排除（§3.99 では連続二十二で十分）、有限個の錐での同時構成と、任意の継続でのtraceの保存を区別する。
- 整Hodge環の同定と特殊ファイバーの全切断環比較は別。C/Aを一つのK3圏のHH torsionと同一視しない。
- §§3.44–3.175では、負巡回複体の整比較、原始階数12の濾過と対、形式Brauer群と高さを扱う。GS の接続入力と定理3.213の独立な水平性、水平な半線型写像とcyclotomic Frobenius、判別式からの積指数の抽出と曲線計数を区別する。閉鏡写像は定理3.224の逆代入と先頭符号を使う。定理3.265は幾何側の結晶作用を決定した。§3.67 と §3.77 は通常の円板理論を使う別証で追加の区間族を監査する。§§3.80–83 は通常の語から水平な負巡回比較を構成し、三族の追加の解析と向きを仮定して既存の OC と同定する。§3.82 で正の微小角を使い、先頭を含む子を除外。§3.87 は有限範囲の相対小摂動、§3.88 は準位集合に適合する Morse 出力を使う。通常の円板の解析・向きと巡回の対は入力。§3.84 の超特異部分への制限は全係数側に限る。§3.75 の相対 Nygaard と §3.76 の完全な標数 p の基底上の絶対 TC⁻・TP の比較を区別する。
- §§3.95–98 の五族の方法では通常の円板・向きと通常の OC の擬同型・対を使い、巡回の対も結論にする。同じ積の §3.96 と積も変える §3.111 の仮定を区別する。§3.99 の二十一個での四入力の検算は §3.108 の全入力の反転とは独立。§§3.100–101 の尺度は全素数、二つの自然比較との照合は奇素数の完全体での指定 K3。§§3.102–105 の超特異性の検査では球面加群模型の指定が必要。§§3.106–107 の分数の傾きは切断を整にする最小冪の付値についてのもの。
- §§3.108–114 では中央反転の連続22個と巡回作用の10個を区別する。後者の下界は単位類だけの判定。自己同値の像の直交群は B の標識が張る部分で作用する。§3.115 の TC の十成分は微分までの同定。§§3.116–118 の入力数86は方程式を経由する場合。§§3.119–120 の固定幅検査が全精度で不十分となる例を保持する。
- §§3.121–126 の十四個は非連続。入力数の下界は全係数側の標構付き問題。最高点の cap と混合模型の向きを区別する。§§3.127–130 の一導分の指定ホモトピーと §3.135 の全方向で各辺の一次項を固定した構成を区別する。§3.136 の右辺は絶対 de Rham。§§3.131–132 は標数 p の中間基底変更後の TC₁ と有限係数の偶数次の像。§3.133 の障害の数値は一対象、§3.134 の有限判定は独立な変数での一次元。
- §§3.137–139 ではスタック化と単一の大域表示、符号の式と整数模型の実現を区別する。§§3.140–143 は全方向の合成、積・対と絶対 de Rham の二入力の比較。最後の差は二で消える。普遍基底では非零（定理3.483）。§3.144 の最小数は入力数2p以下の全係数側。§§3.145–146 の標数三の行列は十三曲線で検算。§§3.147–149 は標数 p の閉変数上。二での対の障害群の商から実際の類の非消滅を推論しない。§§3.150–151 の全対数での傾きの二分は一般の有限停止判定を含まない。
- §§3.152–154 の全係数比較は内部の特異点を残す。§3.155 の符号は整数模型と貼合せが条件。§§3.156–161 では絶対杯積の二捩れを標数二で全変形方向を残して測る。固定曲面や曲線への引戻し、相対 HMS の障害とは異なる。§§3.162–163 の三次式は四次に延びない。§§3.164–167 の有限エタール局所での対の規格化から元の基底での消滅は出ない。§§3.168–170 の有限停止には切断や変数の仮定がある。
- §3.171 の Cox 環は標識格子の多重切断環であり、特異中心の標数零だけなら既知の公式がある。§§3.172–175 は u=0 とし基底形式を残す。補正積の厳密結合性、二入力のホモトピー、全高次の比較は別。厳密可換模型の存在判定での同型は導来圏内での積に対するもの。鏡写像短稿の先行性には Tang 草稿との重複を含める。

## 環境と検証の入口

リポジトリ直下で実行する。

```bash
bash scripts/setup_codex.sh
bash scripts/setup_codex.sh --check
.venv/bin/python scripts/verify_e12_weighted_trace.py
latexmk
```

- セットアップshellのPATHが後続タスクに残るとは仮定せず、Python計算は `.venv/bin/python` を使う。依存・TeXの設定と不足時の手順はCODEX.md。
- 今回の主張に必要な検証だけを選ぶ。周期・Tate行列・Čech符号は `verify_e12_framed_hms.py`。四次積の次数・反転・二つの四角形は `verify_e12_continuation.py`、Novikov基底の支持不等式と指数行列は `verify_e12_novikov.py`、判別式の先頭項は `verify_e12_novikov_leading.py`。全平滑開集合の境界交点数・有限列・標数3の障害、Koszul立方体・Clifford演算・境界切断加群の整数入力は `verify_e12_marked_reconstruction.py`、形式同型復元の有限入力は `verify_e12_tangent_reconstruction.py`、中心慣性は `verify_e12_central_stabilizers.py`、境界解消は `verify_e12_integral_mckay.py`。原始格子、接続、形式群、高さはそれぞれ `verify_e12_primitive.py`、`verify_e12_log_connection.py`、`verify_e12_formal_brauer.py`、`verify_e12_height_strata.py`。GS 角領域は `verify_e12_angular_faces.py`、標数2・7は `verify_e12_binary_height.py` と `verify_e12_seven_height.cpp`。鏡写像は `verify_e12_mirror_cartier.py` と `verify_e12_mirror_integrality.py`。標数7の微分、アフィン境界、非整性は seven_artin、affine、mirror_defect。超特異層・Nygaard・OC・分母と指数の検算は supersingular、cyclotomic、oc_obstruction、mirror_denominator、mirror_exponent。固定素数での桁上がりは mirror_carry、指定した対数の検査は carry_finite、超特異部分の交叉は supersingular_special、special_excess、artin_fitting。五族の演算は oc_cartan、oc_apex、中央の積は sign_eight、sign_window、超特異部分は module_jets、branch_rank、負の閉路は carry_slope。符号の窓は sign_all_orders と sign_proper、巡回作用は root_twists、切断は section_modules、傾きは rational_slopes。球面標識と Hasse は spherical_grid、cap は cap_normalization、合成と超接続は mixed_simplices と flat_lift、行列は section_mf、一次元は line_power。全手順と実行範囲はREADMEにある。
- 有限検算を全次数証明、モジュライ同値、形式証明器の検証としない。依存を変えていない旧大規模窓を定常的に再実行しない。
- `.latexmkrc` と `.vscode/` を使い、PDFとSyncTeXはbuild/へ出力する。`.venv/`、PDF、組版中間物はGitで追跡しない。原稿・設定の変更では必要な組版と参照確認を行い、未実行・環境不足も明記する。
