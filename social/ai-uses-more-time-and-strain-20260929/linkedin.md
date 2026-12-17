【AIを使っているのに、なぜこんなに疲れるのか / Why Does Using AI Feel So Draining?】

AI開発で私が感じる疲れは、モデルの誤答そのものより、誤りの後始末と運用の摩擦が利用者へ戻される設計から来る。伝えた方針の再説明、合意済み作業への再確認、止まった工程の追跡。仕事を前へ進めるより、AIの進め方を監督する時間が積み上がる。国内の開発者体験でも、Claude CodeやCodex CLIで実装が早まる一方、作業状況の把握と成果物レビューが新たな負担になったという声がある。

2026年の縦断調査では、同じ95人を含む参加者の82％がコードを書く時間の減少を答えながら、開発体験の悪化を経験した割合は14％から27％へ増えた。Stack Overflowの2025年調査でも、AIの正確さを信頼しない回答が46％を占める。生産性の実感と仕事の手触りは、同じ方向へ動くとは限らない。AIが速くする工程の横で、指示・監視・検証・修正という監督業務が人間に戻されている。

確認ゲートは、不可逆な操作や外部影響のある行為では必要である。しかし低リスクで戻せる作業まで一律に止めれば、利用者は疲れ、重要な確認への注意まで薄まる。良い設計は、危険度に応じて止める場所を選び、自動テストや差分確認を質問の代わりに先へ回す。導入効果は生成速度ではなく、依頼から完了までの総時間、往復回数、停止時間、そして使った人の気疲れまで含めて測るべきである。

海外の利用者の声も同じ方向を指す。明確な依頼にも再確認が返って往復が増えるというChatGPT利用者の投稿や、Cursorのエージェントが同じ誤診を繰り返して何日も制御に費やしたという報告がある。Qiitaでは、修正の往復が三、四回続くうちに自分で書いたほうが早かった場面も紹介されている。個人の投稿を統計として扱うべきではないが、生成工程の裏側で人間に戻される仕事の形は繰り返し現れる。METRの2025年実験の平均19％遅れも、同機関が2026年に限界を説明した数字である。

English follows below.

Using AI for development can feel strangely tiring, even when the code arrives faster. In my own work, the drain comes less from a wrong answer than from repeated explanations, fresh confirmation requests for work already agreed, and time spent hunting down why a task stopped. Japanese developers report a similar shift: tools such as Claude Code and Codex CLI speed up investigation and fixes, while tracking running jobs, reviewing swollen diffs and reconstructing what changed become the new burden. A 2026 longitudinal study found that eighty-two percent of participants spent less time writing code, yet the share reporting a worse development experience rose from fourteen to twenty-seven percent. Confirmation gates still matter for irreversible actions, but stopping every low-risk task wears people down and weakens attention where it counts. Measure AI from request to completion, including checks, waits and worry.

記事はこちら
https://article.hdnjapan.com/articles/ai-uses-more-time-and-strain-20260929/
