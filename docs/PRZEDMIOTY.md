# Lochy i Potwory – przedmioty i prompty do Gemini

Wszystkie przedmioty poniżej są już w grze (wersja 0.14.0). Na razie mają proste ikonki rysowane w kodzie.
Gdy wrzucisz arkusze z Gemini, podmienię je na ładne grafiki, a nazwy i statystyki zostaną bez zmian.

## Rzadkość (kolumny w każdym arkuszu, od lewej)

| Poziom | Rzadkość | Kolor ramki | Od poziomu postaci |
|---|---|---|---|
| 1 | Zwykły | biały | 1 |
| 2 | Magiczny | niebieski | 4 |
| 3 | Rzadki | złoty | 8 |
| 4 | Legendarny | pomarańczowy | 12 |

## Miejsca na postaci (T-poza w oknie Ekwipunek)

Broń · Głowa · Tułów · Ręce · Nogi · Stopy · 2× Pierścień · Amulet · Kolczyki · 3× Pojemnik

Plecak ma bazowo 12 miejsc. Każdy założony pojemnik dokłada miejsca: Sakiewka +4, Torba podróżna +8, Plecak awanturnika +12 (maks. 48).

---

## Wojownik (ciężka zbroja: pancerz + zdrowie)

| Miejsce | Zwykły | Magiczny | Rzadki | Legendarny |
|---|---|---|---|---|
| Broń | Zardzewiały miecz (+3 obr.) | Żelazny topór (+7 obr.) | Miecz rycerski (+11 obr., +5% kryt.) | Ostrze Smoczej Krwi (+16 obr., +30 zdr., +8% kryt.) |
| Głowa | Skórzany hełm | Żelazny hełm | Hełm rycerski | Smoczy hełm |
| Tułów | Skórzany kaftan | Kolczuga | Napierśnik rycerski | Smocza zbroja |
| Ręce | Skórzane rękawice | Żelazne karwasze | Stalowe rękawice | Smocze szpony |
| Nogi | Skórzane spodnie | Kolcze nogawice | Stalowe nagolenniki | Smocze nagolenniki |
| Stopy | Skórzane buty | Żelazne trzewiki | Rycerskie sabatony | Smocze sabatony |

## Mag (szaty: mana + regeneracja many)

| Miejsce | Zwykły | Magiczny | Rzadki | Legendarny |
|---|---|---|---|---|
| Broń | Sękaty kostur (+3 obr., +10 many) | Różdżka żaru (+6 obr., +20 many) | Kostur gwiezdny (+10 obr., +35 many, +1 reg.) | Berło Otchłani (+15 obr., +50 many, +6% kryt.) |
| Głowa | Kaptur ucznia | Kapelusz adepta | Diadem arcymaga | Gwiezdna korona |
| Tułów | Szata ucznia | Szata adepta | Szata arcymaga | Gwiezdna szata |
| Ręce | Rękawiczki ucznia | Mankiety adepta | Rękawice arcymaga | Gwiezdne dłonie |
| Nogi | Spodnie ucznia | Nogawice adepta | Szarawary arcymaga | Gwiezdne nogawice |
| Stopy | Sandały ucznia | Buty adepta | Trzewiki arcymaga | Gwiezdne kroki |

## Łucznik (skóra: zdrowie + szybkość, trafienia krytyczne)

| Miejsce | Zwykły | Magiczny | Rzadki | Legendarny |
|---|---|---|---|---|
| Broń | Krótki łuk (+3 obr.) | Łuk myśliwski (+6 obr., +5% szybk. ataku) | Długi łuk elfów (+10 obr., +6% kryt.) | Łuk Burzy (+14 obr., +12% szybk. ataku, +8% kryt.) |
| Głowa | Kaptur myśliwego | Kaptur zwiadowcy | Maska strażnika | Kaptur cienia |
| Tułów | Kurtka myśliwego | Kaftan zwiadowcy | Pancerz strażnika | Płaszcz cienia |
| Ręce | Rękawice myśliwego | Karwasze zwiadowcy | Rękawice strażnika | Rękawice cienia |
| Nogi | Spodnie myśliwego | Nogawice zwiadowcy | Spodnie strażnika | Nogawice cienia |
| Stopy | Buty myśliwego | Buty zwiadowcy | Buty strażnika | Buty cienia |

## Biżuteria (dla każdej klasy)

**Pierścienie** (2 miejsca): Miedziany pierścień (+10 zdr.) · Pierścień siły (+3 obr.) · Pierścień many (+20 many) · Pierścień wigoru (+25 zdr., +3% szybk.) · Sygnet łowcy (+5% kryt.) · Pierścień szybkości (+8% szybk. ataku) · Pierścień mędrca (+15 many, +1,5 reg.) · Pierścień Feniksa (+40 zdr., +4 obr., +0,5 reg.)

**Amulety**: Amulet z kła (+4% kryt.) · Amulet życia (+30 zdr.) · Amulet arkanów (+30 many, +1 reg.) · Amulet wojownika (+5 obr.) · Amulet szczęścia (+20% złota) · Amulet Smoka (+5 obr., +30 zdr., +5% kryt.)

**Kolczyki**: Kościane kolczyki (+10 zdr.) · Srebrne kolczyki (+15 many) · Kolczyki wiatru (+6% szybk.) · Kolczyki mędrca (+10% doświadczenia) · Kolczyki krwi (+3 obr., +10 zdr.) · Kolczyki gwiazdy (+20 many, +5% kryt.)

**Pojemniki** (3 miejsca): Sakiewka (+4) · Torba podróżna (+8) · Plecak awanturnika (+12). Kupisz je u Handlarza albo znajdziesz w lochach.

---

# Prompty do Gemini

Każdy arkusz wklej osobno. Najważniejsze: **jednolite magentowe tło #FF00FF**, równa siatka, każda ikona w swoim kwadracie, **bez napisów**.

## Wspólny początek (wklej na górze każdego promptu)

```
Pixel art item icon sprite sheet for a dark fantasy action RPG, 16-bit SNES style,
same style as a pixel dungeon crawler with stone dungeons and warm torchlight.
Each icon is a single item, front 3/4 view, centered in its own square cell,
clean dark 1-pixel outline, limited palette, crisp hard pixels, no anti-aliasing, no blur.
Rarity is shown by the material, not by a frame: column 1 plain and worn,
column 2 better with blue magic accents, column 3 fine with gold trim,
column 4 legendary and ornate with orange/red glow details.
Exact grid, every cell EXACTLY the same size, equal gaps, items never touch or overlap.
SOLID FLAT MAGENTA background #FF00FF everywhere, no checkerboard, no transparency
pattern, no shadows or glow spilling onto the background, NO text, NO labels, NO numbers, no grid lines.
```

## Arkusz 1 – Wojownik (4 kolumny × 6 rzędów)

```
Grid of 4 columns and 6 rows (24 icons). Columns left to right = rarity tiers.
Row 1 weapons: rusty short sword, iron battle axe, knight's longsword, dragon-blood greatsword with red glowing blade.
Row 2 helmets: leather cap helmet, iron helmet, knight's visored helm, dragon-scale horned helm.
Row 3 body armor: leather jerkin, chainmail shirt, knight's steel breastplate, dragon-scale plate armor.
Row 4 gloves: leather gloves, iron bracers, steel gauntlets, dragon claw gauntlets.
Row 5 leg armor: leather trousers, chainmail leggings, steel greaves, dragon-scale greaves.
Row 6 boots: leather boots, iron-capped boots, knight's sabatons, dragon-scale sabatons.
```

## Arkusz 2 – Mag (4 kolumny × 6 rzędów)

```
Grid of 4 columns and 6 rows (24 icons). Columns left to right = rarity tiers.
Row 1 weapons: gnarled wooden staff, ember wand with small flame, starry staff with glowing blue orb, abyss scepter with purple-black crystal.
Row 2 headwear: apprentice cloth hood, adept pointed wizard hat, archmage silver diadem with gem, star crown glowing with constellations.
Row 3 robes: plain apprentice robe, blue adept robe, white-gold archmage robe, deep navy star robe with glowing stars.
Row 4 hand items: cloth gloves, embroidered cuffs, archmage gloves with runes, star-woven gloves glowing.
Row 5 legwear: cloth trousers, adept leggings, archmage silk trousers, star-woven leggings.
Row 6 footwear: simple sandals, adept soft boots, archmage pointed shoes, star-walker boots leaving sparkles.
```

## Arkusz 3 – Łucznik (4 kolumny × 6 rzędów)

```
Grid of 4 columns and 6 rows (24 icons). Columns left to right = rarity tiers.
Row 1 bows: short wooden bow, hunter's recurve bow, elven longbow with leaf carvings, storm bow crackling with blue lightning.
Row 2 headwear: brown hunter's hood, green scout hood, forest warden half-mask, dark shadow hood with glowing eyes.
Row 3 body: hunter's leather jacket, scout's green tunic, forest warden leather armor, shadow cloak in black and purple.
Row 4 hands: leather archery gloves, scout bracers, warden gloves with leaf motif, shadow gloves.
Row 5 legs: hunter's trousers, scout leggings, warden leather pants, shadow leggings.
Row 6 feet: hunter's boots, scout boots, warden boots, silent shadow boots.
```

## Arkusz 4 – Biżuteria i pojemniki (4 kolumny × 6 rzędów)

```
Grid of 4 columns and 6 rows (24 cells, the last cell empty magenta).
Row 1 rings: plain copper ring, iron ring of strength with red stone, silver ring with blue mana gem, green ring of vigor with leaf.
Row 2 rings: hunter's signet ring with wolf crest, swift ring with feather, sage's ring with purple gem, legendary phoenix ring with flaming orange gem.
Row 3 amulets: fang on a leather cord, heart-shaped red life amulet, arcane amulet with blue rune stone, warrior amulet with crossed swords.
Row 4: lucky amulet with gold four-leaf clover, legendary dragon amulet with red dragon eye gem, pair of bone earrings, pair of silver earrings.
Row 5 earrings (each icon shows a PAIR): wind earrings with feathers, sage earrings with purple gems, blood earrings with red drops, star earrings glowing.
Row 6 containers: small leather coin pouch with drawstring, medium leather satchel with strap, large adventurer's backpack with bedroll, empty cell.
```

## Arkusz 5 – T-poza do okna ekwipunku (osobno dla każdej klasy)

```
Pixel art character for an RPG equipment screen, the same hero as in the game
(armored knight warrior with red cape / old wizard in blue robe and pointed hat /
green-hooded female archer — pick ONE per image), standing in a strict T-pose:
arms straight out to the sides, legs slightly apart, facing the viewer, full body visible,
centered, wearing only simple base clothes (no weapon, no helmet).
16-bit style, dark 1-pixel outline, crisp pixels, about 64 pixels tall drawn large.
SOLID FLAT MAGENTA background #FF00FF, no shadow on the background, no text.
```

### Wskazówki

- Jeśli Gemini zrobi inną liczbę rzędów albo kolumn, poproś: „Regenerate with EXACTLY 4 columns and 6 rows, equal cells”.
- Jeśli tło wyjdzie w szachownicę, dopisz: „The background must be one flat color #FF00FF, it is NOT transparency”.
- Arkusze wrzucaj tutaj po jednym. Wytnę ikony i podepnę je pod te nazwy.
