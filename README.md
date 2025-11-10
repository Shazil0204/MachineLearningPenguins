# Mit Pingvin Projekt

## Hvad handler det om?
Jeg har lavet et projekt hvor computeren lærer at gætte hvilken slags pingvin det er. Den kigger på ting som hvor lang næbbet er, hvor stor pingvinen er, og sådan noget.

## Data jeg har brugt
- **Hvor jeg fik det fra**: Seaborn har nogle pingvin data jeg kunne bruge
- **Hvor meget**: 344 pingviner med 7 forskellige ting at måle
- **Hvilke pingviner**: 3 slags (Adelie, Chinstrap, Gentoo)
- **Hvad der bliver målt**: Næb størrelse, vinge længde, vægt, køn, ø

## Hvad fandt jeg ud af med dataen? - Mine tanker

### Hvad slags data er der?
- Målinger af 344 pingviner fra 3 forskellige slags
- Ting som næb størrelse, vinge længde og vægt
- Nogle ting man ikke kan måle: hvilken slags, køn, ø
- Tal man kan måle: alle størrelse ting

### Er der noget der mangler eller som jeg ikke skal bruge?
- **Mangler**: 11 pingviner hvor jeg ikke ved køn, 2 hvor jeg ikke ved målinger
- **Smed væk**: Ø kolonnen (ikke vigtig for at gætte pingvin slags)
- **Beholdt**: Alle målinger + køn (vigtig for at gætte)

### Hvad slags tal og bogstaver er der?
- **Tal**: næb_længde_mm, næb_dybde_mm, vinge_længde_mm, kropsvægt_g
- **Bogstaver**: pingvin slags, køn, ø
- **Data typer**: Decimaltal for målinger, tekst for kategorier

### Er der noget mærkeligt jeg skal fikse?
- Nogle manglende værdier jeg skal gøre noget ved
- Ingen mærkelige tal eller ting der ser forkerte ud

## Hvordan jeg gjorde dataen ren - Mine tanker

### Hvilke kolonner har jeg smidt væk - og hvorfor?
- **Smed væk**: Ø kolonnen - har ikke så meget at gøre med hvordan pingvinerne ser ud
- **Smed væk**: Rækker hvor der manglede ting - nemmere at bare slette dem

### Hvis jeg havde fyldt de tomme pladser ud: hvordan og hvorfor?
- **Hvad jeg gjorde**: Slettede rækker med manglende ting (dropna())
- **Hvorfor**: Kun 11 manglende ting ud af 344, så det gør ikke så meget at slette dem
- **Kunne også have**: Brugt gennemsnit til at fylde ud, men sletning er nemmere

### Hvilke kolonner beholdt jeg - og hvorfor?
- **næb_længde_mm, næb_dybde_mm**: Vigtige ting for at kende pingvin slags fra hinanden
- **vinge_længde_mm**: Vigtig størrelse ting
- **kropsvægt_g**: Anden vigtig størrelse/slags ting
- **køn**: Påvirker måske størrelse målinger
- **slags**: Det jeg vil gætte

## One-Hot Encoding - Mine tanker

### Hvorfor skal jeg lave om på kategorier sådan?
- Computere kan kun regne med tal, ikke ord
- Ting som "Han"/"Hun" skal laves om til tal
- One-hot encoding sørger for at computeren ikke tror "Han=1, Hun=2" betyder at Han er mindre end Hun

### Hvad betyder One-Hot Encoding og hvorfor skal jeg bruge det?
- **One-Hot Encoding**: Laver 0/1 kolonner for hver kategori
- **Eksempel**: køn_Han kolonne: 1 for hanner, 0 for hunner
- **Nødvendigt**: Bevarer kategori naturen uden at lave falske tal sammenhænge
- **drop_first=True**: Undgår problemer (hvis ikke Han, så Hun)

## Opdeling af data - Mine tanker

### Hvordan valgte jeg at dele min data?
- **Opdeling**: 70% til træning, 30% til test
- **Metode**: train_test_split med random_state=42 så jeg får samme resultat hver gang
- **Stratifikation**: Brugt for at holde samme fordeling af pingvin slags i begge dele

### Hvorfor er det vigtigt at have både træning og test data?
- **Træning data**: Lærer computeren mønstre
- **Test data**: Tjekker hvor godt computeren kan gætte på nye ting den ikke har set
- **Forhindrer overfitting**: Computeren kan ikke "snyde" ved at huske træning dataen
- **Realistisk præstation**: Test nøjagtighed viser hvordan det virker i virkeligheden

## Model træning - Mine tanker

### Hvorfor er disse modeller gode til dette job?
- **Beslutnings træ**: God til at klassificere, kan håndtere forskellige data typer, nem at forstå
- **K-Nærmeste naboer**: Simpel, virker godt med små datasæt, ingen antagelser om data fordeling
- **Begge**: Håndterer multi-klasse klassifikation (3 slags) naturligt

### Hvad gør max_depth eller n_neighbors?
- **max_depth=3**: Begrænser træ kompleksitet, forhindrer overfitting, holder modellen simpel
- **n_neighbors=5**: Bruger 5 nærmeste punkter til forudsigelse, balancerer mellem støj (k=1) og over-udglatning (stor k)

## Model evaluering - Mine tanker

### Hvad fortæller min evaluering om model nøjagtighed?
- **Beslutnings træ**: ~94% nøjagtighed - super godt resultat
- **KNN**: ~78% nøjagtighed - godt men lavere end Beslutnings træ
- **Beslutnings træ**: Bedre til at skelne mellem alle tre slags

### Hvilken pingvin slags forveksler modellen mest?
- **Mest forvirring**: Mellem Adelie og Chinstrap pingviner
- **Mindst forvirring**: Gentoo pingviner er nemme at kende
- **Grund**: Gentoo pingviner er fysisk forskellige (større)

### Er der forskel på hvordan modellerne præsterer?
- **Beslutnings træ**: Bedre samlet nøjagtighed og præcision
- **KNN**: Mere konservativ, kæmper med Chinstrap klassifikation
- **Beslutnings træ**: Mere egnet til dette specifikke datasæt

## Overfitting analyse - Mine tanker

### Hvornår ser det ud til at modellen overfitter?
- **Beslutnings træ**: max_depth > 4 viser perfekt træning nøjagtighed (100%) men test nøjagtigheden bliver ikke bedre
- **KNN**: k=1 viser perfekt træning nøjagtighed men lavere test nøjagtighed
- **Tegn**: Stor forskel mellem træning og test præstation

### Hvordan kan jeg se det fra træn/test scores?
- **Overfitting indikatorer**:
  - Træning nøjagtighed meget højere end test nøjagtighed
  - Træning nøjagtighed = 100% mens test nøjagtighed ikke bliver bedre
  - Øger model kompleksitet uden test forbedring

## Feature vigtighed

### Hvilke features er vigtigst for at skelne slags?
Baseret på Beslutnings træ feature vigtighed:
1. **Kropsvægt** - Primær skelne feature
2. **Vinge længde** - Sekundær størrelse indikator
3. **Næb dimensioner** - Slags-specifikke karakteristika
4. **Køn** - Påvirker størrelse målinger

## Konklusion

Beslutnings træ modellen kan med succes forudsige pingvin slags med 94% nøjagtighed ved at bruge fysiske målinger. Kropsvægt og vinge længde er de vigtigste features, hvilket giver biologisk mening da forskellige slags har forskellige størrelse karakteristika.

## Hvordan man kører det
```bash
python main.py
```

Dette vil:
1. Indlæse og udforske dataen
2. Rengøre og forbehandle den
3. Træne begge modeller
4. Vise evaluerings resultater
5. Vise feature vigtighed