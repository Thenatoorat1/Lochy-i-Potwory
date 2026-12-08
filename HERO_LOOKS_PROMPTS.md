# Lochy i Potwory – wygląd postaci po założeniu ekwipunku
# Wygląd postaci po założeniu ekwipunku (wersja 0.22.0)

**Stan w grze:** ikony przedmiotów są już z Twojego arkusza. Wygląd bohatera w świecie zmienia się według **klasy tułowia** (Zwykły / Magiczny / Rzadki / Legendarny). Zwykły = obecny sprite. Potrzebne są więc **9 arkuszy**: 3 klasy × 3 wyższe poziomy. Gra wczyta je sama po przetworzeniu pod nazwami `hero_w1…w3`, `hero_m1…m3`, `hero_a1…a3`.

Każdy arkusz to ta sama postać w tym samym układzie co dotychczasowe arkusze bohaterów, ale w pełnym komplecie danego poziomu (hełm, tułów, rękawice, spodnie, buty i broń z tej samej klasy rzadkości).

## Jak generować (ważne)

1. Wrzuć do Gemini **swój obecny arkusz bohatera tej klasy** (ten z 8 klatkami) jako referencję i napisz: „Keep exactly the same character face, body proportions, pose of every frame and the same layout. Only change the equipment as described.”
2. Wklej wspólny początek + dopisek dla klasy i poziomu.
3. Generuj od poziomu 1 (Magiczny) w górę i trzymaj tę samą twarz i sylwetkę. Jeśli któryś wyjdzie inny, wrzuć poprzedni jako referencję.

## Wspólny początek

```
Pixel art character animation sprite sheet, same hero as the reference image, same face,
same hairstyle and body, same 16-bit dark-fantasy style, dark 1-pixel outline, crisp pixels,
no anti-aliasing. ONE row of EXACTLY 8 frames, equal cells, character always facing right,
feet on the same baseline in every frame, same size in every frame.
Frames 1-4: walk cycle. Frames 5-8: attack animation (windup, swing or cast, impact, recovery),
exactly like the reference sheet.
SOLID FLAT MAGENTA background #FF00FF, not transparency, no checkerboard, no shadow on the
background, no text, no labels, no grid lines, nothing overlapping neighbouring cells.
The character wears this full equipment set:
```

## Wojownik

**Poziom 1 – Magiczny (niebieskie akcenty):**
```
iron helmet with a blue gem, chainmail shirt over dark cloth, iron bracers with blue runes,
chainmail leggings, iron-capped boots, red cape stays; weapon: iron battle axe with a blue glowing edge.
```
**Poziom 2 – Rzadki (złote wykończenia):**
```
knight's visored steel helm with gold trim, polished steel breastplate with gold lion emblem,
steel gauntlets, steel greaves with gold trim, knight's sabatons, red cape stays;
weapon: knight's longsword with golden crossguard.
```
**Poziom 3 – Legendarny (smocze, pomarańczowy blask):**
```
dragon-scale horned helm with orange glowing eyes, dragon-scale plate armor with glowing orange cracks,
dragon claw gauntlets, dragon-scale greaves and sabatons, tattered dark red cape;
weapon: dragon-blood greatsword with a red glowing blade and faint ember particles.
```

## Mag

**Poziom 1 – Magiczny:**
```
pointed blue adept wizard hat, blue adept robe with simple trim, embroidered blue cuffs,
dark trousers, soft adept boots; weapon: ember wand with a small flame at the tip (cast effect orange).
```
**Poziom 2 – Rzadki:**
```
silver archmage diadem with blue gem (no hat), white-gold archmage robe with gold embroidery,
rune gloves with glowing cyan runes, red silk trousers with gold trim, pointed archmage shoes;
weapon: starry staff with a glowing blue orb (cast effect blue-white).
```
**Poziom 3 – Legendarny:**
```
golden star crown with sparkles, deep navy robe covered in glowing golden stars,
star-woven gloves, black star-speckled trousers, star-walker boots leaving sparkles;
weapon: abyss scepter with a purple-black crystal (cast effect purple with dark particles).
```

## Łucznik

**Poziom 1 – Magiczny:**
```
green scout hood with a blue gem clasp, green scout tunic, leather bracers with a blue gem,
green leggings, green boots with blue trim; weapon: hunter's recurve bow with blue string accents.
```
**Poziom 2 – Rzadki:**
```
forest warden half-mask with gold trim, brown-gold warden leather armor with a lion emblem,
warden gloves with leaf motif, gold-stitched leather pants, warden boots with gold buckles;
weapon: elven longbow with leaf carvings and golden details.
```
**Poziom 3 – Legendarny:**
```
dark shadow hood with glowing red eyes, black-and-purple shadow cloak and armor,
shadow gloves with red claws, black leggings with red seams, silent black boots;
weapon: storm bow crackling with blue lightning (arrows with blue sparks).
```

## Wskazówki

- Jeśli liczba klatek nie wyjdzie równa 8, napisz: „Regenerate with EXACTLY 8 frames in one row”.
- Trzymaj tę samą wysokość postaci i stopy na jednej linii we wszystkich klatkach.
- Broń i efekty (iskry, błyski) mogą wystawać poza komórkę. To nie problem, wytnę je razem z postacią.
- Opcjonalnie później: osobna **T-poza** dla okna Ekwipunek w tych samych 4 poziomach (prompt Arkusz 5 z dopiskiem „wearing the full set: …”). Na razie okno pokazuje starą T-pozę.
