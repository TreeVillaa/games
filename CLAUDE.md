# Games collection — rules for every chat

This repo is a collection of small browser games, published by Vercel from the `main` branch.

Live site: https://games-smoky-mu.vercel.app

## Layout
- `index.html` (top level) — the home page. It lists every game as a big tappable card.
- `<folder>/index.html` — one game per folder, e.g. `block-dodge/index.html`.
- `api/chess.js` — the online server for Chess (accounts, friends, leaderboard, live games). Runs as a
  Vercel serverless function and needs an Upstash Redis database connected to the Vercel project
  (Upstash REST env vars `KV_REST_API_URL` / `KV_REST_API_TOKEN`, any prefix; or Vercel's Redis `REDIS_URL`). Its chess rules are a copy of `engineFactory()`
  in `chess/index.html`, so keep them in sync.

- `creaky-last-guest/index.html` — story horror in three chapters (Check In, Dad's Tapes, The Last Dance) with the remodelled, floppy-eared
  Creaky. Plain WebGL, no Three.js. His skinned model (Idle, Walk, Attack) is the base64 GLB on the last line. Each chapter is data plus
  generator scenes (`CH1`, `CH2`, `CH3`). Save key `creakyguest.v1`; `?test` exposes `window.__g`. Separate from `creaky/`, which keeps the old Creaky.
- `storm-interceptor/index.html` — tornado-chasing game. So far: a loading screen (its two pictures are base64 JPEGs of the garage),
  a 3D garage (own scene `gar`), then an endless flat prairie where you drive the truck picked in the garage: Dominator 3 (`buildDominator()`) or Dominator 1 (`buildDominator1()`, shape measured from video, so don't nudge its corner numbers; maroon paint, signs, tape and teeth from the owner's photo). Dominator 2 (`buildDominator2()`) is a smooth skin through a control net `N`, also measured from video. Its details (mesh grille, LED bars, tail logo, louvres, bolts, wind monitor) come from the owner's photos; the owner asked for no raised plates over its wheels. `truckLights()` runs the lamps and halos of Dominators 1 and 2. TIV 1 (`buildTiv1()`) is measured from the owner's video too (plates, windows, turret, claws and the camo itself, kept as a small brightness map in `#tivcamo` and painted by `tivCamo()`), so don't nudge its numbers; its size in metres is an estimate. Its four claw arms swing out and down as its anchors (`T.setSpikes`), each reaching to wherever the ground is. From the owner's spec: only its front suspension drops (`front` in `VEH`, done in the springs, so `setDrop` does not move its body), it has six tyres (`dual`), and `tivLife()`/`tivSound()` run its dust (`dirt`), glass stars, loose cab objects (`loose`) and load-driven sounds. In the driver's seat the camera follows `P.head`, a sprung head driven by the truck's real acceleration. Its suspension plays the air recording, its claws the spike motor under a made-in-code pump. TIV 2 (`buildTiv2()`) is measured from the owner's video the same way (wheels and underside too), so don't nudge its corner numbers; charcoal paint, letters, tape and red rams are from the owner's photos. It has ten wheels (`axles` in `finish()`, each its own tyre and spring in `Rig`) and its body never lowers: six separate steel skirts do (`skirt` in `VEH`, `Rig.skirts()`, `T.setSkirts`), each with its own ram, hinge, ground contact, damage and tear-off. Then four spikes, two from the side rams and two at the tail. The owner asked for it to be the strongest truck, so its spike, wind, armour and glass numbers in `VEH` are raised above TIV 1's. Dorothy (`buildDorothy()`, the Ford E-350 van) is measured from the owner's video the same way, so don't nudge its corner numbers; coating, letters, lamps, plate, rams and gull-wing doors (`T.setDoors`, open in the garage) are from the owner's photos, and the roof weather mast is invented. No spikes (no source mentions any). It has five skirts (`skirt` in `VEH`: nose, sides, rear wings; `Rig.skirts()` branches on 5 or 6) and ram rods that follow them. `parts:true` in `VEH` gives it part conditions (`Rig.parts()`, `cond`, `mob`, `dead`), driven only by wind, load, time and hits, never by storm category; `research()`/`drawRD()` run its dashboard (canvas `RDC`, on screen as `#rd` and in the cab) and warnings. Tornado Attack TA-1 (`buildTA1()`, Steve Green's red Baja-truck interceptor) is measured from the owner's video the same way, so don't nudge its corner numbers; its weight and size are estimates, and the small side stickers are a best reading of a blurry video. No spikes: Drop slams a hydraulic belly pan onto the road (`T.pan`, `pan` in `VEH`, `setPan`), slower when the hydraulics are hurt and able to jam. `parts:2` gives it 12 part conditions (`hurtTA`, `partsTA`, `condTA`), and `researchTA()`/`drawTA()` run its round-gauge dashboard. It must stay weaker than TIV 2. The Test lab also has time in the wind (`LT.exp`), debris amount (`LAB.deb`) and a damage report after each test (`#rep`, `showReport()`, with `oddsTick()` doing 8 repeat runs) for every truck. `STORMS` lists the storm types for every truck: EF0 to EF5 use the tornado, the rest use `gale()` (straight wind, microburst outflow) and `hail()`; `LAB.storm` picks one in the pause menu or Test lab. `cabLoose()` (loose cab objects, dust and wet paint) is shared by the TIVs and Dorothy. Rain (`RAIN`, `WET`, `rainLook()`) comes with every tornado. All use `truckKit()` and are listed in `trucks`. Dominators 1 and 2 have airbags (`air:true`) and no spikes; only Dominator 3 has spikes (TIV 1 has claws). The Dominator Fore (`buildDominatorFore()`) is the owner's own Subaru Forester 3D model, packed as gzip+base64 in `#foremesh` (hidden faces removed, sorted by material as listed in `FORE_PARTS`, unpacked by `loadFore()`/`foreMesh()`; `FORE_AT` holds measured spots on the body), with navy paint, red DOMINATOR letters, roof basket, tape, camera and hood can from the owner's photos; airbags, no spikes. Suspension and spike sounds are the owner's own recordings (base64 MP3s in `#airsnd` and `#spksnd`, played by `clip()`), timed to `dropTime()` and `SPK`. The owner chose the air sound for Dominator 1 and the Fore, and the spike motor sound for Dominators 2 and 3 (`motor:true`), whose suspension uses it too. The Tornado button (RB/LB, T) spawns or ends one (`TW`, cycling cone, wedge, rope sizes): a volume ray-marched at half size into `twRT` and laid over the view at its distance, a storm deck in the sky shader (base `DECK`, 235 m, also written in the sky shader), `junk` debris, lightning, and `wind(x,y,z)` for the air (spin, inflow, updraft, whirls, gusts, pressure). Vehicles are real rigid bodies: class `Rig`, 240 steps a second, no scripted flight; numbers per vehicle are in `VEH` (say there and in `doc` what is documented and what is estimated, and never claim real survival limits). Each has four sprung wheels, wind forces on four quarters of the body, body contact points, and four anchors that load, drag, wear and tear out. `drive()` feeds the controls to the live rig `P` and copies the result to `S` and the model (`pose()`). Damage: `hurt()` records it, `showDamage()`/`dent()`/`tear()` show it, `heal()` restores the model. `DEB` is flying debris that can hit the truck. The owner asked for no spikes on Dominators 1 and 2, so their anchors (and the Subaru's) are an optional orange test kit (`KIT`), off in normal play. Pause menu: Test lab (`LAB`, `LT`), compare every truck loose and anchored (`CMP`), Telemetry (`TEL`), Test anchors. The ground and roads are drawn in a shader; poles, fence posts and bales are placed
  from their position (`gather()`). Three.js is inlined at the bottom; `?test` exposes `window.__g`.

## Rules
1. **One folder per game, one file per game.** Every new game goes in its own folder
   (lowercase-with-dashes name) as a single self-contained `index.html` — inline CSS and JS,
   no build step, no extra files.
2. **Made for phones.** Mobile-first layout with a proper viewport meta tag, **touch controls**
   (keyboard can be an extra), big tap targets, no page scrolling/zooming while playing, and
   a "← Games" link back to `../`.
   **Exception: Lowline (`lowline/`) is standalone** — the owner asked that it has no link back to
   the other games, so don't add one there.
3. **Xbox controller support too.** Every game must also be fully playable with a Bluetooth
   game controller (Xbox-style) using the browser Gamepad API (`navigator.getGamepads()`),
   polled every frame. Touch stays as well, so both work in every game. Standard mapping:
   - Left stick **and** D-pad to move/aim (use a dead zone of ~0.25 on the stick).
   - **A** (button 0) = main action, and also Start / Play again on menus and game-over screens.
   - **B** (button 1) = secondary action if needed; **Start/Menu** (button 9) = start/pause.
   - Menus and game-over screens must be usable with only the controller (no touch needed).
   - Show a short hint on the start screen, e.g. "🎮 Controller: stick to move, A to start".
   - Controllers only appear after a button is pressed — handle `gamepadconnected` and
     keep working if one connects mid-game.
4. **Add every new game to the home page.** Add an entry to the `GAMES` array in the
   top-level `index.html` (folder, title, emoji, blurb, color).
5. **Test it.** Before shipping, load the game in headless Chromium (Playwright is
   pre-installed) at a phone size, check there are no console errors, that touch input
   works, that controller input works (fake a gamepad by overriding `navigator.getGamepads`
   in the test), and that the home page card links to it.
6. **Get it onto `main`.** The owner has given permission to push directly to `main` in this
   repo, because Vercel only publishes `main`. Commit on the working branch, then merge it
   into `main` and push `main` (as well as the working branch).
7. **Always finish with the play link:** `https://games-smoky-mu.vercel.app/<folder>/`
