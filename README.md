# Adventure Time Guide

The guide covers all 280 episodes, bringing scores from three rating systems onto a common
five-point scale, alongside recommendations from five r/adventuretime lists and the reason
for each. Each episode includes the Ooo chronology passages it draws on, so you can see what
story it adds without leaving the guide.

The interactive page is in `web/index.html`, which opens directly in the browser without a
server. The same data in text form is in `data/episodes.tsv`, `data/episodes.csv` and
`data/guia.txt`.

### Language

The page has an **ES / EN** switch in the top-right corner. On a first visit it follows the
browser preference: Spanish if the browser asks for Spanish, English otherwise. The choice is
stored in `localStorage`, and a `?lang=en` or `?lang=es` in the URL overrides it, so a link can
open in one specific language.

The interface and the text written by this project (notes, source descriptions, preset
descriptions, the hand-curated recommendation reasons) are translated. Episode titles, the
synopses, the reasons copied from Reddit and the chronology passages stay in their original
English in both versions: they are third-party text, and rewriting them would be changing the
source. The English version uses the original names (Required / Recommended / Filler, the
Mushroom War, the Fuller-Reduced guide, and so on) and the episode titles exactly as IMDb has
them.

### Presets

The quickest way to start is to click a preset, which sets every filter at once and locks them
so they cannot be changed by accident. You can unlock them to customize without the button
disappearing.

| Preset | What it does | Episodes |
|---|---|---|
| **Lore + PB & Marcy** | The important lore, the whole Bubblegum and Marceline arc and the best episodes | 184 eps, 38 h |
| **The essentials** | What the Fuller-Reduced guide marks as required, with a score of 4 or more | 144 eps, 31 h |
| **Story only** | Episodes that support three or more chronology moments | 89 eps, 20 h |
| **The top 20-30** | Average score above 4.50 | 21 eps, 5 h |

### How the list behaves

Raising the minimum score makes nothing disappear: whatever does not pass is dimmed and stays
where it was, so you still see the gap you leave by skipping it, and you can open and tick it
all the same. The count at the top only includes what passes the filter.

Under "never discarded" you choose which groups are saved from the filters no matter what.
There is one button per list plus a threshold of chronology moments, and each button carries
the number of episodes it reaches, because the sizes are very uneven:

| Group | Episodes |
|---|---|
| Required by the Fuller-Reduced guide | 144 |
| Recommended by the Fuller-Reduced guide | 72 |
| Plot list | 154 |
| Essentials list | 56 |
| Lumpy Space Princess arc | 10 |
| Bubblegum and Marceline arc | 28 |

Turning all six on protects 229 of the 280 episodes, and the filter stops discarding almost
anything. Out of the box the required list and the three-moment chronology threshold are on,
which together protect 173 episodes: with a minimum score of 4 out of 5, 184 episodes pass,
against 103 with no protection at all. With all six groups on and the default chronology
threshold, 240 pass.

Episodes the guide marks as filler have a striped background, and they can be hidden
completely.

What you mark as watched is stored in the `localStorage` of the browser that opens it: it does
not travel to other devices and is lost if you clear the site's data. The hours shown in the
tally are the ones you have left, with watched episodes already deducted. To move your watched
list to another browser or device there are two buttons: "Export watched" downloads a JSON file
and "Import watched" reads it and adds whatever is missing without deleting anything.

## Regenerating it

```bash
./run.sh                  # downloads the sources again and rebuilds everything
./run.sh --sin-descarga   # rebuilds from whatever is already in raw/
```

The data files under `data/` are still produced in Spanish (`guia.txt`, the TSV/CSV headers).
The English text for the page lives in `scripts/i18n_en.py` and is merged in by
`scripts/build_web.py`, so the page can switch language without rebuilding the dataset.

## The sources and how they are read

### Scores

| Source | What it is | How it becomes a score out of 5 |
|---|---|---|
| **IMDb** | Public score from its voters, from thousands to tens of thousands per episode | Divided by two |
| **seriesgraph** | Score from the site's own community, between 150 and 400 voters per episode | Divided by two |
| **Overly Animated** | Ranking of the 280 episodes by Michael Smith, with a grade from A to F | The letter is the score: A is worth 5, F is worth 1 |

The three measure different things, so the average is a consensus and not a truth. The page
also lets you filter by the lowest of the three, which is the strict criterion: only episodes
everyone likes get through.

`tvshows.denialof.services` was discarded as a score source: its heat map reuses the same
identifiers and the same IMDb ratings, so counting it separately would have made IMDb count
twice. It was checked by downloading it, and left out.

### Recommendations

Five r/adventuretime threads, each with its own criterion. The "how many lists recommend it"
counter counts separate threads, not people: inside one thread several users can mention the
same episode and it still counts as one.

| Key | List | Author |
|---|---|---|
| `g` | Fuller-Reduced guide, which sorts the 279 episodes into Required, Recommended and Filler | u/reapertuesday |
| `p` | The episodes that move the plot forward | u/aurkellie |
| `e` | Essentials list, with the additions from the comments | u/kaijujube and commenters |
| `l` | Lumpy Space Princess arc | u/Single-Purpose-7608 |
| `m` | Bubblegum and Marceline arc | u/noodle-kid and commenters |

### Chronology

`atchronology.com` is Jagm's reconstruction of the history of the multiverse, citing where
every fact comes from. From there come 1,143 passages spread over 126 moments, each with its
date in the universe, and each moment pointing to the episodes it rests on.

Counting only how often an episode is cited does not get you far: it says how much weight it
has, but not what it tells, and to find that out you have to go to the page and look it up.
That is why `scripts/parse_lore.py` extracts the text of the passages, and each episode carries
them inside: you read what it adds without leaving the guide. They stay in their original
English, because translating them would be rewriting the source, and its author published the
text under the Creative Commons Attribution 4.0 license, which is what makes it possible to
reproduce it.

The metric used for filtering is the number of distinct **moments**, not citations: fifteen
lines taken from one scene count as one thing. By that criterion, 271 episodes appear in at
least one moment, 193 in two or more, 100 in three or more and 32 in five or more.

The author separately marks his own notes and the material he does not consider canon, almost
all of it from the comics. Those passages are kept and shown with their label, but they do not
count towards the number of moments: there are 64 non-canon entries and 16 notes.

The page also lets you filter by the part of the story each episode tells (155 touch the past,
267 the present and 17 the future) and search inside the passage text, not just the titles:
`mushroom war` returns the 35 episodes that say something about the Mushroom War.

## The three sites that had to be worked around

Three of the seven sources will not just let you download them, and each one needed a
different way in:

- **IMDb** returns `202` with an empty body to any client that is not a browser, so the scores
  do not come from the website but from the files IMDb publishes daily on
  `datasets.imdbws.com`. Since the three weigh 280 MB together, `scripts/fetch.sh` downloads
  them to a temporary directory, cuts out the part for the series and keeps only that.
- **Reddit** returns `403` on `www`, on `old` and on the `.json` of any thread, and also
  through a read proxy. The only route that answers without authentication is the thread's
  Atom feed, `…/comments/<id>.rss`, which brings the post and the comments. It sometimes
  answers empty, so the script retries with pauses.
- **atchronology.com** protects the site with a JavaScript challenge: it serves a page that
  decrypts a value with AES and stores it in a cookie before letting you in.
  `scripts/fetch_atchronology.py` reads the three values of the challenge, runs them through
  the site's own `aes.js` executed with Deno, and repeats the request with the resolved
  cookie. `aes.js` assigns global variables without declaring them, which a Deno module
  forbids, so it is run inside a `new Function`, which does allow sloppy mode.

## How episodes are matched across sources

The sources do not share a numbering. IMDb and the Fuller-Reduced guide use the ten broadcast
seasons; Overly Animated uses the nine production-script seasons; the Bubblegum and Marceline
arc thread uses a third one. The only thing they have in common is the title, so **the
normalized title is the join key** and the number is only a check.

`scripts/match.py` normalizes by removing accents, leading articles, miniseries prefixes
(`Stakes Part 2:`) and punctuation, then tries in this order: exact title, known alias, episode
number if the source numbers the same way as IMDb, unique substring and similarity above 88%.
Every match that is not exact is recorded, and `scripts/build.py` prints them all at the end so
they can be reviewed.

The priority of the number over similarity matters: `Another Five More Short Graybles` contains
`Five Short Graybles` as a substring, which is a different episode, and without that rule they
were matched wrongly.

## Loose ends

- IMDb splits `The More You Moe, The Moe You Know` into two eleven-minute episodes and, the
  other way round, merges the two parts of `Holly Jolly Secrets` into a single entry with a
  single score. The guide respects IMDb's shape, and the sources that tell it the other way are
  split between the two entries or merged into one.
- `Diamonds and Lemons`, the Minecraft crossover, appears at the end of the tenth season marked
  as a special: IMDb recognizes it as an episode of the series but does not give it a number.
- The nine `Frog Seasons` shorts are left out because none of the rating sources scores them.
- In the plot episodes list there is an entry written `S8 El` that could be episode 8 or
  episode 9 of season eight. Since it cannot be known which one it is, it has not been counted.
- Overly Animated writes `The Dairy` where the episode is called `The Diary`, and the
  Fuller-Reduced guide writes `Holly Holly Secrets`. Both typos are resolved by alias.

## Structure

```
run.sh                       rebuilds the whole guide
scripts/fetch.sh             downloads the seven sources into raw/
scripts/fetch_atchronology.py resolves the cookie challenge of atchronology.com
scripts/build_imdb.py        canonical episode base from the IMDb files
scripts/parse_reddit.py      turns the Atom feeds into plain text
scripts/parse_sources.py     one parser per source
scripts/parse_lore.py        extracts the chronology passages with their date and moment
scripts/match.py             title matcher across different numberings
scripts/build.py             joins everything and writes the data and the text guide
scripts/build_web.py         compacts the data and puts it into the page
scripts/i18n_en.py           English text for the Spanish strings built into the data
data/curated_reddit.json     the recommendations that are in prose, transcribed by hand
data/episodes.json           the full dataset, with the chronology passages
data/lore.json               the 1,143 chronology passages on their own
data/episodes.tsv|csv        one row per episode, for filtering with awk or a spreadsheet
data/guia.txt                the guide in plain text, with the reason for each recommendation
web/template.html            the page without the data
web/index.html               the page ready to open in the browser
```

`data/curated_reddit.json` is written by hand because some recommendations live inside the
prose of a comment and no regular expression can pull them out. Each block cites its author
and only collects positive mentions: when someone says an episode is not needed, it is not
recorded.

## Filtering from the command line

The columns of `data/episodes.tsv` are, in order (the header row uses the Spanish names in
brackets): season (`temporada`), episode (`episodio`), code (`codigo`), title (`titulo`),
premiere (`estreno`), `imdb`, `imdb_votos`, `seriesgraph`, `seriesgraph_votos`, `oa_tier`,
`oa_puesto`, average score (`nota_media`), minimum score (`nota_minima`), maximum score
(`nota_maxima`), number of recommendations (`n_recomendaciones`), recommended by
(`recomendado_por`), required (`imprescindible`), filler (`relleno`), lore moments
(`momentos_lore`), lore passages (`pasajes_lore`), lore eras (`eras_lore`).

```bash
# episodes averaging 4 out of 5 or more
awk -F'\t' 'NR>1 && $12>=4' data/episodes.tsv

# average of 4 and recommended by two lists or more
awk -F'\t' 'NR>1 && $12>=4 && $15>=2 {print $3, $12, $4}' data/episodes.tsv

# the strict criterion: none of the three scores below 4
awk -F'\t' 'NR>1 && $13>=4 {print $3, $4}' data/episodes.tsv

# the ones that tell story: average 4 and in three chronology moments
awk -F'\t' 'NR>1 && $12>=4 && $19>=3 {print $3, $19" moments", $4}' data/episodes.tsv

# what an episode adds to the chronology, in text
grep -A6 'S05E14' data/guia.txt
```

## Publishing on the web

The page is static HTML and `web/index.html` works as it is, so it can be published for free
on any static file hosting. The most direct option is GitHub Pages:

```bash
# create the repo on GitHub and push (if that has not been done yet)
gh repo create adventure-time-guide --public --source=. --push

# enable GitHub Pages from the /web folder on the main branch
gh api repos/{owner}/{repo}/pages -X POST -f source.branch=main -f source.path=/web
```

Alternatives if you do not want to use GitHub Pages:

- **Netlify** or **Vercel**: connect the repo and tell it to publish the `web/` folder. Free
  for static sites, with a `*.netlify.app` or `*.vercel.app` domain.
- **Cloudflare Pages**: the same thing, free, with a `*.pages.dev` domain.
- **Surge.sh**: from the terminal, `npx surge web/` and it is published with a free subdomain.
