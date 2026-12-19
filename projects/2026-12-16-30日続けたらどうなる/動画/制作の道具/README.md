# 30日シリーズの動画の作り方(制作の道具)

#1(2026-12-18 完成)で使った道具。作業場所(スクラッチ)は消えることがあるので、ここに控えを置く。

## 流れ
1. 声:VOICEVOX(青山龍星=15.vvm・style 13、話す速さ1.15)で1行=1ファイルのwavを作る
   - `python tts_voicevox.py <VOICEVOXのフォルダ> <出力フォルダ> '[["15.vvm",13,"v1","文",1.15], ...]'`
   - 読みは create_audio_query の accent_phrases で必ず確認(「1晩」は「ひとばん」と入力 など)
2. BGM:`bgm_make.py`(自作。84BPM。`DUR=` を動画の長さに合わせる)→ wav を mp3 に
3. 画面:HyperFrames。`gen2.py` が index.html と compositions/*.html を作る(場面の秒数・文字・棒人間の動き)
   - チェック:`node ~/.claude/skills/hyperframes/scripts/plugin-cli.mjs check --json --safe-zone reels`
   - 静止画:`... snapshot --at 2.5,14,21`
   - 書き出し:`... render -o out.mp4 --quiet`
4. 音量:`ffmpeg -i out.mp4 -c:v copy -af loudnorm=I=-15:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k outn.mp4`(−15 LUFS)

## 見た目の決まり(#1で確定)
- 背景:濃い紺 #0E1B2E(中央 #1C3354 のぼかし)、文字 #F7F3E8、強調の黄 #F2C14E、緑 #8DBBA3
- 文字の中心は画面の真ん中(横540px)。文字の箱は left:192px・width:696px。小さい文字も40px以上
- 表示はリールの安全な範囲(上288〜下1248px)に収める
- 棒人間(横向きの机の人/正面の座った人)。眠っている絵は使わない(#2)
- 最後に「理学療法士ruru」と「VOICEVOX:青山龍星」

## 道具の入れ直し(作業場所が消えたとき)
- VOICEVOX core 0.17.1(Python wheel)+ voicevox_onnxruntime 1.17.3 + open_jtalk_dic_utf_8-1.11 は github.com の VOICEVOX/voicevox_core のリリースから直接ダウンロード。声のモデルは VOICEVOX/voicevox_vvm のタグ0.17.1を git clone(15.vvm が青山龍星)
- HyperFrames は ~/.claude/skills/hyperframes に入っている(CLI 0.10.46)
- フォントは Zen Maru Gothic(google/fonts から読み込み)
- 利用条件:青山龍星は個人の利用ならクレジットで使える。**開業届を出したら権利元に許可を取る**
