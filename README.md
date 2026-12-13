# E12 arithmetic

2026-12-14 / v0.67

`M=U⊕E8(−1)` 標識付き K3 と E12 圏を通じて、整数上のモジュライ、Hodge/Fourier 整格子、相対 HMS と算術的実現を研究する。正本は [GitHub main](https://github.com/uedakazushi/e12-arithmetic/tree/main)。最初に [研究方針](00_research_plan.md) と [AGENTS.md](AGENTS.md) を読み、課題に応じて原稿またはノートへ進む。現在は三本の主要論文の監査・再編・公表準備を優先する。公開研究草稿・未投稿であり、外部査読と網羅的新規性確認は未完である。

## 三本の主要論文

| 原稿 | 内容と役割 |
| --- | --- |
| [e12-arithmetic.tex](papers/e12-arithmetic.tex) | 主たる公表稿。十二 B 標識付き proper CY 圏の内在的な分類、全 Morita 射と全スキーム上の fppf 降下、H30 豊富な M 標識付き K3 との比較 |
| [integral-orthogonal-forms.tex](papers/integral-orthogonal-forms.tex) | 粗モジュライ `Spec R`・半安定直線版 `Proj R`、整 CY/Hodge/Fourier 環、原始 determinant、標数2の SO 切断欠損と標数7の全次数欠損、一節点比較を統合した算術稿 |
| [arithmetic-hms.tex](papers/arithmetic-hms.tex) | 指定相対幾何と局所化 Novikov 基底上の整全圏 HMS、有限 bar による相対生成、基底変更、CY 周期規格化、ordinary な算術的帰結 |

三本の中心主張には本文に証明がある。主張の適用域と追加入力、重点監査箇所は [主定理の依存表](00_research_plan.md#公表主定理からの依存表) を参照する。主稿は全 chamber や非切断 derived moduli を扱わず、算術稿の整格子同定は特殊ファイバーの全切断との同定を含まない。HMS は固定相対全圏の比較であり、全係数の高さ層・絶対 cyclotomic 理論を同時に主張するものではない。

標数2の `B_SO/C_char=Ann(κ(g))(-252)` では κ が零でも欠損は残る。κ の大域消滅・最初の欠損の重み252は未決。標数7では欠損の全重みが 2 mod 4 のため第四 Veronese と Proj が一致する。これらの違い、全 Shimura 特殊ファイバーの切断環、粗商の非平坦基底変換、一節点の同時解消の仮定を区別する。

## 鏡写像短稿と技術的成果

[mirror-map-integrality.tex](papers/mirror-map-integrality.tex) は独立公表候補だが、新規性を再評価中である。正規化 Cartier の整性、Bleau–Sheridan A(1)・B、A(2) の反例、一ブロックの非負性には [Tang の公開草稿](https://aixiv.online/abs/2611.00016) との重複がある。これらだけを本研究固有の成果とせず、非 Fano の逆、有限判定、分母増大・最小冪・有理傾きの追加結果を中心候補として比較する。[確認箇所と残る比較](01_research_notes.md#mirror-novelty) を参照する。

[e12-research-volume.tex](papers/e12-research-volume.tex) は、原始階数12の実現、接続・対・Frobenius、TC⁻/TP、Witt、形式 Brauer 群と高さ、special cycles、不変式環の明示計算など、有効な詳細成果と証明を保持する技術的参照稿である。原始結晶等は未着手ではなく、既存の主張の監査と A 側からの直接計算との差分が次の課題である。総合稿全体を読むことや全計算を再実行することを再開条件にしない。

## 資料の使い分け

| 資料 | 読む場面 |
| --- | --- |
| [00_research_plan.md](00_research_plan.md) | 現在の目標・到達基準・公表優先順位・停止中の課題を確認する |
| [01_research_notes.md](01_research_notes.md) | 証明の注意、一次資料との比較、未解決障害、例・反例から研究を再開する |
| [research/technical-guide.md](research/technical-guide.md) | A–G の現在位置、証明の所在、課題別の再現コマンド・有限検算の射程・出力 hash を調べる |
| [CODEX.md](CODEX.md) | 環境導入、依存・認証、最小の再開手順、組版・保存方法を確認する |
| [scripts/](scripts/)・[certificates/](certificates/) | 指定した主張を支える厳密計算や保存証明書を再現する |

共通証明は同じ節ソースから読み込む。総合稿の節・定理番号と独立稿の番号は異なるため、参照はファイル・ラベルと併せて確認する。生成可能な大量 JSON・行列・PDF は通常 Git で追跡しない。

## 確認状態

2026-12-14、v0.67 の再編後に次を確認した。

| 対象 | 今回の確認結果 |
| --- | --- |
| 主稿 | LuaLaTeX・latexmk による組版成功、83頁。参照・文献・PDF・SyncTeX 検査通過。変更箇所と関連頁を画像で確認 |
| 算術稿 | 同54頁。参照・文献・PDF・SyncTeX 検査通過。全頁の配置を画像で確認 |
| HMS稿 | 同31頁。参照・文献・PDF・SyncTeX 検査通過。全頁の配置を画像で確認 |
| 技術的参照稿 | 同1136頁（前付を含む物理頁数）。参照・文献・PDF・SyncTeX 検査通過。変更した共有節の該当頁を画像で確認 |
| 鏡写像短稿 | 節ソースの所属・参照検査の対象には含めたが、今回は組版し直していない |

四稿の最終ログには TeX の警告・未解決参照・はみ出し・欠落文字がない。`verify_publication.py` は四稿を指定して通過し、現行351節ファイルの所属も確認した。有限検算は `verify_e12_central_stabilizers.py`、`verify_e12_fourier_cusp.py`、`verify_e12_boundary_charts.py`、`verify_e12_hasse.py` を再実行して通過した。これらはそれぞれ指定された有限計算を確認するもので、整周期写像、全次数の保型形式比較、Floer 理論の解析的構成を証明する検査ではない。

数学的な限定監査では、粗商の統合での内容保持、全整数上の周期・cusp 比較に使う一次資料の仮定、標識付き K3 スタックについての既知結果との区別、HMS の生成・新対象の単位条件・CY 規格化の依存関係を確認した。総合稿全体の独立した証明検証や全頁の画像確認は行っていない。

本文の証明、今回の限定監査、有限計算、形式証明、外部査読は別の状態である。既存計算の対象・証明への依存・再現手順は技術案内に保持する。形式証明器による全定理の確認、外部査読、網羅的な優先権調査は未実施である。

## 最小の再現手順

リポジトリのルートで環境を確認する。導入が必要な場合だけ、最初に `bash scripts/setup_codex.sh` を実行する。Python 3.12 推奨、3.11 以上が必要。固定依存は [requirements-codex.txt](requirements-codex.txt)、TeX は LuaLaTeX・LuaTeX-ja・latexmk と日本語フォントを用いる。

```bash
bash scripts/setup_codex.sh --check
latexmk -norc -r .latexmkrc papers/e12-arithmetic.tex
.venv/bin/python scripts/verify_publication.py e12-arithmetic
```

別稿は root 名を `integral-orthogonal-forms`、`arithmetic-hms`、`mirror-map-integrality`、`e12-research-volume` に替える。共通節を変えた場合は該当する各稿を組版する。出力 PDF と SyncTeX は `build/`。`verify_publication.py` を引数なしで使うのは、現行の全 root を組版した後である。

有限検算は [技術案内](research/technical-guide.md#再現環境と検算の選び方) から変更箇所に必要なものを選ぶ。計算の通過を解析的構成、無限の構造定理、全次数の証明の代わりにしない。通常コミット・main への push と hub 更新は [AGENTS.md](AGENTS.md) の保存許可に従う。
