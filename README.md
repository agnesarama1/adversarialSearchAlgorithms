# MiniMax dhe Alpha-Beta Pruning në shah

**Inteligjenca Artificiale · Detyra 3 · Teoria e lojërave**

[Kërkesat e detyrës](https://github.com/adrianymeri/Artificial-Intelligence-2026/blob/main/Detyra3.md) · [Rezultatet e plota](RESULTS.md) · [Ekzekutimi](#ekzekutimi) · [Metodologjia](#metodologjia)

Sa nyje mund të shmangë Alpha-Beta pa ndryshuar vendimin e MiniMax? Për ta matur këtë, projekti analizon të njëjtën fundlojë shahu në katër thellësi kërkimi, fillimisht me të bardhën në lëvizje dhe më pas me të zezën.

**Në të tetë krahasimet, të dy algoritmet zgjodhën të njëjtën lëvizje dhe prodhuan të njëjtin vlerësim e të njëjtin variacion kryesor.** Në thellësinë 4, Alpha-Beta vizitoi 99,62% më pak nyje për të bardhën dhe 98,93% më pak për të zezën.

## Rezultatet në thellësinë 4

| Treguesi | E bardha në lëvizje | E zeza në lëvizje |
|:---|---:|---:|
| Lëvizja e zgjedhur | **`1. Qxd5`** | **`1...Qxd4`** |
| Vlerësimi | +962 cp | −98 cp |
| Nyje të vizituara nga MiniMax | 109 986 | 289 748 |
| Nyje të vizituara nga Alpha-Beta | 423 | 3 096 |
| Koha e MiniMax | 855,73 ms | 2 343,64 ms |
| Koha e Alpha-Beta | 4,29 ms | 34,79 ms |
| Përshpejtimi | **199,48×** | **67,36×** |

Vlerësimi jepet nga këndvështrimi i së bardhës. Një ushtar vlen 100 njësi (*centipawns*, cp). Vlerat pozitive favorizojnë të bardhën, ndërsa ato negative favorizojnë të zezën.

**Variacioni kryesor** (*Principal Variation*, PV) tregon vazhdimin që zgjedh kërkimi kur të dy lojtarët luajnë përgjigjen më të mirë sipas modelit.

- **E bardha** kap mbretëreshën e pambrojtur në d5. Linja vijon me `1. Qxd5 f5 2. Qb7+ Kh6`.
- **E zeza** fiton ushtarin në d4 dhe ruan mbretëreshën. Linja vijon me `1...Qxd4 2. Kh3 Qd7+ 3. Qf5`.

## Ekzekutimi

Kërkohen **Python 3.10+** dhe biblioteka [`chess==1.11.2`](requirements.txt). Biblioteka ofron rregullat e shahut, gjenerimin e lëvizjeve ligjore dhe shënimin algjebrik standard (SAN). Projekti implementon vetë kërkimin dhe vlerësimin e pozicioneve.

### Instalimi

```sh
git clone https://github.com/agnesarama1/adversarialSearchAlgorithms.git
cd adversarialSearchAlgorithms
```

Nga dosja kryesore e projektit, krijoni dhe aktivizoni mjedisin virtual.

**macOS / Linux**

```sh
python3 -m venv .venv
source .venv/bin/activate
```

**Windows PowerShell**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Testet dhe matjet

Me mjedisin virtual aktiv, ekzekutoni komandat e mëposhtme në cilindo sistem.

```sh
python -m pip install -r requirements.txt
python -m unittest -v
python benchmark.py
```

Komanda e fundit afishon dy tabela në formatin Markdown me gjithsej 16 rreshta matjesh. Për t’i ruajtur matjet e reja veçmas nga [rezultatet e raportuara](RESULTS.md), përdorni një skedar tjetër.

```sh
python benchmark.py --repeats 5 --output results-local.md
```

## Pozicioni fillestar

Të dy skenarët nisin me të njëjtën vendosje të figurave. Në shënimin FEN, vetëm fusha e dytë ndryshon sipas radhës së lojtarit.

| Radha | FEN |
|:---|:---|
| E bardha | `8/5pk1/6p1/3q4/3P4/5Q2/5PK1/8 w - - 0 1` |
| E zeza | `8/5pk1/6p1/3q4/3P4/5Q2/5PK1/8 b - - 0 1` |

```text
    a b c d e f g h
 8  · · · · · · · ·  8
 7  · · · · · p k ·  7
 6  · · · · · · p ·  6
 5  · · · q · · · ·  5
 4  · · · P · · · ·  4
 3  · · · · · Q · ·  3
 2  · · · · · P K ·  2
 1  · · · · · · · ·  1
    a b c d e f g h
```

Shkronjat e mëdha përfaqësojnë figurat e bardha. Në diagonalen **d5–e4–f3–g2**, mbretëresha e bardhë mbron mbretin e vet nga mbretëresha e zezë. Kjo kufizon lëvizjet e saj. Në pozicionin fillestar, e bardha ka 8 lëvizje ligjore dhe e zeza ka 28.

## Metodologjia

### Kërkimi

Një nivel i pemës përfaqëson një gjysmëlëvizje. Në thellësinë 4, secili lojtar lëviz dy herë, përveç rasteve kur loja përfundon më herët.

**MiniMax** shqyrton të gjitha vazhdimet ligjore deri në kufirin e kërkimit. E bardha zgjedh vlerën më të lartë dhe e zeza më të ulëtën. Vlerat e pozicioneve fundore përcillen nga gjethet drejt rrënjës për të përcaktuar lëvizjen fillestare.

**Alpha-Beta** mban dy kufij gjatë kërkimit. Alfa (α) është kufiri i poshtëm që e bardha mund të sigurojë, ndërsa beta (β) është kufiri i sipërm që e zeza mund të imponojë. Kur **α ≥ β**, kërkimi ndërpret shqyrtimin e degës sepse vazhdimet e tjera nuk mund të përmirësojnë vendimin e marrë më lart në pemë.

Të dy variantet përdorin të njëjtin funksion vlerësimi dhe të njëjtën renditje të lëvizjeve. Promovimet dhe kapjet me vlerë të lartë shqyrtohen të parat. Kur dy lëvizje kanë vlerë të njëjtë, ruhet e para. Asnjëri variant nuk ripërdor vlerësime të pozicioneve të vizituara më parë.

### Funksioni i vlerësimit

Në kufirin e kërkimit, vlerësimi i një pozicioni aktiv është diferenca mes pikëve të së bardhës dhe atyre të së zezës. Peshat e mëposhtme janë heuristike.

| Faktori | Kontributi për secilën palë |
|:---|:---|
| Materiali | Ushtari 100, kali 320, oficeri 330, torra 500, mbretëresha 900 |
| Përparimi i ushtarëve | +8 për çdo rresht të përshkuar nga rreshti fillestar |
| Lëvizshmëria | +2 për çdo katror që sulmon një kalë, oficer, torrë ose mbretëreshë, duke përjashtuar katrorët e zënë nga figurat e veta |
| Kontrolli i qendrës | +5 për secilin nga katrorët d4, d5, e4 dhe e5 që kontrollon pala, pavarësisht numrit të sulmuesve |
| Mbrojtja e mbretit | +12 për çdo ushtar të vetin pranë mbretit |
| Sulmi ndaj mbretit | +9 për çdo katror të sulmuar pranë mbretit kundërshtar dhe +25 për shah |

Kërkimi kontrollon përfundimin e lojës përpara vlerësimit statik. Mati vlen **100 000 pikë minus largësinë nga rrënja në gjysmëlëvizje**, me shenjë sipas fituesit. Kjo favorizon matin më të shpejtë dhe shtyrjen e një humbjeje të pashmangshme. Pati dhe barazimet automatike vlejnë zero. Modeli nuk trajton kërkesat fakultative për barazim.

### Matja e performancës

Matjet e publikuara u kryen me Python 3.14.7 dhe `chess` 1.11.2 në macOS arm64. Pas një kërkimi paraprak për secilën ngjyrë, programi alternon rendin e algoritmeve dhe raporton medianën e tri matjeve për çdo konfigurim.

| Metrika | Llogaritja |
|:---|:---|
| Nyjet | Çdo vizitë në pemë, përfshirë rrënjën dhe gjethet |
| Koha | Kohëzgjatja e thirrjes së kërkimit, matur me `perf_counter_ns()` dhe kthyer në milisekonda |
| Ulja e nyjeve | 100 × (1 − nyjet e Alpha-Beta / nyjet e MiniMax) |
| Përshpejtimi | Koha e MiniMax / koha e Alpha-Beta |

Programi verifikon që përsëritjet japin rezultate të qëndrueshme, që të dy algoritmet përputhen në vlerësim dhe në të gjithë variacionin kryesor, si dhe që Alpha-Beta nuk viziton më shumë nyje se MiniMax. Koha mund të ndryshojë sipas pajisjes dhe ngarkesës së sistemit.

## Interpretimi i rezultateve

**Ndikimi i thellësisë.** Në thellësinë 1 të dy algoritmet vizitojnë të njëjtat nyje, sepse secila lëvizje çon drejtpërdrejt në një gjethe. Nga thellësia 3 në 4, numri i nyjeve të MiniMax rritet rreth 24 herë për të bardhën dhe 23 herë për të zezën. Për Alpha-Beta, rritja përkatëse është rreth 3 dhe 5 herë.

**Efekti i horizontit.** Në thellësinë 1, e zeza zgjedh `1...Qxf3+` me vlerësim −1003 cp. Kërkimi ndalet menjëherë pas kapjes së mbretëreshës së bardhë. Në thellësinë 2, kërkimi përfshin edhe përgjigjen `2. Kxf3`, ndaj e zeza zgjedh `1...Qg5+`. Në thellësitë 3 dhe 4 zgjedh `1...Qxd4`.

**Përfundimi.** Në këtë fundlojë, Alpha-Beta ruajti vendimin e MiniMax në çdo thellësi dhe uli kohën e kërkimit në thellësitë 2–4. Lëvizjet e zgjedhura janë optimale për thellësinë dhe funksionin e përdorur. Përshpejtimi i matur varet edhe nga pozicioni dhe renditja e lëvizjeve.

## Struktura e projektit

| Skedari | Përmbajtja |
|:---|:---|
| [`search.py`](search.py) | Pozicioni fillestar, renditja e lëvizjeve, MiniMax, Alpha-Beta dhe variacioni kryesor |
| [`evaluation.py`](evaluation.py) | Peshat e figurave dhe vlerësimi pozicional |
| [`benchmark.py`](benchmark.py) | Eksperimentet, verifikimi i rezultateve dhe gjenerimi i tabelave |
| [`tests/test_search.py`](tests/test_search.py) | Testet e kërkimit, të vlerësimit dhe të përfundimit të lojës |
| [`requirements.txt`](requirements.txt) | Versioni i bibliotekës së shahut |
| [`RESULTS.md`](RESULTS.md) | Të 16 matjet me lëvizjet, vlerësimet dhe variacionet kryesore |
