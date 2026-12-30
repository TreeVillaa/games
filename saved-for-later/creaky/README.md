# Saved for later (Creaky)

Not in the game yet. The owner wants these kept. The game does not load anything from here.

- `ink-walter.js`: masked ink Walter (`inkMan(person)`): ink body, cracked friendly-Creaky mask, torn apron, rope, keys, bell, name tag.
  Goes in the game script after the ink code. Call it on `new PPL.Person("steward").wrong()` after a few idle ticks; set `inkU.uIt.value = G.t` each frame.
  It also has an old `inkRise`: do not use it, the live game has a newer one.
- `walter-people.js`: the `PPL` module with `.wrong()` (longer neck, arms, fingers), which ink Walter needs. The live one lacks it.
  It darkens normal Walter's skin (`steward: [0.72, 0.7, 0.67]`); keep `[1, 1, 1]` to leave him as he is now.
- The mask uses `creaky30(c, "mask")`: the live `nice30` code already has that pose.
- `ink-walter-scene-m3.js`: Mission 3 code with the scene where he sinks and rises as ink Walter (removed from the game).
- `walter-limp-m3.js`: older Mission 3 code with Walter's planted-foot limp and scarier chase look.
- `walter-waltz.mp3`: Walter's chase song (7.128 s intro, then a 38.016 s loop).
- `ink-creaky-patch.py`: turns Creaky's module (`TOM`) into ink skin with drips and stained gloves. Now in the live game (the owner said yes).
- `ink-walter.jpg`, `ink-creaky.jpg`: how they look.
