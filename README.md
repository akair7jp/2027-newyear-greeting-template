# New Year Greeting Site Template

写真47枚を使った新年挨拶サイトのテンプレートです。
画像と文章はすべてプレースホルダー（空データ）に置き換えてあります。

## 使い方

0. プレースホルダー画像を生成する: `pip install Pillow && python3 generate_placeholders.py`（フォントは `assets/fonts/` にしっぽり明朝・Zen角ゴシックNewのwoff2を置く。無くても端末フォントで表示される）
1. `assets/photos/` の画像47枚を自分の写真に差し替える（ファイル名はそのまま、または `index.html` 内の `PHOTOS` 配列を書き換える）
2. `assets/collage-only.jpg`（集結後の完成画像）、`assets/newyear-2027.jpg`、`assets/og-2027.jpg` を差し替える
3. `index.html` の挨拶文・名前・年号・リンク（𝕏 / GitHub）・フッターを書き換える
4. カウントダウンの対象日時（`2027-01-01T00:00:00+09:00`）を必要に応じて変更する
5. 静的サイトとして任意のホスティングにデプロイする

## 機能

- 年明けまでのカウントダウン画面（共有プレビューも伏せ字）
- 写真の壁ヒーロー、横2列マーキー（スクロール連動）
- 47枚の写真が舞って集結するGSAP ScrollTrigger演出
- 縦書き挨拶文
- 画面酔い防止機能（四辺の二重線＋アニメーションを減らす）
- 画像の長押し保存無効化

## ライセンス

- コード: MIT License
- フォント「しっぽり明朝」「Zen角ゴシックNew」: SIL Open Font License 1.1
- GSAP: GreenSockのライセンスに従います
