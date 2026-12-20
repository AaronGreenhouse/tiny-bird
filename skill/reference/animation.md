# Tiny bird: animation methods

Part of the `cockatiel-series` skill ("Tiny bird" series). How a canonical still becomes a short animated clip: format, storyboard, motion, rendering and sound. Read all of it before planning an animation.

A canonical image can be turned into a short animated clip (so far "Snack burglar", "Chief inspector", "Mighty dreams", "Mighty dreams (revisited)", "Fluff factory", "Senior reviewer", "Big heart", "Pure dinosaur", "Kitchen timer", "Clean freak", "Stealth master", "Living hat", "Crumb detective", "Fluffy potato" and "Flock leader"). The animation reuses the still's exact drawing, so it looks identical, just moving.

## Format

- An MP4, square 1080 × 1080 at 30 fps, 5–10 seconds long (the first was 9 s). Use H.264 (`-crf 18 -preset veryfast -pix_fmt yuv420p -movflags +faststart`) with AAC sound.
- Name it like the still: `tiny-bird-<title>.mp4`. Also keep a silent copy, `tiny-bird-<title>-silent.mp4`.
- When the animation is final, write a description of it, `tiny-bird-<title>-animation.md`, the same way each still gets a `.md`. It should cover:
  - the files and the still it's based on;
  - the concept;
  - the format (size, frame rate, length, frame count);
  - a timeline table of each beat, with what happens and what sound plays;
  - how it was made (parameters, key frames checked, render settings);
  - the sound design (each sound's recipe and the mix levels);
  - how it was refined from the person's feedback.
- There is no animation artifact type yet, so deliver the MP4 as a file.

## Storyboard shape

Propose the beats in one short list before rendering. The pattern that worked:

1. **The action (about 0–3 s):** her sneaky or silly behaviour plays out.
2. **The payoff (about 3–4.5 s):** a small comic peak, such as the tug and slurp of the noodle.
3. **The reaction (about 4.5–7 s):** she scurries off, and the person finally notices (a "?" pops up over them).
4. **The caption (last about 2 s):** the headline and subline fade in over 0.8 s while the scene holds. The caption is hidden at the start.

**Scenes with no person** ("Mighty dreams", "Fluff factory"): there's no "Huh?" gag, so the comedy comes from her alone. The pattern that worked: a quiet start, the action building up, a comic deflation (the eagle's mighty cry coming out as her tiny "peep"), a physical consequence (she wobbles on her perch and re-grips), then she settles and the caption fades in. In "Fluff factory" the deflation is a tiny consequence of her own action: after the big shake she's pleased with herself, then one of her own feathers floats down onto her beak and makes her sneeze.

**Affection scenes** ("Total bliss"): when the person is in on it, skip the "Huh?" gag. The pattern that worked: she melts into the attention, it stops, she pops up and demands more (a questioning chirp and head bumps into the hand), it resumes, and she sinks deeper than before, landing on the still as the hearts rise into place.

**Tender scenes** ("Big heart"): when the still is a moment of comfort or affection, leave out the "Huh?" gag even when a person is in the scene, because a joke would cut against it. The payoff is warmth instead. The pattern that worked: a sad, quiet start (rain, a tear rolling away, a sniffle), her noticing (a curious head tilt and chirp), the gesture building slowly (she leans in and bows her head to the person's forehead, eye closing into the happy arch), then the heart floating up and beating "ba-dum" while the person's face softens, and the caption.

**Countdown scenes** ("Kitchen timer"): when the joke is how fast she reacts, count it out loud. The pattern that worked: the person leaves, she notices, then a ticking clock winds her up a notch on every tick (crest rising, leaning further toward where they went, anxious peeps getting higher), and she "goes off" on the last tick. Make the count match the caption (the subline says four seconds, so the person is gone exactly four seconds). Afterwards she's instantly calm and innocent (one more nibble, a happy blink). With a person who is in on it, skip the "Huh?" gag.

**Scenes with more than one person** ("Clean freak"): give each person their own steady, separate activity with its own sound (the man eats with fork clinks, the sister sips tea), so the scene feels alive while she gets up to mischief. Decide who notices and who never does, and stage it.

**Pretending scenes** ("Stealth master"): when the person knows exactly where she is and she pretends not to know about them, skip the "Huh?" gag; the joke runs the other way. The pattern that worked: the person tries to get her attention from the start (waving); she gives herself away at once (a startle, a glance back, eyes snapped front), then commits to the bit (tiptoes into hiding, face pressed to the wall); the person tries harder (leans in, waves bigger); she can't resist one slow peek and snaps back, pressing harder; the person gives up (a disappointed "Hmm"); then a part of her she can't control gives her away (her tail wagging behind the rail). Keep the person wordless apart from that one sound: Aaron rejected spoken "Hi!"s and a chuckle.

**Cozy scenes** ("Living hat"): when the still is pure comfort and the person is in on it, there's no joke at anyone's expense and no "Huh?" gag. The comedy is small and physical, from the person carrying on with their own activity underneath her. The pattern that worked: a quiet start (she dozes, breathing); the person's activity jostles her (a page turn: she sways and re-grips); she slips a little, opens one sleepy eye and shuffles back; a fluff-up; the person, without looking up, gives her some affection she leans into (forehead scritches, never pats on the back); then a tiny sigh as she sinks in and lands on the still.

**Detective scenes** ("Crumb detective"): when she's alone and busy at her own little job while people carry on above her, show the job as a rhythm that speeds up (inspect, peck, gone: three times, each faster), then give her a new find that drops in from the people's world (a crumb falling from the table). She reacts (crest flick, a curious "prrp?"), hurries to it and lands on the still. The people never notice her; their only motion and sound are their own steady activity (fork clinks, a swinging foot), so there's no "Huh?" gag.

**Heist scenes** ("Fluffy potato"): when she steals something and hides in plain sight, run the "Huh?" gag around the heist. The pattern that worked: the person busy with their back turned and eyes shut (humming at the stove); she wakes, turns, hops out, takes the loot and hops back; she settles into her disguise (wriggle, fluff up, eyes shut); the person turns back and reaches in by feel; her own contented chirr gives her away ("?", "Huh?", the still); then she finishes the loot right in front of them (crunch, crunch, gulp, chirr).

**Daydream flock scenes** ("Flock leader"): when she daydreams about her flock while doing the same thing for real, the dream echoes her exactly, as in "Mighty dreams": one pecking track drives both the real bird and the dream bird, so every dip, head lift and call happens on the same beat. The rest of the flock must not be coordinated: give each member their own tempo (periods 0.5–1.3 s with jitter) and phase, with pauses to look around. The pattern that worked: she pecks for real, the bubble opens on the flock already foraging, flock calls go back and forth (a family member whistles, both birds lift their heads and answer "peep!"), then her commanding "chir-RUP!" lifts every head to her at once (except the older brother's) before all settle into the still.

**When the still catches a peak moment** (the sneeze in "Fluff factory"), build the clip so that moment lands exactly on the still: start from a clean, calm scene, then let everything reach its place in the still at that instant.

Keep the camera still: no zooms or pans, so it reads like the illustration coming to life.

## Motion

- Move her with the same transforms as the still (feet position, body lean, head counter-rotation), changed per frame.
- **Walking:** alternate which foot is lifted on each step, with a small 3–4 px bob. Tiptoeing is about 4 steps a second; scurrying is about 7. Ease the start and stop of a scurry (smoothstep).
- **Effort:** a quick lean back of about 10° and return reads as a tug.
- **Sleeping:** breathe by scaling her body about 1.2% up and down around her feet (period about 1.7 s). Fade the "z z Z" in one by one, each drifting up and left about 30 px, and hide them when she is disturbed.
- **Dream bubbles:** pop the three trail circles in one by one, nearest her head first, then scale the bubble open from its centre with a gentle overshoot (back-out 0.9; a stronger overshoot pushes it off the frame). The dream's contents scale with it, clipped to the ellipse.
- **Dream echo:** what happens in the dream shows in her real body in small ways, such as her folded wing twitching on each of the eagle's wingbeats or her beak parting for the cry.
- **Puffing up:** scale her body (not her head) about 10% wider and 5% taller around her feet, push her stray feathers outward and lift her crest about 14°.
- **Shaking:** rock her around her feet about ±7° at 6 shakes a second with a small side-to-side sway, eye shut, with the shaking motif (the two ghost copies and the shake arcs) on only while she shakes.
- **Loose feathers:** each one leaves from behind her outline toward its place (about half a second, growing from 55% to full size), then drifts slowly down with a gentle sway (about 11–18 px/s) on a path that passes through its place in the still at the key moment. Ones that end up lying somewhere fall there and lie still. Keep them out of the caption area.
- **Sneezing:** "ah..." (head tips back about 12°, eye squints, beak opens a little, crest lifts), a bigger "...ah..." (about 18°), then the jerk forward and down in about 0.07 s with the chevron eye, the open beak, the burst popping in with a small overshoot, a fading shudder (±4°) and nearby fluff pushed away. Hold about 0.9 s, then recover and blink.
- **Rain on a window:** slide the still's own rain streaks along their slant (about 560 px/s), wrapping inside the window, and set the offset to zero on the last frame so it matches the still.
- **Tears:** a drop wells up at the eye (growing from nothing over about 0.35 s), rolls down the cheek and fades as it drops away. A second one rolls only to its place in the still and stays.
- **A heart appearing:** it starts just above the characters at about 12% size and grows as it floats up to its place (about 1 s), with a small overshoot. It beats in "ba-dum" pairs (about 13% then 9% bigger, 0.25 s apart), each pair softer, settling to its still size.
- **Faces softening:** move a worried brow (front end lifted) and a small downturned mouth back to the still's expression over about a second, after the comfort lands.
- **Wobble:** a damped sway around her feet (12° × e^(−3t) × sin(4πt)) with her feet stepping a few pixels and re-gripping.
- **Looking while leaning:** keep her body lean plus her head turn constant (in "Senior reviewer", `L + H = -7`) so her face stays on the target as she leans in step by step.
- **Opening a beak:** add a hidden lower beak and a dark mouth; to open it, rotate the lower beak down and the upper beak slightly up.
- **Leaving a trail:** footprints appear only behind her as she passes, never ahead of her.
- **Stretchy things:** a noodle, string or ribbon sags while held between her and the object, then zips into her beak along its own curve, straightening as it shortens.
- **People:** they react late and small, for example a head dipping about 10° toward the scene of the crime and a "?" (Space Grotesk 700, #262b40) fading in above their head.
- **The "Huh?" gag (recurring):** the person stays busy and unaware while she gets up to mischief, and notices just before she finishes, while the evidence is still visible (in "Chief inspector", while one small piece of paper is still in her beak). After the "Huh?", she finishes the job right in front of them (there, she gulps the last piece). Their head turns toward her, their brow lifts, a "?" pops in above their head and the approved "Huh?" sound plays, all together. Then the caption fades in. Use this as a recurring gag in the series' animations whenever a person is in the scene: it is the punchline of "Snack burglar" and "Chief inspector". Keep the timing late, just before the last beat of her action, and keep the reaction small.

- **Rearing up (head-on, from "Pure dinosaur"):** calm head-on means wings folded (the raised wings flipped down and narrowed about each shoulder so only their edges show at her sides), head raised about 110 px to sit on top of her body, a slightly sleeker body, a lower crest and only the upper beak. To rear up, swing the wings up into the heart, puff the body, drop the head low and part the beak in a hiss, then open it wide for the shriek with the lines and burst popping in (overshoot) and a small head buzz (about ±3 px).
- **Shadow swell:** her ordinary wall shadow (her side-view drawing as a flat silhouette in the shadow tone, clipped to the wall) grows and crossfades into the T. rex silhouette while she rears, and shrinks back when she stands down.
- **People walking (from "Kitchen timer"):** swing the legs ±12–13° around the hips on a sine stride (about one stride a second), tilt the forward foot, swing the free arm opposite the near leg, and bob the body about 3 px. Mirror the person (`scale(-1 1)` about their feet) to walk out the other way. When they must hit the still's pose, keep a steady pace through that moment and blend the legs to the still's exact angles within about ±0.25 s.
- **Eating from a plate:** lean her body about 40° and push the head down and forward with it bowed about 60°, so the beak reaches the food; a dip is about 0.12 s down and 0.2 s up.
- **Tiptoeing along a rail (from "Stealth master"):** small steps (about 12 px, 0.25 s each), feet alternating; hide the lifted foot's toe curl over the rail while it's up. Her hood ties or other loose accessories flutter (about ±9°, 3 Hz) while she walks and settle after.
- **Peeking without turning (from "Stealth master"):** when she pretends not to look, keep her head still and slide only the eye dot to the back of her eye (about 20 units in her own frame) and hold it; snap it front in about 0.07 s with a tiny "tik". A quick flick back and forth reads as a guilty glance, a slow slide (0.35 s) and a hold as a sneaky peek.
- **The tell:** a part she can't control gives her away: her tail wagging (±10°, 3 Hz, three wags) behind whatever hides her.
- **A person waving:** swing the forearm about the elbow at about 2.2 strokes a second, mostly outward (`A × (0.375 + 0.625 sin)`) so the hand never crosses their face, with the hand turning with it. Vary the size to tell the story (12° friendly, 6° lazy, 18° big with a 3° lean in), and let it die away when they give up.
- **Riding on a person's head (from "Living hat"):** draw her inside the person's head group and counter-rotate her by the head's tilt, so she stays upright while the head moves. Then add her own reactions on top: a damped wobble around her feet when the head jolts (about ±7°), tipping forward and sliding toward the forehead when the head dips, and small steps back to the top.
- **Turning a page (from "Living hat"):** a page of the open book lifts off the page facing the reader, narrows to an edge mid-turn (its width follows |cos(πf)|), rises a little, and lands on the other half behind the cover. Draw it between the facing page and the other half, so it covers the facing page first and slips behind the cover at the end. Keep its printed lines on it while it's on the reader's side. Sound: a papery flutter whose band sweeps up and back, plus a soft flap.
- **Reaching behind the head (from "Living hat"):** to touch a bird on top of a person's head without crossing their face, bring the far arm behind the torso, then up with the elbow out past the back of their hair. Draw the arm behind everything and only the hand in front of the bird. Track the target through every transform, so the hand stays on her as she moves. For scritches, show the back of the hand with three fingertips wiggling (about 6 Hz) and let her bow her head about 24° into it. Aaron rejected pats on her back.
- **Pecking (from "Crumb detective"):** tip her whole body down (lean +14°, head +16°, crouch lower), beak opening and closing over the dip; the food vanishes at the bottom in a small puff (seven dust specks flying out and fading over 0.4 s). Sound: a tiny "tik" of beak on the floor, then a dry crunch.
- **A magnifying glass (from "Crumb detective"):** have the lens magnify the floor group under it, so everything passing under the glass shows larger, and let her wing tip follow its handle. Keep loose crumbs from changing shape between frames: pick the hidden ones by a fixed position and give each moving crumb its own random seed.
- **Hopping in and out of a container (from "Fluffy potato"):** an arc about 90 px high over 0.45 s, feet tucked mid-air, drawn between the container's back and front layers while inside and in front of the container once clear of the rim. Blend her between the fluffed and normal shapes number by number (`PUFF`), and swing a tail that rests across a pile back to about 40° while she stands, so it never pokes through the surface.
- **Flock calls (from "Flock leader"):** the caller lifts their head (pecking stops), opens their mouth (a dark ellipse on a human head, or her open beak) for about 0.28 s, and two small pale sound arcs fade in and out in front of the mouth. The one answering lifts their head about 0.15 s before calling back. When she lifts her head under a thought bubble, move the trail circles with her head (the nearest one fully, the others 60% and 25%) so they never cover her face.
- **A hand from off-frame:** when only part of a person is needed (an intruder), slide their hand and sleeve in from the frame edge, seen from the back of the hand with the thumb on top, at about 1.5× the size you'd first guess so it reads clearly. Yank it back out on the punchline. Use the same hand (`hand()` in `scripts/anim5/ascene.py`; `HAND` in `scripts/gen15/scene.py`) for any person's reaching or hanging hand, scaled to them (0.62 for the girl at scale 1.3) and turned along the forearm: a home-made mitten with a raised thumb looked odd ("Fluffy potato").

General lessons from "Clean freak" (apply them to every animation):

- **Eyes tell who knows.** A person's open eye in profile reads as looking at whatever is in front of them, so anyone who must stay unaware can't keep an open eye aimed at her. Close their eyes (a sip, a blink, a laugh) or lower them to their own business (an upper lid over the top of the eye, looking down at a mug, plate, book or phone), and let them look up only when the story says they notice. Check every bystander's gaze in the key frames, not only the bird's.
- **Give the notice a cause.** The "Huh?" lands best when something she does sets it off: her own sound or move (a proud "chirp!" that gives her away) makes the person look up, rather than the person looking up on their own. Leave about 0.15 s between the cause and the head turn, and about 0.4 s more to the "?".
- **She announces she's done.** When she finishes a job she is proud of, pop up tall, then a proud "chir-RUP!" (beak open with a dark mouth and a small pink tongue, a crest flick) and only then the sparkles with their "ting!". Make the open beak big enough to read at full frame: upper beak about 20° up, lower about 30° down.
- **Keep her in one piece.** Never stretch a neck or slide the head away from the body to reach something: it reads as a wing or a broken bird. Her head stays on her shoulders; she reaches by tipping her whole body (lean about 40–55°, head bowed a further 50° or so) and by moving her feet (a small hop over, a shuffle between targets, a hop home). When her beak has to follow a path (wiping, pecking along, nibbling down a noodle), solve the pose per frame: search lean, head turn and a feet shift for the pose that puts the beak on the target, preferring the base pose, and give any tiny remainder to a head nudge (`wipe_pose()` in `scripts/anim11/frames.py`).
- **Beak wiping (from "Clean freak"):** body tipped down, head bowed so the side of the beak meets the surface, the head swinging side to side along the streak (about 0.45 s along, a short beat at the end), with the shake motif's pale ghost head and swish arcs during each swing. The streak is drawn out behind the beak as it goes, never ahead of it.
- **A little life in the background.** A small ambient motion outside a window (a butterfly, a bird, a falling leaf) makes the room feel real without stealing the scene. Splice it into the room's drawing inside the window's clip, before the glass glare and the frame, so it passes behind them; keep it small (about 60 px), on a loopy path of summed sines, and gone before the still so the still stays unchanged. The butterfly: two mirrored wing pairs (#f2b632 upper with a pale spot, #c9673f lower), a dark body and antennae, flapping by scaling the wings' width 0.2–1.0 at about 4.5 flaps a second.
- **Reuse the still's own code.** Execute the still's script in segments (room, people, table, props) and redraw only what moves from per-frame settings. Then two checks guard the match: `build(STILL)` against the still's render (0 pixels different), and the timeline returning exactly `STILL` at the still's moment.

## How to render

1. Turn the still's scene script into one that reads its pose values (positions, angles, what's visible) from parameters. Add a timeline function that maps time to those values.
2. Before the full render, draw 4–5 key frames at the busiest moments and look at them, and fix any collisions (for example her head running into the vase).
3. Render with Playwright: load the artboard page once, then for each frame swap in the SVG and set the caption's opacity. Screenshot each frame as a JPEG (quality 92) and pipe it straight into ffmpeg (`-f image2pipe -c:v mjpeg`). Write to a temporary `.mp4`, and rename it only when ffmpeg succeeds.
4. Pull a few frames from the finished file to check it.

## Sound

Sounds are synthesized in Python (numpy/scipy), because sound-effect downloads and text-to-speech voices aren't available here. You can't listen to them, so check the timing with a spectrogram and the levels by measuring each sound's peak and RMS. Then ask the person to listen. Add the track with `-c:v copy`, so the picture isn't re-encoded. Offer to drop in a recording the person makes, especially for voices.

The approved sounds from "Snack burglar":

- **Tippy taps (her footsteps):** one tap per step, in time with the lifted foot.
  - Each tap is a single, short, dry "tok": high-passed noise (4th-order high-pass at about 1100 Hz, decay about 2100/s) plus a faint ring at about 1.3–1.7 kHz (decay about 750/s).
  - Alternate the pitch slightly for left and right feet.
  - Never use two hits per step or a low wooden knock, because they sound like horse hooves.
  - Keep the taps low and woody rather than bright and tinny.
- **Slurp:** wet noise through a resonance that rises from about 350 Hz to about 2.5 kHz, with a speeding-up gurgle wobble, ending in a little rising pop.
- **Tug:** a soft stretchy squeak (a sine rising and falling around 900–1400 Hz).
- **"Huh?" (a person noticing):** a breathy "h" (noise shaped by the vowel's formants) into a short "uh" vowel (formants about 640, 1190 and 2390 Hz). The pitch rises from about 120 to 210 Hz, so it sounds like a question. Time it with the "?".
- **Mix:** the voice and the slurp are the loudest (RMS about 0.1–0.2). The taps are crisp but light, with a high peak but low RMS. The final peak is about 0.89.

The approved sounds from "Chief inspector" (recipes in `scripts/anim7/audio.py`):

- **Pen scratching (someone writing):** noise band-passed to 2.5–6.5 kHz, pulsing at about 7 Hz, only while a mark is being drawn. Keep it light (RMS about 0.015).
- **Paper rip:** 0.22 s of noise with random crackle, through a band-pass that rises from about 0.9–4 kHz to 2.4–8 kHz.
- **Nibbles (chewing paper):** 35 ms crisp crunches (noise band-passed to 1.8–7 kHz, fast decay, a little crackle, a faint 2.2–3 kHz ring), about 6 a second with slight timing jitter. Use a louder snip when a shred drops.
- **Gulp:** one last crunch, then a 0.12 s sine falling from about 520 to 260 Hz.
- **Mix:** "Huh?" is the loudest (RMS about 0.25), the rip next (about 0.11), the nibbles and pen light. The final peak is about 0.89.

The approved sounds from "Mighty dreams" (recipes in `scripts/anim1/audio.py`):

- **Sleeping room tone:** noise low-passed at 180 Hz (RMS about 0.005), with soft breathing: noise band-passed to 500–2200 Hz, swelling on each inhale.
- **Bloops (bubble circles popping):** 90 ms sines gliding up, from about 320→720 Hz to 500→1000 Hz, one per circle. The bubble opening is an airy puff (0.45 s of noise band-passed to 300–2400 Hz) with a low 200→420 Hz bloop.
- **Whooshes (wings, swoops):** noise through a band that rises and falls. A swoop is 0.75 s with the low edge at 250→900 Hz; a wingbeat is 0.32 s at 180→650 Hz.
- **Peep (her tiny chirp):** a 0.16 s chirp rising from about 2.7 to 3.6 kHz and dipping to about 3.3 kHz, with a light 38 Hz vibrato and weak 2nd and 3rd harmonics. When it is the punchline, it is the loudest sound (RMS about 0.35).
- **Chair creak:** 0.5 s of noise band-passed to 250–900 Hz, pulsing at 22 Hz. A settle is a soft 0.35 s airy fluff.
- **Mix:** a 0.3 s fade-in and a 0.8 s fade-out, with a final peak of about 0.89.

The approved sounds from "Fluff factory" (recipes in `scripts/anim9/audio.py`):

- **Feather rustle:** band-passed noise plus sparse crackle. The puff-up is 1.5–6 kHz, swelling. The shake is a fast "brrrt": 0.7–5.5 kHz pulsing at 12 Hz (two pulses per shake), over 150–600 Hz flaps on the same pulse.
- **Drift shimmer:** a very light 4–9 kHz airy noise while fluff floats (RMS about 0.006).
- **Questioning chirp:** the peep recipe, short (0.12 s) and rising 2.6→3.5 kHz, after a tiny 50 ms "pff" when something lands on her.
- **"Ah... ah...":** breathy 1.2–5 kHz noise with a squeaky voiced edge rising 1.5→2.1 kHz, then louder and higher (1.6→2.5 kHz).
- **ACHOO!:** a 40 ms "tch" (3–9 kHz), then a 0.26 s squeaky "oo" falling from 2.7 to 1.7 kHz (2nd and 3rd harmonics, 30 Hz vibrato) with a decaying puff of air. It's the loudest sound (RMS about 0.3).
- **Sniffs:** two 90 ms puffs of 1.8–6 kHz noise. A sunny day's room tone is noise low-passed at 300 Hz with two very faint far-off bird chirps.
- **Mix:** the ACHOO is loudest, the "ah"s next (about 0.08), then the chirps and the shake (about 0.06). There's a 0.3 s fade-in and a 0.8 s fade-out, and the final peak is about 0.89.

The approved sounds from "Senior reviewer" (recipes in `scripts/anim2/audio.py`):

- **Keyboard clacks (someone typing):** 35 ms each, about 11 a second with jitter: noise high-passed at 1.8 kHz (decay 1600/s), a soft 350–1200 Hz plastic body (decay 260/s) and a faint 1.1–1.5 kHz ring. Keep them light (peak about 0.35, RMS about 0.01), with the forearm dipping about 1.2° on each keystroke.
- **"hm" (her disapproval):** the peep pitched down into two short falling notes, 70 ms around 2.35 kHz, then 90 ms falling from about 2.2 to 1.8 kHz, with a small nod and a slightly open beak.
- **"peep!" (her verdict):** the peep recipe, brighter (0.15 s from 2.9 kHz, rising about 1 kHz, 30 Hz vibrato), with a beak jab and the crest swinging up about 16°. The loudest sound (RMS about 0.5); "Huh?" next (about 0.28).

The approved sounds from "Total bliss" (recipes in `scripts/anim3/audio.py`):

- **Scritches (fingers scratching feathers):** noise band-passed to 2.5–7 kHz plus half as much 0.9–2.5 kHz, shaped by |sin|³ of the hand's circling (one stroke per half turn), only while the hand scratches. Keep it light (RMS about 0.03).
- **Contented chirr:** a soft, low trill: a tone gliding from about 2.1 to 1.7 kHz with a 26 Hz flutter, 0.35–0.45 s.
- **Heart bloops:** the bubble bloop, quieter (90 ms sines gliding up, from 380→760 Hz to 580→1100 Hz, one per heart).
- **Head bump (nudging a hand):** a 0.11 s feathery "fmp" (150–700 Hz noise, sine-squared envelope) with a quick 2–6 kHz rustle.
- **Beak grind (perfect contentment):** tiny 4 ms scrapes band-passed to 2.5–8 kHz, about 24 a second with timing jitter, swelling in soft bursts at 0.9 Hz (RMS about 0.04).
- **Mix:** the questioning chirp is loudest (RMS about 0.45), then the peeps and chirrs, then the bumps and bloops, with the scritches and grind underneath. The final peak is about 0.89.

The approved sounds from "Big heart" (recipes in `scripts/anim4/audio.py`):

- **Rain on the window:** noise band-passed to 900–6000 Hz with a slow swell, a 280 Hz low-passed wash, and about 22 drops a second (12 ms high-passed clicks with a faint 2.5–4.2 kHz ring). A quiet bed (RMS about 0.02).
- **Sniffles:** 0.16–0.2 s nasal inhales, noise band-passed to 900–4200 Hz plus a little 300–900 Hz.
- **Coo (her contented chirr):** 0.3–0.4 s, gliding 1.7 → 2.1 → 1.7 kHz with a 7 Hz vibrato, 2nd and 3rd harmonics and a 24 Hz amplitude trill (RMS about 0.16).
- **Heart appearing:** the bloop (300 → 680 Hz) and a warm two-note chime, sines at 880 and 1318.5 Hz, 0.18 s apart, decaying over about 1.5 s.
- **Heartbeat:** a 0.22 s thump per beat, a sine falling 62 → 44 Hz with 2nd and 3rd harmonics so small speakers carry it, and a soft low click; loudness follows the heart's pulse. It's the loudest sound.
- **Mix:** heartbeat and chirp loudest, the coo next, sniffles and chime softer, rain under everything. 0.3 s fade-in, 0.8 s fade-out, final peak about 0.89.

The approved sounds from "Pure dinosaur" (recipes in `scripts/anim5/audio.py`):

- **SKREEE! (her shriek):** 1.15 s. A tone rising from 2.5 to 3.2 kHz and sagging slightly, with harmonics 2 to 4, a 23 Hz vibrato and a slow random pitch drift, gated by an 85 Hz square buzz pulsing at 7 Hz (scratchy), plus 2–7 kHz grit. It's the loudest sound (RMS about 0.23).
- **Hiss:** about 1 s of 2.5–9 kHz noise with some 1.2–3 kHz, rising (RMS about 0.1).
- **Sleeve rustle:** noise band-passed to 300–2500 Hz, swelling in and out (RMS about 0.03). A quick whoosh (0.35 s, band low edge 400→1500 Hz) when the hand yanks back.
- **Mix:** the SKREEE! is loudest, then the hiss and the fluff, with a 0.3 s fade-in, a 0.8 s fade-out and a final peak of 0.89.

The approved sounds from "Kitchen timer" (recipes in `scripts/anim10/audio.py`):

- **WHEEEP?! (her contact call):** 0.84 s. A "whee" rising 2.3→3.3 kHz (0.5 s), a tiny break, then a sharp "EEP?" at 3.7 kHz (0.34 s) that sags and lifts at the end like a question; harmonics 2–4, 24 Hz vibrato, a slow random pitch drift and 2–7 kHz grit. The loudest sound (RMS about 0.44).
- **Clock ticks:** 50 ms each: a click high-passed at 1.5 kHz (4th order, fast decay), a 500–1400 Hz body and a faint ring alternating 3.3 and 2.7 kHz (tick, tock). Let them grow louder as tension builds.
- **Footsteps (a person walking):** soft soles on wood, 90 ms: noise low-passed at 380 Hz with a light 1.2–4 kHz scuff, one per half stride, in step with the legs. Keep them light (RMS about 0.01).
- **Seed crunches (eating millet):** the nibble recipe, 30 ms, two per dip.
- **Mix:** the WHEEEP well above everything (peeps about 0.17, ticks peak about 0.7), 0.3 s fade-in, 0.8 s fade-out, final peak 0.89.

The approved sounds from "Clean freak" (recipes in `scripts/anim11/audio.py`):

- **Chirp! (her proud verdict, "chir-RUP!"):** the "peep!" recipe (0.15 s from 2.9 kHz, rising about 1 kHz, 30 Hz vibrato), then a shorter, higher note (0.1 s from 3.3 kHz, rising 0.5 kHz) at 70%. The loudest sound (RMS about 0.45).
- **Ting! (sparkles appearing):** a small bell, 0.9 s: 2637 Hz with partials at 5274 and 7240 Hz, slow decays, a 3 ms attack. RMS about 0.19.
- **Fwip (beak wiped on a surface):** 0.3 s of noise through a band that rises to about 3.3 kHz and falls again, with a faint 1.5–2 kHz squeak in the middle. One per swipe, a little louder each time (RMS about 0.1).
- **Fork clink (on a plate):** 0.25 s: sines at 3150, 4720 and 6900 Hz with fast decays, plus a 3–9 kHz click. Each time the fork touches down.
- **Tea sip:** 0.3–0.4 s of noise with a 14–24 Hz wobble through a band rising from about 500 Hz to 1.8 kHz, then a quiet "ahh" breath (400–2500 Hz noise). Light (RMS about 0.02).
- **Toe taps (a hop landing):** 30 ms of 1.5–5 kHz noise with a faint 900 Hz knock, two per landing, very light.
- **Mix:** the chirps loudest, then "Huh?" (about 0.21) and the tings, the fwips and clinks crisp, the sips and taps light, the room tone underneath. 0.3 s fade-in, 0.8 s fade-out, final peak 0.89.

The approved sounds from "Stealth master" (recipes in `scripts/anim12/audio.py`):

- **Wave swish (a hand waving):** sound libraries score a wave with a small, airy cloth whoosh. 0.17 s of noise through a band (700–3000 Hz down stroke, 900–3600 Hz up stroke) that sweeps up about 30% and back, sine-squared envelope, centred on the hand's fastest moment, one per stroke. Loudness follows the size of the wave, so a lazy wave is silent. Light (RMS about 0.05).
- **"Hmm" (a person giving up, disappointed):** a closed-mouth hum, 0.62 s, after a 70 ms breathy "h". Additive: harmonics of a pitch lifting from 168 to about 178 Hz, then falling to about 116 Hz, weighted by a nasal murmur (strong peak at 250 Hz, weak ones at 1000 and 2200 Hz), low-passed at 1.8 kHz. The loudest sound (RMS about 0.32). This additive formant voice (`voice()` in `audio.py`) is the base for any short wordless vocal sound.
- **Tik (her eye snapping front):** 40 ms: a 2.9 kHz sine decaying at 180/s plus a click high-passed at 3 kHz.
- **Tail swishes:** 0.13 s rustles of 1.2–5.5 kHz noise, one per half wag.
- **Also used:** the tippy taps, the head-bump "fmp" (her face meeting the wall) and a 0.18 s feather ruffle (1.5–6 kHz) for a startle. Mix: the "Hmm" loudest, then the taps, then the swishes and tiks; 0.3 s fade-in, 0.8 s fade-out, final peak 0.89.

The approved sounds from "Crumb detective" (recipes in `scripts/anim14/audio.py`):

- **Muffled fork clinks (heard from under the table):** the "Clean freak" clink, low-passed at 5 kHz.
- **Tik (beak on the floor):** 40 ms: a 2.4 kHz sine decaying at 180/s plus a 2.5–8 kHz click.
- **Crunch (eating a crumb):** 0.16 s of nine dry crackles (12 ms bursts of 1.8–7 kHz noise), right after the tik.
- **Pat (a crumb landing):** 60 ms of 400–2500 Hz noise plus a 520 Hz thud; a quieter one on the bounce.
- **"prrp?" (curious):** the peep recipe, 0.22 s from 2.5 kHz rising 0.9 kHz, with a 38 Hz trill.
- **Mix:** the "prrp?" and the closing chirr loudest, the clinks, tiks and crunches crisp, the taps light. 0.3 s fade-in, 0.8 s fade-out, final peak 0.89.

The approved sounds from "Fluffy potato" (recipes in `scripts/anim15/audio.py`):

- **Sizzle (a pan frying):** a hiss of 2.5–9 kHz noise swelling gently at 0.37 Hz plus about 900 tiny 1–4 ms crackles (1.8–9 kHz); a quiet bed. A short spit of it when something is taken from the pan.
- **Humming (a person, eyes shut):** a ten-note tune in the closed-mouth `voice()` from "Stealth master" (nasal murmur at 300 Hz), low-passed at 2.5 kHz, RMS about 0.12.
- **"Huh?" for the girl:** the approved recipe pitched up (190 → 310 Hz, formants 700, 1250, 2600 Hz).
- **Landing in potatoes:** the head-bump "fmp" plus a low 170–210 Hz knock of potatoes shifting. Also used: feather ruffles, wing whooshes, tippy taps, the "tik", crunches, a gulp and chirrs.

The approved sounds from "Flock leader" (recipes in `scripts/anim16/audio.py`):

- **Chip peck (pecking wood chips):** a woody "tik" (1.9 kHz sine decaying at 160/s plus a click high-passed at 2.2 kHz), then a 0.16 s rustle of seven 12 ms crackles (0.9–5 kHz). Chips landing: 20 ms ticks.
- **Flock contact whistle ("wee-oo"):** 0.34 s; the pitch rises about 32% and falls back below the start, 28 Hz vibrato, 2nd and 3rd harmonics. Pitched for each person: the man 1.55 kHz, the mother 2.15, the boy 2.4 (0.24 s), the girl 2.65. Softer than her peeps (she's the star).
- **Garden birds (an outdoor dream):** very quiet 90 ms chirps at 3.8–4.7 kHz, often in pairs. Soft 1.5–6 kHz grass pecks for a flock.
- **Also used:** the bubble bloops and puff, the "peep!", the "chir-RUP!", a feathery rustle when many heads lift, and the contented chirr. Mix: the "chir-RUP!" loudest, then her peeps, then the whistles; 0.3 s fade-in, 0.8 s fade-out, final peak 0.89.

**Rendering without Python Playwright** (cloud sessions): `anim12/dump.py` writes each frame's SVG and caption opacity to a JSON-lines file, and `anim12/film.js` renders it with Node Playwright and pipes the JPEGs into ffmpeg. The same split works for any animation.

## Re-staging an animation in a redrawn scene

When a canonical image is redrawn in a new setting (as "Mighty dreams (revisited)" redrew image #1), reuse the original animation rather than making a new one: copy its scripts folder (`anim1` became `anim8`), swap `still_inner.svg` for the new still, cut the room from it, and wrap the animated dream and bird groups in the new still's placement transforms. Keep the timeline and the sound unchanged, and move the trail circles, z's and caption to their places in the new still. Check that `build()` with no settings reproduces the new still before rendering.
