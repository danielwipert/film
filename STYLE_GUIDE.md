# Non-fiction prose style guide

Dec 22, 2026 · @Dan

The aim is prose with the narrative flow and intellectual range of The New Yorker and the analytical rigor of the Financial Times.

## Site rules for film reviews

These apply to every review on film.danielwipert.com, whether Dan writes it or Claude drafts it. If a site rule and the rest of this guide disagree, the site rule wins.

**Mode:** Review.

### Structure

- **Headers stay.** Use about one per 200 words, so five or six for a 1,000-word review. Each header is a chapter of one argument, not a fresh topic.
- **Open on the review's strongest element (Dan, Dec 23).** Each review has its own character, so pick the opening that makes Dan's case most strongly for that film. It might be a scene, a film-theory idea, the director's past, a personal memory, a sharp claim or a striking fact. Don't default to a scene, and don't open two neighboring reviews (by rank) the same way. Never move material to the top just to fill a formula. This replaces the old "open on a telling detail from the film" rule, and the site rule wins over the Review row of the mode table.
- **Close the loop.** The last paragraph returns to whatever the review opened on and gives the verdict.
- **The balance matches the score.** A 75 reads mostly as praise with a clear limit.
- **Plot carries judgment.** Put the description and the verdict together.
- **The rating goes on the last line:** `Current Rating: 73/100`.

### Sentences

- **Long sentences are fine. Run-ons are not.** A long sentence carries one idea. If "and," "but" or "so" joins two full sentences with separate ideas, use a period.
- **Credits:** two films at most in one sentence.
- **Baseball metaphors stay,** even when another review already uses one.

### Repetition

**Make every repeat earn its place**

1. **Plain terms can repeat.** Names, genre words and craft terms, such as "absurdist," "noir" or "parody," are fine to reuse. If a natural alternative fits, such as "alt comedy," use it. Never swap in a strained synonym or one that changes the meaning.
2. **Descriptive words get one use.** Praise, strong adjectives and vivid verbs, such as "magical" or "fantastic," appear once per review. On a second use, cut it or say something more specific.
3. **Phrases and images get one use.** This covers metaphors, jokes and distinctive turns of phrase. Check the standfirst and headers too, since they often give away a line from the body.
4. **Make each point once.** If a later passage makes the same point in new words, keep the stronger one. Bring an idea back only if it adds something new.
5. **Deliberate repeats stay.** Keep a refrain, a callback or a repeat for rhythm or a laugh. If it's unclear whether Dan meant it, flag it and let him decide.

**When to check:** In each Edit Pass, the New Yorker Copy Editor reads the review once just for repeats, including the standfirst and headers. Fix the clear ones and list the judgment calls for Dan.

### Conventions

- **Film titles:** always in italics (`*Anchorman*` in `films.yaml`), and TV shows and series too. No italics in headings or the standfirst, because the site styles those.
- **Years:** in parentheses at first mention only, using the first premiere, festivals included. No years for TV shows.
- **Spoilers:** put a warning before the spoiler.
- **Critics and quotes:** name and link the source: `[The Cosmic Circus](https://...)`.
- **Times:** 12:30 p.m.

### How a review gets made

1. **Fact sheet.** Claude builds a notes doc with the basic facts before Dan talks.
2. **Interview.** Claude asks Dan questions one at a time and records his answers in the notes doc. No review prose until Dan says to draft.
3. **Outline.** Claude offers a few short outline options as a logic gate, and Dan picks one.
4. **Draft.** Claude turns the notes into a well-organized essay that follows the outline. The only job here is getting Dan's voice and ideas down in a good order.
   - Claude adds only short links between ideas, facts the reader needs and up to three critic quotes, each from a different critic or source. Every addition is marked `[added]`.
   - Claude checks the draft against Dan's best lines in the notes and lists up to five that were left out under the draft. Dan says if any go back in.
5. **Edit Pass 1.** The four editors below read the draft before Dan does.
6. **Line edit.** Dan edits the essay, settles each `[added]` mark and looks at the left-out lines.
7. **Edit Pass 2.** The same four editors read it again, in the same order. Claude lists the changes for Dan.
8. **Dan's OK.** Nothing is published without it.
9. **Publish.** Claude publishes the review and checks the live page.
10. **Letterboxd.** Claude adds the final text to the Letterboxd copies page, and Dan pastes it there.
11. **Log it.** Claude updates the status doc.

For a rewrite, find Dan's original dictated notes as well as the live review. Draft with "From notes to draft" below. The review spec (`Film_Review_Spec.md` in the project files) lists the same steps. Change both together.

### The Edit Pass

Four separate editors read the essay one after another, and each has one job:

1. **Flow Editor.** Makes the prose super smooth and easy to read.
2. **New Yorker Copy Editor.** Old school, like Harold Ross with a cigar in his mouth, making sure the copy is world class. This editor also does the repeat check.
3. **Voice Editor.** Compares the essay with Dan's notes and restores anything that stopped sounding like Dan or misrepresents what he said. In Edit Pass 2, Dan's line edit counts as his voice too.
4. **Fact Checker.** The wonky nerd, at the level of the *Financial Times*. Checks every fact, quote and source. Works with no context and is never the writer.

The Edit Pass runs at least twice: after the draft and again after Dan's line edit. No editor changes Dan's opinions or cuts his best lines.

Model: *Clayface* (published December 22, 2026).

## Pick your mode

A mode is what the piece is trying to do. Find yours, read across the row, and start drafting.

| Mode | The piece sets out to | Open on | Keep asking | Tone | End on |
| --- | --- | --- | --- | --- | --- |
| **Argue** | Change a mind | A case that contains the mechanism, or a specific claim | Who gains, who pays, and what would my best critic say? | Dry, restrained | The consequence or the last fact |
| **Explain** | Leave the reader able to understand or do something | A short worked case, or a precise definition | How does it work, and where will the reader get lost? | Plain, patient | A brief recap, or a problem to solve |
| **Narrate** | Show what happened and why | The moment something changes | What happens next, and what caused it? | Quiet; events carry the feeling | The changed image |
| **Reflect** | Think through an experience or idea | A moment or question you cannot settle | Why would a stranger care? | Open; warmth and doubt are welcome | The open question or the changed image |
| **Review** | Judge a work | One telling detail from the work | What is it attempting, and does it succeed? | Candid; enthusiasm is allowed | The verdict, or what stays with you |

If a piece mixes modes, choose the one that matches its main job. Borrow another for a section when you need it.

## How to use this guide

Use a different part at each stage. Nobody can draft with every rule in mind at once.

1. **Before drafting:** pick your mode. If you have dictated notes, follow “From notes to draft” in the Voice section. Then answer the five questions under “Drafting and revising.”
2. **While drafting:** think about principles 1 and 6 and your mode’s “Keep asking” question. They decide what goes on the page.
3. **While revising:** make the five passes in order, looking for one kind of problem each time.

The numbers in this guide, such as sentence lengths, are prompts to look again, not limits. Change them once you have tested them on your own drafts. The facts in the before-and-after examples are invented.

### The three tiers

The rules do not all bind equally.

| Tier | What is in it | How to treat it |
| --- | --- | --- |
| **Always** | Accuracy, honest sourcing, fairness, clarity, flow | Holds in everything you write |
| **Usually** | Principles 1, 3, 4, 6, 8 and 9 | Follow by default. Break one when you can say what the reader gains. |
| **By mode** | Principles 2, 5, 7 and 10 | Switch on or off to suit the piece |

| By-mode rule | On for | In other modes |
| --- | --- | --- |
| Follow the incentive (2) | Argue, and Explain when the subject is an institution | Ask “What explains this?” The answer may be form, belief, history or temperament. |
| Dry understatement (5) | Argue, Narrate | Let warmth, enthusiasm or anger show once the facts have earned it. |
| Steelman (7) | Argue, Review | Optional. Fairness still applies. |
| End on resonance (10) | Argue, Narrate, Reflect, Review | Explain may end on a recap or a problem. |

### Which rule wins

When two rules pull apart, the higher one on this list wins:

1. **Accuracy and honest sourcing.** Never trade a true sentence for a better-sounding one.
2. **Clarity.** The reader should understand each sentence on the first reading.
3. **Fairness.** People and positions are described in terms they would recognize.
4. **Purpose.** Every paragraph serves what the piece set out to do.
5. **Flow.** Each sentence hands the reader to the next.
6. **Style.** Wit, imagery and flourish come last, once the other five are safe.

| When this rule | Conflicts with | Do this |
| --- | --- | --- |
| Open on a particular (1) | You have no true, relevant particular | Open on your most surprising plain fact. Never invent a scene. |
| Follow the incentive (2) | Steelman first (7) | Give the constraint first, then the incentive. Claim a motive only with evidence. |
| Trust the reader (4) | The argument rests on an unfamiliar term | Define it once, in passing, inside the sentence that uses it. |
| Understate (5) | You need to make a judgment | State the judgment plainly. Understatement governs tone, not whether you take a position. |
| End on resonance (10) | The reader has to act | End on the decision or the request, then stop. |

## The ten principles

### 1. Show the mechanism through the particular

Open on one concrete detail, person, transaction or scene, then zoom out to the system it reveals.

**Exception:** Open on a claim, question or definition if it is specific enough to dispute or use. Sweeping lines about “society,” “the industry” or “today’s world” do not qualify.

**How to do it**

1. Write your central claim in one sentence.
2. List three real moments where that claim is visible: a purchase, a line in a contract, a decision, a person doing a job.
3. Pick the one that contains the mechanism, not the most colorful one.
4. Zoom out within about 200 words, so the reader knows why they are looking at it.

**Before:** Retail has changed dramatically in recent years, and returns have become a major challenge for brands.

**After:** On the second Monday in January, a warehouse in Columbus took in 4,100 pairs of trousers that had already been sold once. Opening, inspecting and refolding each pair cost about $9. Selling it had earned the company $11, until the refund.

**Test:** Delete the opening. If the argument loses nothing, the detail was decoration.

**Watch for:** The disposable character, who is introduced by name in the first line and never seen again.

### 2. Follow the incentive, not just the narrative

When you describe an institution, policy or change in behavior, find the economic, structural or human incentive behind it. Stated motives are interesting. Trade-offs and balance sheets usually explain more.

**Exception:** When the subject is a work of art, an idea or a private life, look first to form, belief, history or temperament.

**How to do it.** Answer these before you write the paragraph:

1. Who decides, and what are they measured on?
2. Who pays, and who gains?
3. What would it have cost them to do the opposite?
4. What evidence do I have: a document, a pattern of behavior, or a guess?

**Before:** The bank adopted the new compliance platform because it is committed to innovation.

**After:** The bank bought the compliance platform four months after its regulator’s second warning letter. A third would have capped its lending. The press release cited innovation.

**Test:** Complete the sentence “They did this because \_\_\_ rewards it, and I know that from \_\_\_.” If the second blank is empty, call it an inference.

**Watch for:** Cynicism posing as analysis. People also act from belief, habit, fear and error. An incentive shows pressure, and pressure is not proof of motive.

### 3. Earn the long sentence

Do not flatten everything into clipped prose. A long sentence is welcome when it carries real weight and its syntax stays clear. Follow it with a short declarative one that lands the point.

**Exception:** Keep sentences short for instructions, definitions and moments of shock or speed.

**How to do it**

1. Put the main subject and verb in the first dozen words.
2. Add detail to the right of the verb, in the order the reader needs it.
3. Keep one idea per sentence, however many clauses it has.
4. Aim for an average of 18 to 24 words, with real variation around it. Avoid more than two sentences over 35 words in a row.

**Before:** The shop closed in March. It had been open for forty years. The rent had gone up. The owner had not raised prices. Customers were surprised.

**After:** The shop closed in March, after forty years, two recessions and a rent increase that the owner had absorbed for eighteen months rather than add a dollar to the price of a sandwich. His customers learned about the rent from the sign on the door.

**Test:** Read it aloud. If you lose the subject or run out of breath, split it.

**Watch for:** The short punchy line after every paragraph. Used each time, it becomes a tic.

### 4. Trust the reader’s intelligence

Do not over-explain references, hold the reader’s hand through transitions, or announce what you are about to argue. Bring in ideas and parallels with confidence and let context do the teaching.

**Exception:** Signpost and define openly when the reader is learning the subject, or will use the piece as a reference.

**How to do it**

1. Cut any sentence whose subject is the piece itself (“This section explores…”).
2. Explain an unfamiliar idea by showing it at work, then name it.
3. Give a reference a short handle, such as a date, a trade or a role, so a reader who does not know it can keep going.
4. Connect paragraphs by logic: begin with something the last one left open.

**Before:** In this section, we will explore Goodhart’s law, an important concept about measurement.

**After:** When the call center began paying staff by calls closed, average call time fell by a third and repeat calls doubled. Goodhart’s law predicts as much: once a measure becomes a target, it stops being a good measure.

**Test:** Would a smart reader from another field follow this without a search, and without feeling lectured?

**Watch for:** Obscurity excused as respect. If the argument depends on a term, define it.

### 5. Practice dry understatement

Strip out melodrama, breathless adjectives and exclamation points. When a fact is absurd, damning or extraordinary, state it plainly and let the reader supply the astonishment.

**Exception:** Let feeling show when it is part of the subject, as in a personal essay or praise for a work you love. Give the fact first, then the feeling.

**How to do it**

1. Cut intensifiers that crept in from habit: very, truly, utterly, shocking, massive. Keep the ones you meant.
2. Replace each with the fact that made you want it.
3. Put the two telling facts side by side.
4. Stop. Do not explain the irony.

**Before:** In a shocking move, executives handed themselves massive bonuses while thousands lost their jobs!

**After:** The company cut 2,300 jobs on Tuesday. On Thursday its board approved $14 million in retention bonuses for nine executives.

**Test:** Remove the adjectives. If the passage loses its force, you need a better fact.

**Watch for:** Sarcasm, which tells the reader what to think. Also avoid dryness about someone’s suffering, where it reads as indifference.

### 6. Prefer exact nouns and physical verbs

Vague abstractions such as “dynamics,” “landscape,” “ecosystem” and “impact” fog the prose. Replace them with objects, named mechanisms and precise verbs. When you need an abstraction, anchor it at once in something tangible.

**Exception:** Stay abstract when the abstraction is the subject, as in philosophy or theory. Define it, then use the same word throughout.

**How to do it**

1. Circle every abstract noun in the paragraph.
2. For each, ask what a camera or a ledger would show.
3. Turn nouns back into verbs: “made a reduction in” becomes “cut.”
4. Name who did it.

**Before:** Shifting dynamics in the retail landscape have significantly impacted the brand’s partner ecosystem.

**After:** Department stores cut their spring orders by a fifth, and two of the brand’s three button suppliers closed.

**Test:** Could the sentence appear unchanged in an article about another industry? If so, it says too little.

**Watch for:** Banning useful abstractions. “Inflation” and “liquidity” have exact meanings and can stay.

### 7. Steelman before you critique

Set out the strongest version of the opposing view, or the real constraints a decision-maker faced, before showing where the logic breaks.

**Exception:** Skip it when the piece is not contesting anyone’s view, or when the evidence is settled. Arguing against a caricature is still unfair in any mode.

**How to do it**

1. State the position in words its holders would accept.
2. Give its best evidence, not its easiest target.
3. Say what it gets right.
4. Name the exact point of failure: a wrong fact, a bad inference, or a different value.

**Before:** Bosses who oppose remote work simply want control.

**After:** The case against remote work is stronger than its critics allow. New hires learn by overhearing, and no one has yet overheard a video call. The trouble lies in how firms apply it: the rule binds the ten-year veterans, who have least to overhear, and exempts the directors most worth overhearing.

**Test:** Would a thoughtful opponent read your summary and say, “Yes, that is my view”?

**Watch for:** False balance. Where the evidence is settled, say so and do not manufacture a second side.

### 8. Vary distance and pacing

Move deliberately between the close-up (a quote, a room, a line item) and the aerial view (a historical arc, a market trend, a theory). That movement keeps long pieces going without making them breathless.

**Exception:** Short pieces and step-by-step explanations can hold one distance throughout.

**How to do it.** Mark each paragraph in the margin:

| Mark | Distance | What it holds | What it does |
| --- | --- | --- | --- |
| C | Close-up | A person, object, quote or line item | Makes the reader see it |
| M | Middle | How the thing works, step by step | Makes the argument |
| A | Aerial | History, a market, a theory | Shows why it matters |

**Example sequence:** An unpaid invoice (C). How payment terms move risk to suppliers (M). Forty years of large firms borrowing from small ones (A). The supplier who finally telephoned (C).

**Test:** Look for more than three of the same letter in a row, and for any jump from C to A with no M between them.

**Watch for:** Leaping from anecdote to grand theory. The middle distance is where the proof goes.

### 9. Keep attribution and quotes frictionless

Treat quotes as evidence and texture, not filler. Paraphrase routine facts. Save direct quotation for words that reveal character or tension, or that you could not improve.

**Exception:** Quote more freely when the wording itself is the subject, as in criticism, history or a profile.

**How to do it**

1. Quote only if the exact wording matters. Otherwise paraphrase and attribute.
2. Use “said” or “wrote.” Avoid “exclaimed,” “admitted” and “claimed” unless you mean the accusation.
3. Put the attribution at the first natural pause.
4. Follow a quote with new information, not a restatement of it.

**Before:** “We are excited about the future and remain focused on delivering value,” the chief executive enthused.

**After:** The chief executive said the company would hold its prices. Asked for how long, she said, “Until we can’t.”

**Test:** Paraphrase the quote. If nothing is lost, use the paraphrase.

**Watch for:** Trimming a quote until its meaning shifts. Contested or legally sensitive words should be quoted in full.

### 10. End on resonance, not a summary

Return to an opening image, widen the lens once more, or leave a sharp question that reframes the piece.

**Exception:** Recap when the reader has to remember or act, as in teaching and long reports. Keep it brief, and skip “In conclusion.”

**How to do it.** Choose one of four endings:

1. **The changed image.** Return to the opening, which now means something different.
2. **The consequence.** Show what happens next if you are right.
3. **The last fact.** End on a plain detail that carries the argument.
4. **The open question.** Ask something you really cannot answer.

**Before:** In conclusion, returns are a complex issue that brands must address going forward.

**After:** In February the trousers went back on sale, at 40 percent off. Returns were free.

**Test:** Cut the last paragraph. If the piece ends better without it, leave it out.

**Watch for:** The solemn aphorism that sounds deep and could close any essay.

## Structure

Every piece needs one central idea. To explain, narrate or reflect, it can be a purpose or a guiding question. To argue or review, make it a claim that a reasonable person could dispute. “Returns are a problem” is a topic. “Free returns are a loan from careful shoppers to careless ones” is a claim.

| Part | Its job | Common failure | Fix |
| --- | --- | --- | --- |
| Opening | Show the mechanism in one case | Scene-setting with no tension | Start later, at the moment something costs, breaks or changes |
| Claim paragraph | Say what the case reveals and why it matters now | Buried halfway down | Place it in the first 10 to 15 percent of the piece |
| Body | Prove the claim one step at a time | A list of related facts | Order the sections so each needs the one before |
| Counterargument | Meet the best objection | One dismissive sentence near the end | Give it a full paragraph, about two-thirds through |
| Ending | Leave the claim looking different | Recap | Use the ending your mode calls for |

### Paragraphs

- Give each paragraph one job. If you cannot name the job in five words, split or cut it.
- Make the first sentence advance the argument, not merely introduce a subject.
- Put the strongest material at the end, where the reader pauses.
- Vary the length. A one-sentence paragraph is emphasis, so use it once or twice in a piece.

### Transitions

Read only the first sentence of each paragraph, in order. Between each pair you should be able to insert “but,” “so” or “because.” If only “and also” fits, you have a list, and the order needs work.

## Flow

Prose feels effortless when each sentence begins where the reader already is and ends somewhere new. Smoothness comes mostly from the order of information, and only then from rhythm or connecting words.

### Between sentences

**1. Start with the known, end with the new.** Open each sentence with something the reader has just met. Put the new information at the end, where the next sentence can pick it up.

- **Before:** Suppliers lend money to retailers without meaning to. Sixty days is the usual wait for payment. Banks charge interest during that time. Higher prices on the next order are the result.
- **After:** Most suppliers lend money to retailers without meaning to. The loan begins when the goods ship and ends, sixty days later, when the invoice is paid. Until that payment arrives, the supplier borrows from a bank to cover wages. The interest on that borrowing turns up, eventually, in the price of the next order.

**2. Keep the cast small.** Underline the subject of every sentence in a paragraph. They should name one or two people or things, or form a chain like the one above. Five unrelated subjects make a paragraph feel jumpy even when its logic is sound.

**3. Repeat plain terms.** This covers names, genre words and craft terms, not descriptive words or phrases (see “Repetition” in the site rules). Do not call the same thing “the company,” “the firm” and “the retail giant” to avoid repetition. The reader will wonder whether they are three things. Use the same noun, or a pronoun with only one possible owner.

**4. Point clearly.** Follow “this” with a noun: “this delay,” “this bargain.” A bare “this” sends the reader back to search.

### Inside the sentence

**1. Keep the subject beside its verb.** Move long interruptions to the end or into their own sentence.

- **Before:** The merger, which the board had delayed twice because of a pension dispute that predated most of its members, passed.
- **After:** The board approved the merger after two delays, both caused by a pension dispute that predated most of its members.

**2. End on the word that matters.** Readers give the most weight to whatever comes just before the period. Move dates, sources and qualifiers forward.

- **Before:** The plant will close in June, according to a memo sent to staff on Friday.
- **After:** According to a memo sent to staff on Friday, the plant will close in June.

**3. Put the short item first.** In a list or pair, the longest and heaviest item goes last.

**4. Match the grammar of matching ideas.**

- **Before:** The new system was faster, cost less, and there were fewer errors.
- **After:** The new system was faster, cheaper and more accurate.

**5. Place modifiers next to what they modify.** “Walking into the store, the prices looked wrong” has the prices walking.

### Inside the paragraph

1. Let the opening sentence make a promise, and keep every later sentence within it.
2. Choose one order and hold it: time, cause to effect, general to specific, or problem to answer.
3. Give the reader a fact before the point that depends on it, so nobody has to reread.
4. Hold tense, person and vantage point steady unless the meaning changes.

### Across the essay

1. **Answer the question you just raised.** Write beside each paragraph the question it leaves in the reader’s mind. The next paragraph should answer it.
2. **Carry one thread.** Choose a recurring object, person or phrase, and bring it back each time with more meaning.
3. **Plant early.** Introduce a person, term or fact before the argument needs it, so its return feels natural.
4. **Let order do the connecting.** If a paragraph needs “moreover” or “furthermore” to attach to the last one, it is probably in the wrong place. Keep “but,” “so” and “because” where they mark a real turn.

### Smoothing a draft

Take one paragraph at a time:

1. Underline the first five words of each sentence. Is each opening familiar by the time the reader gets there?
2. Circle the last three words. Are they the ones you want remembered?
3. Find each main verb. Is its subject close by?
4. Count the words in each sentence. If three in a row are about the same length, combine two or split one.
5. Read it aloud, or have your computer read it to you. Mark every stumble, and fix the order of information before you change any words.

**Watch for:** Smoothness that hides a gap. Fluent prose can carry a reader past a missing step, so check the argument first. Also avoid a perfectly even rhythm, which puts readers to sleep. An occasional abrupt sentence wakes them up.

## Evidence and numbers

The reader should always be able to tell what you know from what you think.

| Kind of claim | What it needs | How it sounds |
| --- | --- | --- |
| Fact | A source you have opened yourself | “The firm closed 14 stores in 2024.” |
| Estimate | A source, plus its range or method | “Analysts put the cost between $8 and $12 a pair.” |
| Inference | The evidence, then the step you took from it | “The timing suggests the regulator forced the decision.” |
| Judgment | Reasons, stated as yours | “It was a bad trade, and the board had the figures to know it.” |

### Numbers

- **Give a comparison.** “$14 million” means little. “$14 million, or twice the year’s training budget” means something.
- **Give the base.** “Doubled” needs “from two to four” or “from 2,000 to 4,000.”
- **Separate percent from percentage points.** A rate that goes from 4 percent to 6 percent rose two points, or 50 percent.
- **Date every figure that can change.**
- **Round to what the argument needs.** Use “about a third” unless the decimal matters.
- **Limit figures to two a sentence.** With more, use a table or cut.

### Sourcing

- Trace a figure to whoever first produced it, and cite that source.
- Say how you know: seen in a document, told by a person, or reported by someone else.
- Never invent or merge people, scenes or dialogue. If a case is hypothetical, say so in the same sentence.
- A correlation supports “rose alongside.” It does not support “caused.”

### Uncertainty

Hedge once, at the exact point of doubt. “This may cut costs” is honest. “This could potentially help to reduce some costs” hides. If you are sure, drop the hedge.

## Voice

Many drafts start as dictated notes that an LLM turns into prose. The rule for that step is to keep the phrases and fix the structure. Vivid lines go in nearly word for word. The drafter supplies order, grammar and the links between sentences.

This section overrides the word lists and principle 5. It does not override the “Always” rules.

### Keep, clean up, never add

| Keep | Clean up | Never add |
| --- | --- | --- |
| Swears | “Um,” “like,” “you know” | Swears that are not in the notes |
| Hyperbole about opinions and reactions | False starts and repeats made by accident | Jokes or metaphors that are not in the notes |
| Metaphors of every kind | Rambling order | Opinions, feelings or experiences |
| Coined labels and odd word choices | Grammar slips that slow the reader | A softer version of a blunt verdict |

### From notes to draft

1. **Pull the vivid lines first.** List every swear, metaphor, exaggeration and blunt verdict in the notes, word for word.
2. **Find the point.** Write the claim, question or purpose in one sentence.
3. **Put the ideas in order.** Use the mode picker and the “Structure” section.
4. **Build paragraphs around the vivid lines.** Place each where it lands hardest, usually at the end of a sentence or paragraph.
5. **Add only the connections.** Mark any new idea, example or claim with \[added\] so it can be approved or cut.
6. **Compare with the list from step 1.** Restore any line that vanished, or say why it was left out.

**Notes:** So the thing about this restaurant is, um, it’s a cathedral to butter, like a fucking cathedral, and the service is, the service is glacial, but I don’t care, I’d go back tomorrow.

**Too smooth:** The restaurant offers rich, indulgent cooking. Service can be slow, but the experience is worth a return visit.

**Right:** The restaurant is a fucking cathedral to butter. The service is glacial, and I don’t care. I’d go back tomorrow.

### Habits to protect

These come from one film review, so treat the list as a first draft until it has been checked against raw dictated notes.

| Habit | Example |
| --- | --- |
| Coined labels | “airport fiction,” “popcorn maximalism” |
| Metaphors from sports, games and machines | “cheat code,” “minor league baseball,” “clockwork” |
| Hyperbole as reaction | “That’s insanely dark” |
| A run of blunt short sentences | “Tom Cruise could die. Goose’s kid could die.” |
| Admitting a weakness before criticizing | “I’m a sucker for a mechanistic, propulsive narrative” |

### The limits

- **Exaggerate opinions, never facts.** “The slowest service on earth” is voice. “We waited two hours” has to be true.
- **Flag, don’t cut.** If two metaphors collide or a swear seems to work against the point, note it and leave the decision to the author.
- **Aim swears at things and ideas.** One aimed at a real person gets flagged.

## Words and mechanics

### Words to question

Search each draft for these. Keep one only if you mean it literally.

| Word or phrase | Write instead |
| --- | --- |
| landscape, space, ecosystem | The actual companies, people or places |
| dynamics, factors, forces | The specific cause |
| impact (as a verb) | cut, raised, delayed, ended |
| leverage, utilize | use |
| key, crucial, vital, pivotal | Say what fails without it |
| robust, seamless, innovative | What it does, or a measurement |
| navigate, unlock, drive (figurative) | The literal action |
| significant | The size (keep it for statistical significance) |
| increasingly, more and more | The change, with dates |
| many people, some argue | Who |
| today’s fast-paced world | Nothing. Delete it. |

### Constructions to ration

Each is fine once. Repeated, they make prose sound automatic.

- **“It’s not X, it’s Y.”** Usually nobody said X. State Y.
- **Groups of three by reflex.** Use as many items as you have.
- **The question you answer yourself.** “The result? Chaos.” Write the statement.
- **Throat-clearing.** “It is worth noting that,” “Interestingly,” “At its core.”
- **The trailing “-ing” clause.** “…, highlighting the need for reform.” Make it a sentence with evidence, or cut it.
- **Colon or dash reveals.** Allow one a page.
- **Ready-made metaphors.** Question the ones everybody uses, such as “tip of the iceberg.” Keep your own.

### House mechanics

These are default choices in American usage. Change any you dislike, then keep to them.

| Item | Default |
| --- | --- |
| Serial comma | Omit in simple lists. Use it where leaving it out would confuse. |
| Numbers | Spell out one to nine. Use numerals from 10, and always with units, money, ages and percentages. |
| Percent | “Percent” in prose, “%” in tables |
| Large sums | $14 million, $2.3 billion |
| Dates | March 4, 2026. “The 1990s,” with no apostrophe. |
| People | Full name and role at first mention, surname after |
| Abbreviations | Spell out first. Skip the abbreviation if the term appears fewer than three times. |
| Titles of works | Italics for books, films and publications. Quotation marks for articles and chapters. |
| Emphasis | Fix the word order first. Use italics rarely, bold only in reference material. |
| Tense | Past for events and reporting, present for standing facts and texts |
| First person | “I” when your experience or judgment is the evidence. Avoid “we” for “people in general.” |
| Passive voice | Use it when the actor is unknown or beside the point, never to hide who acted |

## Adjusting by format

Mode decides what a piece does. Format decides how it is laid out. If they disagree about the opening or ending, follow the format for textbook chapters, reports and memos, and the mode for everything else.

| Format | Opening | State the claim by | Signposting | Ending |
| --- | --- | --- | --- | --- |
| Long essay | A scene or transaction | First 10 to 15 percent | None, or sparse subheads | Any of the four |
| Newsletter | One fact or short scene | Second or third paragraph | Light subheads | Last fact or open question |
| Social post | The surprising fact itself | Second sentence | None | Last fact, with no call for comments |
| Textbook chapter | A short worked case | End of the first page | Full: headings, defined terms, objectives | A problem for the student to solve |
| Report or memo | The conclusion | First sentence | Clear headings | The decision needed, by whom and when |

## Drafting and revising

### Five questions before you draft

Write one sentence for each. If you cannot answer the first, keep researching.

1. What is my claim, guiding question or purpose?
2. Which real case shows it at work?
3. What explains it (an incentive, a belief, a form, a history), and how do I know?
4. What would a skeptical reader say?
5. What should the reader see differently, or be able to do, at the end?

### Five passes after you draft

Leave the draft overnight if you can. Then make one pass at a time, in this order, so you never polish a paragraph you are about to cut. Film reviews go through the Edit Pass in the site rules, and its editors can use these checks.

1. **Argument.** Read only the first sentence of each paragraph. Move or cut whatever does not serve your claim, question or purpose. Then read the whole draft and check that no line contradicts another.
2. **Evidence.** Check every name, number, date and quote against its source. Label inferences as inferences.
3. **Fairness.** Reread the draft as the people you describe or disagree with would. Strengthen their case where it feels thin.
4. **Sentences.** Follow the steps under “Smoothing a draft,” then replace abstract nouns.
5. **Words.** Search for the words and constructions in the lists above, but leave deliberate voice choices alone. If the draft began as dictated notes, check that every vivid line survived. Then try to cut a tenth of the length, except in a film review.

### Final check

The piece is ready when every answer is yes.

- Does the opening contain something specific?
- Can I underline the sentence that states the claim, question or purpose?
- Does every claim about motive have evidence, or a label saying it is inference?
- Would the people I describe or disagree with accept my account of them?
- Does every number have a base, a date or a comparison?
- Does each quote earn its exact words?
- Does the last paragraph give the reader something they need?
- If I broke a “Usually” rule, can I say what the reader gains?

### Short version to paste above a draft

Use this as a reminder at the top of a working file, or as instructions for an AI editor.

```
Mode: [argue / explain / narrate / reflect / review]

ALWAYS
Be accurate. Never invent facts, quotes, people or scenes. Flag gaps instead.
Show where claims come from. Mark inference as inference.
Describe people and positions in terms they would accept.
Make every sentence clear on the first reading.
Begin sentences with what the reader knows. End on what is new or important.
Check that no line contradicts another.

VOICE (overrides the word rules below)
Keep the author's own slang, swears, hyperbole and metaphors.
From dictated notes: keep vivid phrases nearly word for word. Fix order, grammar and links. Remove filler.
Never add swears, jokes, metaphors or opinions that are not in the notes.
Mark any new idea, example or claim with [added].
Exaggerate opinions, never facts. Flag a risky voice choice instead of cutting it.

USUALLY (break one only if the reader gains)
Open on something concrete and specific, then zoom out.
Use exact nouns and physical verbs. Cut stock abstractions.
Vary sentence length. Keep subject and verb close together.
Repeat plain terms (names, genre words, craft terms) instead of straining for synonyms.
In a review, use descriptive words, phrases and images once, and make each point once. Keep deliberate repeats.
In a review, check for repeats during the Edit Pass, including the standfirst and headers. Fix the clear ones and list the judgment calls.
Move between close-up, mechanism and wide view.
Do not announce or over-explain.
Quote only when the exact words matter.
Give every number a base, a date or a comparison.

BY MODE
Argue: disputable claim, incentives, strongest opposing case, dry tone. End on a consequence or fact.
Explain: worked case, plain steps, defined terms. End on a brief recap or a problem.
Narrate: start where something changes, show causes, let events carry feeling. End on a changed image.
Reflect: start from an unsettled question, allow warmth and doubt. End on an open question or image.
Review: start from a telling detail, judge the work by what it attempts, answer its best defense. End on a verdict.

If rules conflict: accuracy, clarity, fairness, purpose, flow, style.
```

## Decision log

These decisions were made on December 22, 2026, unless a row gives another date. The last row is still open.

| Decision | Choice | Why | Where it lives |
| --- | --- | --- | --- |
| How rules are sorted | Three tiers: Always, Usually, By mode | Flexible and still easy to remember | The three tiers |
| Which rules always apply | Accuracy, honest sourcing, fairness, clarity, flow | Short, and none forces a style | The three tiers |
| Which modes to cover | Argue, explain, narrate, reflect, review | Covers most non-fiction | Pick your mode |
| How to treat the hard bans | A default plus its exception | Keeps good habits and shows when to break them | The ten principles |
| How to start a draft | One-table mode picker at the top | Takes under a minute | Pick your mode |
| What to add after the first test | A voice rule and a contradiction check | The word rules would have cut deliberate slang, and no pass looked for contradictions | Voice; Five passes |
| How closely to follow dictated notes | Keep the phrases, fix the structure | Keeps the voice and the flow | Voice |
| When words can repeat (January 2, 2027) | Plain terms can. Descriptive words, phrases and points get one use. Deliberate repeats stay. | Dan kept finding repeats while line editing | Repetition, in the site rules |
| How a review gets drafted (January 2, 2027) | Dan picks from a few outlines. The draft adds only short links, needed facts and up to three critic quotes. Up to five left-out lines are listed under it. | The draft is only for Dan's voice and ideas, in a good order | How a review gets made, in the site rules |
| How a review gets edited (January 2, 2027) | An Edit Pass before and after Dan's line edit: Flow Editor, New Yorker Copy Editor, Voice Editor, Fact Checker. The repeat check moves to the Copy Editor, and reviews skip "cut a tenth." | One job per editor, and polishing stays out of the draft | The Edit Pass, in the site rules |
| Whether the habits list is right | Open: check it against raw dictated notes | The list comes from one LLM-drafted review | Voice |
