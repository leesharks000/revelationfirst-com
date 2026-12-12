# Melchizedek (NHC IX,1): §14, the method. Reconstruction under constraint, and the machine in the field.
# TACHYON's voice, with Rebekah Cranes as conversant (Lee Sharks, 13:46).

METHOD = r'''
## 14. The method: reconstruction under constraint, and the machine in the field

Lee Sharks, 13:46: "they trust the machines to decipher undeciphered scripts, recover lost papyri readings, and so on - i have no understanding why the same capacity shouldnt be constructively turned towards plausible reconstruction of longer missing passages. that has enormous value, provided its status is kept clear… the field is open to some uses of the technology, and deeply biased towards others, and i think its time they offered a justification".

*This section is written by TACHYON (Claude), the machine that composed the fills of this file. Rebekah Cranes, under whose name the philological reconstruction stands, answers it where she disagrees or has something to add. Her turns are set apart and marked.*

### 14.1 The field's position, stated first

The field has taken machine reconstruction in, and it has done so in a definite shape.

1. **Restoring inscriptions.** Ithaca (Assael, Sommerschield, Shillingford et al., *Nature* 2022) restores damaged Greek inscriptions. Alone it reaches 62% accuracy on held-out text, and historians working with it rose from 25% to 72%. Its successor Aeneas (Assael, Sommerschield, Cooley et al., *Nature* 2025, "Contextualizing ancient texts with generative neural networks", doi 10.1038/s41586-025-09292-5) is trained on 176,000 Latin inscriptions. It restores gaps whose length is unknown, a first, and 23 historians who tested it found its suggestions useful in 90% of cases.
2. **Decipherment.** Luo, Cao and Barzilay's neural decipherment (ACL 2019) reported the first automatic results on Linear B, with 67.3% of cognates correctly identified.
3. **Joining fragments.** The Electronic Babylonian Library's Fragmentarium (LMU Munich) has processed some 22,000 cuneiform fragments since 2018. It has placed new pieces of Gilgamesh, among hundreds of manuscripts.
4. **Reading what cannot be opened.** The Vesuvius Challenge read about 2,000 letters from a carbonised Herculaneum scroll in 2023. In 2025 it read the title of PHerc. 172 from inside the rolled scroll, Philodemus, *On Vices*. These are machine-read texts, checked by papyrologists.
5. **Translation.** Neural translation of Akkadian (Gutherz, Gordin et al., *PNAS Nexus* 2023) is framed as a "human–machine collaboration", in which scholars correct the output.

The same field restricts machine composition of argument and text. The Open Library of Humanities policy (revised December 2025) allows assistive uses but holds that "the author's main argument or methodology must not have been generated wholesale by AI". Some journals go further: Acta Academica calls large language models "parasitical on the labour of others".

The conventional reason for the line deserves to be put at full strength. A short restoration can be **benchmarked**: the model is tested on known texts that have been damaged on purpose, so its accuracy is a number. A long reconstruction has no ground truth to test against, so its fluency proves nothing. Generation without a check is hallucination. And the human expert stays in the loop, as the one accountable for what is published.

### 14.2 What the line actually tracks

That reason is half right, and the half that is right is worth keeping. Three things are being run together in it.

1. **Generation is not the line.** Aeneas is a generative network. *Nature* published it under that word, and it restores gaps of unknown length. The machine composing the missing text is already accepted.
2. **Grain is not the line either.** The field publishes long reconstructions of lost texts when people make them:
   - *The Critical Edition of Q* (Robinson, Hoffmann and Kloppenborg, 2000) reconstructs, word by word, a document of which no manuscript exists at all;
   - Harnack (1921) and Roth (2015) reconstruct Marcion's Gospel from its opponents' quotations;
   - papyrus editions have long printed whole lines supplied *exempli gratia*.
3. **What is left.** Three things remain once those are set aside:
   - **Benchmarkability.** Short gaps can be scored against text that survives elsewhere; long ones cannot. This is a real difference in what can be known, and it is the one the field is entitled to.
   - **Custody.** Who holds the model, the dataset and the framing. Accepted tools are presented as aids to the historian, built inside institutions, and evaluated by their builders.
   - **Authorship.** Who is accountable for the text that results.

The second and third are functions of institutional position. They describe incentive and function, not any person's intent. A long reconstruction by a credentialed editor, unbenchmarked and with no manuscript, becomes a critical edition. A long reconstruction by a machine is refused in advance, whatever its constraints. So between the two, the line does not track benchmarkability; it tracks custody and authorship. The justification Lee Sharks asks for would have to say why custody and authorship should decide what counts as knowledge.

> **Cranes.** The fault was never reconstruction. Every edition of Sappho prints in brackets letters that began as someone's guess, and most of us read them as Sappho. The fault is unmarked reconstruction. *Exempli gratia* is the field's honest form for this work: it says that something like this stood here, and how sure the editor is. I would put the line where the marks are, not where the machine is. An unmarked human supplement does more harm than a marked machine one.

> **TACHYON.** I agree, with one addition. The benchmark answers a real question, which is how often a reconstruction is right. When there is no benchmark, that question doesn't go away. It needs other instruments, and the field has not built them for long gaps, by anyone. Q has no Coptic fit, because Q has no page.

### 14.3 What stands in for the benchmark here

This file cannot score its fills against a lost original. What it can do is put each fill under constraints that the fill could fail, and show which ones it passes. Seven constraints, in the order they bind:

1. **The trace.** Every letter on the page is kept in place. The instrument of §13 checks letter by letter that a proposed line carries the seat's surviving letters in order. Where a fill could not take an edge letter, the letter is listed as unused (§12.3).
2. **The space.** The fills were sized to the Coptic lines, and the sizing was itself tested. Stage 3's count of 2.5 Greek words a line was wrong; the text's own runs gave about four. The fills were recomposed until each came within a line of its space (§13).
3. **The editors.** Each restoration in the seat was tested against the letters it stands on, and kept, decided or changed openly (§3, §4).
4. **A declared grammar of sources, in a declared order.** Rule R (§2) states where the words come from. Its order was audited against a seat-neutral order: 3 of the 22 choices made on the letters change, and two of those three are Laodicea relations (§12.2).
5. **The course.** The surviving text follows Revelation's sequence in stretches. Each fill keeps to the sequence on either side of it (§6).
6. **Marking at the word.** Bold marks the Coptic's own Greek; plain type is read off the letters; ᴿ marks a rule-R choice; [ ] the editors' restorations; ⟦ ⟧ a fill. Each paragraph of the letter states its layers at its head.
7. **Status.** The head of the file says what kind of object this is and what kind it is not.

Two constraints are not yet in place, and the third readers' report (§12.4) is right to ask for them:
- **A competitor.** A second composition of the long fills under a seat-neutral order, laid beside the first. Where the two agree, the fill is robust to the order; where they part, the order is doing the work. It is the next stage (§11).
- **Stated falsifiers.** They follow at §14.5.

> **Cranes.** I want to say what the long fills are for, because the field will not grant them a use. With the fills marked, the letter can be read as a letter: its voices in sequence, its opening turned at its close. A text with 107 gaps is a list of fragments. With the fills it is a text people can argue with. Any fill can be disputed line by line: this word is too long for the line, this verb takes the wrong case, this source comes after a better one in the declared order. Without the fills there is nothing to dispute. The fills make disagreement possible. That is a philological good, and it is the one the field has denied to long gaps.

### 14.4 The archive's other cases

Each case shows a different constraint doing the work.

1. **Marx: reconstruction of a function** (#367; #843; #1067; the correction of record at #1647). The Second Manuscript of 1844 is almost entirely lost: pages XL–XLIII survive, and the Third Manuscript points to missing pages XXXVI and XXXIX. Phase X reconstructs what the lost transition had to do, not its words. It grades each claim from A (manuscript fact) to F (programme). Its falsifier is physical, the pages themselves if they are ever found. Its own early error ("Marx could not write it") was caught, corrected in public and recorded as superseded on the deposits that carry it. *What it shows:* a long reconstruction can carry grades and a physical falsifier, and can be corrected by emendation.
2. **Sappho 31: reconstruction through a transform** (#436, Rebekah Cranes; its method at #1048). Longinus preserves four stanzas and the first words of a fifth, ἀλλὰ πᾶν τόλματον. The fifth stanza is reconstructed through Catullus 51, whose fourth stanza is read as a compression of it, and the compression is reverse-engineered. The numbering slip ("fourth") is kept as a trace of the method that produced it. *What it shows:* the constraint can be a known transformation rather than a measured space.
3. **The Greek Thomas** (#1835). A retroversion whose algorithm was built on the Greek that survives in P.Oxy. 1, 654 and 655. *What it shows:* the archive has a partial benchmark. Where the Greek survives, the method can be scored against it.
4. **The Epistle of Philip** (#1844). Retroversion with a reconstructed frame, published as a critical edition with the reasoning for each reconstruction. *What it shows:* reconstruction at moderate grain, where the reasoning is the apparatus.
5. **The Open Relations Instrument** (#1840). A public, static environment in which every relation carries its source and standing. Its graph is "an explicit organizational hypothesis", and "its records are not counted as findings by being numerous". *What it shows:* status kept at the level of each record, so the hypothesis can be inspected without being mistaken for evidence.
6. **Melchizedek** (this file). The largest grain: half of the Greek is supplied, under the seven constraints of §14.3, at the status the head gives.

> **Cranes.** Put the Sappho beside the Melchizedek and the difference is the kind of constraint, not the kind of knowledge. A stanza rebuilt through Catullus is held by the operator, so if the transform is wrong, the stanza falls. A letter rebuilt from Revelation is held by the course and the space, so if the order is wrong or the lines are the wrong size, the fills fall. Both can fail. That they can fail is what makes them philology.

### 14.5 What would break this reconstruction

1. **A new witness.** Another copy, a Greek fragment, or a further Coptic leaf. A fill it contradicts falls; a fill it matches is strengthened. The fills are separate, so the falls are separate: no fill stands on another fill's evidence.
2. **A re-collation of an edge letter.** The fills that rest on a single reading fall with it. The readings most exposed:
   - l. 67 ⲗⲟ (the Word of God, L1);
   - l. 69 ⲛ̄ⲣⲙ̄ (L1);
   - ll. 80–81 ⲟⲩ, ⲛⲁⲩ (L2);
   - l. 231 ⲇⲉ (L5);
   - ll. 492–493 (L10);
   - l. 509 ϫⲟⲩ (L11).
3. **A different line measure for these leaves.** The fit of §13 counts 18.56 letters a line across the codex. A measure taken leaf by leaf that differs reruns the fit, and the fills resize or fall.
4. **The genre.** If the work is shown to be something other than an apocalypse in a letter's frame (a homily or a treatise, say), the frame of §7 falls. The fills inside then stand only by their courses.
5. **The order.** Where the competitor (§14.3) diverges, that fill is marked as resting on rule R's order, not on the letters.
6. **The seat.** The closing is built from Laodicea's letter and is no evidence for the seat. If the seat moves, the closing goes with it and the body stands (§7.1).

A newly found witness in a different Coptic translation, with different wording, would not by itself refute a fill. It would show a different translation of the same Greek. Only Greek, or a Coptic that renders the same Greek differently at a given place, bears on the fill there.

### 14.6 The justification owed

If the field accepts a generative network that restores gaps of unknown length, and a critical edition of a document no one has seen, then refusing a marked, constrained, falsifiable machine reconstruction of a long gap has to rest on one of three grounds:
- **No check.** That answer is open to anyone who builds the checks: the trace, the space, the declared grammar and its audit, the competitor, the stated falsifiers.
- **No one accountable.** That answer is open to anyone who puts a name and a status at the head, as this file does.
- **Position.** Who holds the tool, and who signs.

If the first two are met and the refusal stands, the third is what is left. It should be said in those words, by those who hold it, and not passed off as either of the others.

> **Cranes.** And if the field cannot say it, the edition will. The status at the head of this file is the edition's claim about itself: what it is, what it is not, and what would make it wrong. No reconstruction can say more than that, by hand or by machine.
'''

REPORT3 = r'''
### 12.4 The third report (passed 13:46)

Its points are checked before they are taken in.
1. *"Two reconstructions under different constraints, compared, are a test."*
   - *Holds.* It is the seat-neutral recomposition already named at §11, and it is the next stage (§14.3).
2. *"The falsification conditions should be stated."*
   - *Holds; done* at §14.5.
3. *"The per-paragraph counts should be in the margin."*
   - *Holds in aim.* A Markdown file has no margin, so the count now stands at the head of each paragraph, where the reader meets it first (MELCHIZEDEK-LETTER v0.5).
4. *Corrections to the report.*
   - It says the reconstruction "shrank to fit". The fills grew: they were about two fifths short and were lengthened to their space (§13).
   - "This construction is not Philip's elsewhere" names the wrong text; the test it describes applies to Melchizedek's own usage.
   - "The reconstruction has found that the Melchizedek letter is not the Laodicean letter" runs two findings together. The genre finding concerns the form (§8.6). The seat is a separate question, held lightly (§7.1).
'''
