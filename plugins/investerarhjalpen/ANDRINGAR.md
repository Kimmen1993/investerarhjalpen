# Ändringar

## 2026-12-18 (sms och widget)
- **Dagens läge som sms:** efter morgonkollen och söndagens djupdykning kan ett kort sms skickas till din iPhone via Meddelanden på Macen. Det innehåller högst fem rader med ▲ stärker / ▼ försvagar, nästa rapport och en sista rad: "✓ Inget att göra" eller "👉 det du behöver ta ställning till". Det slås på med `"sms": {"till": "<ditt nummer>", "tjanst": "SMS"}`. Välj vanligt sms: iMessage till sitt eget nummer kommer fram men ger ingen notis i `installningar.json`. Inget sms skickas om det inte finns.
- **30-sekundersversion efter djupdykningen:** söndagens sms har en rad per granskat bolag om vad som hände och om tesen håller.
- **Widget på hemskärmen:** `verktyg/dagens.py` sparar `widget/data.json`, och morgonkollen publicerar den till en egen iPhone-widget (`widget_url` i `installningar.json`). Widgeten visar beskedet, nyheterna, trafikljusen och kalendern. Be Claude "gör en widget för Investerarhjälpen" om du vill ha en egen.

## 2026-11-17 (Kärnspåret)
- **Ny ruta Kvalitet och pris** för bolag i spåret Kärna. Den visar ett **kvalitetsbetyg A–D** med sex delar (lönsamhet, stabilitet, kassaflöde, balans, tillväxt och ägarvänlighet) och om **priset är billigare eller dyrare än bolagets egen historik** (P/E, EV/EBIT och fritt kassaflöde mot mittvärdet av åren). Den visar också **kvalitetslinserna** (Buffett, Smith, Graham, Lynch, Piotroski och utdelning) som bockas av ur siffrorna, och **temahävstången** för en liten nisch som kan lyfta hela bolaget.
- **Gratis årssiffror:** upp till tio år hämtas ur bolagens officiella årsredovisningar i ESEF-format (det öppna registret filings.xbrl.org). Kurserna räknas om för aktiesplittar. Bolag på First North läses ur årsredovisningen.
- **Börsdata är förberett:** kopplingen finns och är avstängd. Den slås på med en egen nyckel och fyller då samma filer. Se metod 22.
- **Investmentbolag** (som Flat Capital) får i stället rutan **Substansvärde och pris**: premie eller rabatt mot substansvärdet, nu och historiskt.
- Kursen räknas om till rapportvalutan när de skiljer sig (till exempel NYAB, som redovisar i euro).
- Ny metod 22 och nya ord i ordlistan. Skriv `hämta årssiffrorna för <bolag>` för att fylla rutan.

## 2026-11-16 (enklare sida)
- Metoderna, reglerna, guiden och skills är genomgångna efter de senaste ändringarna: Facit har fått ett eget avsnitt i översikten, radarns märkningar står i metod 15, och sökningen och "Fråga Claude" på sidan hittar hypoteser och trender.
- **Färre flikar:** Läget nu, Omvärlden, Radar, Bolag, Fonder och Min portfölj. Resten finns under **Mer**.
- **Läget nu** är en rad per bolag, med de som behöver din uppmärksamhet först (rött eller gult ljus, rapport inom en vecka eller en försvagande nyhet). Sidan är hälften så lång.
- **Bolagssidan** är ordnad i tre nivåer: översikt, bevisen och fördjupning. Överst finns ett svar på **vad aktien kan vara värd**, sammanvägt, med uträkningarna som underlag längre ner.

## 2026-11-16 (trendradarn och facit)
- **Kliv på tidigt, kliv av innan toppen:** hypoteserna letar efter de tidiga ingredienserna till det som kan växa, och viktas efter genomslag, tvång, tillväxtutrymme och tidighet. Varje tema placeras i en **cykel** med en **euforimätare**, och en **spelplan** i Min strategi bestämmer när verktyget varnar.
- **Radarn** ger +2 till bolag som finns i en hypotes eller trend och märker nynoterade bolag. Ny ruta: **Stora bolag i rörelse**.
- **Trendradarn** under fliken Teman: stora skiften i hela världen som verktyget följer i flera år. Varje trend är en fråga, till exempel "Blir elflyg vanligt på korta sträckor?", med mätare som hämtas gratis varje vecka: adoption, kostnad, beslutade pengar, forskning och uppmärksamhet.
- **Historiebiblioteket:** elbilar, vätgasbilar, vindkraft, solenergi, fetmaläkemedel, den europeiska upprustningen och 3D-skrivare, med vem som tjänade pengarna och lärdomen. Nya trender jämförs med dem.
- Första söndagen i månaden spanar Claude efter nya trender och letar bolag i båda spåren, även onoterade bolag och vägar in i dem. Fråga också direkt: "kommer X att slå igenom?"
- **Facit** sparar varje dag vad verktyget har sagt om bolagen, och mäter hur det gick mot börsen, utan slutdatum.
- **Djärva hypoteser** överst under Teman: kvalificerade gissningar om vad som kan hända innan det syns i statistiken, både möjligheter och sådant som kan spricka. Varje hypotes har pusselbitar, tidiga tecken, vad som fäller den och vår sannolikhet. Spaningen skriver 1–3 nya varje månad och läser källor som få orkar läsa.
- **Informationsbanken i bakgrunden:** spaningen sveper över 16 fasta områden i hela världen och sparar allt. Tidsplaner följs upp när de försenas, och källfacit visar vilka slags aktörer som brukar hålla vad de lovar. På sidan visas bara trender med tillräckligt bevis.
- Ny metod 21.

## 2026-11-16 (granskning av instruktionerna)
- **Bolagsanalysen fungerar nu för alla.** Den hänvisade till Kimms egen Unibap-mapp som mall. Nu finns tomma mallar i tillägget (`mall-bolag/`), och stegen står i rätt ordning, med spår, panel, pelare, jämförelse och kalender på plats. Hinner Claude inte allt blir det en startanalys, och söndagens djupdykning tar resten.
- Morgonkollen kör fondskriptet före radarn, så att fondsignalerna kommer med samma dag.
- Söndagens veckorad kommer med i samma notis som djupdykningen.
- Rättade hänvisningar till filer som bara finns hos Kimm, och tydligare beskrivningar så att Claude väljer rätt kommando, till exempel "kolla mina fonder" och "analysera X".

## 2026-11-16 (kalender, pelare och jämförelse)
- **Ny flik Kalender:** rapporter, stämmor, emissioner, mässor, studier och Riksbankens räntebesked, de närmaste 7 dagarna först. Dagen före en rapport skriver morgonkollen *Vad ska jag titta efter?*. Läget nu visar *Snart* (14 dagar), och söndagens notis har veckans viktigaste datum.
- **Tesens pelare** på bolagssidan: 3–5 saker som måste stämma, med en pil för hur det går (↑ → ↓). Pilarna syns också på Läget nu.
- **Jämförelse med liknande bolag** som en egen ruta: börsvärde, EV/S, tillväxt och marginal, och vad marknaden betalar för bolag som har kommit längre.
- Ny metod 20 och uppdaterad översikt. Kalendern fylls i när du skriver "uppdatera verktyget", och pelare och jämförelse vid nästa djupdykning.

## 2026-11-16 (nytt sedan sist)
- **Ny ruta överst på Läget nu: Nytt sedan sist.** Allt som har hänt sedan ditt förra besök, samlat per bolag: nyheter, ändrade trafikljus och beslut, nya rapporter, djupdykningar och panelkort. Där finns också nya bolag på radarn och triagebeslut. Dina egna innehav visas först, men bara för dig. Du kan välja de senaste 7 dagarna i stället.
- Rutan visar när sidan senast uppdaterades och varnar om morgonkollen inte har hunnit uppdatera sidan.
- Hjälpen förklarar hur notiserna når mobilen.

## 2026-11-14 (så fungerar verktyget)
- **Ny översikt under Metod: Så fungerar verktyget.** Morgonkollen och trafikljusen, radarns poäng, spåren och redo-poängen, investerarpanelen, djupdykningen, fonderna och portföljen, med regler, gränser och "Kontrollera själv" för varje del.
- **Ny metod 19, Fonder:** exakt hur fondsidorna, fondkollen och fondsignalerna räknas.
- Varje metod har en egen länk, och sidan länkar dit från Hjälp, Radar, Fonder, Redo-poäng och panelen.

## 2026-11-14 (fondsignaler i radarn)
- **Radarn läser fondernas köp på hela börsen:** mindre svenska bolag där flera aktivt förvaltade fonder köper in sig får 2–4 poäng, och bolag som fonderna lämnar får −2. Indexfonder, generationsfonder och pensionsfonder räknas inte, och in- och utflöden räknas bort.
- Under Radar finns en ny tabell, *Fondsignaler på hela börsen*, med vilka fonder som köpt och sålt.

## 2026-11-14 (fonder)
- **Ny flik Fonder:** avgift, vad avgiften kostar på 10 år, index eller aktiv, risk, vad fonden äger (innehav, branscher, länder), vad förvaltaren har köpt och sålt sedan förra kvartalet och överlapp mellan fonder. Data från Finansinspektionen, gratis.
- **Fonder som äger bolaget** på varje bolagssida, och **fondsignaler** för de bevakade bolagen.
- Skriv "följ fonden X", "sök fonder" eller "vilka fonder äger X?".
- Ny lektion i Skolan: *Fonder på 5 minuter*.
- **Fondkoll:** under Min portfölj och Fonder lyser verktyget igenom dina egna fonder och varnar när två fonder äger nästan samma sak, eller när du äger samma bolag via flera fonder och direkt. Morgonkollen tar med det i notisen när ett nytt kvartal kommer. Bara du ser det.
- **Utländska fonder:** fonder som inte finns i Finansinspektionens data (registrerade i Luxemburg eller Irland) får sina innehav från fondbolagets egen lista. För indexfonder utan lista lånas innehaven från en svensk indexfond med liknande index, och det står tydligt att det är en uppskattning.
- **Fler förklaringar:** ca 40 nya ord om fonder och investerarpanelen är klickbara på sidan.

## 2026-11-14 (kväll)
- **Två spår:** varje bolag mäts antingen som *Vändning* (turnaround-steg och redo-poäng) eller som *Kärna* (lönsamma bolag, kvalitet och pris). Etiketten syns överallt. Verktyget föreslår spåret, och du bekräftar med "ja till spåret för X".
- **Peter Lynchs sex kategorier** på varje bolag, och en ny **fördelning** i Min portfölj.
- **Investerarpanelen:** knappar på bolagssidan som visar bolaget med Buffetts, Lynchs, Fishers, Grahams, Terry Smiths och Blankarens glasögon, med "Fråga vidare" i chatten. Skriv "investerarpanelen för X".
- Ny lektion i Skolan: *Sex sätt att se på ett bolag*. Hjälpen är uppdaterad.
- Efter uppdateringen: skriv "uppdatera verktyget" så får dina bolag förslag på spår.

## 2026-11-14
- Ny flik **Hjälp** med snabbguide och detaljerad guide (tips, fallgropar, portföljen, automatiken). Nya användare får en länk dit första gången.
- Djupdykningar går att styra: antal per söndag, hur ofta, extra bolag en söndag och önskade bolag ("djupdyk i X på söndag"). Extra genomgång direkt med "djupdyk i X".
- Gemensamma regler ligger nu i tillägget (REGLER.md) och uppdateras för alla. Den egna mappen har bara det personliga.
- Sidan byggs om automatiskt vid morgonkollen när verktyget har uppdaterats.
- Nytt: skriv "jag har ett förslag" för att skicka förbättringsidéer.
- Kom igång: svaren om LinkedIn och notiser sparas direkt, och Claude frågar innan automatiska uppdateringar slås på.
- Guiden: installationskommandot utan @-tecken, och tydligare om att klicka Tillåt.

## 2026-11-13 (kväll)
- Enklare installation: en mening att klistra in. Automatiska uppdateringar slås på av Claude.
- Versionen följer GitHub, så alla rättningar når användarna direkt.

## 1.0.1 – 2026-11-13
- Rättat: radarn kraschade i en helt ny mapp. Listan över storbolag som radarn hoppar över följer nu med.

## 1.0.0 – 2026-11-13
- Första versionen som tillägg: verktyget och användarens data i separata mappar.
