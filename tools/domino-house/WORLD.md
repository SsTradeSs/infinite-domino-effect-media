# The Domino House: world bible (Wave 4)

One page, so all 10 Wave 4 episodes look like one series. Every Blender shot follows it.
Script: `domino_house.py`. Episodes: `episodes.json`. Plan: DEV-8 and the Hub's "Book promo videos with the Domino pipeline" doc.

## The idea
The book's household, living through real money events. A cutaway of their kitchen at night,
seen like a dollhouse with the front wall removed. Every cost is a real object, and every cost is a domino.
The camera follows one domino falling into the next, so the viewer sees the chain the book describes.
The last domino is always the book.

## 3D storytelling (Sam's rule, Dec 16)
The narration builds the world. **Every development the voice mentions happens on screen, in the 3D set, on its words.**
Nothing is only said. Each episode lists its developments in `episodes.json` under `story`, one per phrase, with the exact
words it shows (`say`); `storycheck.py` fails an episode if any word of the narration has no development.
Actions in `domino_house.py`: `drop_in` (a cost is set down as it is named), `warn` (owed costs glow amber),
`print_labels` (hidden costs print onto their dominoes), `stamp` (v9: the hidden costs are stamped on in rust ink on "prints", the domino jolts, all flash together on "costs"), `move_away` (the first home slides away, its light goes out),
`notebook` (Sam's notebook with the book's math), `book_glow`, and `beat` (a development built elsewhere: letter, chain,
cover, or the compose end card). New episodes add new actions here rather than leaving a line undramatized.
Pilot 1 example: "Car payment." the CAR PAYMENT domino drops onto the table; "But nobody prints what it really costs."
GROCERIES, NIGHT OUT, SAVINGS and FIRST HOME print onto blank dominoes; "uses up tomorrow" the model house slides away
down the table and its window goes dark.

## Cast
- **Marcus and Tia**: never miss a bill, but pay for it in ways no statement shows (Ch 19).
- **Ashley and Mike**: start every month $1,278.50 behind (Ch 7, Ch 15).
- Both households are hypothetical examples from the book. Say "an example from the book" in every episode that uses them.
- Pilots keep people off-screen (pulled-back chairs, a mug, a paystub). If people appear later, they are flat 2D
  editorial figures with 2.5D depth (Sam's preference), never realistic AI humans.

## Rooms and set
- **Kitchen (built):** cutaway room 5.2 x 4.0 x 2.7 m, dark cut faces on the floor slab and ceiling, wood floor,
  warm putty walls, baseboard. Kitchen table 1.9 x 1.0 m in the center, two chairs pulled back.
- **Window:** back wall, left, a real opening with rust curtains: outside, a snowy night street (navy sky, a neighbour's dark house with two lit windows). The only cold light in the room.
- **Kitchen (v6, Dec 17):** sage cabinets and a wood counter on the right of the back wall (kettle, jar, fruit bowl), a fridge with notes, a clock, a thermostat and a calendar, a rug under the table, plaster walls with texture. The room should never read as a toy box.
- **Dominoes (v6):** 0.14 x 0.22 m faces, 0.19 m apart. Each one is pushed on its word, falls under gravity and rests on the next (about 45 deg); when the book goes down the whole chain collapses flat, like a real one. Labels are as big as the face allows. Red edge glow stays soft (peak 2.5) so it never glares on the book.
- **Model house (v6):** gable roof, chimney, lawn base, two warm windows and a door facing the front. In `move_away` it slides sideways across the `house` shot and its windows go dark.
- **Pendant lamp:** over the table, warm 2700 K pool of light. The table is always the brightest place.
- **Thermostat:** back wall, right. A cost that lives on the wall (heating episodes).
- **Next rooms (not built yet):** front door with mail slot (letters arrive), TV through a doorway (news events).

## Props (every cost is an object)
Envelope stamped "OPEN IMMEDIATELY", stack of bills, credit card, paystub ("NET PAY"), mug, grocery bag,
model house ("a first home"), the book. Real-world events come in as physical props: a newspaper on the table,
the TV in the next room, a letter through the door, each with its source shown on screen in compose.

## Dominoes
- Ivory, bevelled, 10 x 3.5 x 20 cm at table scale, charcoal pips and a divider on the face that looks back up the chain.
- The cost's name is printed on the top half of that face in Inter Bold caps (CAR PAYMENT, INSURANCE, GROCERIES...).
- When a domino falls, its top edge lights **red** (money lost). The chain runs left to right along the table.
- The book stands at the end of the chain, is hit, slides forward and lands flat, cover up, under a **blue** light.

## Palette and color meanings (same as the 2D series)
| Use | Color |
|---|---|
| Money lost | red `#D9140D` (falling domino edges) |
| The way out | green (not used in pilot 1) |
| Warning | amber |
| Insight, the book | blue `#407AFF` (light on the book) |
| Cover accent, stamps | rust `#9E3314` |
| Paper, dominoes | ivory `#EDE6D1`, cream `#DBCCAD` |
| Night outside | deep blue `#0D1A42` |

## Camera rules
- Portrait 1080 x 1920, 30 fps (rendered every 2nd frame, smoothed to 30 fps in compose, like RYC).
- Six shot types (`house` added Dec 16; v6: from the front, the book in the foreground and the house sliding across the frame behind it): `letter` (close on the table prop that opens the episode), `row` (low along the standing chain,
  reading the names), `follow` (travels with the falling chain; v6: three-quarter from behind and above so the labels face the camera), `wide` (the whole cutaway: warm lamp vs cold window),
  `book` (top-down on the book as the last domino).
- A new shot is a hard cut. Inside a shot the camera only creeps in (10%) or travels with the chain. No spins, no orbit.
- Shallow depth of field (f/2.8) focused on the subject of the line being said.
- Every shot must show what the number means for the household. A shot that only decorates is cut.

## Captions and overlays (compose step, not Blender)
Word-by-word captions and on-screen sources are added in compose, inside the safe zone:
y 270-1370, nothing below y 1500, nothing in the right 120 px below y 1300. Real statistics always carry a source.
