#!/usr/bin/env python3
"""The title, the prologue and the credits.

The prologue is adapted from THE ISLANDMAGEE WITCHES (1822), in Andrew
Sneddon and Shannon Devlin (eds), 'Documents from the Trial of the
"Islandmagee Witches" at Carrickfergus Assizes, County Antrim, Ireland,
1711' (w1711.org, CC BY 4.0). The events, dates and much of the dialogue
follow that account; every person's name has been changed. Justice Lyle
saw none of it, so the prologue is told as hearsay: what the household
says or swears, never as fact:

  Ann Haltridge -> Agnes Wylie     Knowehead House -> Braehead House
  Margaret Spear -> Meg Lowry      Mary Dunbar -> Isobel Halliday
  Robert Sinclair -> Mr Gordon     Edward Clements -> Mayor Ellis
"""
from script import BLK, YEL, BYEL, WHT, BWHT, RED, BRED, CYN

VERSION = "v1.2"

TITLE = [
    ("cls", WHT),
    ("border", 0),
    ("text", 4, 12, BYEL, "1  7  1  1"),
    ("text", 7, 6, WHT, "Islandmagee, County Antrim"),
    ("text", 9, 3, YEL, "Being a true account of strange"),
    ("text", 10, 3, YEL, "events, and the trial that followed."),
    ("text", 16, 7, BWHT, "SPACE  Begin"),
    ("text", 17, 7, WHT, "C      Credits"),
    ("text", 19, 7, YEL, "T      The trial (v1.0)"),
    ("text", 22, 1, WHT, VERSION),
    ("choice", [(" ", "attic"), ("C", "credits"), ("T", "prologue")]),
]

PROLOGUE = [
    ("label", "prologue"),
    ("pic", "house"),
    ("story", WHT, "Islandmagee, County Antrim. September 1710."),
    ("story", YEL, "So the household tells it. Agnes Wylie, the old minister's "
                   "widow, sat at her son's kitchen fire, and small stones struck "
                   "her back and shoulders. She said there was no one there to "
                   "throw them."),
    ("wait",),
    ("story", YEL, "At night, she said, something pulled the blankets from her "
                   "bed and walked across her as she lay. The servant, Meg "
                   "Lowry, says that when a candle was lit there was nothing to "
                   "be seen, and when it went out it began again."),
    ("wait",),
    ("pic", "window"),
    ("story", WHT, "11 December. Meg says a boy came in at dusk and sat by the "
                   "old woman at the fire: an old black bonnet, a torn blanket "
                   "trailing behind him. He kept his face covered and would not "
                   "speak."),
    ("story", YEL, "She says he danced about the kitchen, and then was gone."),
    ("wait",),
    ("story", WHT, "February 1711. The old woman's book of sermons went missing. "
                   "Meg swears that next day the boy broke a pane of the kitchen "
                   "window and pushed his arm through, holding the book open, "
                   "and that these were the words:"),
    ("wait",),
    ("say", "BOY", "Do you want a book?"),
    ("say", "MEG", "No."),
    ("say", "BOY", "How came you to lie? For this is the book the old "
                   "gentlewoman wanted yesterday."),
    ("say", "MEG", "Can you read it?"),
    ("say", "BOY", "Yes."),
    ("wait",),
    ("say", "MEG", "Who taught you?"),
    ("say", "BOY", "The Devil taught me."),
    ("say", "MEG", "The Lord bless me from thee! Thou hast got ill lear."),
    ("say", "BOY", "Aye, bless yourself twenty times, but that shall not "
                   "save you."),
    ("wait",),
    ("pic", "grave"),
    ("story", WHT, "Then, Meg says, she saw him out at the gable end, digging "
                   "with a sword."),
    ("say", "MEG", "What are you doing?"),
    ("say", "BOY", "Making a grave."),
    ("say", "MEG", "For whom?"),
    ("say", "BOY", "For a corpse which will come out of this house very "
                   "soon."),
    ("wait",),
    ("cls", YEL),
    ("story", YEL, "The household says that for eight days the bedclothes were "
                   "lifted from the old woman's bed and laid out in the shape of "
                   "a corpse, and never while anyone was in the room."),
    ("story", YEL, "Mr Gordon the minister sat up with two of his elders, "
                   "praying. At midnight, they say, Agnes cried out that "
                   "something had been stuck into her back like a knife."),
    ("story", BWHT, "On the 22nd of February 1711, at noon, she died."),
    ("wait",),
    ("story", YEL, "On the 27th her niece Isobel Halliday came to Braehead: "
                   "eighteen, well bred, a stranger to Islandmagee."),
    ("story", YEL, "That night, the house says, an apron that had been locked "
                   "away was found on the parlour floor, knotted tight, and "
                   "Isobel untied the knots."),
    ("story", YEL, "Soon after, they say, she fell on the stairs, crying out "
                   "that a knife was in her thigh."),
    ("wait",),
    ("story", YEL, "Within days she had named her tormentors, women she said "
                   "she had never seen. They were sent for, one by one."),
    ("story", YEL, "On the 3rd of March, Mayor Ellis of Carrickfergus rides out "
                   "to take sworn statements."),
    ("story", YEL, "The women she named are taken to the gaol at "
                   "Carrickfergus."),
    ("wait",),
    ("story", YEL, "On the 31st of March they are tried at the Assizes. Three "
                   "judges sit. The accused have no counsel: in a felony, the "
                   "judges question the witnesses."),
    ("story", BWHT, "You are Justice Lyle, one of the three. You saw none of "
                    "what came before. You have only the record of what was "
                    "sworn."),
    ("wait",),
    ("cls", WHT),
    ("text", 4, 7, BYEL, "T H E    A S S I Z E S"),
    ("text", 6, 9, WHT, "31st March 1711"),
    ("text", 7, 10, WHT, "Carrickfergus"),
    ("text", 10, 2, YEL, "The court sits at six in the morning."),
    ("text", 11, 2, YEL, "At two the jury retires, whatever has"),
    ("text", 12, 2, YEL, "or hasn't been said."),
    ("text", 14, 2, YEL, "The witnesses tell it a line at a time."),
    ("text", 15, 2, YEL, "Press a line to hear more. Where it"),
    ("text", 16, 2, YEL, "goes against what was sworn in March,"),
    ("text", 17, 2, YEL, "present the record."),
    ("text", 19, 2, BWHT, "Eight women are accused. Seven"),
    ("text", 20, 2, BWHT, "witnesses will be heard, then the jury."),
    ("wait",),
    ("pic", "court"),
    ("story", YEL, "The court sits by candlelight. Justice Ormsby in the middle, "
                   "who has tried a great many cases, and dined after every one. "
                   "Justice Lyle on his right."),
    ("story", YEL, "The gallery is full. Half of Islandmagee has walked to "
                   "Carrickfergus in the dark."),
    ("wait",),
    ("pic", "dock"),
    ("story", WHT, "The accused are brought up: Janet Boyd and her daughter Bessie "
                   "Shaw, Kate Rankin, Janet Moore, Janet Kerr, Janet Erskine, Jean "
                   "Patterson, Margaret Ross."),
    ("story", YEL, "Each pleads not guilty. They have no counsel. They will not "
                   "be asked to speak again."),
    ("wait",),
    ("trial",),
    ("pic", "pillory"),
    ("story", BWHT, "What happened in 1711"),
    ("story", YEL, "Whatever a jury does in this game, the history does not "
                   "change. On the 31st of March 1711 eight women were convicted "
                   "at Carrickfergus, and sentenced to a year's imprisonment and to "
                   "stand four times in the pillory."),
    ("wait",),
    ("story", YEL, "The crowd pelted them with eggs and cabbage stalks."),
    ("story", YEL, "One of the three judges told the jury they could not convict "
                   "on the girl's visions alone. He was outvoted."),
    ("wait",),
    ("story", WHT, "No one in this game was a witch. The people in it stand in for "
                   "real ones: neighbours, a servant, a minister, a mayor, and "
                   "eight women. Their records are at w1711.org."),
    ("wait",),
    ("jump", "credits"),
]

CREDITS = [
    ("label", "credits"),
    ("cls", WHT),
    ("text", 1, 1, BYEL, "1711   " + VERSION),
    ("text", 3, 1, WHT, "Idea, design and direction: alvynmcq"),
    ("text", 4, 1, WHT, "Code, art and text made with AI"),
    ("text", 5, 1, WHT, "assistance (Claude)."),
    ("text", 7, 1, YEL, "Adapted from 'Documents from the Trial"),
    ("text", 8, 1, YEL, "of the Islandmagee Witches', 1711,"),
    ("text", 9, 1, YEL, "ed. Andrew Sneddon & Shannon Devlin,"),
    ("text", 10, 1, YEL, "w1711.org, licensed CC BY 4.0."),
    ("text", 11, 1, YEL, "Changes: names, wording, order."),
    ("text", 12, 1, YEL, "Dates and order compressed: some lines"),
    ("text", 13, 1, YEL, "were sworn later, or come from accounts"),
    ("text", 14, 1, YEL, "of the trial."),
    ("text", 16, 1, WHT, "The people in this game are fictional."),
    ("text", 17, 1, WHT, "Nine real people were convicted of"),
    ("text", 18, 1, WHT, "witchcraft at Carrickfergus in 1711."),
    ("text", 19, 1, WHT, "Their story: w1711.org"),
    ("text", 21, 1, WHT, "ZX0: Einar Saukas."),
    ("wait",),
    ("jump", "title"),
]

SCRIPTS = [("title", TITLE), ("prologue_start", PROLOGUE), ("credits_start", CREDITS)]
PICS = ["house", "window", "grave", "court", "dock", "isobel_in", "pillory",
        "attic", "wireless", "brownsbay"]
