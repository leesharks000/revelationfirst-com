import json
F=[
{"id":"W1","member":"A presiding figure takes bread, blesses or gives thanks over it, breaks it and gives it out; the gathered company eats (and, at the last meal, a cup is taken with thanksgiving and given to all to drink)","matthew":"14:19; 15:36; 26:26-27"},
{"id":"W2","member":"The food/cup of the meal is identified with the presider's own body and blood: covenant blood poured out for many, for remission of sins - the meal as covenant/sacrificial act","matthew":"26:26-28; cf. 20:28"},
{"id":"W3","member":"The meal points forward to an eschatological banquet: eating/drinking anew in the coming kingdom, reclining with the patriarchs, a royal wedding feast, the bridegroom's feast","matthew":"26:29; 8:11; 22:1-10; 25:10; 9:15"},
{"id":"W4","member":"Admission to the table is reversed or contested: the expected/invited guests (sons of the kingdom) are excluded or refuse, outsiders (from east and west, from the roads, bad and good, Gentile 'dogs' under the table) are brought in; one unfit guest is cast out","matthew":"8:11-12; 22:3-14; 15:26-27; 21:31; 25:10-12"},
{"id":"W5","member":"Table fellowship with the impure/marginal (tax collectors and sinners) is criticised by purity-keepers and defended by the presider","matthew":"9:10-13; 11:19"},
{"id":"W6","member":"Purity and permission rules about food are stated and contested or overruled: handwashing before bread, what enters the mouth, Sabbath eating, holy bread lawful only to priests, cleansing the cup","matthew":"15:1-20; 12:1-8; 23:25-26"},
{"id":"W7","member":"Rank and order of seats/places: the first couch at dinners and chief seats are coveted and condemned; requests for places at right and left are refused; the greatest must become servant; first/last reversed","matthew":"23:6-12; 20:20-28; 18:1-4; 19:30; 20:16"},
{"id":"W8","member":"Enthronement: the Son of Man sits on a throne of glory / at the right hand (Ps 110 'sit at my right'), and his followers will sit on twelve thrones judging the tribes","matthew":"19:28; 25:31; 22:44; 26:64; 20:21-23"},
{"id":"W9","member":"Serving food as the measure: the servant (diakonos) role, the faithful slave who gives food in season vs the one who eats and drinks with drunkards, feeding the hungry least = feeding the king; women/angels serve","matthew":"20:26-28; 23:11; 24:45-49; 25:35-45; 8:15; 27:55; 4:11"},
{"id":"W10","member":"The table company is the Twelve; a betrayer is among those dipping in the same dish; disciples act as intermediaries distributing to the crowd","matthew":"26:20-25; 14:19; 15:36"},
{"id":"W11","member":"Feast calendar: the meal is prepared as Passover on the first day of unleavened bread, at evening, closed with hymn-singing","matthew":"26:2, 26:17-20, 26:30"},
{"id":"W12","member":"Fasting/abstaining versus feasting and the cup of suffering: no fasting while the bridegroom is present; John neither eating nor drinking vs the Son of Man eating and drinking; vow not to drink the vine's fruit until the kingdom; 'can you drink my cup'","matthew":"9:14-15; 11:18-19; 26:29; 20:22-23; 26:39,42"}
]
json.dump(F,open('/tmp/blind3/features.json','w'),ensure_ascii=False,indent=1)
