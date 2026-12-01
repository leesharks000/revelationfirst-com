#!/usr/bin/env python3
"""Revelation rearranged from the centre outward, with its images compressed (03:20, 03:21). The order of telling follows the order of place. Every statement carries its verses; the script checks each reference and counts what is covered."""
import re, pathlib
D = pathlib.Path(__file__).resolve().parent; R = D.parents[2]
ALL = [l.split("\t", 1)[0][4:] for l in (R/"data/corpora/gnt-nestle1904/text/Rev.txt").read_text().split("\n") if "\t" in l]
S = [
("0. On the throne", """A throne stood in heaven, and one was seated on it, in look like jasper and carnelian (4:2-3). In the right hand lay a book, written inside and on the back, shut with seven seals (5:1). This is the one who is and was and is coming, the Almighty, who lives for ever (1:8).

The seated one speaks once more, at the end: Behold, I make all things new. Write. It is done. I am the Alpha and the Omega. To the thirsty I will give from the spring of the water of life, freely. The one who overcomes will inherit these things. The cowardly and the liars have their part in the lake (21:5-8).

From this face those on earth beg the rocks to hide them (6:16). From this face, at the last, earth and heaven flee, and no place is found for them (20:11)."""),
("1. In the midst", """A Lamb, standing, as slain, with seven horns and seven eyes (5:6). He was announced as the Lion of Judah, the Root of David, who overcame (5:5). He came and took the book out of the right hand (5:7).

He opened the seals: the first (6:1), the second (6:3), the third (6:5), the fourth (6:7), the fifth (6:9), the sixth (6:12). He opened the seventh, and there was silence in heaven about half an hour (8:1).

The Lamb in the midst of the throne shepherds those in white and leads them to springs of the water of life (7:17). A child, born to rule the nations with an iron rod, is caught up to God and to his throne (12:5)."""),
("2. Around", """A rainbow, like emerald (4:3). Twenty-four thrones, and on them twenty-four elders, in white, with gold crowns (4:4). Four living creatures, full of eyes before and behind: like a lion, like a calf, with a face as of a man, like an eagle flying; six wings each; day and night they do not rest: Holy, holy, holy (4:6-8). Around these, angels, ten thousands of ten thousands (5:11).

What they do, they do again and again. The creatures give glory; the elders fall, and throw their crowns before the throne: You are worthy, for you made all things (4:9-11). When the Lamb takes the book they fall before him, each with a harp and gold bowls of incense, which are the prayers of the holy ones, and they sing a new song: You were slain, and bought for God with your blood out of every tribe and tongue and people and nation (5:8-10). The angels: Worthy is the Lamb that was slain (5:12). Every made thing in heaven, on earth, under the earth and on the sea answers; the creatures say Amen; the elders fall (5:13-14). So again at the multitude (7:11-12), at the seventh trumpet (11:16-18), and at the fall of the city (19:4).

What goes out from here. At each of the first four seals one creature says: Come (6:1, 6:3, 6:5, 6:7). One of the creatures hands the seven angels seven gold bowls full of the anger of God (15:7). One of the elders tells the seer not to weep (5:5); one asks him who those in white are, and tells him (7:13-14)."""),
("3. Before", """Seven lamps of fire, burning, which are the seven spirits (4:5). A sea of glass, like crystal (4:6). Later it is mixed with fire, and those who overcame the beast stand on it with harps and sing the song of Moses and of the Lamb (15:2-4).

A strong angel asks who is worthy to open the book. No one in heaven, on earth or under the earth can. The seer weeps much (5:2-4).

The golden altar. Under it the souls of the slain cry: How long? Each is given a white robe and told to rest a little while (6:9-11). An angel stands at it with a gold censer; the smoke of the incense goes up with the prayers; he fills the censer with the altar's fire and throws it on the earth (8:3-5). A voice from its horns looses the four angels at the great river (9:13-14). The altar itself says: True and just are your judgments (16:7).

Those who are brought to stand here. A multitude no one can count, of every nation, in white, with palms: Salvation to our God and to the Lamb. They came out of the great affliction and washed their robes white in the blood of the Lamb. They serve day and night. They will not hunger or thirst, and God will wipe every tear from their eyes (7:9-10, 7:15-16). The hundred and forty-four thousand sing a new song that no one else can learn (14:3). A great crowd: Hallelujah. The marriage of the Lamb has come, and his wife has made herself ready, in fine linen, bright and clean. Blessed are those called to the supper (19:1-3, 19:6-9). And at the end the dead, great and small: books are opened, and another book, which is of life, and each is judged by what was done (20:12)."""),
("4. Out of it", """Lightnings, voices, thunders (4:5). They come again at the seventh seal, the seventh trumpet and the seventh bowl, each time with more: an earthquake; hail; an earthquake such as never was (8:5, 11:19, 16:18).

A voice: It is done (16:17). A voice: Praise our God, all you his slaves, small and great (19:5). A voice: Behold, the tent of God is with humankind, and he will tent with them; and death will be no more (21:3-4).

A river of the water of life, bright as crystal (22:1)."""),
("5. The temple and the sky", """Heaven outside the room.

The trumpets. Seven angels who stand before God are given seven trumpets (8:2, 8:6). They sound: the first (8:7), the second (8:8), the third (8:10), the fourth (8:12), the fifth (9:1), the sixth (9:13), the seventh (11:15). At the seventh, great voices: The kingdom of the world has become our Lord's and his Christ's. The temple of God in heaven is opened, and the ark of his covenant is seen (11:15, 11:19). An eagle in mid-heaven: Woe, woe, woe (8:13).

The sign. A woman clothed with the sun, the moon under her feet, a crown of twelve stars, crying out in labour. A great red dragon, seven heads, ten horns; his tail drags a third of the stars. He stands before her to eat the child (12:1-4). War in heaven: Michael and his angels against the dragon. The dragon is thrown down to the earth. A voice: Now has come the salvation. They overcame him by the blood of the Lamb and the word of their witness. Woe to the earth and the sea (12:7-12).

The three angels. One, with an eternal gospel: Fear God. A second: Fallen is Babylon. A third: whoever worships the beast will drink the wine of anger unmixed (14:6-11). A voice: Blessed are the dead who die in the Lord from now on (14:13).

The cloud. On a white cloud one like a son of man, a gold crown, a sharp sickle. An angel out of the temple cries to him: Reap. Another angel out of the temple, with a sickle; another from the altar, who has charge of the fire (14:14-15, 14:17-18).

The bowls made ready. Seven angels with the seven last plagues. The temple of the tent of witness is opened. They come out in clean linen, gold at the breast. The temple fills with smoke, and no one can go in until the plagues are finished (15:1, 15:5-6, 15:8). A great voice out of the temple: Go, pour out (16:1).

The rider. Heaven opened: a white horse. The one seated on it is called Faithful and True. His eyes a flame; on his head many diadems; a name written that no one knows but himself; a robe dipped in blood. His name is called the Word of God. The armies of heaven follow on white horses. From his mouth a sharp sword. On the robe and on the thigh: King of kings and Lord of lords (19:11-16). An angel standing in the sun calls the birds to the great supper (19:17-18)."""),
("6. The earth and the sea", """*The seals arriving.* One: a white horse, a bow, a crown, conquering (6:2). Two: a red horse; peace taken from the earth; a great sword (6:4). Three: a black horse, a balance; a measure of wheat for a day's wage; do not harm the oil and the wine (6:5-6). Four: a pale horse, Death, and Hades after; a fourth of the earth (6:8). Six: an earthquake; the sun black as sackcloth, the moon as blood; stars fall as a fig tree drops its figs; the sky rolled up like a book; kings and slaves hide in caves (6:12-15, 6:17). Between the sixth and the seventh: four angels at the four corners hold the four winds; an angel from the sunrise has the seal of the living God; a hundred and forty-four thousand are sealed, twelve thousand from each tribe (7:1-8).

*The trumpets arriving.* One: hail and fire mixed with blood; a third of the earth, a third of the trees, all green grass burnt (8:7). Two: a mountain of fire thrown into the sea; a third of the sea blood (8:8-9). Three: a star, Wormwood, on the rivers and springs (8:10-11). Four: a third of sun, moon and stars struck dark (8:12). Five: locusts out of the smoke, like horses made ready for war, faces as of men, hair as of women, teeth as of lions, tails as of scorpions; five months; they do not kill (9:3-10). Six: four angels loosed at the Euphrates; horsemen, two hundred million; fire, smoke and sulphur; a third killed; the rest do not turn (9:14-21). Between the sixth and the seventh: a strong angel comes down wrapped in cloud, a rainbow on his head, his face as the sun, his feet as pillars of fire, a little book open in his hand; right foot on the sea, left on the land. Seven thunders speak, and the seer is told to seal it and not write. The angel swears by the one who made heaven and earth and sea: no more delay. The seer takes the little book and eats it; sweet in the mouth, bitter in the belly. You must prophesy again (10:1-11). A reed is given: measure the temple and the altar, leave the outer court; the nations will trample the holy city forty-two months (11:1-2). Two witnesses in sackcloth, twelve hundred and sixty days: two olive trees, two lampstands. Fire from their mouth; power to shut the sky so that no rain falls, and to turn water to blood. The beast kills them. Their bodies lie in the street of the great city, which is called in spirit Sodom and Egypt, where their Lord was crucified: three days and a half. Breath of life enters them. They go up in the cloud. An earthquake; a tenth of the city falls (11:3-13).

*The woman and the dragon.* She flees to the wilderness, to a place made ready, twelve hundred and sixty days (12:6). The dragon, thrown down, hunts her. She is given the two wings of the great eagle. The serpent pours a river from his mouth; the earth opens and swallows it. He goes to make war on the rest of her seed, and stands on the sand of the sea (12:13-18).

*The two beasts.* Out of the sea: ten horns, seven heads; like a leopard, feet as a bear's, mouth as a lion's. The dragon gives it his power and his throne. One head as slain, and healed. Forty-two months. War on the holy ones (13:1-10). Out of the earth: two horns like a lamb, and it speaks like a dragon. It makes an image of the first beast and gives it breath. A mark on the right hand or the forehead, without which no one buys or sells. Its number is six hundred and sixty-six (13:11-18).

*Zion and the harvest.* On Mount Zion the Lamb, and with him a hundred and forty-four thousand with his name and his Father's name on their foreheads. Firstfruits. They follow the Lamb wherever he goes (14:1-2, 14:4-5). The earth is reaped. The vine of the earth is gathered and trodden in the winepress outside the city: blood to the horses' bridles, sixteen hundred stadia (14:16, 14:19-20).

*The bowls arriving.* One: on the earth; a sore on those with the mark (16:2). Two: the sea becomes blood as of a dead man (16:3). Three: rivers and springs become blood; the angel of the waters says: You are just (16:4-6). Four: on the sun; people are scorched, and curse (16:8-9). Five: on the throne of the beast; its kingdom goes dark (16:10-11). Six: the Euphrates dries, a road for the kings from the sunrise; three unclean spirits like frogs gather the kings to Harmagedon. Behold, I come as a thief (16:12-16). Seven: on the air; the great city splits in three; islands flee; hail the weight of a talent (16:19-21).

*The great city.* In a wilderness, a woman seated on a scarlet beast, in purple and scarlet, a gold cup in her hand, on her forehead a name: Mystery, Babylon the great. She is drunk with the blood of the holy ones. The beast was, and is not, and is about to come up. The seven heads are seven mountains, and seven kings. The ten horns are ten kings, who will hate the whore and burn her (17:1-7, 17:9-18). An angel: Fallen, fallen. A voice: Come out of her, my people. In one hour. The kings, the merchants and the shipmasters stand far off and weep. Their cargo: gold, silver, pearls, linen, purple, silk, ivory, cinnamon, wine, oil, wheat, cattle, horses, and bodies, and the lives of people. A strong angel throws a millstone into the sea. No harp, no mill, no lamp, no voice of bridegroom and bride is heard in her again. In her was found the blood of prophets (18:1-24).

*The last battles.* The beast and the kings make war on the rider. The beast and the false prophet are taken; the rest are killed by the sword from his mouth, and the birds are filled (19:19, 19:21). Thrones: those beheaded for the witness live and reign a thousand years. The first resurrection (20:4-6). The adversary is loosed; Gog and Magog; they surround the camp of the holy ones and the beloved city; fire comes down (20:7-9). The sea, Death and Hades give up their dead (20:13)."""),
("7. Under", """The abyss. A star fallen from heaven is given the key of its shaft; smoke goes up as from a great furnace (9:1-2). Its angel is king over the locusts: Abaddon, Apollyon (9:11). The beast comes up out of it (11:7, 17:8). An angel with the key and a great chain binds the dragon a thousand years and seals it over him (20:1-3).

The lake of fire and sulphur. The beast and the false prophet, alive (19:20). The devil (20:10). Death and Hades, and whoever is not found written in the book of life. This is the second death (20:14-15)."""),
("8. The seven assemblies", """Each: who speaks; what is known; what is promised to the one who overcomes.

Ephesus. The one who holds the seven stars and walks among the lampstands. You tested the false apostles. You left your first love. The tree of life (2:1-7).

Smyrna. The first and the last, who was dead and lived. Your affliction and your poverty, but you are rich. Ten days. Be faithful to death. The crown of life; no hurt from the second death (2:8-11).

Pergamum. The one with the sharp two-edged sword. You live where the adversary's throne is. Antipas, my witness. Some hold the teaching of Balaam. Hidden manna, a white stone, a new name (2:12-17).

Thyatira. The Son of God, eyes as flame, feet as bronze. Your last works are more than the first. You put up with Jezebel. Authority over the nations; the morning star (2:18-29).

Sardis. The one who has the seven spirits and the seven stars. You have a name that you live, and you are dead. Wake. White garments; a name not wiped from the book of life (3:1-6).

Philadelphia. The holy, the true, who has the key of David. An open door. Little power, and you kept my word. A pillar in the temple; the name of God, of the new Jerusalem, and my new name (3:7-13).

Laodicea. The Amen, the faithful witness, the beginning of God's creation. Neither cold nor hot. You say, I am rich; you are wretched, poor, blind, naked. Buy gold refined by fire. I stand at the door and knock. To sit with me in my throne, as I sat with my Father in his (3:14-22)."""),
("9. The island", """John, on the island called Patmos, for the word of God and the witness of Jesus, in spirit on the Lord's day, hears behind him a great voice as of a trumpet: Write what you see in a book and send it to the seven assemblies (1:9-11).

He turns. Seven gold lampstands, and in their midst one like a son of man: a robe to the feet, gold at the breast; head and hair white as wool, as snow; eyes as a flame; feet like bronze fired in a furnace; a voice as of many waters; seven stars in the right hand; a sharp two-edged sword from the mouth; a face as the sun (1:12-16).

He falls at his feet as dead. The right hand is laid on him: Do not fear. I am the first and the last, and the living one. I was dead, and behold, I am alive for ever, and I have the keys of Death and of Hades. Write (1:17-20).

A door stands open in heaven, and the first voice: Come up here (4:1).

The heading. The revelation of Jesus Christ, which God gave him, and he sent by his angel to his slave John. Blessed is the one who reads it aloud, and those who hear and keep it. The time is near (1:1-3). John to the seven assemblies in Asia: grace and peace from the one who is and was and is coming, from the seven spirits before his throne, and from Jesus Christ, the faithful witness, firstborn of the dead. He comes with the clouds, and every eye will see him (1:4-7).

The close. These words are faithful and true. Behold, I come quickly. John falls before the angel, and is told: Do not. I am a fellow slave. Worship God. Do not seal the words of this book. I, Jesus, sent my angel. I am the root and the offspring of David, the bright morning star. The Spirit and the bride say: Come. A warning against adding and against taking away. Yes, I come quickly. Amen. Come, Lord Jesus (22:6-21)."""),
("The centre, come down", """A new heaven and a new earth; the sea is no more. The holy city, new Jerusalem, coming down out of heaven from God, made ready as a bride (21:1-2).

From a great high mountain the seer is shown it. Its light is like jasper. A wall great and high; twelve gates, twelve angels, the names of the twelve tribes; twelve foundations, with the twelve names of the twelve apostles of the Lamb. It is measured with a gold reed: foursquare, twelve thousand stadia, the length and the breadth and the height equal; the wall a hundred and forty-four cubits. The wall is jasper; the city pure gold, like glass. The foundations are twelve stones. The twelve gates are twelve pearls, each gate of one pearl. The street is gold, as glass that is seen through (21:9-21).

There is no temple in it: the Lord God the Almighty is its temple, and the Lamb. It needs no sun or moon: the glory of God lights it, and its lamp is the Lamb. The nations walk by its light. Its gates are never shut. There is no night there (21:22-27).

The river comes out from the throne of God and of the Lamb, down the middle of the street. On this side and that, the tree of life, twelve fruits, one each month; its leaves are for the healing of the nations. No curse any more. The throne of God and of the Lamb is in it. His slaves see his face, and his name is on their foreheads. They reign for ever (22:2-5)."""),
]
LINE = [
("On the throne", "Throne. One seated: jasper, carnelian. In the right hand a book, sealed seven times."),
("In the midst", "Lamb, standing, slain. Seven horns, seven eyes. Takes the book. Opens: one, two, three, four, five, six. Seven: silence, half an hour."),
("Around", "Rainbow, emerald. Twenty-four thrones. Elders, white, gold crowns. Four creatures, all eyes: lion, calf, face of a man, eagle. Six wings. Holy, holy, holy. Angels, ten thousands of ten thousands. Crowns thrown down. Harps. Bowls of incense. A new song. Come. Come. Come. Come."),
("Before", "Seven lamps. Sea of glass. Golden altar; under it the slain: How long? White robes. A censer; fire thrown down. A multitude no one can count: white, palms. Every tear wiped. The dead, great and small. Books opened."),
("Out of it", "Lightning. Voices. Thunder. It is done. A river."),
("The temple and the sky", "Seven trumpets. An eagle: Woe, woe, woe. Temple open; the ark. A woman: sun, moon, twelve stars, in labour. Red dragon, seven heads, ten horns. The child caught up. War; the dragon thrown down. Three angels. A white cloud; one like a son of man; a sickle. Smoke in the temple. Seven bowls. Heaven open: a white horse, eyes of flame, a robe dipped in blood, the Word of God, a sword from the mouth."),
("The earth and the sea", "White horse, bow. Red horse, sword. Black horse, balance. Pale horse, Death. Sun black, moon blood, stars falling like figs, sky rolled up. Four winds held. A hundred and forty-four thousand sealed. Hail and fire. A burning mountain into the sea. Wormwood. A third of the light. Locusts like horses. Two hundred million horsemen. An angel, one foot on sea, one on land; a little book, eaten: sweet, bitter. A reed. Two witnesses, sackcloth; dead in the street three days and a half; standing. The woman in the wilderness; eagle's wings; a river swallowed. Beast from the sea. Beast from the earth: image, mark, six hundred and sixty-six. Lamb on Zion. Harvest. Winepress; blood to the bridles. Sores. Sea of blood. Rivers of blood. Scorching sun. Dark on the beast's throne. Euphrates dry; frogs; Harmagedon. The city in three; islands gone; hail. A woman on a scarlet beast, gold cup: Babylon. Fallen, fallen. Merchants far off, weeping; cargo down to bodies and lives. A millstone. Birds fed. A thousand years. Gog and Magog; fire."),
("Under", "Shaft. Smoke. Abaddon. A chain, a thousand years. Lake of fire: beast, false prophet, devil, Death, Hades."),
("The seven cities", "Ephesus: first love left. Smyrna: poor, and rich. Pergamum: where the adversary's throne is. Thyatira: last works more than the first. Sardis: a name that you live, and dead. Philadelphia: an open door. Laodicea: neither cold nor hot."),
("The island", "Patmos. A voice behind. Seven lampstands. One like a son of man: hair white as wool, eyes flame, feet bronze, seven stars, a sword from the mouth. Fell as dead. A right hand: Do not fear. Write. A door open in heaven."),
("The centre, come down", "New heaven, new earth, no sea. A city coming down, a bride. Foursquare. Twelve gates, twelve pearls. Gold street like glass. No temple. No sun. No night. River from the throne. Tree of life, twelve fruits. His face."),
]
TREE = """Lee Sharks, 03:24: “it almost needs to be arranged as a tree - throne.room, then split parallel layers side by side”.

**Root.** Throne. One seated. Book in the right hand. Lamb in the midst. Rainbow, elders, four creatures around. Lamps, glass sea, altar before.

**First split: three, side by side.** Each leaves the room from a different place and lands on the same earth.

| | Seals | Trumpets | Bowls |
|---|---|---|---|
| from | the midst: the Lamb opens | before: seven angels; fire off the altar | around: a creature hands them out |
| 1 | white horse, bow | hail, fire, blood: a third of the earth | sores |
| 2 | red horse, sword | burning mountain: a third of the sea | the sea, blood |
| 3 | black horse, balance | Wormwood: a third of the rivers | the rivers, blood |
| 4 | pale horse, Death | a third of sun, moon, stars | the sun scorches |
| 5 | the slain under the altar: How long? | the shaft opened; locusts | dark on the beast's throne |
| 6 | sun black, moon blood, stars fall, sky rolled up | Euphrates: four angels, two hundred million | Euphrates dry; frogs; Harmagedon |
| between | four winds held; the sealed; the multitude | little book eaten; a reed; two witnesses | nothing |
| 7 | silence, half an hour | the kingdom has become our Lord's; the ark seen | It is done; the city in three |
| the room answers | lightning, voices, thunder, earthquake | the same, and hail | the same, and an earthquake such as never was |

**The rings, and what each sends out.**

| Ring | What is there | What leaves it |
|---|---|---|
| On the throne | one seated; the book | the book, into the Lamb's hand; the last words: It is done |
| In the midst | the Lamb | the seven seals, opened one by one |
| Around | rainbow, elders, four creatures, angels | Come, four times, at seals 1 to 4; the seven bowls, handed over by one creature; the elders' falling at trumpet 7 |
| Before | lamps, glass sea, altar | the seven trumpets, by the angels who stand there; the slain at seal 5; fire thrown down after seal 7; a voice at trumpet 6; the altar's word at bowl 3 |
| Out of it | lightning, voices, thunder | the answer at each seventh; the voice at bowl 7; at the end, the river |

So in the columns above, the room itself acts at seals 1, 2, 3, 4, 5 and 7, at trumpets 6 and 7, and at bowls 3 and 7. Everywhere else it has sent and does not act.

**Second split: two, side by side.** Everything on one side has its double on the other.

| The Lamb's side | The dragon's side |
|---|---|
| a woman: sun, moon, twelve stars | a woman: purple, scarlet, a gold cup |
| in labour; fled to the wilderness | seated on a beast, in a wilderness |
| a lamb, standing, as slain | a beast, one head as slain, and healed |
| seven horns, seven eyes | seven heads, ten horns |
| a name on the foreheads | a mark on hand or forehead |
| a hundred and forty-four thousand | six hundred and sixty-six |
| the throne | the adversary's throne; the beast's throne |
| two witnesses | a false prophet |
| a white horse; the armies of heaven | the kings of the earth, gathered |
| the supper of the marriage | the supper of the birds |
| a city coming down, a bride | a city thrown down, a millstone |
| a river, a tree | a lake of fire |

**The edge.** Seven cities. An island. One man, turning at a voice behind him.

**The end.** The root, on the ground: the throne in a city with no temple, a river running from it down the street.
"""
def refs(t):
    out = []
    for grp in re.findall(r"\(([0-9:,\- ]+)\)", t):
        for r in grp.split(","):
            r = r.strip(); m = re.fullmatch(r"(\d+):(\d+)(?:-(\d+))?", r); assert m, r
            c, a, b = int(m[1]), int(m[2]), int(m[3] or m[2])
            for v in range(a, b + 1): assert f"{c}:{v}" in ALL, f"{c}:{v}"; out.append(f"{c}:{v}")
    return out
cov = set(); per = []
for name, t in S: r = refs(t); cov |= set(r); per.append((name, len(set(r)), len(re.findall(r"\S+", t))))
miss = [v for v in ALL if v not in cov]
SIM = [("Seal", ["6:1", "6:3", "6:5", "6:7", "6:9", "6:12", "8:1"], ["6:1", "6:3", "6:5", "6:7", "—", "—", "—"], ["—"] * 4 + ["6:9-11", "—", "8:3-5"], ["6:2", "6:4", "6:5-6", "6:8", "—", "6:12-17", "—"]),
       ("Trumpet", ["—"] * 7, ["—"] * 7, ["—"] * 5 + ["9:13-14", "—"], ["8:7", "8:8-9", "8:10-11", "8:12", "9:1-11", "9:14-21", "11:15-19"]),
       ("Bowl", ["—"] * 7, ["15:7"] + ["—"] * 6, ["—", "—", "16:7", "—", "—", "—", "—"], ["16:2", "16:3", "16:4-6", "16:8-9", "16:10-11", "16:12-16", "16:17-21"])]
o = ["# Revelation from the centre outward", "", "Working file, not a deposit. 2026-11-29.", "",
 "Lee Sharks, 03:20: “please prepare an edition of revelation rearranged from the center outward. this is hard to do because some of the temporality is simultaneous on either side of the center. her the linear narrative follows the spatial narrative, from center out”. 03:21: “and compress the images.”", "",
 f"The order of telling is the order of place, as THRONE.md has it: on the throne, in its midst, around, before, out of it; then heaven outside the room; then earth and sea; then what is under; then the seven cities; then the island where the seer is. Inside each place the book's own order is kept, so time still runs forward within a ring. Each image is given once, where it stands, with every verse that returns to it. The English is a compression made from the seated Greek (Nestle 1904). It is not a translation, and it is no existing version. {sum(p[2] for p in per)} words; {len(cov)} of {len(ALL)} verses are carried by a reference.", "",
 "One decision is the editor's. The city of chapters 21 and 22 is put last. It is the centre again, on the earth, with the rings gone; set first it would undo the going out. It can be moved.", ""]
o += ["## The line", "", "Lee Sharks, 03:22: “very staccato, little narrative framing: throne, book in right hand, lamb - center outward, a to b to c in a line”.", ""]
for n, t in LINE: o += [f"**{n}.** {t}", ""]
o += [f"{sum(len(re.findall(r'[^ ]+', t)) for _, t in LINE)} words. The same again follows, opened out, with its verses.", ""]
o += ["## The tree", "", TREE]
for name, t in S: o += [f"## {name}", "", t, ""]
o += ["## Where the same moment stands in several places", "", "The three sevens happen at once on both sides of the centre. Read across a row for one moment; read down a column for one place.", "",
 "| | | In the midst | Around | Before | Earth, sea, sky |", "|---|---|---|---|---|---|"]
for nm, mid, ar, be, ea in SIM:
    for i in range(7): o.append(f"| {nm} | {i+1} | {mid[i]} | {ar[i]} | {be[i]} | {ea[i]} |")
o += ["", "The seals are opened at the centre and land on the earth. The trumpets are sounded in heaven outside the room and nothing at the centre moves for them, except the altar's voice at the sixth. The bowls are handed out from the ring around, once, and after that only the altar speaks. At each seventh the centre answers with lightning, voices and thunder (8:5, 11:19, 16:18).", "",
 "## Count", "", "| Place | Verses | Words |", "|---|---|---|"] + [f"| {n} | {v} | {w} |" for n, v, w in per]
o += ["", f"Verses not carried by any reference ({len(miss)}): " + (", ".join(miss) if miss else "none") + ".", "", "These are refrains, connectives and repeated formulas, or details dropped in compressing. They are listed so that nothing is silently lost."]
(D/"REVELATION-CENTRE-OUT.md").write_text("\n".join(o) + "\n"); print(len(cov), len(ALL), len(miss), miss)
