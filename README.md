# Shah • MiniMax dhe Alpha-Beta

[Detyra 3 – Inteligjenca Artificiale](https://github.com/adrianymeri/Artificial-Intelligence-2026/blob/main/Detyra3.md) · [Të gjitha matjet dhe variacionet kryesore](RESULTS.md)

Në thellësinë 4, e bardha fiton mbretëreshën me **1. Qxd5**. Kur lëviz e zeza e para, kërkimi zgjedh **1...Qxd4**, duke fituar ushtarin në d4. Të dy algoritmet japin të njëjtën lëvizje, vlerë dhe linjë kryesore në të tetë krahasimet.

## Ekzekutimi

Nga rrënja e projektit, me Python 3.10 ose më të ri në macOS/Linux, ekzekutoni komandat e mëposhtme. Nëse mjedisi ekziston, mjafton ta aktivizoni.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest -v
python benchmark.py
```

Komanda e fundit afishon 16 rreshtat e rezultateve. Për të zëvendësuar tabelat me matje të reja përdorni `python benchmark.py --repeats 3 --output RESULTS.md`. Kohët varen nga pajisja dhe ngarkesa e sistemit.

## Modeli i kërkimit

Pozicioni fillestar është `8/5pk1/6p1/3q4/3P4/5Q2/5PK1/8 w - - 0 1`. Për skenarin e dytë ndryshon vetëm radha nga `w` në `b`. Biblioteka `chess` trajton rregullat, lëvizjet ligjore dhe shënimin algjebrik (SAN). Projekti funksionon pa motor të jashtëm shahu.

| Skedari | Përgjegjësia |
|---|---|
| [search.py](search.py) | Pozicioni fillestar, renditja e lëvizjeve, MiniMax dhe Alpha-Beta |
| [evaluation.py](evaluation.py) | Materiali, pozicioni, lëvizshmëria dhe siguria e mbretit |
| [benchmark.py](benchmark.py) | Matjet, verifikimi i rezultateve dhe gjenerimi i tabelave |
| [tests/test_search.py](tests/test_search.py) | Testet e algoritmeve dhe të pozicioneve përfundimtare |

Kërkimi gjeneron lëvizjet ligjore vetëm një herë për nyje. Në kufirin e thellësisë mjafton të gjendet lëvizja e parë ligjore për të përjashtuar matin dhe patin. Për sulmet e mbretit dhe të ushtarëve përdoren tabela të parallogaritura.

Një nivel përfaqëson një lëvizje të një lojtari. MiniMax (`pruning=False`) shqyrton çdo vazhdim deri në kufirin e thellësisë ose në përfundim të lojës. E bardha maksimizon vlerën dhe e zeza e minimizon. Variacioni kryesor (PV) bashkon lëvizjen e zgjedhur në çdo nyje me përgjigjet më të mira të vazhdimit.

Me `pruning=True`, alfa ruan kufirin e poshtëm që mund të sigurojë e bardha dhe beta kufirin e sipërm që mund të sigurojë e zeza. Kur α ≥ β, vazhdimet e mbetura nuk mund ta përmirësojnë zgjedhjen e paraardhësit. Të dy versionet u japin përparësi promovimeve dhe kapjeve me fitim të lartë material. Në barazi ruhet lëvizja e parë. Renditja e mirë mundëson prerje më të hershme. Nuk përdoret memorizim i pozicioneve.

## Vlerësimi

Rezultati është diferenca mes pikëve të së bardhës dhe të së zezës. Një ushtar vlen 100 cp. Peshat janë zgjedhje heuristike për këtë fundlojë.

| Faktor | Pikët për secilën palë |
|---|---|
| Materiali | Ushtari 100, kali 320, oficeri 330, torra 500, mbretëresha 900 |
| Pozicioni | +8 për çdo rresht që ushtari ka përparuar nga rreshti fillestar |
| Lëvizshmëria | +2 për çdo katror të sulmuar nga secila figurë përveç mbretit dhe ushtarëve, pa katrorët e zënë nga figura të veta |
| Kontrolli i qendrës | +5 për çdo katror të kontrolluar nga bashkësia d4, d5, e4, e5 |
| Siguria e mbretit | +12 për çdo ushtar pranë mbretit të vet, +9 për çdo katror të sulmuar pranë mbretit kundërshtar dhe +25 për shah |

Mati ka përparësi ndaj vlerësimit statik. Fituesi merr 100 000 pikë minus numrin e gjysmëlëvizjeve nga rrënja, me shenjë pozitive për të bardhën dhe negative për të zezën. Kjo favorizon matin më të shpejtë dhe vonon humbjen. Pati dhe barazimet automatike vlejnë zero. Kërkimi nuk supozon se lojtari kërkon barazim opsional.

## Analiza e matjeve

[benchmark.py](benchmark.py) numëron çdo vizitë, përfshirë rrënjën dhe gjethet. Pas një kërkimi paraprak, mat vetëm kërkimin me `perf_counter_ns`, alternon rendin e algoritmeve dhe raporton medianën në milisekonda. Ulja e nyjeve është 100 × (1 − nyjet AB / nyjet MiniMax). Përshpejtimi është koha MiniMax / koha AB.

| Radha në thellësinë 4 | PV | cp | Nyje MiniMax → AB | Koha (ms) MiniMax → AB | Përshpejtimi |
|---|---|---:|---:|---:|---:|
| E bardha | 1. Qxd5 f5 2. Qb7+ Kh6 | +962 | 109986 → 423 | 855.7286 → 4.2897 | 199.48× |
| E zeza | 1...Qxd4 2. Kh3 Qd7+ 3. Qf5 | −98 | 289748 → 3096 | 2343.6379 → 34.7916 | 67.36× |

Në thellësinë 1 nuk ka degë për të prerë dhe administrimi i kufijve kushton pak kohë shtesë. Nga thellësia 3 në 4, MiniMax viziton rreth 24 herë më shumë nyje për të bardhën dhe 23 herë për të zezën. Për Alpha-Beta këta faktorë janë rreth 3 dhe 5. Në thellësinë 4, prerjet shmangin 99.62% dhe 98.93% të nyjeve përkatësisht.

Për të zezën, në thellësinë 1 kapja 1...Qxf3+ duket vendimtare (−1003 cp), sepse kërkimi ndalet para përgjigjes 2. Kxf3. Në thellësinë 2 algoritmi sheh rikapjen dhe zgjedh 1...Qg5+. Në thellësitë 3 dhe 4 zgjedh 1...Qxd4. Ky efekt i horizontit shpjegon pse optimaliteti vlen për thellësinë dhe funksionin e zgjedhur. Për këtë eksperiment Alpha-Beta ruan zgjidhjen e MiniMax dhe ul ndjeshëm kohën në thellësitë 2–4.
