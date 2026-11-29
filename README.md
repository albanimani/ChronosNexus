# Chronos Nexus: Autonomous Interstellar Civilization Optimization

## Pershkrimi i Projektit

Chronos Nexus eshte nje projekt i zhvilluar ne Python, i cili simulon menaxhimin dhe optimizimin e nje qyteterimi nder yjor.

Projekti modelon nje galaktike si nje graf me planete dhe rruge qe lidhin ato. Qellimi eshte te optimizohet perdorimi i resurseve, planifikimi i misioneve, zgjedhja e rrugeve dhe perzgjedhja e infrastruktures.

Sistemi perdor algoritme te ndryshme per te marre vendime efikase dhe per t'u pershtatur ndaj ndryshimeve dinamike ne galaktike.

## Objektivat e Projektit

Objektivat kryesore te Chronos Nexus jane:

- Modelimi i galaktikes si nje graf dinamik me pesha.
- Gjetja e rrugeve optimale midis planeteve.
- Optimizimi i shpenzimit te karburantit, kohes, distances dhe rrezikut.
- Shperndarja efikase e resurseve midis planeteve.
- Planifikimi i misioneve duke marre parasysh kapacitetin dhe disponueshmerine e anijeve kozmike.
- Perzgjedhja e infrastruktures brenda nje buxheti te caktuar.
- Parashikimi i mungeses se resurseve.
- Reagimi ndaj ngjarjeve dinamike dhe riplanifikimi i misioneve.

## Algoritmet e Perdoruara

Projekti perdor tri teknika kryesore algoritmike:

### 1. Dijkstra - Planifikimi i Rrugeve

Per gjetjen e rruges me koston me te ulet midis dy planeteve perdoret algoritmi Dijkstra.

Kostoja e nje rruge llogaritet duke kombinuar:
- Distancen
- Konsumin e karburantit
- Kohen e udhetimit
- Rrezikun

Perdorimi i nje funksioni te kostos se ponderuar mundeson vleresimin e rrugeve sipas disa kritereve.

### 2. Greedy Algorithm - Alokimi i Resurseve

Algoritmi Greedy perdoret per shperndarjen e resurseve midis planeteve.

Ne cdo hap zgjidhet nje mundesi e pershtatshme e alokimit, duke synuar shperndarjen efikase te resurseve dhe zvogelimin e mungesave.

Gjithashtu, projekti perfshin planifikimin proaktiv te furnizimit bazuar ne parashikimin e mungesave te resurseve.

### 3. Dynamic Programming - Perzgjedhja e Infrastruktures

Per perzgjedhjen e infrastruktures perdoret teknika Dynamic Programming, konkretisht problemi 0/1 Knapsack.

Algoritmi zgjedh kombinimin e objekteve infrastrukturore qe maksimizon vleren strategjike brenda buxhetit te caktuar.

### Planifikimi i Misioneve

Planifikimi i misioneve perdor nje qasje greedy, ku misionet renditen sipas prioritetit dhe afatit kohor. Per secilin mision kontrollohen kapaciteti, karburanti, aftesite dhe disponueshmeria e anijeve kozmike.

## Struktura e Projektit

Projekti eshte i organizuar ne disa module kryesore:

```text
ChronosNexus/
│
├── algorithms/
│   ├── infrastructure_selection.py
│   ├── mission_scheduling.py
│   ├── resource_allocation.py
│   └── route_planning.py
│
├── models/
│   ├── dynamic_event.py
│   ├── galaxy.py
│   ├── infrastructure.py
│   ├── mission.py
│   ├── planet.py
│   ├── route.py
│   └── spacecraft.py
│
├── simulation/
│   ├── event_handler.py
│   ├── replanning.py
│   └── resource_prediction.py
│
├── experiments/
│   └── benchmark.py
│
├── tests/
│   ├── test_dynamic_event.py
│   ├── test_galaxy.py
│   ├── test_infrastructure.py
│   ├── test_infrastructure_selection.py
│   ├── test_mission.py
│   ├── test_mission_scheduling.py
│   ├── test_planet.py
│   ├── test_replanning.py
│   ├── test_resource_allocation.py
│   ├── test_resource_prediction.py
│   ├── test_route.py
│   ├── test_route_planning.py
│   └── test_spacecraft.py
│
└── README.md
```

### Organizimi i moduleve

- `algorithms/` - Implementimi i algoritmeve kryesore.
- `models/` - Klasat dhe strukturat e te dhenave.
- `simulation/` - Menaxhimi i ngjarjeve dinamike, riplanifikimi dhe parashikimi i resurseve.
- `experiments/` - Testimi i performancës me dataset-e te madhesive te ndryshme.
- `tests/` - Testet automatike per verifikimin e funksionalitetit.

## Instalimi dhe Ekzekutimi

### Kerkesat

Per ekzekutimin e projektit nevojiten:

- Python 3
- Pytest per ekzekutimin e testeve

### Instalimi i Pytest

Hap terminalin ne folderin e projektit dhe ekzekuto:

```bash
python -m pip install pytest
```

### Ekzekutimi i Testeve

Per ekzekutimin e te gjitha testeve perdor:

```bash
python -m pytest -v
```

### Ekzekutimi i Benchmark

Per testimin e performancës se algoritmeve perdor:

```bash
python -m experiments.benchmark
```

Benchmark mat kohen e ekzekutimit dhe perdorimin e memories ne dataset-e te madhesive te ndryshme.

## Rezultatet Eksperimentale

Per vleresimin e performancës jane perdorur tri dataset-e:

| Dataset | Planete | Rruge | Anije kozmike | Misione |
|---|---:|---:|---:|---:|
| Small | 100 | 500 | 50 | 50 |
| Medium | 1,000 | 10,000 | 100 | 500 |
| Large | 10,000 | 100,000 | 500 | 5,000 |

### Rezultatet e ekzekutimit

| Dataset | Misione te planifikuara | Koha e planifikimit te misioneve | Memoria |
|---|---:|---:|---:|
| Small | 10 | 0.00259 s | 0.36 MB |
| Medium | 29 | 0.376 s | 5.14 MB |
| Large | 99 | 10.064 s | 51.67 MB |

### Analiza

Rezultatet tregojne se koha e ekzekutimit dhe perdorimi i memories rriten me rritjen e madhesise se dataset-it.

Sistemi arrin te procesoje deri ne 10,000 planete, 100,000 rruge dhe 5,000 misione ne dataset-in Large.

Numri i misioneve te planifikuara varet nga disponueshmeria e anijeve kozmike, kapaciteti, karburanti, rruget dhe afatet kohore.

Koha dhe memoria e paraqitur jane rezultate te nje ekzekutimi konkret dhe mund te ndryshojne varesisht nga pajisja dhe kushtet e ekzekutimit.

## Ngjarjet Dinamike dhe Riplanifikimi

Chronos Nexus mbeshtet ndryshimet dinamike qe mund te ndodhin gjate simulimit te galaktikes.

Disa nga ngjarjet qe trajtohen jane:

- Bllokimi i nje rruge.
- Rritja e nivelit te rrezikut ne nje rruge.
- Zvogelimi i prodhimit te resurseve ne nje planet.
- Shkaterrimi i nje anijeje kozmike.

Pas ndodhjes se nje ngjarjeje, sistemi kontrollon nese vendimet e meparshme jane ende te vlefshme.

Nese nje mision ndikohet nga ndryshimet, sistemi mund te kryeje riplanifikimin e rruges per te gjetur nje zgjidhje alternative.

Projekti gjithashtu perfshin parashikimin e mungeses se resurseve dhe planifikimin proaktiv te furnizimit per te parandaluar mungesat e mundshme.

## Testimi

Projekti permban teste automatike te zhvilluara me `unittest` dhe te ekzekutuara me `pytest`.

Testet mbulojne:

- Modelet e planeteve, rrugeve, misioneve dhe anijeve kozmike.
- Planifikimin e rrugeve.
- Alokimin dhe parashikimin e resurseve.
- Planifikimin e misioneve.
- Perzgjedhjen e infrastruktures.
- Trajtimin e ngjarjeve dinamike.
- Riplanifikimin pas ndryshimeve ne galaktike.

Rezultati i fundit i testeve:

**120 teste te kaluara dhe 4 subtests te kaluara.**

## Perfundim

Chronos Nexus demonstron perdorimin e algoritmeve dhe strukturave te te dhenave per zgjidhjen e problemeve komplekse te optimizimit ne nje mjedis dinamik.

Projekti kombinon algoritme te ndryshme per planifikimin e rrugeve, alokimin e resurseve, planifikimin e misioneve dhe perzgjedhjen e infrastruktures.

Gjithashtu, benchmark-et dhe testet automatike mundesojne vleresimin e funksionalitetit dhe performancës se sistemit.
