"""The echoes (stage 4, 1985: the wireless). DRAFT, 2 Dec.

Adapted freely from the depositions and accounts in Sneddon & Devlin (eds),
w1711.org, CC BY 4.0, with every name changed (NOTES.md has the list), and
invented where play needs it. The echoes show only what physically
happened: no spectre ever appears in them.

Text rules (scripts/echocheck.py checks them):
  a page       at most 7 rows of 40 columns, word-wrapped
  dial names   people at most 11 characters, places at most 14
Never "witch", anywhere. The accused are ordinary in their own echoes.
Humour at the Mayor and the minister only.

A setting is (day, month, time, place, people): the people exactly as
the echo has them, in any order. Months run SEP 1710 to MAR 1711.
"""

MONTHS = ["SEP", "OCT", "NOV", "DEC", "JAN", "FEB", "MAR"]   # 1710, then 1711
TIMES = ["MORNING", "NOON", "EVENING", "NIGHT"]
MAX_PEOPLE = 4

# id: (dial name, full name)
PEOPLE = {
    "isobel": ("ISOBEL", "Isobel Halliday"),
    "hugh": ("HUGH WYLIE", "Hugh Wylie, of Braehead"),
    "mwylie": ("MARGARET W.", "Margaret Wylie, his sister"),
    "lowry": ("MEG LOWRY", "Margaret Lowry, servant"),
    "boyd": ("JANET BOYD", "Janet Boyd, of Brown's Bay"),
    "shaw": ("BESSIE SHAW", "Bessie Shaw, her daughter"),
    "dickey": ("DICKEY", "William Dickey, farmer"),
    "gordon": ("MR GORDON", "Mr Robert Gordon, minister"),
    "ellis": ("MAYOR ELLIS", "Thomas Ellis, Mayor of Carrickfergus"),
    "moore": ("JANET MOORE", "Janet Moore, of Islandmagee"),
}

# id: (dial name, full name)
PLACES = {
    "hall": ("BRAEHEAD HALL", "the hall, Braehead House"),
    "kitchen": ("KITCHEN", "the kitchen, Braehead House"),
    "room": ("ISOBEL'S ROOM", "Isobel's room, Braehead House"),
    "boyds": ("BROWN'S BAY", "Janet Boyd's house, Brown's Bay"),
    "parlour": ("MAYOR'S HOUSE", "the Mayor's parlour, Carrickfergus"),
}

# The paper tag tied to the set: the first setting, and what the dials hold
# before any echo is heard.
TAG = {
    "text": "Braehead. 28th Feb. Evening. The hall. Miss H. come. H.W.",
    "people": ["isobel", "hugh"],
    "places": ["hall"],
}


# The set as Ruth finds it (stage 4 step 1): left at the morning of the
# trial, the hall, no one switched on.
START = (31, "MAR", "MORNING", "hall")


def echo(id, day, month, time, place, people, pages, names=(), places=(),
         leads=(), count=False, show=None):
    """leads: (echo id, the words in this echo that point to it).
    show: what is on screen above the text, ("portrait", name) or
    ("pic", name); None for the text alone."""
    return {"id": id, "day": day, "month": month, "time": time, "place": place,
            "people": list(people), "pages": pages, "names": list(names),
            "places": list(places), "leads": list(leads), "count": count,
            "show": show}


ECHOES = [
    echo("arrive", 28, "FEB", "EVENING", "hall", ["isobel", "hugh"], [
        "Rain on the door. A girl in a wet cloak, a box at her feet. "
        "HUGH WYLIE: 'Miss Halliday. You are welcome to Braehead, though "
        "you find us in black. My mother is a week in the ground.'",
        "ISOBEL: 'I am sorry for it, sir. My father said I was to keep your "
        "sister company, and be of use.' HUGH: 'Margaret will be glad of "
        "you. The house has not been easy since September.'",
        "ISOBEL: 'Not easy, sir?' HUGH: 'Stones at the windows. The "
        "bedclothes pulled off my mother in the night. Ask Lowry, she will "
        "tell you more than you want. She sits up with Margaret in the "
        "kitchen. They will be there tonight.'",
        "HUGH: 'Lowry will show you your room in the morning. Go up and "
        "sleep, miss. You are white as the wall.'",
    ], names=["mwylie", "lowry"], places=["kitchen", "room"],
       leads=[("kitchen", "They will be there tonight.")],
       show=("portrait", "isobel")),

    echo("kitchen", 28, "FEB", "NIGHT", "kitchen", ["lowry", "mwylie"], [
        "The fire banked. Two women, and a pot of something going cold. "
        "LOWRY: 'She's a slip of a thing for a house like this.' MARGARET "
        "WYLIE: 'She is eighteen, Meg, and a long way from home.'",
        "LOWRY: 'I know who it was in September, so I do. Janet Boyd. She "
        "came to the door begging in August and the mistress turned her "
        "off. Her and that daughter of hers, Bessie, down at Brown's Bay.'",
        "MARGARET WYLIE: 'Hush. You'll have the girl hearing it.' LOWRY: "
        "'She'll hear it soon enough. All the island says it.' MARGARET: "
        "'All the island says a great deal.'",
        "LOWRY: 'I'll be up at first light. The mistress's apron is gone "
        "from the press, the good one, and I'll find it if I have to turn "
        "the girl's room out.'",
    ], names=["boyd", "shaw"], places=["boyds"],
       leads=[("apron", "I'll be up at first light. ... the girl's room")], show=("portrait", "lowry")),

    echo("apron", 1, "MAR", "MORNING", "room", ["isobel", "lowry"], [
        "Grey light. LOWRY, on her knees by the bolster: 'Here it is. The "
        "mistress's apron, and tied in knots. One, two, three... five.' "
        "ISOBEL: 'I never touched it. I never saw it before.'",
        "LOWRY: 'I know you didn't, miss. It's them that did it. Loose "
        "them.' ISOBEL: 'Who is them?' LOWRY: 'You heard what's said of "
        "Janet Boyd.' ISOBEL: 'I have heard nothing. I came last night.'",
        "Isobel's hands shake on the knots. LOWRY: 'There. There now. The "
        "master says Mr Gordon is to come and pray with you this evening, "
        "and the family with him.'",
    ], names=["gordon"],
       leads=[("fit", "Mr Gordon is to come ... this evening")], show=("portrait", "isobel")),

    echo("fit", 1, "MAR", "EVENING", "room", ["isobel", "hugh", "mwylie",
                                               "gordon"], [
        "Candles. Mr Gordon reading. Isobel stiffens, cries out, and falls "
        "against the bed. HUGH: 'Hold her! Hold her arms!'",
        "ISOBEL: 'A woman. There, by the bed. An old woman in a blue "
        "cloak.' Nobody else in the room sees anything. MARGARET WYLIE, "
        "slowly: 'A blue cloak. That is Janet Boyd to the life.'",
        "ISOBEL: 'I do not know her name. I do not know anyone here.' "
        "MR GORDON: 'The Lord will tell us her name, child.' HUGH: 'Write "
        "it down, Margaret. Janet Boyd. The first of March, at the "
        "evening prayers.'",
        "HUGH: 'Dickey will fetch her here in the morning, and the "
        "daughter with her.' MR GORDON: 'And I will ride to Carrickfergus "
        "and dine with Mayor Ellis the day after tomorrow. He likes to be "
        "told first.'",
    ], names=["dickey", "ellis"], places=["parlour"],
       leads=[("brownsbay", "an old woman ... by the bed (where was she?)"),
              ("fetched", "Dickey will fetch her here in the morning"),
              ("parlour", "dine with Mayor Ellis the day after tomorrow")],
       count=True, show=("portrait", "gordon")),

    # Left to the player: Isobel cried that Janet Boyd was at the bed on the
    # first of March, at evening prayers. Where was Janet Boyd?
    echo("brownsbay", 1, "MAR", "EVENING", "boyds", ["boyd", "shaw"], [
        "A small house, a turf fire, nets drying on the rafters. Janet Boyd "
        "is mending one. Her blue cloak hangs by the door. Bessie is "
        "kneading tomorrow's bread.",
        "BESSIE: 'Sam Dickey asked was I going to the fair.' JANET: 'And "
        "what did you tell him?' BESSIE: 'I told him I'd see.' JANET: "
        "'Good girl. Make him wait.'",
        "They laugh. Janet threads the needle again: her eyes are not what "
        "they were. Neither of them leaves the house all evening.",
    ], show=("pic", "brownsbay")),

    echo("fetched", 2, "MAR", "MORNING", "hall", ["isobel", "dickey", "boyd",
                                                  "shaw"], [
        "DICKEY, at the door, cap in hand: 'I've brought them, miss. Is "
        "that them? The old one and her daughter. That'll be them, will "
        "it?'",
        "Isobel looks at the two women and her face goes white. She sinks "
        "back in the chair. DICKEY: 'There. You see. As soon as she seen "
        "them.' JANET BOYD: 'The girl's ill. Somebody get her water.'",
        "JANET BOYD: 'I never set foot in this house since the mistress "
        "sent me away, and that's the truth before God.' BESSIE, very "
        "quiet: 'Mammy.'",
    ], show=("portrait", "dickey")),

    echo("parlour", 3, "MAR", "NOON", "parlour", ["ellis", "gordon"], [
        "A good fire, a better dinner. MAYOR ELLIS: 'Two already, Mr "
        "Gordon! Before the Assizes have so much as packed. Carrickfergus "
        "will be the talk of Dublin.'",
        "MR GORDON: 'There is a Janet Moore on the island, Mr Mayor. She "
        "comes late to the sacrament and leaves early.' MAYOR ELLIS: 'Then "
        "send for her. If the girl knows her face, the Lord has spoken. If "
        "she does not, the Lord is being careful.'",
        "MAYOR ELLIS: 'I always find, Mr Gordon, that a test works best "
        "when one knows the answer first.' He helps himself to the goose.",
    ], names=["moore"], show=("portrait", "ellis")),
]

# 1985: shown after the echo named (or "start", before the first tuning).
NOW = [
    {"after": "start", "pages": [
        "ISLANDMAGEE, 1985. Braehead House is to be sold in May. Ruth "
        "Agnew, Carrickfergus Borough Council, is to list what is in it. "
        "The attic is the last job. The attic is always the last job.",
        "Under a dust sheet: a wireless set, older than her father, with a "
        "paper tag tied to the dial. The writing is very old. She plugs it "
        "in anyway.",
    ]},
    {"after": "arrive", "pages": [
        "The valves tick as they cool. Ruth sits on the floor of the attic "
        "for a long time. Then she gets her notebook out of her bag.",
        "RUTH (notebook): 'Kitchen. Tonight. 28th Feb. Who was in it?'",
    ]},
    {"after": "fit", "pages": [
        "The phone downstairs. The council: is the list done? Ruth says "
        "nearly. She goes back up the stairs two at a time.",
        "RUTH (notebook): 'The girl said a woman was at the bed. Nobody "
        "else saw her. So where was Janet Boyd that evening?'",
    ]},
]

# The ledger: the moment Isobel cried out against each woman, and the truth.
# answer: (the place or person, the echo that shows it)
LEDGER = [
    {"accused": "boyd", "moment": "fit",
     "where": ("boyds", "brownsbay"), "named": ("lowry", "kitchen")},
    {"accused": "shaw", "moment": "fetched",
     "where": ("boyds", "brownsbay"), "named": ("lowry", "kitchen")},
    {"accused": "moore", "moment": None,       # her echoes come next
     "where": None, "named": ("gordon", "parlour")},
]
CONFIRM = 3        # answers confirmed three at a time
