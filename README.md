# Hindi Reel Trending Topics

Hindi AI reels ke liye trending topic dhoondhne wala chhota sa free tool.
A small, free tool that finds trending topics for Hindi AI reels.

## Ye kya karta hai / What it does

- Bade Hindi AI creators ki taaza reels padhta hai.
- Har reel ko views aur comments per day ke hisaab se rank karta hai,
  taaki purani viral reel ke muqable nayi tez badhti reel upar aaye.
- Ek saaf markdown report deta hai: creator, date, views, comments,
  score aur reel ka link.

It reads recent reels from large Hindi AI creators, ranks them by
views and comments per day, and prints a clean markdown report.

## Kaise chalaye / How to run

Python 3 chahiye. Koi paid API nahi lagti, magar reel data ke liye ek
local Instagram data CLI chahiye jo `posts` command par JSON deta ho.

```bash
export INSTAGRAM_ACCOUNT_ID="your-account-id"
export INSTAGRAM_CLI="/path/to/instagram-cli"   # agar PATH mein nahi hai

python3 trending-topics.py            # pichhle 7 din
python3 trending-topics.py --days 3   # pichhle 3 din
python3 trending-topics.py --creators sachin.tech aiwith.om
```

## Score ka matlab / Scoring

```
score = comments/day + views/day/1000
```

Views chhupe hon to sirf comments gine jaate hain.

## Topic chunte waqt / Picking a topic

Seedhi copy kaam nahi karti. Har topic ko 3 sawaal se parakho:

1. Number bada ho sakta hai, 2x ki jagah 10x?
2. Koi ginti wala rule hai jise log saath count karein?
3. Ek naam wale character ki kahani ban sakti hai?

Teenon ka jawab nahi, to woh sirf copy hai.

## Licence

MIT — free hai, client aur earning wale kaam mein bhi use kar sakte
hain. Dekho [LICENSE](LICENSE).

Banaya: Deepak Roy ([@deepakroy.ai](https://www.instagram.com/deepakroy.ai))
