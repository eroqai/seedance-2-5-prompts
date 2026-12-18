# Seedance 2.5 prompts: tested examples with the clip each one made

**eroq (eroq.ai) is a private, uncensored AI image and video generator with its own engines; free to start with 40 credits, no card.**

<p><img src="assets/seedance-2-5-multi-shot-space.gif" width="420" alt="A Seedance 2.5 render with two shots in one clip: two astronauts in white suits on a space-station truss above the Earth, then a close-up of a white gloved hand gripping a handrail."></p>

Write a Seedance 2.5 prompt as one paragraph in a fixed order: who, where and when, what happens in order, one camera move, the light, then the sound. This repository collects Seedance 2.5 prompts next to a GIF of the render: 10 with the exact prompt and settings that made the clip shown, and 7 eroq video-effect recipes that you run with a picture of your own. We make eroq: every clip here was rendered on eroq between October and December 2026, and every prompt is free to copy (CC0).

- [How to prompt Seedance 2.5](#how-to-prompt-seedance-25) · [Prompts with their exact clip](#prompts-with-the-exact-clip-they-made) · [Video effect recipes](#video-effect-recipes) · [More renders](#more-seedance-25-renders) · [Run these prompts](#run-these-prompts) · [FAQ](#faq)
- Machine-readable: [`prompts.json`](prompts.json) holds every entry as a request body for `POST /v1/videos/generations` (for an effect, add your picture).

## How to prompt Seedance 2.5

Summarised from eroq's [Seedance 2.5 prompt guide](https://eroq.ai/blog/seedance-2-5-prompt-guide) and [Seedance 2.5 on eroq](https://eroq.ai/blog/seedance-2-5-guide).

1. **One paragraph, in this order**: who (with what they wear or hold), where and when, the beats in order, one camera move, light and colour, then sound. Every layer you skip is a choice the engine makes for you.
2. **Beats, joined in order**: "then", "as she reaches…", "a moment later", "by the end". Plan one beat every four to six seconds: two for 10 seconds, three or four for 20, five or six for 30. A five-second idea stretched to twenty loops or wanders.
3. **One camera move**, named in words ("slow push-in", "tracking shot at shoulder height", "slow orbit around the table"). On a long take, one move that develops ("starts wide and slowly pushes in to a close-up by the last beat"). Two moves is the most before it looks like an edit.
4. **Length**: a 10-second take reads well at 40 to 70 words; a 30-second take needs its five or six beats spelled out, usually 90 to 140 words.
5. **Frames or references, one mode per clip.** With a first or last frame, describe only the motion between them. Without frames, reference pictures hold faces and props, and the prompt describes the whole scene.
6. **Sound**: a "Sound:" clause with three concrete things ("wind, boots crunching on snow, a distant rumble"), and lines in quotes with a delivery verb (*whispers*, *calls over the wind*). One short line every four or five seconds.
7. **Several shots**: never write "cut to" in a single prompt. Seedance 2.x can cut inside one clip and keep the same people, wardrobe and light across the cuts: in the studio that is a Cinema scene, in the API a `shots` array (up to six shots in one clip, see [the example below](#10-two-shots-in-one-clip-multi-shot)).
8. **Iterate cheaply**: keep the seed and change one phrase at a time; block the take at 480p (or on Seedance 2.0 Mini, where the prompt carries over word for word), then render the keeper.

Seedance 2.5 is moderated by its provider, which may also log prompts, and it turns down input pictures and clips of real-looking people. A refusal returns `400 content_blocked` and costs nothing.

## Prompts with the exact clip they made

Each prompt is copied from the render's record, with the settings it was rendered with (seed and sound are listed only where we recorded them). Model `seedance-2-5` on eroq, text only, rendered on 9 and 10 December 2026. The GIFs are the clips cut down to 320 px, without sound. Prices: [Run these prompts](#run-these-prompts).

Three things these renders taught us:

- **Describe people precisely.** Twice a take came out with the face of a well-known actor or actress (from a vague "a woman in her thirties", and from a boxer with his face in frame), and we dropped it. The kept prompts give age, skin and hair, or keep the face out of frame.
- **Name what must not appear, in the prompt.** Seedance 2.5 takes no negative prompt on eroq (`negative: false` in `GET /v1/engines`), so "plain, unbranded" and the "No text, no logos, no lettering" endings sit in the prompt text. They help but do not guarantee it: Seedance still added a flag to one suit (entry 10).
- **Expect the move to be followed loosely.** "Smooth 360-degree orbit" turned about 180 degrees, and the "frozen" athlete of entry 4 still moved.

### 1. Orbit around a still subject in a moving crowd

<img src="assets/seedance-2-5-orbit.gif" width="320" alt="Seedance 2.5 render: the camera circles a woman with short dark curls in a long red coat standing still on a sunlit plaza between glass towers while office workers blur past.">

> Smooth 360-degree orbit around a woman in her mid-thirties with warm brown skin and short dark natural curls, in a long red wool coat, standing still in the middle of a busy sunlit plaza between glass high-rises in an American downtown at noon, office workers streaming past her in motion blur while she stays perfectly still and calm. Steadicam orbit, 35mm, bright daylight, deep blue sky, natural colors. No neon, no night, no signs, no text, no logos.

`480p` · `5 s` · `16:9` · `seed 1010` · `sound off` · rendered 10 Dec 2026 · id `orbit`

**Why it works:** the subject is told to stay perfectly still while the crowd streams past, so the only motion that reads is the camera's. Seedance turned about 180 degrees, not the 360 asked. A first take that described her only as "a woman in her thirties" came out with the face of a well-known actress and was dropped: this second prompt gives her skin and hair.

### 2. Crane up from a couple to the whole town

<img src="assets/seedance-2-5-crane-up.gif" width="320" alt="Seedance 2.5 render: the camera rises from a couple slow dancing on an empty stone square at dusk, over string lights and rooftops, until the lit old town fills the frame.">

> Crane shot rising from a couple slow dancing alone on an empty cobblestone town square at dusk, up above the string lights and the rooftops until the whole old town glows below, cinematic, warm palette

`480p` · `5 s` · `16:9` · rendered 9 Dec 2026 · id `crane-up`

**Why it works:** the move has a start (the couple), a path (above the string lights and the rooftops) and an end (the whole old town below), so the camera knows where to stop.

### 3. Dolly zoom in a hotel corridor

<img src="assets/seedance-2-5-dolly-zoom.gif" width="320" alt="Seedance 2.5 render: a dolly zoom in a long hotel corridor; a woman in black stands far down the corridor while the walls and ceiling lights stretch and warp around her.">

> Classic vertigo dolly zoom: the camera dollies forward while zooming out at the same time, so the woman in a black dress standing in the middle of a long hotel corridor stays exactly the same size in the centre of the frame, while the corridor walls, doors and lamps behind her stretch away and warp dramatically, eerie warm light, cinematic

`480p` · `5 s` · `16:9` · rendered 9 Dec 2026 · id `dolly-zoom`

**Why it works:** it spells out the mechanics (dolly forward while zooming out), what stays fixed (her size in the centre of the frame) and what changes (the walls stretch and warp). Our first prompt for this move only named the effect ("Dolly zoom vertigo effect on a man in a grey suit…") and was not kept; the clip shown comes from this one.

### 4. Bullet time over a rooftop gap

<img src="assets/seedance-2-5-bullet-time.gif" width="320" alt="Seedance 2.5 render: a parkour athlete in a dark jacket in mid-air above a city at dusk, droplets hanging around him and city lights below.">

> Bullet time: time is completely frozen. A male parkour athlete in his twenties hangs motionless in mid-air above a rooftop gap, every raindrop around him suspended and still, while the camera alone glides in a smooth half circle around him at constant height, revealing the city behind, nothing moves except the camera, cinematic

`480p` · `5 s` · `16:9` · rendered 9 Dec 2026 · id `bullet-time`

**Why it works:** frozen time is said three ways ("time is completely frozen", "hangs motionless", "nothing moves except the camera"), and the move is bounded: a half circle at constant height. Even so, the athlete does not stay frozen: he moves through his jump. Our first bullet-time prompt (a breakdancer mid-spin) was not kept.

### 5. Whip pan from the stove to the pass

<img src="assets/seedance-2-5-whip-pan.gif" width="320" alt="Seedance 2.5 render: a chef under hanging copper pans sends up a burst of flame, the camera whips across the kitchen in a blur and lands on a cook setting a plated dish on the pass.">

> Fast whip pan across a busy restaurant kitchen, from a chef tossing flames in a wok to a waiter catching the finished plate at the pass, streaking motion blur between the two, warm tungsten light, cinematic

`480p` · `5 s` · `16:9` · rendered 9 Dec 2026 · id `whip-pan`

**Why it works:** both ends of the pan are named (the flames, the plate at the pass) with the blur between them, so the move has somewhere to land. In the clip a cook sets the plate down on the pass; no waiter catches it.

### 6. Handheld follow up a subway staircase

<img src="assets/seedance-2-5-handheld.gif" width="320" alt="Seedance 2.5 render: a handheld camera follows a man in a navy jacket up a subway staircase with graffiti on the walls, out into bright morning sun on a city street.">

> Handheld camera following a man in his late thirties with a short grey beard and a navy work jacket as he jogs up a crowded subway staircase into bright morning daylight, subtle documentary shake, natural light, real street life, cinematic

`480p` · `5 s` · `16:9` · rendered 9 Dec 2026 · id `handheld`

**Why it works:** handheld gets a reason to move (he jogs up into daylight) and a limit ("subtle documentary shake"). It is our second prompt for this move: the first followed "a young woman in a denim jacket" and was not kept; this one gives an age and precise features.

### 7. Pull-back from a violinist to the skyline

<img src="assets/seedance-2-5-pull-back.gif" width="320" alt="Seedance 2.5 render: the camera pulls back from a violinist playing on a rooftop at blue hour until a city skyline with lit windows surrounds her.">

> Slow pull-back away from a lone violinist playing on a rooftop at blue hour, gradually revealing the whole glittering city skyline around her, cinematic, wide anamorphic

`480p` · `5 s` · `16:9` · rendered 9 Dec 2026 · id `pull-back`

**Why it works:** about 25 words are enough for one move in five seconds: start close on one subject, then say what the move reveals ("the whole glittering city skyline").

### 8. Slow-motion close-up, the face kept out of frame

<img src="assets/seedance-2-5-boxer-close-up.gif" width="320" alt="Seedance 2.5 render: slow-motion close-up of a wrapped fist against a tan leather heavy bag, dust hanging in the air, morning sun through high warehouse windows; no face in frame.">

> Extreme close-up, slow motion, the boxer's face stays out of frame: only the wrapped fist, forearm and shoulder of a man in his thirties with light olive skin, in plain black hand wraps, landing a punch on a plain, unbranded tan leather heavy bag in an old warehouse gym, the bag's surface rippling, sweat droplets and chalk dust bursting off the impact, frozen in shafts of bright morning sun pouring through high windows, 1/2000 s shutter, 85mm, natural colors. Daylight only. No faces, no red lights, no text, no logos, no lettering.

`480p` · `5 s` · `16:9` · `seed 1010` · `sound off` · rendered 10 Dec 2026 · id `boxer-close-up`

**Why it works:** the first take showed the boxer's face, which looked like a known actor; this prompt keeps it out of frame twice ("the boxer's face stays out of frame", "No faces"). Shutter and lens ("1/2000 s shutter, 85mm") ask for the slow-motion look in camera terms. The GIF is the clip trimmed to 4.6 s with a 0.4 s crossfade, so it loops.

### 9. Push-in through a festival crowd

<img src="assets/seedance-2-5-festival-push-in.gif" width="320" alt="Seedance 2.5 render: the camera pushes through a sunlit festival crowd with raised hands toward a DJ in a white shirt on a truss stage as golden confetti cannons fire.">

> Push-in from the middle of a huge open-air summer festival crowd, a few fans' shoulders and raised hands sharp in the foreground, everyone in the crowd wearing t-shirts, tank tops and summer shirts, toward a big main stage with steel truss and speaker stacks where a DJ in her thirties with light brown skin and a high curly ponytail, in a white linen shirt, stands at plain, unbranded DJ equipment and throws both arms up as confetti cannons fire, golden confetti glittering in bright afternoon sun, deep blue sky. Crane-like push-in, 24mm, real crowd, summer daylight grade. No bare backs, no shirtless people, no lasers, no night, no banners, no screens, no text, no logos, no lettering.

`480p` · `5 s` · `16:9` · `seed 1010` · `sound off` · rendered 10 Dec 2026 · id `festival-push-in`

**Why it works:** this is our third prompt for the shot. The first gave a field of hands that looked generated and a stage like a white box; the second pushed in from the middle of the crowd toward a real stage with speaker stacks; the third added, word for word, the clothing line, "plain, unbranded DJ equipment" and "no bare backs, no shirtless people". The "No …" list is followed only in part: two or three bare shoulders remain in the background.

### 10. Two shots in one clip (multi-shot)

<img src="assets/seedance-2-5-multi-shot-space.gif" width="320" alt="Seedance 2.5 render with two shots: astronauts on a space-station truss above the Earth, then a close-up of a white gloved hand gripping a handrail next to a helmet visor.">

```json
{
  "model": "seedance-2-5",
  "prompt": "Original space action in hard sunlight: two astronauts in completely plain, unmarked white suits with mirrored gold visors (no flags, no patches, no emblems, no name tags on the suits) wrestle on the outside of a slowly spinning space-station truss in low Earth orbit, the blue curve of Earth and white clouds filling the lower frame, the sun flaring off their visors, a severed tether whipping past. IMAX-like clarity, crisp daylight contrast, natural colors. No black hole, no planet rings, no flags, no mission patches, no text, no logos, no lettering.",
  "shots": [
    { "prompt": "Wide: the station truss spins slowly against the Earth; one astronaut kicks the other off the truss.", "seconds": 3 },
    { "prompt": "Close-up: a plain white gloved hand catches a handrail at the last second, the unmarked white sleeve and the gold visor in frame, Earth turning behind.", "seconds": 2 }
  ],
  "resolution": "720p",
  "aspect": "16:9",
  "seed": 1010,
  "audio": false
}
```

`720p` · `3 s + 2 s` · `16:9` · `seed 1010` · `sound off` · rendered 10 Dec 2026 · id `multi-shot-space`

**Why it works:** what both shots share goes in `prompt`; each shot gets its own line and length in `shots`. Seedance cuts inside the clip and keeps the suits, the station and the light from one shot to the next. Even with "completely plain, unmarked … no flags, no patches", it stitched a flag on a shoulder in the close-up for 0.75 s: we cut those 18 frames, so the GIF runs 4.3 s instead of 5.

## Video effect recipes

An eroq video effect is a written recipe plus **a picture you bring**. The picture rides one of two ways: as the **first frame** (the effect happens to the picture; `aspect: "retain"` keeps its shape), or as a **reference** (`reference_mode: "identity"`: the picture says who stars and the engine builds the effect's own scene). Below, each recipe is shown as eroq sends it. Three of them (Pumpkin head, Sheet ghost, Bat swarm) leave their light clause open for your own words; it is shown here with its default words, which the studio uses when you write none. Open any of them in the [Effects tab of the video studio](https://eroq.ai/studio/video?mode=effects), or send the body from `prompts.json` with your picture in `references`.

**On Seedance, mind the picture.** Seedance refuses a photo of a realistic person as the first frame (its answer: "may contain real person"), and it turns down pictures of real-looking people as references too. A refusal costs nothing (`400 content_blocked`). Use a picture Seedance accepts, or write the person out in words in place of "the person in the picture". eroq's own engine, eroq Motion One, takes a photo as the first frame; eroq's policy still applies: no real identifiable people without consent.

**About the previews.** We rendered them on Seedance 2.5 on 13 and 14 October and 1 November 2026. Because of that refusal, several were made text to video, with our cast described in words in place of "the person in the picture" (Clones, Pumpkin head, Sheet ghost, Bat swarm), and Burning man started from a wide picture. Treat each GIF as what the effect looks like, not as a word-for-word render of the recipe.

### 11. Burning man: a double made of fire

<img src="assets/seedance-2-5-effect-burning-man.gif" width="320" alt="Seedance 2.5 preview of the Burning man effect: a rider on a horse on a salt flat at sunset; a figure made of fire rises beside her and reaches out its burning hand.">

> A double of the person in the picture made entirely of fire steps out in front of them, flames roaring, and reaches out for a handshake; they hesitate, then take the burning hand, face to face with their flaming counterpart, warm firelight on their face. Cinematic, dramatic.

Picture: **first frame** · suggested `480p` · `5 s` · `aspect: retain` · id `effect-burning-man` · [open in the studio](https://eroq.ai/studio/video?mode=effects&effect=burning-man)

**Why it works:** the recipe is a sequence with a turn: the double steps out, reaches out, a hesitation, then the handshake. Beats in order, the way the prompt guide asks for.

### 12. Clones moving in sync

<img src="assets/seedance-2-5-effect-clones.gif" width="320" alt="Seedance 2.5 preview of the Clones effect: a woman with a black bob in a white shirt walks forward through a sunlit loft while identical copies of her appear behind her, moving in sync.">

> Identical clones of the person in the picture appear throughout the scene, same face, same outfit, all mirroring their movements in perfect sync, while the original steps forward toward the camera. Steady camera, music-video energy.

Picture: **first frame** · suggested `480p` · `5 s` · `aspect: retain` · id `effect-clones` · [open in the studio](https://eroq.ai/studio/video?mode=effects&effect=clones)

**Why it works:** it says what the copies share (same face, same outfit, the same movements) and gives the original a different action (stepping toward the camera), so the copies read as copies.

### 13. Melting into a glossy puddle

<img src="assets/seedance-2-5-effect-melting.gif" width="240" alt="Seedance 2.5 preview of the Melting effect: a silver-haired man in a grey suit in a white room melts into a glossy black puddle on the floor.">

> The person in the picture slowly melts into a glossy puddle: their body softens and drips, their clothes and accessories stretch into shiny liquid trails, until everything pools on the ground. Smooth, surreal, realistic liquid.

Picture: **first frame** · suggested `480p` · `5 s` · `aspect: retain` · id `effect-melting` · [open in the studio](https://eroq.ai/studio/video?mode=effects&effect=melting)

**Why it works:** the change is written in stages (the body softens and drips, the clothes stretch into trails, everything pools), and the material is named ("glossy", "realistic liquid").

### 14. Studio slide: copies in layered 3D motion

<img src="assets/seedance-2-5-effect-studio-slide.gif" width="240" alt="Seedance 2.5 preview of the Studio slide effect: copies of a woman with a black bob in a black outfit slide past each other at different sizes against an orange background.">

> Against a solid colour studio background, several copies of the person in the picture appear at once at different sizes, angles and depths, and smoothly slide past one another in layered 3D motion, each one posing. Clean fashion-reel look.

Picture: **reference** · suggested `480p` · `5 s` · `3:4` · `reference_mode: identity` · id `effect-studio-slide` · [open in the studio](https://eroq.ai/studio/video?mode=effects&effect=studio-slide)

**Why it works:** a plain background and a single kind of motion (layers sliding past each other) keep several copies of one person readable.

### 15. Pumpkin head

<img src="assets/seedance-2-5-effect-pumpkin-head.gif" width="240" alt="Seedance 2.5 preview of the Pumpkin head effect: a man in a dark suit walks down a foggy cobblestone street lined with lamps; his head bursts into flame and becomes a glowing carved pumpkin, and he straightens his jacket.">

> The person in the picture walks slowly toward the camera down a foggy cobblestone street at night, in slow motion. Mid-stride their head bursts into a swirl of orange embers and becomes a large carved jack-o'-lantern with a crooked, toothy grin, candlelight flickering inside its eyes; they keep walking, straighten their collar and give the camera a slow, cocky nod. Warm orange glow against cold blue fog, shallow depth of field, fashion-film look.

Picture: **reference** · suggested `480p` · `5 s` · `3:4` · `reference_mode: identity` · id `effect-pumpkin-head` · [open in the studio](https://eroq.ai/studio/video?mode=effects&effect=pumpkin-head)

**Why it works:** slow motion, a walk toward the camera, the change mid-stride, then a reaction after it (the collar, the nod). The light is one contrast, warm orange against cold blue fog: that is the clause you can rewrite.

### 16. Sheet ghost

<img src="assets/seedance-2-5-effect-sheet-ghost.gif" width="240" alt="Seedance 2.5 preview of the Sheet ghost effect: a woman in a black dress in a candlelit hallway is covered by a falling white sheet that becomes a ghost with two black eye holes.">

> The person in the picture stands in the candlelit hallway of an old mansion and looks into the camera with a small smile. A white bedsheet falls from above and covers them completely; it settles into a classic Halloween ghost with two round black eye holes, lifts gently off the floor and floats toward the camera, its hem swaying, the candle flames bending as it drifts past. Warm candlelight, soft haze, cinematic and playful.

Picture: **reference** · suggested `480p` · `5 s` · `3:4` · `reference_mode: identity` · id `effect-sheet-ghost` · [open in the studio](https://eroq.ai/studio/video?mode=effects&effect=sheet-ghost)

**Why it works:** each step of the change is written out (the sheet falls, settles into the ghost, lifts, floats toward the camera), and the candle flames bending as it passes show the motion.

### 17. Bat swarm under the moon

<img src="assets/seedance-2-5-effect-bat-swarm.gif" width="240" alt="Seedance 2.5 preview of the Bat swarm effect: a woman in a red coat on a rooftop under a full moon spreads her arms and breaks apart into a swarm of bats.">

> The person in the picture stands on a city rooftop at night under a huge full moon, light fog, the wind in their hair, and looks into the camera with a slight smile. They spread their arms and their whole body breaks apart into hundreds of small black bats that whirl upward in a spiral and fly straight at the camera, filling the frame with fluttering wings, before clearing to the empty moonlit rooftop. Cold blue moonlight, cinematic and elegant.

Picture: **reference** · suggested `480p` · `5 s` · `3:4` · `reference_mode: identity` · id `effect-bat-swarm` · [open in the studio](https://eroq.ai/studio/video?mode=effects&effect=bat-swarm)

**Why it works:** the swarm gets a path (whirl upward, fly straight at the camera) and an ending (the empty moonlit rooftop), so the clip resolves instead of looping.

## More Seedance 2.5 renders

More of our Seedance 2.5 clips, shown without their prompts: they are not published in this collection.

<table>
  <tr>
    <td align="center" width="33%"><img src="assets/seedance-2-5-more-whale.gif" width="180" alt="Seedance 2.5 render: a whale gliding through an empty concrete parking garage, daylight at the far end."><br><sub>Seedance 2.5, made on eroq: a whale in a parking garage</sub></td>
    <td align="center" width="33%"><img src="assets/seedance-2-5-more-cake.gif" width="180" alt="Seedance 2.5 render: a giant tiered white cake on a snowy mountain peak topples into an avalanche toward a small chalet."><br><sub>Seedance 2.5, made on eroq: a cake avalanche</sub></td>
    <td align="center" width="33%"><img src="assets/seedance-2-5-more-lighthouse.gif" width="180" alt="Seedance 2.5 render: a lighthouse on dark rocks at night whose beam turns into a burst of golden fireworks."><br><sub>Seedance 2.5, made on eroq: a lighthouse turning into fireworks</sub></td>
  </tr>
  <tr>
    <td align="center"><img src="assets/seedance-2-5-more-stonehenge.gif" width="320" alt="Seedance 2.5 render: a giant made of stone carries a block toward a ring of standing stones at golden hour while small figures watch."><br><sub>Seedance 2.5, made on eroq: a stone giant building a stone circle</sub></td>
    <td align="center"><img src="assets/seedance-2-5-more-aerial.gif" width="320" alt="Seedance 2.5 render: an aerial shot follows a car along a mountain road above a sea of clouds at sunset, a plume of smoke behind it."><br><sub>Seedance 2.5, made on eroq: an aerial chase above the clouds</sub></td>
    <td></td>
  </tr>
</table>

## Run these prompts

Read from [`GET https://eroq.ai/v1/models`](https://eroq.ai/v1/models) (public, no key) and `GET /v1/engines` on **18 December 2026**. eroq bills in credits: $9.99 for 1,000 (Starter pack) to $99.99 for 12,000 (Scale pack). Seedance 2.5 needs the **Creator plan** ($48.99 a month, 6,000 credits).

| Resolution | Credits per second | $ per second (Starter → Scale) | A 5-second clip |
| --- | --- | --- | --- |
| 480p | 44 | $0.44 → $0.37 | 220 credits ($2.20 → $1.83) |
| 720p | 98 | $0.98 → $0.82 | 490 credits ($4.90 → $4.08) |

- 1080p and 2K are the 720p render passed through eroq Upscale, billed as the 720p rate plus eroq Upscale's (9 credits a second at 1080p, 14 at 2K).
- Length: 4 to 30 seconds in one-second steps; your plan sets the ceiling, 20 seconds on Creator and the full 30 on Studio and above. Aspects: 16:9, 4:3, 1:1, 3:4, 9:16, 21:9.
- The 40 free credits at signup do not cover a Seedance clip. To try a prompt for less, Seedance 2.0 Mini runs on every account: 75 credits for 5 seconds at 480p.
- A render that fails refunds itself; a refused prompt or picture is refused before anything is charged.
- How Seedance 2.5 on eroq compares with other providers, price per second: [eroqai/seedance-2-api](https://github.com/eroqai/seedance-2-api).

**1. Get a key.** Create an eroq account at [eroq.ai](https://eroq.ai), then an API key ([authentication](https://eroq.ai/docs/authentication)). Check it with a free call:

```bash
export EROQ_API_KEY=eroq_sk_...
curl -sS https://eroq.ai/v1/account -H "Authorization: Bearer $EROQ_API_KEY"
```

**2. Start a clip.** The POST charges and answers `202` with a job id. This is entry 7, as rendered (220 credits):

```bash
curl -sS https://eroq.ai/v1/videos/generations \
  -H "Authorization: Bearer $EROQ_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "seedance-2-5",
    "prompt": "Slow pull-back away from a lone violinist playing on a rooftop at blue hour, gradually revealing the whole glittering city skyline around her, cinematic, wide anamorphic",
    "seconds": 5,
    "resolution": "480p",
    "aspect": "16:9"
  }'
```

**3. Poll** `GET https://eroq.ai/v1/videos/generations/{id}` every few seconds (free). `status` goes `processing` (with `phase`: `queued` or `generating`) then `succeeded`, with the MP4 in `data[0].url`, or `failed`, with an `error` object and the credits already back. Docs: [video](https://eroq.ai/docs/video), [video status](https://eroq.ai/docs/video-status), [webhooks](https://eroq.ai/docs/webhooks) if you would rather be called.

**An effect** adds your picture. For a reference effect such as Pumpkin head:

```json
{
  "model": "seedance-2-5",
  "prompt": "The person in the picture walks slowly toward the camera down a foggy cobblestone street at night, …",
  "seconds": 5,
  "resolution": "480p",
  "aspect": "3:4",
  "references": ["https://example.com/your-picture.jpg"],
  "reference_mode": "identity"
}
```

For a first-frame effect, leave out `reference_mode` and send `"aspect": "retain"`: the first picture in `references` is the first frame, and the clip keeps its shape. Up to six reference pictures ride on Seedance 2.5.

**Or run any entry by its id** with the scripts in [`scripts/`](scripts). Each reads `prompts.json`, prints the request and its price in credits (from `/v1/models`), then starts, polls and downloads the clip:

| Script | Needs | Example |
| --- | --- | --- |
| [`scripts/run.py`](scripts/run.py) | Python 3.9+, `pip install -r scripts/requirements.txt` | `python scripts/run.py orbit --dry-run` |
| [`scripts/run.mjs`](scripts/run.mjs) | Node 18+, no dependencies | `node scripts/run.mjs crane-up --resolution 720p` |
| [`scripts/run.sh`](scripts/run.sh) | `curl` and `jq` | `./scripts/run.sh effect-clones https://example.com/picture.jpg` |

`--list` (or `run.sh` with no argument) lists the ids. `--dry-run` (or `DRY_RUN=1`) prints the request and sends nothing. Effects need a picture: `--image URL`.

Errors come as `{"error": {"message", "type", "code"}}` with the HTTP status: `400 content_blocked` (refused by the provider, nothing charged), `401` the key, `402` top up (nothing charged), `403` the model needs the Creator plan, `429` wait `Retry-After` seconds.

## FAQ

### What makes a good Seedance 2.5 prompt?

One paragraph in a fixed order: who, where and when, the beats in order, one camera move, the light, then the sound. On a long take, write one beat every four to six seconds and let the camera move develop instead of adding a second move.

### How long should a Seedance 2.5 prompt be?

Long enough for one beat per four to six seconds of clip: a 10-second take reads well at 40 to 70 words, a 30-second take usually needs 90 to 140. The five-second examples above run from 26 words (one move, one subject) to 117 (a crowd, a stage and a list of what must not appear).

### Can I use a photo of a person as the first frame in Seedance 2.5?

Not a photo of a realistic person: Seedance refuses it ("may contain real person"), as a first frame and as a reference picture, and the refusal costs nothing. Describe the person in words instead, or use eroq's own engine, eroq Motion One, which takes a photo as the first frame (eroq's policy applies: no real identifiable people without consent).

### How do I make several shots in one Seedance 2.5 clip?

Send a `shots` array to `POST /v1/videos/generations`: two to six shots, each with its own `prompt` and `seconds`, and the shared description in `prompt`. Seedance cuts inside the clip and keeps the people, wardrobe and light across the cuts. Entry 10 above is a working example.

### How much does a Seedance 2.5 clip cost on eroq?

44 credits a second at 480p and 98 at 720p (read 18 December 2026): a 5-second clip is 220 credits at 480p ($1.83 to $2.20 depending on the pack) and 490 at 720p. It needs the Creator plan.

### Is Seedance 2.5 uncensored?

No. On eroq too, its provider moderates prompts and pictures, and Seedance 2.5 is not private. eroq's own engines follow one written policy rather than a blanket content filter: fiction only; nothing involving minors, no real identifiable people without consent, nothing illegal ([policy](https://eroq.ai/legal/aup)). Private mode (`private: true`) exists only on eroq's own engines, not on Seedance.

## Links

- Model page: [Seedance 2.5 on eroq](https://eroq.ai/models/seedance-2-5) · [eroq Motion One](https://eroq.ai/models/eroq-motion-one)
- Guides: [Seedance 2.5 prompt guide](https://eroq.ai/blog/seedance-2-5-prompt-guide) · [Seedance 2.5 on eroq](https://eroq.ai/blog/seedance-2-5-guide) · [AI video camera moves](https://eroq.ai/blog/ai-video-camera-moves-guide) · [Camera controls](https://eroq.ai/tools/camera-controls) · [AI video effects](https://eroq.ai/tools/ai-video-effects)
- API: [video docs](https://eroq.ai/docs/video) · [OpenAPI](https://eroq.ai/openapi.json) · [prices](https://eroq.ai/pricing)
- Price comparison across providers: [eroqai/seedance-2-api](https://github.com/eroqai/seedance-2-api) · More examples: [eroqai/eroq-api-examples](https://github.com/eroqai/eroq-api-examples)

Not an official ByteDance repository. Corrections are welcome: open an issue.

## License

- **Prompts** (the prompt and recipe texts in this README and in `prompts.json`): [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). Copy, change and use them anywhere, no credit needed.
- **Code** (`scripts/`): [MIT](LICENSE).
- The GIFs in `assets/` are eroq's own renders, shown as examples; the two grants above do not cover them.
