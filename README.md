# Lochy i Potwory

Przeglądarkowe action RPG w stylu pixel art: obóz, trzy klasy, stałe lochy z bossami i losowe lochy bez końca.

Zagraj: https://thenatoorat1.github.io/Lochy-i-Potwory/

## Sterowanie

- WASD / strzałki: ruch
- LPM lub spacja: atak
- PPM lub F: umiejętność klasy
- X / C: nowe umiejętności odblokowywane na poziomie 5 i 9
- E: interakcja (NPC, brama, schody, skrzynie, portal)
- Q / R: mikstura życia / many
- + / - lub kółko myszy: zoom (3 poziomy); M: dźwięk (wszystko / bez muzyki / cisza); I: ekwipunek; 1 / 2: zwój ognistego deszczu / zwój powrotu
- Esc: zamknij okno

Na telefonie pojawia się joystick i przyciski.

## Zawartość

- Klasy: Wojownik (Wir ostrzy, Uderzenie w ziemię od 5 poz., Cios tarczą od 9), Mag (Lodowa nowa, Piorun od 5), Łucznik (Salwa, Zatruta strzała od 5, Deszcz strzał od 9)
- Obóz: Kowal (ulepszenia broni i pancerza), Handlarz (mikstury), Mistrz Gildii (zmiana klasy)
- Stałe lochy: Pajęcze Gniazdo, Krypta Kości, Ognista Otchłań, każdy z bossem
- Losowe Lochy: nowy układ przy każdym wejściu, rosnąca trudność, elitarne potwory
- Postęp zapisuje się w przeglądarce (localStorage)

## Wersje

Numer wersji widać w menu i w prawym dolnym rogu ekranu gry (stała `VERSION` w `index.html`).

- **0.95.0** – Drzewko wyprawy (Menu albo okno gry wieloosobowej): 9 umiejętności w 3 gałęziach (Zwiadowca, Szabrownik, Ocalały), działają tylko na wyprawie po łup; punkty za sławę ze skrzyń, potworów i wyniesionego łupu. Każdy mieszkaniec obozu (9 osób) ma własną pulę zadań z nagrodami; „!” nad głową to nowe zadanie, „?” to gotowa nagroda.
- **0.94.0** – Wyprawa po łup ma wybór stawki: „Bez utraty” (równi bohaterowie, jak dotąd) albo „Z utratą sprzętu” (własny bohater; śmierć, brak wyjścia na czas, porzucenie lub zamknięcie gry zabiera to, co na sobie i w plecaku; po wyjściu zostają znaleziska i sprzęt z worków poległych). Skrzynia, złoto, poziom i ulepszenia zawsze zostają. Na wyprawę z utratą idą tylko gracze, którzy sami ją wybrali.
- **0.93.0** – nowy tryb „Wyprawa po łup” (extraction) dla 1–8 graczy: każdy sam lub drużyny A–D (1 vs 1, 2 vs 2, 3 vs 1, każdy na każdego). Równy bohater, skrzynie ze skarbami, potwory, walka między graczami, worek z łupem po poległym, trzy wyjścia otwierane po 1:30, koniec po 7:00. Wyniesiony łup to złoto dla twojego bohatera; sprzętu nie można stracić. Start: Gra wieloosobowa → pokój → Wyprawa po łup. Pokój mieści teraz 8 graczy.
- **0.92.0** – mgła wojny: w lochu widać tylko to, co już odkryte (tak jak na minimapie). Reszta jest czarna, z miękką krawędzią, która odsłania się w miarę chodzenia.
- **0.91.0** – wszystkie okna mieszczą się na ekranie bez przewijania (telefon pionowo i poziomo, komputer): w razie potrzeby układają się w dwie kolumny, robią się ciaśniejsze albo dzielą na zakładki i strony.
- **0.90.0** – co-op: w tym samym lochu i na tym samym piętrze gracze walczą z tymi samymi potworami i bossami (wspólne życie, +60% za każdego kolejnego gracza). Przedmioty z potworów są wspólne, kto pierwszy, ten bierze, a wyrzucony przedmiot może podnieść znajomy. Złoto i doświadczenie dostaje każdy, ofiary dla bossa liczą się razem, unikaty i skrzynie każdy ma swoje.
- **0.89.0** – kopia zapisu: w Menu (Esc) i na ekranie wyboru bohatera można zapisać postęp (postać, skrzynię i wyniki) do pliku albo tekstu i wczytać go na innym urządzeniu.
- **0.88.0** – talenty: od 10. poziomu co dwa poziomy wybierasz 1 z 3 ulepszeń (12 talentów, każdy do 3 razy), np. mocniejsze umiejętności, leczenie za zabicia czy lepsze mikstury. Klawisz T albo Menu; postacie z wyższym poziomem dostają zaległe wybory od razu.
- **0.87.0** – pierwsze minuty i czytelność: nowy gracz widzi strzałkę do Bramy Lochów i krótkie podpowiedzi (atak, umiejętność, mikstura, plecak, kowal). Duże napisy są mniejsze i nie zasłaniają postaci, a na telefonie licznik ofiar nie nachodzi już na poziom bohatera.
- **0.86.0** – Kroniki w Menu (Esc): 17 osiągnięć z nagrodami w złocie oraz bestiariusz wszystkich 16 potworów i bossów. Po pokonaniu 100 potworów jednego gatunku (bossów: 3) zadajesz im 5% więcej obrażeń.
- **0.85.0** – cele w Losowych Lochach: co 5 pięter skrzynia za wytrwałość (raz dziennie na piętro) i punkt startu („Od piętra 5” w Bramie Lochów). Nowe „Wyzwanie tygodnia”: ten sam loch dla wszystkich graczy, nowy w każdy poniedziałek, z osobnym rankingiem.
- **0.84.0** – zadania dnia: bard Dobrogost przy scenie (nad głową „!”) daje codziennie trzy zadania za złoto i doświadczenie, a za komplet dodatkowy przedmiot z bonusem. Seria kolejnych dni podnosi złoto do +100%. Podgląd postępu także w Menu (Esc).
- **0.83.0** – ciekawsze łupy: sprzęt i biżuteria mogą wypaść z 1–3 losowymi bonusami (np. „Żelazny topór niedźwiedzia +2”), a każdy z sześciu bossów ma własny unikat (fioletowy). Za pierwszym razem unikat wypada na pewno, potem z szansą 25%.
- **0.82.0** – zielona strzałka przy lepszym sprzęcie: nad przedmiotem leżącym na ziemi, w plecaku i na ikonie plecaka, a przy podniesieniu napis „Lepszy!”.
- **0.81.0** – mocniejsze uderzenia: cios krytyczny i zabicie potwora na ułamek sekundy zatrzymują obraz i trzęsą ekranem, kryt ma większą liczbę i więcej iskier, a śmierć bossa i mini bossa pokazuje się w zwolnionym tempie.
- **0.80.0** – śmierć mniej boli: zebrane ofiary dla bossa i piętro zostają zapisane. Po śmierci przycisk „Wróć do walki” wraca na to samo piętro, a w Bramie Lochów można wybrać zapisane piętro albo zacząć od początku. Nadal tracisz 25% złota; po pokonaniu bossa punkt powrotu znika.
- **0.79.0** – nowe umiejętności odblokowywane z poziomem, z grafikami z arkuszy użytkownika. Wojownik: Uderzenie w ziemię (poziom 5, krąg z pękającą ziemią) i Cios tarczą (poziom 9, ogłusza na 2 s). Mag: Piorun (poziom 5, do trzech wrogów, krótki paraliż). Łucznik: Zatruta strzała (poziom 5, trująca chmura na 4 s) i Deszcz strzał (poziom 9). Klawisze X i C, na telefonie nowe okrągłe przyciski. Bossowie są odporni na ogłuszenie, mini bossy trzyma o połowę krócej (assets18.js, `attack_src/build.py`).
- **0.78.0** – grafiki ataków z arkuszy użytkownika zamiast kształtów rysowanych kodem. Pociski maga z wybuchami, strzały łucznika i cięcia wojownika wyglądają inaczej dla każdej z czterech broni klasy i świecą w jej kolorze. Nowe animacje Lodowej nowej, Wiru ostrzy i Salwy, efekty trafień mieczem, strzałą i lodem, kryształki lodu pod nogami spowolnionych potworów. Zwój ognistego deszczu zrzuca meteory: obrażenia (bez zmian) zadaje teraz spadający meteor, a po nim zostaje dogasający krater (assets17.js, budowane przez `attack_src/build.py`).
- **0.77.0** – ofiary mają własne ikony i animacje z arkuszy użytkownika: wypadają z potworów, błyskają przy podniesieniu, a złożone spadają na ołtarz i rozbłyskują. Gdy komnata się otworzy, z obu ołtarzy bije słup światła. W trzech lochach doszła druga ofiara z własnym ołtarzem: Zatrute Kanały 25 królewskiego i 25 toksycznego szlamu, Zarośnięte Ruiny 20 żołędzi i 20 bursztynu, Lodowe Krypty 40 dusz (znicz rozpala się sam) i 40 kryształów lodu. Licznik pokazuje ikonę i liczbę każdej ofiary.
- **0.76.0** – grafiki użytkownika w portalach i ołtarzach. Każda klasa ma dwa własne portale: w lochu (kamienna brama z lwem, łuk maga z księgą, leśna brama z jeleniem) i w mieście (obozowa brama z mieczem, astrolabium, dwa łuki), z kręcącym się wirem w kolorze klasy i animacją otwierania; każdy gracz w drużynie widzi portale innych w ich wyglądzie. Ołtarze przy bramie bossa napełniają się w trzech stopniach i są animowane: krew ścieka, monety spadają, dąb rośnie, płomień dusz faluje (assets16.js, budowane przez `portal_src/build.py`).
- **0.75.0** – komnata bossa jest zapieczętowana, dopóki nie zbierzesz ofiary pasującej do lochu. Pajęcze Gniazdo: 60 nici losu na wrzeciona; Zatrute Kanały: 50 królewskiego szlamu do kadzi; Krypta Kości: 400 złota podniesionego w lochu do mis (złożone złoto przepada); Zarośnięte Ruiny: 40 żołędzi Pradębu do donic; Ognista Otchłań: 76 krwi potworów do kielichów; Lodowe Krypty: 56 dusz zabitych potworów, znicze rozpalają się same. Potwory pasujące do lochu dają 2, mini boss 5. Licznik u góry ekranu, po złożeniu ofiary „Komnata Otwarta”. Postęp przechodzi między piętrami i przez zwój powrotu, w drużynie się sumuje, a gdy na ostatnim piętrze zabraknie potworów, nadciągają kolejne. Portale mają kolor klasy (wojownik ognisty, mag fioletowy, łucznik zielony), także u innych graczy; kod czeka na arkusze `pt_<klasa>_d` / `pt_<klasa>_c` i `al_<motyw>`.
- **0.74.2** – Wojownik w podstawowym wyglądzie znów macha mieczem przy ataku, w każdym kierunku: zamach, cięcie ze smugą i powrót (wcześniej w ataku pokazywały się klatki chodu). Widać to też u innych graczy w drużynie (assets15.js, budowane przez `hero_src/build_attack.py`).
- **0.74.1** – z Mirellą, Dobrogostem i mieszkańcami przy scenie da się znów wygodnie porozmawiać: wystarczy stanąć obok, wcześniej trzeba było na nich niemal wejść. Każde ma pięć różnych odpowiedzi.
- **0.74.0** – scena w obozie, Mirella, Dobrogost, mieszkańcy, koń, słupek, sianko i wiaderko zmniejszone o jedną czwartą, żeby pasowały do gracza i reszty postaci. Konia można pogłaskać (E): podnosi głowę, parska i kopie kopytem.
- **0.73.0** – dźwięki sceny w obozie: Dobrogost gra na lutni trzy melodie zgrane z tańcami Mirelli (w trzeciej słychać tamburyn), widownia klaszcze i gwiżdże, a po każdym tańcu bije brawo, słychać szum płomieni i szelest szarfy. Koń Bursztyn parska, cicho rży, żuje siano i grzebie kopytem w rytm animacji. Wszystko słychać tylko w pobliżu i cichnie z odległością; przy scenie muzyka obozu ścisza się. Lutnią steruje suwak muzyki, resztą suwak efektów (`audio/st_*.mp3`, `audio/hr_*.mp3`)
- **0.72.0** – grafiki z arkuszy użytkownika na scenie w obozie: scena z kotarą i latarniami, Mirella z trzema tańcami z pełnym obrotem i ukłonem, bard Dobrogost, Bogna, Zbyszko i Dziadek Mirosz. Obok sceny stoi koń Bursztyn przywiązany sznurem do słupka: macha ogonem, schyla się i je sianko, grzebie nogą; przy nim sianko i wiaderko z ruszającą się wodą (assets14.js, źródła w camp_src/stage/, cięcie camp_src/build_stage.py).
- **0.71.0** – drewniana scena w obozie, na wschód od ogniska przy murze. Tancerka Mirella tańczy na zmianę trzy tańce (płomieni, z szarfą, z tamburynem) i kłania się po każdym, bard Dobrogost gra na lutni na skraju sceny, a przed sceną stoją Bogna, Zbyszko i Dziadek Mirosz: podziwiają, klaszczą i gwiżdżą. Każdą z pięciu postaci można zagadać (E), odpowiada w dymku; w kodzie jest miejsce na przyszłe zadania (`FOLK[...].quest`). Grafika na razie rysowana kodem, arkusze użytkownika podmienią ją przez `st_*` w AS.
- **0.70.0** – komnaty bossów mają grafiki z arkuszy użytkownika: w każdym lochu własny filar, rozbity filar, posąg i duża rzecz do schowania się, małe ozdoby i świecące lampy pod ścianami oraz duży znak na środku podłogi (assets13.js, źródła w boss_src/).
- **0.69.0** – w komnatach bossów stoją cztery filary i dwa rozbite filary. Można się za nimi schować: zatrzymują pociski, a ciosy, stożki i pierścienie bossa nie ranią, gdy przeszkoda stoi między nim a graczem (napis „Osłona!”). Erupcje, sople i spadające krople nadal trafiają. Boss obchodzi przeszkody. Grafika filarów na razie z kamienia murów danego lochu.
- **0.68.0** – szósty i ostatni boss z etapami: Hrymgar, Smok Wiecznej Zimy (Lodowe Krypty, ostatnie piętro) zamiast Lodowego Lorda, w komnacie za lodową bramą. Etap 1: ugryzienie, salwa lodowych odłamków, zamach ogonem. Etap 2: szpony, mroźny oddech, nalot z góry z soplami. Etap 3: szybuje: szczęki duszy, lodowe włócznie, ryk zamieci z gradem sopli i ogłuszeniem po niej. Grafiki z arkuszy użytkownika (assets12.js, źródła w boss_src/).
- **0.67.0** – piąty boss z etapami: Ignaroth, Serce Wulkanu (Ognista Otchłań, ostatnie piętro) zamiast Demona Otchłani, w komnacie za lawową bramą. Etap 1: uderzenie młotem z pękającą lawą, rzut lawy z młota, kowalski ryk z erupcjami i chochlikami. Etap 2: bicz, lawowy oddech, płonąca szarża zostawiająca erupcje. Etap 3: unosi się: ognisty szpon z kulą lawy, burza ognistych piór, erupcja rdzenia z ogłuszeniem po niej. Grafiki z arkuszy użytkownika (assets11.js, źródła w boss_src/).
- **0.66.0** – czwarty boss z etapami: Pradąb, Strażnik Ruin (Zarośnięte Ruiny, ostatnie piętro), w komnacie za bramą z twarzą w pnączach. Etap 1: uderzenie pięściami, rzut głazem, tupnięcie. Etap 2: zamach korzenną maczugą, salwa cierni, korzenie wyrastające pod graczem. Etap 3: zakorzeniony dąb, który nie chodzi: uderzenie konarem, deszcz zarodników i puls bursztynowego serca z ogłuszeniem po nim, a korzenie same sięgają po gracza. Grafiki z arkuszy użytkownika (assets10.js, źródła w boss_src/).
- **0.65.0** – trzeci boss z etapami: Morgath, Strażnik Grobowca (Krypta Kości, ostatnie piętro) zamiast Króla Kości, w komnacie za czaszkową bramą. Etap 1: cięcie mieczem, pchnięcie tarczą-wiekiem, uderzenie w ziemię z pęknięciami biegnącymi do gracza. Etap 2: cięcie dookoła, naprowadzane czaszki, kościane dłonie spod ziemi i szkielety. Etap 3: seria czterech ostrzy, rzut kościaną włócznią, kościany cyklon z ogłuszeniem po nim. Grafiki z arkuszy użytkownika (assets9.js, źródła w boss_src/).
- **0.64.0** – bramy komnat bossów z grafik użytkownika (zamknięta i otwarta): pajęczynowa w Pajęczym Gnieździe i żelazne wrota w Zatrutych Kanałach; cztery pozostałe motywy czekają w assets8.js na swoich bossów. Naprawione drobne dziury w karminowych częściach Arachny.
- **0.63.0** – drugi boss z etapami: Arachna, Tkaczka Losu (Pajęcze Gniazdo, ostatnie piętro) zamiast Matki Pająków, w komnacie za kratą oplecioną pajęczyną. Etap 1: cięcie szponami, sieć zostawiająca pajęczynę, która spowalnia, jedwabna lina przyciągająca gracza. Etap 2: jadowite ukąszenie z wypadem, plwocina z kałużą jadu, wylęg pająków z jaj. Etap 3: trzy skoki nożycami z rzędu, deszcz jadu, burza odnóży z ogłuszeniem po niej. Poprawka: jaja i szlamy liczą teraz tylko potwory w pobliżu bossa. Grafiki z arkuszy użytkownika (assets7.js, źródła w boss_src/).
- **0.62.0** – pierwszy boss końcowy z etapami: Szlamobrzuch, Król Ścieków (Zatrute Kanały, ostatnie piętro). Duża komnata 24 × 18 pól za przedsionkiem i kratą, która zamyka się za graczem. 3 etapy z osobnym wyglądem i po 3 ataki: język, kule szlamu, uderzenie brzuchem / łańcuch, pękające bąble, trująca chmura / pięść ze szlamu, salwa rodząca szlamy, fala przez komnatę z jedną luką. Ataki mają ostrzeżenie na ziemi, po najmocniejszym boss jest ogłuszony. Grafiki z arkuszy użytkownika (assets6.js, źródła w boss_src/).
- **0.61.0** – nowe cienie w obozie i lochach: miękka sylwetka postaci, potwora lub obiektu kładziona na ziemi, odchylona od ognisk, pochodni i portali, z ciemniejszą plamą pod stopami (w trybie Prosta sama miękka plama). Obóz: kamienny mur z mchem i filarami w stylu lochów, las za murem, brukowany plac przy ognisku, wydeptane ścieżki do straganów, krzewy, kwiaty i kępy trawy; kolizje bez zmian. Usunięte różowe resztki tła w drogowskazie, koronach drzew i przy lasce Mistrza Gildii oraz stare płaskie cienie wypalone w grafikach (camp_src/fix_cutouts.py)
- **0.60.0** – nowe ściany lochów we wszystkich 6 motywach: kamienna krawędź w kolorze lochu zamiast szarych kratek, zaokrąglone narożniki, wyższy mur z cokołem i filarami, cienie przy ścianach, skała gasnąca w ciemności; motywy mają własne detale (mech, śnieg, lawa, fioletowa magia). Usunięte białe kropki między płytami podłogi. Układ map i kolizje bez zmian
- **0.59.2** – naprawiony „skaczący” chód postaci w strojach: w arkuszach strojów (najbardziej u maga) postać była w każdej klatce przesunięta w bok nawet o kilkanaście pikseli, teraz gra przy wczytaniu wyrównuje klatki do środka tułowia. Skrzynia w obozie ma normalny rozmiar i stoi po lewej stronie drogowskazu, nad ścieżką (pojemność 48 bez zmian).
- **0.59.1** – prawdziwa grafika wspólnej skrzyni w obozie (zamknięta i otwarta, pixel-art z ChatGPT) zamiast tymczasowej rysowanej kodem; otwiera się, gdy okno skrzyni jest otwarte. Nowy plik assets5.js (źródło: camp_src/build_stash.ps1).
- **0.59.0** – skrzynia w obozie pod drogowskazem przy ognisku: 48 miejsc na nieużywany ekwipunek, wspólna dla wszystkich postaci w tej przeglądarce (zostaje po zmianie klasy u Mistrza Gildii i po nowej grze), przedmioty zachowują wytrzymałość. Dotknięcie przedmiotu przekłada go między plecakiem a skrzynią, do tego przyciski „Włóż wszystko” i „Sortuj”. Tymczasowa grafika skrzyni rysowana kodem.
- **0.58.0** – grafika WebGL2, etap 3 (cząsteczki na karcie graficznej): żar unoszący się z pochodni i ognisk, smuga iskier za kulami ognia i kwasem, iskry wokół portali, więcej świecących iskier przy trafieniach, skrzyniach i beczkach, deszcz iskier przy awansie, kurz unoszący się w świetle w lochach. Do kilku tysięcy cząsteczek naraz bez obciążania procesora; tryb Prosta bez zmian.
- **0.57.0** – grafika WebGL2, etap 2 (post-process): poświata (bloom) wokół ognia, czarów, portali i pochodni; delikatna, ruchoma mgła w lochach, jaśniejsza w świetle; winieta przyciemniająca brzegi ekranu. Poświata tylko w trybie Wysoka, mgła i winieta także w Średniej.
- **0.56.0** – grafika WebGL2, etap 1: nowe światło liczone na karcie graficznej – ściany rzucają cienie (pochodnia za ścianą nie świeci przez nią), kolor światła miesza się z otoczeniem; w Menu (Esc) i w Opcjach na ekranie głównym przełącznik „Grafika”: Wysoka (z cieniami) / Średnia (bez cieni) / Prosta (stary tryb Canvas 2D). Bez WebGL2 albo gdy gra zwalnia, sama przechodzi na niższy tryb.
- **0.55.1** – poprawka: przyciski 👥 i 💬 (oraz okno czatu) chowają się, gdy otwarte jest okno ekwipunku lub inne okno, więc nie zasłaniają już przycisku X.
- **0.55.0** – multiplayer: panel drużyny po lewej (główka postaci, numer, imię, poziom, gdzie jest, pasek życia – także gdy jesteście w różnych miejscach) z przyciskiem „Przenieś” (teleport obok gracza, także do jego lochu); czat 💬 (Enter otwiera, dymek z nową wiadomością, licznik nieprzeczytanych).
- **0.54.0** – multiplayer: portale powrotu z lochu otwierają się w obozie obok siebie (miejsce wg numeru gracza), z numerem i imieniem nad portalem; widać portale innych graczy, a wejście w portal znajomego przenosi do jego lochu (to samo piętro); numer gracza przy imieniu postaci; płynny ruch innych graczy (bufor i interpolacja z opóźnieniem dopasowanym do sieci, mniej skakania na LTE).
- **0.53.2** – multiplayer: przez serwer zapasowy pozycja wysyłana 5×/s i tylko gdy się zmienia (plus co 1 s), żeby publiczny broker nie zrywał połączenia; dziennik pokazuje utratę połączenia z serwerem zapasowym; gra na GitHub Pages sama przeładowuje się do nowej wersji (cache Safari).
- **0.53.1** – multiplayer: serwer zapasowy łączy się od razu, niezależnie od Metered i sieci P2P; po chwilowej utracie zasięgu / powrocie do karty sam się wznawia (gracz znika dopiero po 20 s ciszy); założyciel pokoju dostaje zawsze ten sam kod pokoju (do 12 h), więc po ponownym założeniu znajomy trafia do tego samego pokoju; z listy znikają pokoje nieaktywne od 45 s.
- **0.53.0** – multiplayer: serwer zapasowy – gdy połączenie P2P (WebRTC) nie przejdzie przez sieć komórkową, dane graczy idą przez publiczny broker MQTT (WebSocket, emqx + hivemq); P2P ma pierwszeństwo, gdy działa. Na liście graczy widać „P2P” albo „przez serwer”.
- **0.52.4** – multiplayer: miejsca startowe – gracze 2 i 3 pojawiają się obok gracza 1 (w obozie i na starcie lochu), a nie na nim; okno pokoju pokazuje na stałe stan przekaźnika Metered (pobrane serwery albo dokładny błąd) i wynik testu TURN; dłuższy limit czasu pobierania danych przekaźnika.
- **0.52.3** – multiplayer: własny przekaźnik TURN z Metered (konto gry, darmowy plan) – połączenie telefon na danych komórkowych ↔ komputer; dziennik pokazuje, czy pobrano dane przekaźnika.
- **0.52.2** – multiplayer: działający zapasowy przekaźnik TURN (Open Relay ze statycznym sekretem, krótkie hasła liczone w przeglądarce) dla telefonu na danych komórkowych; dołączanie do otwartego pokoju z listy nie wysyła już hasła (autouzupełnione hasło blokowało połączenie); dziennik pokazuje test TURN, znalezienie gracza, złe hasło, nieudane połączenie i typ połączenia (bezpośrednio / przez TURN).
- **0.52.1** – „Gra wieloosobowa” na ekranie głównym otwiera ten sam ekran wyboru bohatera co „Zacznij grę” (Kontynuuj / nowa postać), a potem od razu panel pokoi.
- **0.52.0** – multiplayer jak w Stromiźnie: Trystero przypięte do 0.22.0, łączenie równolegle przez 3 sieci pośredniczące (torrent, mqtt, nostr) z deduplikacją wiadomości i własnym ID, TURN Open Relay przywrócony (w 0.22 działa poprawnie).
- **0.51.1** – multiplayer: usunięty martwy publiczny TURN (opóźniał/psuł łączenie); opcjonalny TURN z Metered przez stałą `TURN={app,key}`; lepszy komunikat przy peer-connect-failed.
- **0.51.0** – multiplayer: lista dostępnych pokoi (Firestore, kolekcja `rooms`), zakładanie pokoju z nazwą i opcjonalnym hasłem (hasło szyfruje łączenie P2P), dołączanie z listy, odświeżanie, wpis znika po wyjściu hosta.
- **0.50.6** – mobilne: przycisk menu (i odznaka graczy) przesunięty pod minimapę, żeby jej nie zasłaniał.
- **0.50.5** – naprawa: błąd rysowania beczek/skrzyń (0.48.0) przerywał klatkę – w lochach znikali gracz i potwory (ukryte pod beczką w świetle).
- **0.50.4** – „Gra wieloosobowa” z ekranu głównego bez zapisu prowadzi najpierw przez tworzenie postaci (klasa + imię), a potem od razu otwiera pokój.
- **0.50.3** – multiplayer: dodane serwery TURN (zapasowe połączenie przez przekaźnik, gdy bezpośrednie P2P blokuje sieć komórkowa/firewall – błąd peer-connection-failed).
- **0.50.2** – Multiplayer: bez oczekiwania na getSelf, dziennik połączenia w oknie pokoju (łatwiejsza diagnoza).
- **0.50.1** – Przycisk „Gra wieloosobowa” w menu startowym (wchodzi do obozu i otwiera okno pokoju).
- **0.50.0** – Gra wieloosobowa (alfa, P2P przez internet): Menu (Esc) → Gra wieloosobowa, kod pokoju, widać innych graczy w obozie i lochu (nazwa, klasa, ekwipunek, zdrowie), „Idź do niego” prowadzi do jego lochu i piętra. Potwory i łupy na razie osobne dla każdego gracza.
- **0.49.1** – Zużycie jest teraz osobne dla każdej sztuki: nowy taki sam przedmiot ma pełną wytrzymałość. Zużyty przedmiot można naprawić u kowala albo sprzedać (cena zależy od stanu) i wymienić na nowy.
- **0.49.0** – Sklepy: przedmioty na stronach (zakładki 1, 2, 3…) bez przewijania i przycisk „Sprzedaj wszystko” (Handlarz, Kowal, Wróżka). Zużycie broni i zbroi w walce (0 = zniszczone, brak bonusów), naprawa u Kowala za złoto (jedna sztuka lub wszystko). Mniejsza czcionka napisów przy drogowskazie.
- **0.48.1** – Własne dźwięki rozwalania: beczka, skrzynka, skrzynia, lont, wybuch i kościotrupek (6 plików prop_*.mp3).
- **0.48.0** – Beczki, skrzynki i zwykłe skrzynie można rozwalać (atak, strzała, kula ognia, wir/nova). Wypada z nich złoto, mikstury, czasem przedmiot, a bywa że wyskoczy nietoperz lub kościotrupek (animacja). Część beczek wybucha ogniem i rani gracza oraz potwory w pobliżu, wybuch rozwala sąsiednie beczki. Nowa grafika animacji z Magnific (assets4.js).
- **0.47.4** – napisy drogowskazu dalej od tablicy; Brama Lochów, Kowal i Handlarz wyżej.
- **0.47.3** – napisy drogowskazu jeszcze dalej od tablicy i wyżej.
- **0.47.2** – napisy drogowskazu odsunięte od tablicy i podniesione.
- **0.47.1** – napisy na drogowskazie przy ramionach tablicy, „Brama Lochów” nad znakiem.
- **0.47.0** – portal z lochu stawia postać przy bramie u góry obozu; zwój powrotu tworzy w obozie portal przy ognisku, którym wraca się do tego samego miejsca w lochu (wrogowie i skrzynie zostają); drogowskaz 2x większy, bliżej ogniska i skrzyżowania.
- **0.46.0** – dźwięki potworów: każdy zwykły potwór ma własne chodzenie/atak/stanie/śmierć, bossowie atak/umiejętność/ryk/śmierć (48 nowych plików audio/mon_*.mp3); logo na ekranie tytułowym nie ucina się na niskich ekranach.
- **0.45.1** – mag: poprawione kierunki dół-prawo / dół-lewo (szedł tyłem).
- **0.45.0** – nowe animacje chodzenia bohaterów (Gemini) w 6 kierunkach ruchu (dół, góra i ukosy; prawo/lewo korzystają z ukosów dół-prawo/dół-lewo) dla wszystkich trzech klas; widoczne przy podstawowym wyglądzie, po założeniu lepszego zestawu wraca stary sprite. Nowy plik assets3.js.
- **0.44.0** – brak ataków przez ściany (miecz, wir, nova, pociski i wybuchy wymagają linii widzenia); skrzynia i portal po bossie zawsze pojawiają się na przejściowym miejscu, nigdy w ścianie.
- **0.43.0** – cienie pod kramami i namiotami w obozie oraz pod bossem pająkiem liczone z faktycznego kształtu sprite’a (przestały „unosić się”).
- **0.42.0** – dopisek „Alpha” przy numerze wersji (menu, ekran gry, High Score).
- **0.41.0** – globalna lista High Score (Firebase Firestore): nazwa gracza, wynik i numer wersji gry; zakładki Globalne/Lokalne, filtr „tylko ta wersja”, kolejka wysyłki gdy brak sieci.
- **0.40.0** – ikony głośniczka w grze (wszystko / bez muzyki / wyciszony, przekreślony) oraz przycisk menu z trzema kreskami na telefonie (odpowiednik Esc).
- **0.39.0** – dźwięki ognia: ognisko w bazie, palenisko kowala i ciche pochodnie (pętle, głośność zależy od odległości).
- **0.38.0** – pasek wczytywania na pierwszym ekranie (postęp pobierania grafik i przygotowania sprite’ów).
- **0.37.2** – Mistrz Gildii ma cichy dźwięk w bezruchu (szept zaklęcia).
- **0.37.1** – kowal: dźwięk podrzucania młotka (uderzenie o kowadło zostaje na przyszłe animacje); wróżka i handlarz w bezruchu mają ciche dźwięki w tle (dzwoneczki, mamrotanie).
- **0.37.0** – dźwięki zakładania zbroi tier 1–3 oraz animacji NPC w obozie (kowal, handlarz, mistrz gildii, wróżka – stoi i lot); głośność zależy od odległości gracza.
- **0.36.0** – nowe dźwięki (Magnific): pająk (sieć, kwas, skok, wściekłość) i mini bossy (ogień, pazury, mroczne zaklęcie, skrzydła, wskrzeszenie); każdy w 2 wariantach losowanych. Oryginały w audio_src_originals/.
- **0.35.1** – przyciski dotykowe (telefon) używają nowych ikon: atak zależny od klasy, moc, mikstury, zwoje.
- **0.35.0** – imię gracza: po wyborze klasy trzeba wpisać imię bohatera (max 14 znaków); widać je na ekranie gry, przy przycisku Kontynuuj i w High Score.
- **0.34.1** – ikony ataku Maga (kula ognia) i Łucznika (strzała) na pasku skrótów.
- **0.34.0** – High Score (lokalny, top 10: punkty za zabójstwa, piętra i bossów; przycisk w menu głównym) oraz menu pauzy pod Esc z przyciskiem „Wróć do ekranu głównego”.
- **0.33.0** – nowe ikony paska skrótów (atak wojownika, umiejętność, mikstura życia, mikstura many, zwój ognistego deszczu, zwój powrotu) w assets2.js; Mag i Łucznik mają nadal stare ikony ataku.
- **0.32.3** – zakładki także u Kowala (Ulepszenia / Skup broni i zbroi) i Wróżki (Kup / Sprzedaj mikstury i zwoje, 40% ceny). Handlarz skupuje wszystko.
- **0.32.2** – okno Handlarza ma zakładki KUP / SPRZEDAJ (sprzedaż pokazuje liczbę przedmiotów w plecaku).
- **0.32.1** – wygląd postaci składa się z części: hełm (głowa), pancerz (tułów) i spodnie/buty (nogi) są brane z osobnych tierów, więc założenie samego hełmu zmienia tylko głowę. Wojownik i Mag; pozostałe sloty bez przedmiotu pokazują wygląd tier 0.
- **0.32.0** – grafiki ekwipunku na postaciach: Wojownik i Mag mają własne arty chodzenia/ataku dla tierów 1–3 (zależnie od założonego pancerza), a okno ekwipunku pokazuje T-pozę odpowiednią dla klasy i tieru (Łucznik: tylko T-pozy). Nowe grafiki w assets2.js.
- **0.31.0** — Cztery mini bossy z arkuszy demonów: Diablik Ognia (kule ognia, szarża), Czerwona Furia (cięcie pazurami, skok, szarża), Demoniczny Czarownik (słup ognia w miejscu gracza po ostrzeżeniu, trzyma dystans, raz się odradza) i Skrzydlata Demonica (kule ognia, cięcie, furia). Każdy wpada w furię przy 50% HP i wyzwala pierścień ognia. Pojawiają się na 2. i 3. piętrze stałych lochów oraz losowo w losowych lochach; gwarantują drop.
- **0.30.0** — Nowa Olbrzymia Matka Pająków (boss Pajęczego Gniazda) z pełnym zestawem animacji: pajęczyna (spowalnia), plucie kwasem, skok z ugryzieniem (pudło ogłusza ją), przywoływanie młodych pająków, wściekłość przy 50% HP, animacje trafienia, ogłuszenia i śmierci. Nowy pocisk kwasu. Mocniejsza kwantyzacja grafik, żeby zmieścić się w limicie rozmiaru.
- **0.29.0** — Nowy Król Kości (boss krypty, też Strażnik Ruin i Lodowy Lord): kula kości, uderzenie laską, wysysanie życia niebieskim promieniem (leczy bossa), rytuał przywołania szkieletów, rage przy 50% HP, ogłuszenie, trafienie i śmierć.
- **0.28.0** — Demon Otchłani w pełni animowany: skok z lądowaniem, szarża, machnięcie ogniem, kula ognia, ryk z przywołaniem chochlików, power-up przy 50% HP (rage: szybszy, fala ognia), ogłuszenie po fali/uderzeniu w ścianę (+50% obrażeń), klatki trafienia i śmierci.
- **0.27.0** — Nowy Demon Otchłani (boss): 16 klatek (chód + rzucanie kuli ognia), duży sprite zamiast starego pikselartu.
- **0.26.0** — Rekwizyty lochów z nowych arkuszy: animowane pochodnie (ruiny, lód, ogień), posągi, kryształy, kolumny, trumny, kości, paleniska z światłem; losowo rozstawiane w pokojach motywów.
- **0.25.0** — Nowe motywy lochów z arkuszy: Zatrute Kanały (poz. 3), Zarośnięte Ruiny (poz. 7), Lodowe Krypty (poz. 13) + nowe podłogi/ściany dla Krypty i Otchłani; 6 motywów w losowych lochach, nowi bossowie.
- **0.24.1** – naprawione przezroczyste piksele w ciele pająków, szkieletów, chochlików i drzew
- **0.24.0** – droga w obozie z kafli (pionowa i pozioma), zamiast rysowanej kodem
- **0.23.4** – większy portal powrotu (proporcjonalny do postaci)
- **0.23.3** – stragany i namioty rysowane razem z drzewami (drzewo nie wchodzi już na kramik)
- **0.23.2** – naprawione przezroczyste dziury w sprite'ach NPC (Kowal) i wróżki
- **0.23.1** – poprawione opisy na drogowskazie (brama i wróżka zamienione)
- **0.23.0** – nowa brama i portal powrotu (8 klatek), drzewa ruszają się tylko co jakiś czas, napisy przy drogowskazie
- **0.22.1** – NPC, Wróżka i drogowskaz w podwójnej rozdzielczości (ostrość jak u bohaterów)
- **0.22.0** – nowe rekwizyty, schody, podłogi, mury i trawa; ikony przedmiotów z arkusza Gemini (95 szt.); wygląd bohatera zależy od klasy pancerza na tułowiu (potrzebne arkusze hero_<klasa>_<tier>)
- **0.21.0** – nowe animowane NPC (Kowal, Handlarz, Mistrz Gildii: idle + okresowe akcje) i animowany drogowskaz
- **0.20.0** – nowa Wróżka: animacja idle i okresowy lot w obozie (pozostałe animacje czekają na misję)
- **0.19.0** – animowane drzewa (kołyszą się na wietrze), nowe sprite'y: pająk, szlam, magma, chochlik, szkielet; nowe skały
- **0.18.0** – nowa grafika lochów: brama z animowanym portalem, podłogi i ściany, pochodnie, beczki, skrzynie, kości, pająki, nietoperze, schody, kolce, skrzynie ze skarbem, pajęczyna (wszystko w podwójnej rozdzielczości)
- **0.17.0** – obóz renderowany w podwójnej rozdzielczości: grafiki z Gemini (drzewa, skały, namioty, kramy, ogniska, trawa) w pełnej jakości
- **0.16.1** – podgląd bohatera przy wyborze postaci nie jest już ściśnięty
- **0.16.0** – nowa grafika obozu z Gemini: trawa, drzewa, skały, namioty i kramy, animowane ognisko i palenisko kowala, ścieżki z poszarpaną krawędzią
- **0.15.0** – nowe, dokładniejsze sprite'y bohaterów (Wojownik, Mag, Łucznik): 8 klatek z Gemini (chód + atak), 4x wyższa rozdzielczość
- **0.14.5** – podpisy postaci w obozie (Kowal, Handlarz, Mistrz Gildii, Wróżka) wyświetlane nad ich głowami, nie na postaciach
- **0.14.4** – w lochach kamera zawsze trzyma gracza na środku ekranu, na każdym poziomie zoomu
- **0.14.3** – na komputerze też ikona plecaka (nad miksturami na dolnym pasku) otwiera ekwipunek
- **0.14.2** – na telefonie przycisk ekwipunku w kształcie skórzanego plecaka nad miksturami
- **0.14.1** – grafiki 95 przedmiotów z Gemini (ikony w plecaku, na postaci, w sklepie i na ziemi) oraz T-pozy wojownika, maga i łucznika w oknie ekwipunku
- **0.14.0** – prawdziwe efekty dźwiękowe i 3 podkłady muzyczne wygenerowane w Magnific (folder `audio/`); ekwipunek: T-poza z 13 miejscami (broń, głowa, tułów, ręce, nogi, stopy, 2 pierścienie, amulet, kolczyki, 3 pojemniki), plecak 12 miejsc + pojemniki (+4 / +8 / +12), 95 przedmiotów w 4 rzadkościach, łup z potworów, elit, bossów i skrzyń, skup i pojemniki u Handlarza, klawisz I
- **0.13.2** – drogowskaz przeniesiony na lewą górną stronę skrzyżowania, żeby deski lepiej wskazywały kierunki
- **0.13.1** – dwukrotne kliknięcie (lub stuknięcie) zakładki bohatera od razu go wybiera
- **0.13.0** – drogowskaz przy ognisku w obozie: migocząca latarnia, a gdy podejdziesz, przy deskach pojawiają się podpisy (Brama Lochów, Kowal, Handlarz, Mistrz Gildii, Wróżka)
- **0.12.1** – naprawione celowanie na telefonie: dotknięcia ekranu nie udają już myszy (postać nie obraca się i nie strzela w zapamiętany punkt, niezależnie od zoomu); automatyczne celowanie tylko we wrogów przed postacią, inaczej strzał w kierunku ruchu
- **0.12.0** – ostrzejsza grafika w grze: rysowanie w pełnej rozdzielczości ekranu (na telefonie 2×), postacie skalowane o całkowitą wielokrotność (równe piksele, bez poszarpanych krawędzi), oświetlenie liczone w połowie rozdzielczości dla płynności
- **0.11.0** – wybór bohatera na zakładkach (awatar + nazwa klasy), animowany podgląd postaci, paski statystyk, broń i umiejętność
- **0.10.1** – muzyka na ekranie startowym rusza od razu (albo przy pierwszym dotknięciu, jeśli przeglądarka blokuje dźwięk), ikona głośnika do wyciszania
- **0.10.0** – ekran startowy: animowane tło lochu z logo (otwierający się wirujący portal, ogień w paleniskach, iskry, mgła, świecące runy), „Naciśnij dowolny klawisz”, menu Zacznij grę / Opcje (głośność muzyki i efektów) / Podziękowania, ozdobne ramki 9-slice
- **0.9.0** – dźwięk: efekty dla walki, czarów, mikstur, złota, skrzyń, sklepów, kowala, wróżki, bramy i portali; 3 generatywne melodie folk-fantasy (obóz, lochy, walka z bossem); przycisk dźwięku i klawisz M
- **0.8.0** – nowa brama lochów w obozie: otwiera się, gdy podchodzisz (iskra → wir), i gaśnie, gdy odchodzisz; nowe animowane portale w lochach (kamienny łuk, wir, błyski; po zabiciu bossa portal pojawia się z animacją)
- **0.7.3** – poprawione proporcje: bohaterowie i NPC 1,8×, potwory 1,5×, bossowie 1,2×, drzewa w obozie większe
- **0.7.2** – naprawiony zoom: postacie, potwory, NPC i przedmioty skalują się razem z otoczeniem; rozmiar postaci wrócił do +20%
- **0.7.1** – postacie, potwory i NPC większe względem otoczenia (+50% względem pierwotnego rozmiaru)
- **0.7.0** – zoom na 3 poziomy (Daleko / Normalnie / Blisko): przycisk z lupą, klawisze + i -, kółko myszy; wybór zapamiętywany
- **0.6.3** – postacie, potwory i NPC powiększone do +20% (względem pierwotnego rozmiaru)
- **0.6.2** – postacie, potwory i NPC powiększone o 5%
- **0.6.1** – na telefonie osobne przyciski mikstur życia i many w kształcie butelek z liczbą sztuk, liczniki na zwojach
- **0.6.0** – Wróżka w obozie: błogosławieństwo (darmowe, raz na wyprawę), dopalacze na 2 minuty (siła, zwinność, tarcza) i zwoje: ognisty deszcz (klawisz 1) i powrót do obozu (klawisz 2)
- **0.5.0** – nowe postacie w obozie: Kowal, Handlarz i Mistrz Gildii z animacją
- **0.4.0** – cała grafika z arkuszy Gemini: kafelki lochu 32 px, ściany, beczki, skrzynie, pochodnie, kolce, schody, portal; 5 animowanych potworów; 3 bossów; nowy obóz z kramami, namiotami, drzewami i bramą. Grafiki są w `assets.js`
- **0.3.0** – prawdziwe animacje postaci z nowego arkusza Gemini: 4 klatki chodu i 4 klatki ataku dla każdej klasy
- **0.2.0** – nowe postacie graczy (Wojownik, Mag, Łucznik) wycięte z grafik z Gemini, animacja chodu i wypadu przy ataku, duże portrety w menu
- **0.1.0** – pierwszy grywalny prototyp
