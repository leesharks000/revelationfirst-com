import json
F=json.load(open('/tmp/blind3/features.json'))
ids=[f['id'] for f in F]
def m(d):
    out={}
    for i in ids:
        if i in d:
            w,n=d[i]; out[i]={"present":1,"words":w,"note":n}
        else: out[i]={"present":0,"words":"","note":""}
    return out
C={}
C['C01']=m({
 'W2':("σφάξουσιν αὐτὸ ... λήμψονται ἀπὸ τοῦ αἵματος ... ὄψομαι τὸ αἷμα (12:6-7,13)","relational: sacrificial meal whose blood protects; animal victim, not presider's body; not covenant"),
 'W4':("ἕκαστος πρόβατον κατ’ οἴκους πατριῶν ... συλλήμψεται ... τὸν γείτονα (12:3-4)","relational: admission by household/neighbour, not contested"),
 'W6':("οὐκ ἔδεσθε ... ὠμὸν οὐδὲ ἡψημένον ... ἄζυμα ἐπὶ πικρίδων (12:8-10)","relational: food rules stated and kept, not overruled"),
 'W10':("κατὰ ἀριθμὸν ψυχῶν ... συναριθμήσεται (12:4)","relational: company fixed by count; no Twelve, no betrayer"),
 'W11':("πάσχα ἐστὶν Κυρίῳ ... τῇ τεσσαρεσκαιδεκάτῃ ... πρὸς ἑσπέραν ... ἑορτάσετε (12:6,11,14)","Passover at evening, feast as memorial")})
C['C02']=m({
 'W1':("הכוהן ישלח ידו לרשונה להברך בראשית הלחם והתירוש (1QS 6:4-6); [הוא מ]ברך את רשית הלחם (1QSa 2:19)","1QS extant; 1QSa partly restored. Presider is the priest, not the messiah"),
 'W3':("באחרית הימים (1QSa 1:1); משיח ישראל ידיו בלחם (1QSa 2:20)","extant letters for both phrases; future messianic meal"),
 'W4':("אנשי השם [קריאי] מועד לעצת היחד (1QSa 2:11,13)","relational: company of the summoned/renowned; 'called' (קריאי) is restored; kept, not reversed"),
 'W7':("איש כתכונו ישבו (1QS 6:4); הכוהנים ישבו לרשונה והזקנים בשנית (6:8); איש לפי כבודו (1QSa 2:14,16,21)","extant; rank kept and enforced, including priest before messiah (2:19-20)"),
 'W10':("עשרה אנשים ... אל ימש מאתם איש כוהן (1QS 6:3-4); עד עשרה אנש[ים] (1QSa 2:22)","relational: quorum of ten with a priest; 1QS extant; no betrayer")})
C['C03']=m({
 'W1':("προσεύχονται τῷ θεῷ θυμήρη γενέσθαι ... τὴν εὐωχίαν (66)","relational: collective prayer over the feast; the president (πρόεδρος) expounds scripture, does not bless or break bread"),
 'W6':("ἄζυμοι μὲν οἱ ἄρτοι ... τῇ κρατίστῃ τῶν ἱερέων ἀπονεμηθῆναι ... ἀπέχεσθαι δὲ τῶν αὐτῶν (81-82); τράπεζα καθαρὰ τῶν ἐναίμων (73)","relational: holy unleavened bread reserved to priests, rule kept (others abstain) - Matthew 12:4 overrides the same rule"),
 'W7':("οἱ πρεσβύτεροι κατακλίνονται ταῖς εἰσκρίσεσιν ἀκολουθοῦντες (67); χωρὶς ... ἐπὶ δεξιά ... ἐπ’ εὐώνυμα (69); ἐν αἷς ἐδήλωσα τάξεσι (75)","relational: ranked reclining by seniority in philosophy, men right, women left"),
 'W9':("διακονοῦνται δὲ οὐχ ὑπ’ ἀνδραπόδων ... ἐλεύθεροι δὲ ὑπηρετοῦσι (70-72); τοὺς διακόνους (75)","service by free young men as sons; service honoured"),
 'W11':("δι’ ἑπτὰ ἑβδομάδων ... προέορτος μεγίστης ἑορτῆς ... πεντηκοντάς (65); μίμημα ... κατὰ τὴν ἐρυθρὰν θάλασσαν (85-87); παννυχίδα (83)","relational: Pentecost eve, not Passover; the Exodus sea-crossing hymned at night"),
 'W12':("οἶνος ... οὐκ εἰσκομίζεται, ἀλλὰ ... ὕδωρ (73); νηφάλια (74); μεθυσθέντες ... τὴν καλὴν ταύτην μέθην (89)","relational: abstention from wine, 'sober drunkenness'; feasting vs abstaining set against Greek symposia (40-63)")})
C['C04']=m({
 'W1':("λαβὼν ἄρτον εὐλογήσας ἔκλασεν καὶ ἔδωκεν ... λαβὼν ποτήριον εὐχαριστήσας ἔδωκεν ... ἔπιον ἐξ αὐτοῦ πάντες (14:22-23)","near-identical"),
 'W2':("τοῦτό ἐστιν τὸ σῶμά μου ... τὸ αἷμά μου τῆς διαθήκης τὸ ἐκχυννόμενον ὑπὲρ πολλῶν (14:22,24)","lacks 'for remission of sins'"),
 'W3':("ὅταν αὐτὸ πίνω καινὸν ἐν τῇ βασιλείᾳ τοῦ Θεοῦ (14:25)",""),
 'W10':("μετὰ τῶν δώδεκα ... εἷς τῶν δώδεκα, ὁ ἐμβαπτόμενος μετ’ ἐμοῦ εἰς τὸ τρύβλιον (14:17,20)",""),
 'W11':("ὀψίας γενομένης ... ὑμνήσαντες ἐξῆλθον (14:17,26)","relational within the range: evening and hymn; Passover named only outside 14:17-26"),
 'W12':("οὐκέτι οὐ μὴ πίω ἐκ τοῦ γενήματος τῆς ἀμπέλου (14:25)","")})
C['C05']=m({
 'W1':("Μελχισεδὲκ ... ἐξήνεγκεν ἄρτους καὶ οἶνον ... ἱερεύς ... ηὐλόγησεν (Gen 14:18-19)","relational: priest-king brings out bread and wine and blesses Abram/God, not the food; no breaking"),
 'W8':("Κάθου ἐκ δεξιῶν μου (Ps 109:1); ἱερεὺς ... κατὰ τὴν τάξιν Μελχισέδεκ (109:4)","Ps 109:1 is the verse Matthew quotes at 22:44")})
C['C06']=m({
 'W1':("προκατεύχεται δ’ ὁ ἱερεὺς τῆς τροφῆς ... ἐπεύχεται πάλιν (2.131)","relational: priest prays before and after; baker sets the bread; no breaking/giving by presider"),
 'W4':("μηδενὶ τῶν ἑτεροδόξων ἐπιτέτραπται παρελθεῖν (2.129); συγκαθεζομένων τῶν ξένων (2.132); πρὶν ... τῆς κοινῆς ἅψασθαι τροφῆς ὅρκους (2.139)","relational: admission controlled by doctrine and oath; outsiders barred (guest-members admitted)"),
 'W6':("ἀπολούονται τὸ σῶμα ψυχροῖς ὕδασιν ... μετὰ ταύτην τὴν ἁγνείαν ... καθαροί (2.129)","purity washing before the meal, kept"),
 'W7':("καθισάντων μεθ’ ἡσυχίας ... ἐν τάξει (2.130,132); τοῖς πρεσβυτέροις ὑπακούουσιν (2.146)","relational: order and deference to elders kept"),
 'W9':("ὁ σιτοποιὸς ... παρατίθησι τοὺς ἄρτους, ὁ δὲ μάγειρος ... παρατίθησιν (2.130)","relational: functionaries serve; service not made the measure of greatness"),
 'W12':("ἡ διηνεκὴς νῆψις ... μετρεῖσθαι ... τροφὴν καὶ ποτὸν μέχρι κόρου (2.133)","relational: sobriety and measure")})
C['C07']=m({
 'W3':("εἰσελεύσομαι πρὸς αὐτὸν καὶ δειπνήσω μετ’ αὐτοῦ (3:20)","relational: the coming one dines with the hearer; not a patriarchal/royal banquet"),
 'W4':("ἐάν τις ... ἀνοίξῃ τὴν θύραν (3:20)","relational, turned: the door is opened by the hearer to the knocking guest; in Matthew 25:10-12 the bridegroom shuts the door on those knocking"),
 'W8':("δώσω αὐτῷ καθίσαι μετ’ ἐμοῦ ἐν τῷ θρόνῳ μου ... ἐκάθισα μετὰ τοῦ Πατρός μου (3:21)","")})
C['C08']=m({
 'W2':("ἔθυσεν ... θυσίας ... καὶ ἔφαγον καὶ ἔπιον ἐναντίον Κυρίου (29:21-22)","relational: sacrificial feast; no body/blood identification, no covenant"),
 'W8':("ἐκάθισεν Σαλωμὼν ἐπὶ θρόνου Δαυεὶδ (29:23)","enthronement of David's son")})
C['C09']=m({
 'W1':("λαβὼν ἄρτον εὐχαριστήσας ἔκλασεν καὶ ἔδωκεν ... δεξάμενος ποτήριον εὐχαριστήσας ... διαμερίσατε (22:17,19)","two cups; 'took cup' order differs"),
 'W2':("τὸ σῶμά μου τὸ ὑπὲρ ὑμῶν διδόμενον ... ἡ καινὴ διαθήκη ἐν τῷ αἵματί μου (22:19-20)","'for you'; 'new covenant'; no remission of sins"),
 'W3':("ἕως ὅτου πληρωθῇ ἐν τῇ βασιλείᾳ ... ἵνα ἔσθητε καὶ πίνητε ἐπὶ τῆς τραπέζης μου ἐν τῇ βασιλείᾳ μου (22:16,30)",""),
 'W7':("τίς αὐτῶν δοκεῖ εἶναι μείζων ... ὁ μείζων ... ὡς ὁ νεώτερος ... τίς γὰρ μείζων, ὁ ἀνακείμενος ἢ ὁ διακονῶν (22:24-27)","at the table itself; Matthew carries it at 20:25-28"),
 'W8':("καθήσεσθε ἐπὶ θρόνων τὰς δώδεκα φυλὰς κρίνοντες (22:30)","Matthew carries it at 19:28"),
 'W9':("ἐγὼ δὲ ἐν μέσῳ ὑμῶν εἰμι ὡς ὁ διακονῶν (22:27)",""),
 'W10':("οἱ ἀπόστολοι σὺν αὐτῷ ... ἡ χεὶρ τοῦ παραδιδόντος με μετ’ ἐμοῦ ἐπὶ τῆς τραπέζης (22:14,21)","'apostles', hand on the table rather than dipping in the dish"),
 'W11':("τοῦτο τὸ πάσχα φαγεῖν (22:15)",""),
 'W12':("οὐκέτι οὐ μὴ φάγω ... οὐ μὴ πίω ... ἀπὸ τοῦ γενήματος τῆς ἀμπέλου (22:16,18)","vow extended to eating")})
C['C10']=m({
 'W2':("Ἰδοὺ τὸ αἷμα τῆς διαθήκης (24:8); ἔθυσαν θυσίαν σωτηρίου (24:5)","phrase shared; blood is animal blood sprinkled on the people, not drunk"),
 'W4':("ἐγγιεῖ Μωσῆς μόνος ... αὐτοὶ δὲ οὐκ ἐγγιοῦσιν· ὁ δὲ λαὸς οὐ συναναβήσεται (24:2); τῶν ἐπιλέκτων (24:11)","relational: graded access, elect admitted, people kept below"),
 'W7':("προσκυνήσουσιν μακρόθεν ... Μωσῆς μόνος (24:1-2)","relational: stations by rank of nearness"),
 'W10':("δώδεκα λίθους εἰς τὰς δώδεκα φυλάς (24:4); ἑβδομήκοντα (24:1,9)","relational: numbered company; twelve as stones/tribes; no betrayer")})
C['C11']=m({
 'W1':("manducare panem benedictum vite, et bibere calicem benedictum incorruptionis (lines ~4413-4414)","relational: blessed bread and cup, no presider act; Latin OCR"),
 'W3':("manducet panem vite tue ... intret in requiem quam preparasti electis tuis, et vivat ... per eterna secula (~4433-4437)","relational: bread of life tied to eternal rest prepared for the elect (cf. Matt 25:34 ἡτοιμασμένην)"),
 'W4':("non decet ... osculari mulierem alienigenam ... connumera eam populo tuo (~4412-4435)","outsider first refused, then prayed into the people"),
 'W6':("manducat a mensa eorum panes anchonis, et bibit de spondis eorum calicem anedras (~4415-4416)","food separation from the idol-table stated and kept")})
C['C12']=m({
 'W3':("ὁ γάμος τοῦ Ἀρνίου ... τὸ δεῖπνον τοῦ γάμου τοῦ Ἀρνίου (19:7,9)",""),
 'W4':("Μακάριοι οἱ ... κεκλημένοι; ἐδόθη αὐτῇ ἵνα περιβάληται βύσσινον ... τὰ δικαιώματα τῶν ἁγίων (19:8-9)","relational: the invited and the wedding garment (cf. Matt 22:11-12); no reversal of guests")})
C['C13']=m({
 'W1':("ἔλαβεν ἄρτον καὶ εὐχαριστήσας ἔκλασεν ... ὡσαύτως καὶ τὸ ποτήριον (11:23-25)","no 'gave' of bread stated"),
 'W2':("τοῦτό μού ἐστιν τὸ σῶμα τὸ ὑπὲρ ὑμῶν ... ἡ καινὴ διαθήκη ... ἐν τῷ ἐμῷ αἵματι (11:24-25)","no 'poured for many', no remission"),
 'W3':("τὸν θάνατον τοῦ Κυρίου καταγγέλλετε, ἄχρι οὗ ἔλθῃ (11:26)","relational: forward to the coming, no banquet"),
 'W4':("ὃς ἂν ἐσθίῃ ... ἀναξίως ... δοκιμαζέτω δὲ ἄνθρωπος ἑαυτόν (11:27-28); καταισχύνετε τοὺς μὴ ἔχοντας (11:22)","relational: worthiness test for eating; shaming of have-nots rebuked"),
 'W7':("ἕκαστος γὰρ τὸ ἴδιον δεῖπνον προλαμβάνει ... ἀλλήλους ἐκδέχεσθε (11:21,33)","relational: precedence at table rebuked"),
 'W10':("ἐν τῇ νυκτὶ ᾗ παρεδίδετο (11:23)","relational: betrayal night only; no Twelve, no dish")})
out={"features":F,"candidates":{}}
for k,v in C.items():
    out["candidates"][k]={"score":sum(x['present'] for x in v.values()),"members":v}
out["turns"]={
 "C01":"TURNED. The Passover setting is kept (W11), but the blood of the slaughtered animal and its protective sign go to the presider's own blood 'for remission of sins', and the household-by-count company becomes the Twelve. The turns all point one way: the victim and the blood move onto the presider's person.",
 "C02":"TURNED, consistently. The priest blesses bread and wine first and the Messiah of Israel reaches for the bread second, with everyone seated by rank (איש לפי כבודו). In Matthew the Messiah blesses and breaks himself, no priest is present, chief seats are condemned and the greatest serves (23:6-11), and the called are sinners and people from the roads, not 'men of renown'. Every turn removes priestly and graded precedence. The blessing, the rank order and the ten-man quorum rest on extant letters in 1QS 6:3-8; משיח ישראל is extant at 1QSa 2:20; 'called' (קריאי), 'sit' at 2:14, and part of מברך at 2:19 are restored.",
 "C03":"Mostly TURNED, one member KEPT. Holy bread reserved to priests (82) is overridden in Matthew (12:4); abstention from wine and 'sober drunkenness' is set against the Son of Man 'eating and drinking' (11:19) and the cup; ranked reclining is dissolved (23:6-12). Service by free people as honour (70-72) is kept and sharpened (the greatest is servant). The turns that are present point one way, away from ascetic, priestly and ranked order.",
 "C04":"KEPT. The wording is nearly identical. Matthew adds 'eat', 'all of you', 'for remission of sins' and 'my Father's kingdom' and names Judas. Nothing is set against Mark.",
 "C06":"TURNED, consistently. Washing before the meal is overruled for hands (15:20); keeping the heterodox out is answered by eating with tax collectors and sinners (9:10-13); order and deference to elders become renunciation of rank; constant sobriety and measure become 'glutton and wine-drinker' (11:19). Every shared member is reversed in the same direction, against separation, purity and rank.",
 "C07":"Mixed, and the turns scatter. The throne shared with the Father is roughly kept (19:28, 25:31), though 20:23 says the seats are 'not mine to give'. Dining with the coming one is kept as future drinking (26:29). The door is turned: in Revelation the hearer opens it to the knocking Lord, while in Matthew the bridegroom shuts it on those who knock (25:10-12).",
 "C09":"KEPT in content and MOVED in place. Luke has the dispute over greatness, the servant at table and the twelve thrones inside the supper; Matthew places them at 20:20-28 and 19:28 and keeps the supper bare. The cup sequence and 'for you' and 'new covenant' differ. Nothing is set against Luke.",
 "C10":"TURNED, consistently. 'The blood of the covenant' is kept verbatim but moves from animal blood sprinkled on the people to the presider's blood, drunk by 'all'. Graded access (Moses alone near, elders far off, the people below) becomes the whole company drinking. Eating and drinking before God becomes drinking anew in the Father's kingdom. Every turn points toward participation through the presider's person.",
 "C11":"Partly KEPT, partly TURNED, in two directions. Bread of life and the blessed cup, and admitting the outsider, run with Matthew's admission of outsiders (8:11, 15:27). The separation rule (no contact with the idol-table eater until she is converted) is set against by Matthew's eating with sinners. The Latin OCR makes the wording loose.",
 "C13":"Mostly KEPT. The bread and cup words and the rebuke of table precedence run with Matthew. One member is TURNED: Paul's worthiness test (examine yourselves, eating unworthily) stands against Matthew's hall filled with 'bad and good' (22:10), although Matthew keeps a garment test (22:11-13). The 'remembrance' command is not carried. The turns are few and do not form a single direction."}
json.dump(out,open('/tmp/blind3/scores.json','w'),ensure_ascii=False,indent=1)
for k,v in out["candidates"].items(): print(k,v["score"])
