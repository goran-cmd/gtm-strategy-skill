# Mini scenariji (srpski, latinica): klinika i web shop
<!-- Cilj: pokazati kako verzija 1.1 skill-a menja izlaz za lokalni uslužni biznis i za e-commerce. Klinika je HIPOTETIČKA (nema stvarnih podataka; sve brojke su [placeholder] ili Assumed). Za web shop je upotrebljena samo javno dostupna tehnička provera sajta clogz.rs (skripta, 2026-12-07). Ovo nije kompletna strategija, već sažet izvod ključnih novih koraka. -->

## Scenario A: privatna ginekološka/ortopedska/stomatološka klinika u Beogradu (hipotetički klijent)

### 0. Inputs and assumptions (Ulazi i pretpostavke)
| Stavka | Šta je korišćeno / nedostaje / pretpostavljeno | Oznaka |
|---|---|---|
| Sajt klinike i Google Business Profile | Korišćeno: usluge, cenovnik, recenzije (datum pregleda) | Sourced |
| Broj termina nedeljno, no-show stopa, prosečna vrednost pacijenta | Nedostaje. Dobiti iz sistema za zakazivanje | Gap |
| Udeo pacijenata iz preporuka vs Google vs Instagram | Pretpostavka: preporuke dominiraju; potvrditi pitanjem "Kako ste čuli za nas?" | Assumed |
| Pravila oglašavanja zdravstvenih usluga | Označeno za pravnu proveru; nije pravni savet | Gap |

### 1. Inventar usluga (obavezan korak)
Svaka usluga je zasebna "linija": naziv, ciljna grupa, motiv odluke, cena, kapacitet (termini/nedelja), marža (Gap dok se ne dobije). Strategija se gradi oko 2-3 usluge sa najvećom maržom i slobodnim kapacitetom, ne oko "svega što klinika radi".

### 2. Market-quality gate i procena tržišta
- Problem: veliki i povremen (zavisi od usluge) -> zahteva poverenje, recenzije, preporuke; "frequent" se postiže kroz preglede/kontrole i članarine.
- Procena (bottom-up, lokalna): `stanovnika u okolini x udeo sa potrebom (izvor?) x spremnost da plati privatno (Assumed) x kapacitet klinike`. Rezultat je opseg; presudan je kapacitet, ne veličina tržišta. Search-led provera: obim pretrage za "[usluga] Beograd" iz Ahrefs/Keyword Planner (Sourced kad se povuče).

### 3. Segmenti (sve navedeno, i bez dokaza)
Lista pre bodovanja: npr. pacijenti sa hitnim bolom, planirani pregledi, korporativni paketi za zaposlene, mlade porodice, dijaspora. Segment bez dokaza ostaje na listi kao Gap sa zadatkom za validaciju (npr. 5 razgovora sa pacijentima). Beachhead = segment + konkretan slučaj upotrebe ("zakazivanje prvog pregleda za [usluga] u roku od 3 dana, Novi Beograd").

### 4. Pozicioniranje + stress-test
Copy test: "najbolja klinika, iskusni lekari" može da kaže svaka -> nije pozicioniranje. Trade-off izjava: "nismo najjeftiniji, ne radimo [usluge]". Dokaz: kvalifikacije lekara, broj recenzija, transparentan cenovnik. Pravni flag: pre/posle fotografije, svedočanstva i popusti za zdravstvene usluge -> pravna provera.

### 5. Kanali i GEO/AEO
Primarni (hipoteza): Google Business Profile + lokalni SEO (stranica po usluzi i gradu), motor za recenzije, preporuke od lekara/ordinacija; sekundarno Meta/Instagram edukativni sadržaj. AI provera: 20 promptova na srpskom i engleskom ("najbolja klinika za [usluga] u Beogradu", "koliko košta [usluga]") u ChatGPT/Gemini/Perplexity/AI Overviews, 3 ponavljanja; beleži se ko je pomenut i koji izvori su citirani. Fan-out: za svaku uslugu pokriti cenu, pripremu, trajanje, rizike, oporavak, pitanja pred zakazivanje.

### 6. Budžet i kapacitet
`potrebno novih pacijenata = ciljni prihod / prosečan prihod po pacijentu`; `budžet = pacijenti x cena akvizicije (CAC)` + 10-20% za eksperimente; **gornja granica = kapacitet termina**. Bez istorijskog CAC: re-forecast u 4. i 8. nedelji.

### 7. Metrike
North Star: zakazani prvi pregledi nedeljno. Ulazne: pozivi/pravci/klikovi sa GBP, konverzija forme za zakazivanje, vreme odgovora na upit, recenzije (broj, ocena), no-show, udeo preporuka. Stope se računaju samo za zatvorene kohorte.

## Scenario B: WooCommerce web shop (primer: clogz.rs - samo javna tehnička provera)

### Deterministička provera (`scripts/ai_readiness_check.py clogz.rs --pages 5`, 2026-12-07; Sourced, High)
- robots.txt dozvoljava AI i pretraživačke botove osim WooCommerce/administrativnih putanja (`/wp-admin/`, `?add-to-cart=` i sl.); sitemap je **indeks** sa 8 podsitemap-ova, uzorak od ~700+ URL-ova; `llms.txt` postoji.
- Pet proverenih stranica (početna, kolekcije, prodavnica, 2 proizvoda): status 200, jedan H1, canonical, `lang=sr-RS`, strukturirani podaci (OnlineStore, Organization, MerchantReturnPolicy, SearchAction na početnoj; 10-19 JSON-LD tipova po stranici). **Nema tehničkih flagova za pregled.**
- Zaključak za strategiju: tehnička osnova za AEO je dobra; ne preporučivati "popravke" strukture (guard against false fixes). Ograničenje je u sadržaju i prisustvu: citirani izvori, recenzije, vodiči za kupovinu, feed kvalitet (Gap: Merchant Center izveštaj nije dostupan).

### Šta nova verzija skill-a dodaje za web shop
1. **Inventar linija**: brendovi/kategorije kao linije sa maržom i zalihama (Gap dok se ne dobiju).
2. **Cost-to-win**: budžet = (ciljna marža / marža po porudžbini) x CAC, uz proveru zaliha i kapaciteta isporuke; MER i doprinosna marža posle oglasa kao North Star.
3. **Fan-out za kategorije**: za "Crocs papuče" pokriti veličine, materijal, održavanje, dečija vs odrasla, poređenje modela, dostava/povrat; jedna "owning" stranica po familiji pitanja.
4. **AI provera**: promptovi na srpskom ("gde kupiti [model] u Srbiji", "da li je [model] udoban za ..."); šta citiraju asistenti (prodavnice, forumi, Reddit, YouTube).
5. **Retrospektiva i eksperimenti**: log eksperimenata sa kill kriterijumom (npr. ako ROAS < prag nakon 3 nedelje, prebaci budžet).
