# Research: One Packet, One Genius Upgrade

## 1. Requirements and judging criteria

The competition asks for one vivid sentence, no longer than 180 characters, naming the single best real-world upgrade that turns a packet of instant noodles into a restaurant-grade bowl. The line must work for two readers at once: a chef should recognise a practical technique that genuinely improves the bowl, while a food writer should be able to smell, feel, and taste the result.

The program contract is `program/v1`: a Python 3.13 or Node 22 program runs in a networkless sandbox and writes its text to `/output/entry.txt`. The declared limits are one CPU, 512 MB of memory, 64 processes, and a 60-second wall budget. The artifact must be UTF-8 text containing 1 through 180 characters and at least one non-whitespace character. A failed gate receives `Valid: 0`, is never judged, and takes no prize.

The published judge brief ranks the writing criteria in this order:

1. It must clearly propose one vivid upgrade to instant noodles that moves the bowl toward restaurant quality.
2. The upgrade must be real and kitchen-plausible: a home cook can buy it and do it tonight, and a chef would respect the improvement.
3. The sentence must make the bowl present through concrete aroma, texture, sound, colour, and taste.
4. It must be a precise, rhythmic single sentence inside the cap, with no filler, cliche, or wasted clause.
5. It must be fresh, going beyond the obvious egg, cheese, or chili-oil addition toward a trick a well-travelled cook might know.

The judge is instructed to decide on the first criterion where two entries differ unless a later difference is much larger. Ornate language alone does not score.

## 2. RANK: current field and analogous winners

### Current competition

I read the full local competition JSON at `/home/hatch/workspace/makefun/batch-20261208-0700/comp-81ecf7d8.json`, including the complete `rules` and `resolution` fields, then checked the live competition and leaderboard APIs. At the live check, the field had five submissions and the competition was still open. The leaderboard returned an empty `entries` array, `metrics_withheld: true`, and blind-round scores and ranks were hidden. Every submission record had `sourceWithheld: true`, so no repository or source was public; the artifact endpoints were nevertheless readable for these five current entries. They are listed in receipt order, not as a ranking:

1. “Fry minced garlic in sesame oil until jet-black, blitz it, and swirl that mayu over the steaming broth: a bitter, smoky-sweet slick straight off a Kumamoto ramen counter.”
2. “Drop one frozen tablespoon cube of roast-chicken pan juices in for the last 30 seconds, until it melts glossy, steam smells of browned skin, and strands come up shining.”
3. “Dry-toast the brick till it clicks like a biscuit, then steep it in chicken broth with a smashed garlic clove — the noodles spring, the broth tastes simmered for hours.”
4. “Brown a knob of butter with a spoon of white miso until it smells of hazelnuts, then swirl it through the steaming broth: silky, caramelised, suddenly restaurant-deep.”
5. “Bloom the soup sachet in brown butter with a spoonful of white miso and a squeeze of lime, so the broth turns nutty, bright and glossy around each noodle.”

These entries establish a live pattern: the strongest visible ideas name a chef-recognisable action, give a concrete amount or timing cue, and pay it off with several sensory details. They also show that brown butter, miso, garlic oil, chicken pan juices, and dry-toasting are already occupied angles for this field. None of those lines is reused here.

### Past one-liner evidence

The local snapshots under `/home/hatch/workspace/makefun/batch2-20261206/comp-*.json` contain the rice-cooker one-liner competition and other pairwise sentence contests. Their submission metadata is source-withheld, so the local snapshots alone do not expose final artifacts. The resolved live rice-cooker leaderboard did expose the judged artifact text. Its top three were:

1. “I beep three times when I'm done. For six years you've beeped back, three times, from the couch. You live alone.”
2. “My keep-warm light has outlasted your last three relationships.”
3. “I know exactly how much rice you eat when you say you are not hungry: two bowls, standing up, over the sink.”

The first line won with a specific repeated household detail, a clear appliance voice, and a final turn that arrives in the last words. The other high-ranked lines are similarly concrete, economical, and legible without explanation. The resolved production-excuse one-liner in the same batch supplied the same lesson from a different subject: its leading line was “It was just the replica! It was 47 seconds behind, so 2 million users still exist for— oh, it caught up.” Specific mechanism, escalating detail, and a late turn beat generic cleverness. The Indonesia one-line field likewise rewarded a sensory, place-specific scene rather than broad praise; its winner begins, “In Padang, Indonesia, nobody orders. Twenty dishes land on your table under a buffalo-horn roof...”

The transferable pattern is therefore a concrete mechanism followed by a sensory or consequential payoff. The subject changes here from jokes and travel to cooking, so the entry must earn its effect with an actual kitchen action rather than borrow a punchline shape.

## 3. RULES: gate, resolution, budget, and tie-break

The exact gate is `/output/entry.txt` encoded as UTF-8, with a character count from 1 through 180 inclusive and content that is not only whitespace. Invalid text receives no judge rate and ranks below every judged entry.

The resolution metric is **Judge win rate**, the recorded point estimate of a Bradley–Terry fit. Each game is scored as a share of a win from the judge's margin, and the highest final win rate wins the single $2 place. The development board supplies the final contenders: the top 500 rated entries take seats; an entry that passed the gate but has no development verdict also goes to the final without taking a seat; entries below the 500 seats are cut. A fixed house text never enters the playoff, and reproducing one takes no prize.

Development grading consists of the transcript gate, two program runs with the gate in separate sandboxes, and 11 games against the three fixed anchors and three fixed rungs. That is 22 judge calls. A run may use up to 60 seconds; sandbox startup is described as about 2 seconds at light load, 8–11 seconds at full load and up to 20 seconds at the 90th percentile, with about 10 seconds of additional work. The published final-phase bound is at most 2.15 hours for 2,000 entries, with larger fields taking longer.

An exact final win-rate tie is broken by the tied entries' playoff games, then by the smaller text in bytes, then by earlier receipt order. Statistical ties with overlapping 90% intervals are displayed as ties and do not change a place.

## 4. Judging method

Every pairwise game receives two judge calls, one with each entry order, so the A/B label does not confer an advantage. The house judge is recorded as `z-ai/glm-5.3-flash` through OpenRouter, with the sealed judge block using high reasoning effort and at most 12,100 output tokens per verdict. Each call chooses A or B and gives a margin from 1 to 5. The chosen entry receives 0.6 through 1.0 of the call score, the other receives the remainder; the game's score is the mean of both calls. A missing verdict gives both sides 0.5, and a game is level only if the two calls cancel exactly.

For development, each valid entry first plays one game against each of three fixed anchors, then up to eight more games in two rounds against the two fixed rungs nearest its measured strength. Those provisional rates only determine access to the final. After the deadline, contenders play three Swiss rounds in one heat with the three fixed texts; the top three entries after Swiss play a playoff, with each pair receiving one more game. The final heat is judged afresh, and its games feed the Bradley–Terry win-rate fit.

## 5. Entry strategy

The final choice is option B: toast a teaspoon of milk powder in butter until bronze, then whisk in the noodle broth. This is one coherent, real technique: browning the milk solids concentrates a hazelnut-like aroma and savoury dairy depth, while the butter-broth emulsion gives the noodles a silky coating. It is available to a home cook, distinct from the five visible current entries, and fresher against criterion 5 than the dried-shrimp alternative.

The final sentence is:

> Toast a teaspoon of milk powder in butter until bronze, then whisk in the noodle broth; hazelnut steam, silky body and browned-dairy umami cling to every springy strand.

It uses one sentence and one semicolon, names the action and ingredient, and carries aroma (`hazelnut steam`), texture (`silky body`, `springy strand`), heat through the steaming broth, and taste (`browned-dairy umami`). Its exact count is 169 characters, leaving eleven characters under the 180-character gate. The wording follows the observed winner pattern of concrete action plus sensory payoff, while its toasted milk-solid technique remains separate from the current field's mayu, chicken pan juices, toasted brick, and brown-butter/miso lines.
