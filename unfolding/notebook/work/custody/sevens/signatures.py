"""Each church letter's own words (read off Rev 2:1–3:22), by root, located in each Pauline unit (custody 5.19bl). A reading aid:
shows where Paul's units hold the material of each of the seven, so the treatment can be read at the place."""
import sys, pathlib, json, collections
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H.parents[1] / 'instrument')); import items
SIG = {'Ephesus': 'κόπος κοπιάω ὑπομονή βαστάζω ἀπόστολος ψευδής ἀγάπη πρῶτος ἀφίημι μνημονεύω πίπτω μετανοέω λυχνία μισέω ξύλον παράδεισος',
       'Smyrna': 'ἔσχατος νεκρός ζάω θλῖψις πτωχεία πλούσιος βλασφημία Ἰουδαῖος συναγωγή Σατανᾶς πάσχω διάβολος φυλακή πειράζω θάνατος στέφανος',
       'Pergamum': 'ῥομφαία θρόνος κρατέω ἀρνέομαι μάρτυς διδαχή σκάνδαλον εἰδωλόθυτος πορνεύω πολεμέω μάννα κρύπτω ψῆφος καινός',
       'Thyatira': 'φλόξ πῦρ διακονία γυνή προφῆτις διδάσκω πλανάω μοιχεύω κλίνη τέκνον ἐραυνάω νεφρός καρδία βαθύς βάρος ποιμαίνω ῥάβδος σκεῦος ἀστήρ πρωϊνός',
       'Sardis': 'πνεῦμα ἀστήρ ὄνομα γρηγορέω στηρίζω λοιπός πληρόω κλέπτης ὥρα μολύνω ἱμάτιον περιπατέω λευκός ἄξιος βίβλος ἐξαλείφω ὁμολογέω',
       'Philadelphia': 'ἀληθινός κλείς ἀνοίγω κλείω θύρα δύναμις τηρέω ἀρνέομαι ψεύδομαι προσκυνέω ἀγαπάω πειρασμός οἰκουμένη ταχύς στῦλος ναός Ἰερουσαλήμ',
       'Laodicea': 'ἀμήν ἀρχή κτίσις ψυχρός ζεστός χλιαρός ἐμέω πλουτέω χρεία ταλαίπωρος ἐλεεινός πτωχός τυφλός γυμνός χρυσίον πυρόω αἰσχύνη κολλούριον φιλέω ἐλέγχω παιδεύω ζηλεύω κρούω δειπνέω καθίζω νικάω'}
U = {'Corinth': ['1CO', '2CO'], 'Ephesus': ['EPH'], 'Philippi': ['PHP'], 'Colossae': ['COL'], 'Galatia': ['GAL'], 'Thessalonica': ['1TH', '2TH'], 'Rome': ['ROM']}
I = items.items(proper=True); out = {}
for c, ws in SIG.items():
    rs = {w: items.rids(w) for w in ws.split()}
    for u, bks in U.items():
        vs = [k for k in I if k[0] in bks]; n = len(vs)
        hits = {w: [f'{k[0]} {k[1]}' for k in vs if I[k] & r] for w, r in rs.items()}
        out[f'{u}|{c}'] = {w: h for w, h in hits.items() if h}
json.dump(out, open(H / 'signatures.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
