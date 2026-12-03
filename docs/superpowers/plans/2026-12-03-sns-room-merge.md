# Threads部・Instagram・楽天ROOM部の統合(10人体制) 作業計画

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** SNS-リポジトリで、10人の社員がThreads・Instagramリール・楽天ROOMを回せるようにする。

**Architecture:** 社員は `.claude/agents/NN-slug.md`(10ファイル)、手順は `.claude/skills/*/SKILL.md`、ROOMの資料は `room/`。旧28人は `archive/agents-28/` にしまう。構造は `scripts/check_team.py` で検査する。

**Tech Stack:** Markdown、Python 3(検査スクリプトのみ)

**Spec:** `docs/superpowers/specs/2026-12-03-sns-room-merge-design.md`

## Global Constraints

- 文章はすべて日本語。カタカナ語は少なく(元から英字の商品名・型番・URLは除く)
- `rules/` の中身は変えない。足すときは `rules/CHANGELOG.md` に記録
- 既存の原稿(`threads/2026-11-30週/`・`threads/2026-12-07週/`・`projects/`)は変えない
- 社員ファイルの見出し:`## 目的` `## 入力情報` `## 作業手順` `## 出力形式` `## 完了条件` `## 引き継ぎ事項` `## やらないこと` `## 参照ルール`。frontmatter の `name` はファイル名の番号を除いた部分
- 外部への連絡(send_message)と定期タスクの変更は、オーナーにもう一度確認してから(Task 6)
- 作業ブランチ:SNS- `claude/adoring-galileo-8t8imq`/-room `claude/adoring-galileo-8t8imq`

## Review Focus

1. 手順書に旧28人の番号(例:`24-caption-writer`)が残る → 存在しない社員を呼んで止まる。Task 1 の検査「手順書が呼ぶ社員は全員いる」で防ぐ
2. 旧28人が `.claude/agents/` の下に残る → 同じ名前の社員が2人読み込まれる。Task 1 の「想定外の社員ファイル」検査で防ぐ
3. ROOMの紹介文が `room/` と -room で食い違う → -room 側は移転メモだけにする(Task 4)。Task 4 の検査「-room の content/room に紹介文が残っていない」
4. `threads/room-items.md` を消すと、過去の週の原稿の参照が切れる → 消さずに「`room/掲載一覧.md` に移りました」の1行にする(Task 4)
5. 定期タスク(日曜18:13)がThreads部の会話に届き続け、旧手順で28人を動かす → Task 6 でオーナー確認のうえ届け先を変える。変えるまでは Threads部の会話に「作業しない」連絡を先に送る

---

### Task 1: 検査スクリプトを10人に合わせる

**Files:**
- Modify: `scripts/check_team.py`

**Interfaces:**
- Produces: `AGENTS` = `["01-research","02-planning","03-threads-writer","04-reel-writer","05-room-curator","06-design","07-review","08-fact-check","09-compliance","10-analytics"]`、`SKILLS` に `"room-listing"` を追加、`OTHER_FILES` に `"room/紹介文一覧.md"` `"room/ハッシュタグ.md"` `"room/候補20点.md"` `"room/掲載一覧.md"` を追加

- [ ] **Step 1: 検査を書き換える**
  - `AGENTS` を上の10人に。`22-quality-check` の検査 → `07-review`(入力情報に「04」と「03」を含む)。`14-fact-check` の検査 → `08-fact-check`(「不明」「要確認」を含む)
  - 新しい検査 `check_skill_refs()`:各 SKILL.md の中の `\b\d\d-[a-z-]+` に当たる文字列がすべて `AGENTS` にある(`00-progress-manager` は部長として許可)
  - 新しい検査:`archive/agents-28/` に旧28ファイルがある
  - 新しい検査:`room/紹介文一覧.md` に「【PR】」がある
- [ ] **Step 2: 実行して落ちることを確かめる**
  Run: `python3 scripts/check_team.py`
  Expected: `NG: agent missing: 01-research.md` など、`NG:` 行が出て終了コード1
- [ ] **Step 3: コミット** `git commit -m "検査を10人体制に合わせる(まだ落ちる)"`

### Task 2: 10人の社員を作り、旧28人をしまう

**Files:**
- Move: `.claude/agents/00〜27-*.md` → `archive/agents-28/`(`git mv`)
- Create: `.claude/agents/01-research.md` 〜 `10-analytics.md`(設計書 2章の表のとおり)

**Interfaces:**
- Consumes: Task 1 の `AGENTS`
- Produces: 社員名(frontmatter `name`):`research` `planning` `threads-writer` `reel-writer` `room-curator` `design` `review` `fact-check` `compliance` `analytics`

- [ ] **Step 1: 旧28人を `git mv` でしまう**。`archive/agents-28/README.md` に「2026-12-03 統合で使わなくなった。中身の参照用」と書く
- [ ] **Step 2: 10人を書く**。各人は「まとめる元」の旧ファイル(`archive/agents-28/`)と -room の `.claude/agents/` から、作業手順・やらないことを残してまとめる。全員の出力形式に `templates/handoff.md` を入れる。追加で:
  - 05:-room の CLAUDE.md の「紹介文」ルール(1行目【PR】、NG語、タグ1商品4つ、症状のタグ禁止、ストレッチポールの商標、入浴剤の一文)
  - 09:旧15+-room compliance-officer(ステマ規制・薬機法・ROOM規約・商標)
  - 07:採点は100点満点、90点未満は差し戻し(旧13)と、最終チェックリスト(旧22)
  - 10:オーナーの手作業を増やさない(数字は「日曜の夜にスクショを送るだけ」)
- [ ] **Step 3: 検査** Run: `python3 scripts/check_team.py` Expected: 社員の `NG:` が消え、残りは手順書と `room/` の NG のみ
- [ ] **Step 4: コミット** `git commit -m "社員を10人に再編、旧28人はarchiveへ"`

### Task 3: 手順書を10人に書き直し、ROOM掲載の手順を足す

**Files:**
- Modify: `.claude/skills/{threads-weekly,reel-production,idea-generation,planning-meeting,rule-update,all-hands-meeting}/SKILL.md`
- Create: `.claude/skills/room-listing/SKILL.md`

**Interfaces:**
- Consumes: Task 2 の社員名
- Produces: スキル `room-listing`(合言葉「ROOMに載せる:○○」)

- [ ] **Step 1: 6つの手順書の担当番号を新しい10人に置き換える**。対応は設計書2章「まとめる元」。`reel-production` の ★承認1〜3 と必須の言葉(REEL_REQUIRED)は残す。`threads-weekly` の「楽天ROOM部との共有」は「同じ部署の05と照合する」に変え、send_message の手順を消す。description の「28人」を「10人」に
- [ ] **Step 2: `room-listing` を書く**。流れ:05が紹介文とタグ4つを書く → 09が審査 → オーナーへ(すぐ貼れる形) → 載せたら `room/掲載一覧.md` に追記 → 03がThreadsの導線に使えるようにする
- [ ] **Step 3: 検査** Run: `python3 scripts/check_team.py` Expected: 残りの NG は `room/` のファイルだけ
- [ ] **Step 4: コミット** `git commit -m "手順書を10人体制に、ROOM掲載の手順を追加"`

### Task 4: ROOMの資料を `room/` に移す

**Files:**
- Create: `room/紹介文一覧.md` `room/ハッシュタグ.md` `room/候補20点.md` `room/残り15点_紹介文と審査.md` `room/掲載一覧.md` `room/README.md`(-room の `content/room/` から。`掲載一覧.md` は `threads/room-items.md` と -room 引き継ぎメモ2章をまとめたもの)
- Modify: `threads/room-items.md`(中身を「`room/掲載一覧.md` に移りました(2026-12-03)」の1行に)
- Modify(-room 側): `content/room/` の各ファイルを移転メモに置き換え、`CLAUDE.md` 冒頭に「2026-12-03 SNS-に統合。作業はSNS-で」

- [ ] **Step 1: ファイルを移す**(中身は変えない。ファイル名だけ日付を外す)
- [ ] **Step 2: 検査** Run: `python3 scripts/check_team.py` Expected: `OK: all checks passed`
  Run(-room): `grep -l "【PR】" /home/user/-room/content/room/*.md` Expected: 何も出ない
- [ ] **Step 3: コミット**(両リポジトリ) `git commit -m "ROOMの資料をSNS-のroom/へ移す"`

### Task 5: CLAUDE.md と部署一覧を新しい部署に

**Files:**
- Modify: `CLAUDE.md`(部署名・10人の表・合言葉に `room-listing`・フォルダに `room/` と `archive/`・-room の「言葉のルール」「紹介文はこの部署の版が正」を入れる)
- Modify: `meetings/部署一覧.md`(Threads部・楽天ROOM部・Instagram設計部 → 1行にまとめ、連絡先をこの会話 session_01NpduCyAQxypjT2ZpSbHp9r に)
- Create: `threads/進行状況.md` の先頭に「2026-12-03 統合。部長はROOM部だった会話」

- [ ] **Step 1: 書き換える**
- [ ] **Step 2: 検査** Run: `python3 scripts/check_team.py` Expected: `OK: all checks passed`
- [ ] **Step 3: コミットしてプッシュ** `git push -u origin claude/adoring-galileo-8t8imq`(両リポジトリ)

### Task 6: 連絡と定期タスク(オーナー確認つき)

- [ ] **Step 1: オーナーに確認する**:①Threads部・Instagram設計部に「作業をやめて」と送る ②戦略室に統合を伝える ③定期タスク trig_01UJV5RfispuSx8DxePjyKYi(日曜18:13)と trig_01EM4FN9gGHLAKuc1mNEEhG6(土曜19:47)の届け先をこの会話に変える ④AI秘書の会話の「Threads投稿案」の定期タスクを確かめる
- [ ] **Step 2: 承認されたものだけ実行**。送る前に `list_sessions` で相手の会話が残っているか確かめる。冒頭は「【共有】SNS・ROOM部から」
- [ ] **Step 3: オーナーに「どこに何を送ったか」を一言で報告**
