# SLK-27: co-op, party and save notes for story

Tunde Choi, technical director. Last edit 2026-05-29. Status: agreed with engineering, except where marked OPEN.

Short version of what the engine will and won't do, so story can plan on it. Ask me for the long version if you enjoy that sort of thing.

## Party

- The field party is three bodies on one rope: the lead and two companions. The rope solver, the climbing and the AI spacing are all built for three. There is no two-body rope and no solo state.
- This holds from the moment the opening ends (about 40 minutes into chapter 1) until the ending cinematic starts in chapter 5. Camp scenes can have anyone in them.
- The player picks the two at camp from whoever is with the crew. If story takes somebody away in the field, a replacement walks up from camp at the next rest stone. That works as long as there is a replacement.
- The dog: a quadruped can't carry the line, so it can follow the party but can't be one of the three.

## Drop-in co-op

- The second player joins as one of the two companions on the rope. Their choice which. They can swap to the other at any rest stone.
- They can come and go at any time outside a conversation.
- They get everything that belongs to that companion: the body, the kit, the cord at the belt with its knots, and the companion's own journal page (goal, worries, what they think of everybody). Players in test loved the journal page. It's the thing that made them feel like a person and not a spare gun.
- If the companion being played leaves the party and there is nobody to swap to, the guest is dropped to the lobby. In *Undertow* this was our number one co-op complaint. We are not shipping it again.
- Story state belongs to the host's save. The guest takes home cosmetics and a chapter marker.
- OPEN: who chooses in conversations. The system can take input from host, guest or both. We need a ruling from design.
- OPEN: whether a guest can make or be given a promise. Same.

## Story state

- 48 persistent story states per save. A state can hold up to eight values, so a promise is one state, not five.
- **Any one scene may test at most three persistent states.** This is QA's rule and I back it. *Undertow* had a campfire scene that tested nine and we were still finding holes in it after launch. Epilogue vignettes count as separate scenes.
- Tests can read: a state's value, the day, the chapter, where a person or object is, who is in the party, whether something was said. They can't read tone, intent or how the player feels about it. I know. I've been asked.
- A derived count ("how many cut knots") is one state if we keep it as a running counter.

## Saving

- One rolling autosave and three manual slots. We can hold the autosave across a scene if story wants a choice to settle, up to about ten minutes. We can't stop people reloading a manual save and we shouldn't try.

## Things people keep asking

- Yes, a companion can be hurt and recover. Cheap.
- Yes, a promise can have a day on it. The day clock is already in.
- No, we can't generate dialogue on the fly. Everything spoken is recorded.
