# MilestoneReforecast 工程予測デスク

**正式配布候補v1.0.0（開発版実ブラウザCI成功、正確な正式版CI待ち）。** [English](README.md) · [MIT](LICENSE)

小規模制作・開発の架空工程、匿名設備/計算枠容量、基準計画、着手・完了・残工数、変更比較、採用、監査復旧までをつなぐ無料ローカルアプリ。実従業員評価・金融・実日程連携には使いません。

## 起動

[MilestoneReforecast-v1.0.0.zip](MilestoneReforecast-v1.0.0.zip) をダウンロードして展開。**展開後のMilestoneReforecastフォルダ内**でPython 3.11以上を使い、以下を実行。

```sh
python -m milestone.server --db milestone-reforecast.sqlite3 --port 8786
```

http://127.0.0.1:8786 を開く。実行時通信・アカウント・費用なし。

リポジトリ取得後に照合して展開する場合、ルートから以下を実行。

```sh
python verify_bundle.py MilestoneReforecast-v1.0.0.zip SHA256SUMS --extract milestone-extracted
cd milestone-extracted/MilestoneReforecast
python -m milestone.server --db milestone-reforecast.sqlite3 --port 8786
```

存在しない展開先を指定。[外部SHA-256](SHA256SUMS)と全member manifestで内容一致を検証します。配布元証明ではありません。

## 合成デモ

基準完了13枠。工程A着手後、時計2で残工数3を記録し見込み16枠へ。さらにC所要7、BUILD容量を[6,8)で1にすると見込み22枠。基準と予測ガント、設備負荷、容量無視の下限・局所待ちを比較します。比較自体は台帳を変更せず、明示採用で仮定と予測を保存。時計進行後は残工数再見積が必要で、実績を自動推定しません。履歴・JSON・CSV・過去revision分岐・非破壊復元も可能です。

EXACTは有限探索完了、FEASIBLEは全制約確認済みだが最適性未証明、HOLDは要確認または全工程案未確認、INFEASIBLEはモデル内で実行不可を証明した場合。OpenProjectには既に依存・資源管理・基準比較があり、本作は小規模・設備容量・ローカル・明示実績と復旧に焦点。独占機能・現場需要・納期保証は主張しません。

## 検証

Python 3.12.16で29 tests合格。実HTTP/SQLite含む。独立全列挙600合成fixture×JSON整列前後の1,200比較で378 EXACT・207 INFEASIBLE・15 HOLDの開始終了・目的値・状態一致。開発版の正確なZIPは2026年12月28日の[GitHub Actions run 52292984592](https://github.com/Masanori-Spec/milestone-reforecast/actions/runs/52292984592)（job 161720822554、commit `dc5ca7cdf724e97618f2058b88f2d41756ef2706`）で外部SHA-256・22メンバー・改変拒否3件、29バックエンド/独立オラクル/HTTP試験と実Chromium受入15項目に合格（Chrome Headless Shell 151.0.7922.34、PC相当9ワークフロー・スマホ幅6画面、page error/外部request各0）。開発版ZIP SHA-256は `779ba91cf2481fc878cf2b06258d91e0d0a4534e5d934405cd54f53acd2c4cd4`。v1.0.0正式配布候補は検証済みアプリ・サンプル・テストのバイト列を維持し、UI/サーバー内の0.1.0/開発版表示も意図的に残しています。ドキュメント・配布メタデータのみ更新。正式ZIPは固有のSHAを持ち、正確な正式版CIはこれからです。実画面の目視/物理端末/正式アクセシビリティ監査・実納期保証は未実施。 [正式版CI](.github/workflows/verify.yml)ではv1.0.0 ZIPを明示対象にし、外部SHAと内部manifest・改変拒否・抽出後試験・公式Chromiumを無料標準runnerで実行します。

詳しい日英資料・合成バックアップ・設計・テストはZIP内。MIT。共通基盤の一部はGearTurnaround/QualityTraceDesk MITから改変。
