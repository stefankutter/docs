#!/usr/bin/env python3
"""Einmaliger Umbau von P4 auf die Gliederung vom 22.12.2026 (Stil P1 bis P3).

Liest die alte Fassung (git: HEAD) und schreibt die neue Datei.
Aufruf:  python3 protokolle/_bau/umbau_p4.py
"""
import re, subprocess, os

WURZEL = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PFAD = "protokolle/p4-junk-ueberwinden.md"
alt = subprocess.run(["git", "show", "HEAD:" + PFAD], cwd=WURZEL, capture_output=True, text=True, check=True).stdout


def teil(kopf_regex, ebene=1):
    """Text eines Abschnitts ohne seine Ueberschrift."""
    m = re.search(r"^" + "#" * ebene + " " + kopf_regex + r".*\n", alt, re.M)
    rest = alt[m.end():]
    n = re.search(r"^#{1," + str(ebene) + r"} ", rest, re.M)
    return (rest[: n.start()] if n else rest).strip()


erk = teil("Erkennst du dich")
erst = teil("Erst klären")
worum = teil("Worum es geht")
s1, s2, s3, s4, s5 = (teil(f"Stufe {i}", 2) for i in range(1, 6))
bp = teil("Beste Praxis")
tabelle = bp[: bp.index("**Was nicht trägt")].strip()
autor = teil("Notiz des Autors")
traegt = teil("Was trägt")
mit = teil("Mit der Praxis")
fuer = teil("Für die Praxis")
quellen = teil("Quellen und Stand")

worum_abs = worum.split("\n\n")
kern = "\n\n".join(worum_abs[:2])
worum_rest = "\n\n".join(worum_abs[2:])

ZUSATZ = "**Rauchstopp und Dauer-Medikation.** NICE NG209 1.14.23: Mittel, deren Spiegel vom Rauchen oder vom Aufhören abhängt, auf Wirkung und Nebenwirkung überwachen und die Dosis anpassen; genannt sind Clozapin, Olanzapin, Theophyllin und Warfarin. Die Umstellung des Abbaus läuft binnen Tagen (PMID 15289794). <!-- kb: Z1181 -->"
assert fuer.rstrip().endswith(":::")
fuer2 = fuer.rstrip()[:-3].rstrip() + "\n\n" + ZUSATZ + "\n:::"
quellen2 = quellen.replace("Fassung 0.9", "Fassung 0.95").replace("v56j", "v57o")
quellen2 = re.sub(r"„Nie untersucht\S* heißt nicht „wirkt nicht\S*", "„Noch nicht untersucht“ ist kein Ergebnis in die eine oder andere Richtung.", quellen2)

neu = f'''---
kennung: P4
nutzen: "Raus aus der Schleife"
titel: "Junk überwinden"
untertitel: "Belohnungs-System · Ausschleichen · Dabeibleiben"
version: "0.95 (Entwurf zur Durchsicht)"
datum: "Dezember 2026"
kb_version: "v57o"
datei: "sk_junk_ueberwinden_protokoll.pdf"
---

**Für wen ist dieses Protokoll?** Für alle, denen etwas schwer zu lassen fällt, obwohl es ihnen nicht guttut: Kaffee, Essen, Alkohol, Cannabis, Zigaretten, Bildschirm oder Glücksspiel. Es zeigt zuerst den gemeinsamen Weg und dann je ein kurzes Kapitel. Wer die Prinzipien dahinter vertiefen will, findet die geistig-emotionale Seite in Protokoll P2, dem „Geistig-Emotionalen Regenerationsprotokoll".

::: hinweis
**Wichtiger Hinweis:** Dieses Dokument ist eine Informationsgrundlage für das Gespräch mit deiner Praxis. Es ersetzt keinen ärztlichen Rat. Lies zuerst den Abschnitt „Erst klären". Ein verordnetes Mittel wird nie auf eigene Faust abgesetzt oder umgestellt.
:::

„Junk" meint hier alles, was schwer zu lassen ist. Es geht nicht darum, wie oft du etwas nimmst, sondern darum, wie schwer das Weglassen fällt. Für Kaffee, Alkohol und Rauchen folgt später je ein eigenes Unter-Protokoll.

# Erkennst du dich wieder? {{#erkennst-du-dich}}

{erk}

# Erst klären {{#erst-klaeren}}

{erst}

::: warn
**Rauchstopp und Dauer-Medikamente:** Wenn du Dauer-Medikamente nimmst und mit dem Rauchen aufhörst, sag das deiner Praxis. Bei manchen Mitteln steigt der Spiegel im Blut, und die Menge muss angepasst werden. <!-- kb: Z1181, Z180 -->
:::

# 1. Das Problem: Warum der Wille allein selten reicht {{#worum-es-geht}}

## 1.1 Ein Belohnungs-System, viele Zugänge {{#kernmechanismus}}

::: hinweis
**Kernmechanismus**

{kern}
:::

## 1.2 Warum es von selbst läuft und was sich umkehrt {{#umkehr}}

{worum_rest}

## 1.3 Wenn eines geht und etwas anderes wächst {{#verlagerung}}

Achte beim Weglassen darauf, ob etwas anderes mehr wird: Cannabis statt Alkohol, Süßes statt Zigarette, Bildschirm statt Feierabend-Bier. <!-- kb: Z1188 -->

Die Regel ist das nicht. In den meisten von 96 Studien wurde mit dem Aufhören auch anderes besser. Wo doch etwas anderes an die Stelle trat, waren die Ergebnisse schlechter (PMID 34536796). Darum lohnt der Blick darauf. <!-- kb: Z167, Z1032 -->

# 2. Das Protokoll: Der Rahmen {{#stufen}}

Du entscheidest, wo du anfängst. Der Rahmen gilt für jedes Kapitel.

## 2.1 Die Reihenfolge {{#reihenfolge}}

1. **Zuerst die Sicherheit.** Wer täglich viel trinkt oder Beruhigungsmittel nimmt, hört damit nie von heute auf morgen allein auf, sondern klärt den Weg vorher mit der Praxis. <!-- kb: Z1183, Z180 -->
2. **Pro Zeit ein großer Schritt.** Was du gerade aufgibst, braucht ein paar Wochen Aufmerksamkeit. Kleine Anpassungen an anderer Stelle sind dabei in Ordnung. Das ist aus den Entzugs-Verläufen abgeleitet. Einen Versuch, der „eins nach dem anderen" mit „alles zugleich" vergleicht, gibt es für Alltags-Junk nicht. <!-- kb: Z1184 -->
3. **Kaffee steht vorn.** Er ist der leichteste Einstieg, und besserer Schlaf macht alles Weitere leichter: Wer vor dem Rauchstopp schlecht schläft, fällt häufiger zurück (PMID 28553407). <!-- kb: Z614 -->
4. **Alkohol und Rauchen zugleich?** Mit dem Rauchen aufhören, während man das Trinken angeht, gefährdet das Trockenbleiben nach den meisten Studien nicht (PMID 27878808, 15612860). Ein großer Versuch fand es schlechter (PMID 15700504). Das ist also nicht eindeutig. Wer gerade frisch mit dem Trinken aufhört, kann das Rauchen auch einige Wochen später angehen. <!-- kb: Z1186 -->

## 2.2 Eine Woche hinschauen {{#stufe-1}}

{s1}

## 2.3 Morgen-Anker {{#morgen-anker}}

Leg für den ersten Griff des Tages einen festen Ersatz bereit: Licht, kurze Bewegung, etwas mit Eiweiß. Koffein ersetzt Schlaf nie, es verschiebt ihn nur. <!-- kb: I041 -->

## 2.4 Abend-Anker {{#abend-anker}}

Der Abend ohne Glas, ohne Zigarette oder ohne Bildschirm ist zuerst eine Lücke. Entscheide vorher, was dort hinkommt: ein Getränk, das du magst, ein Spaziergang, ein fester Anruf. <!-- kb: Z175 -->

::: autor
**Praxiserfahrung**

*Platz für Stefan: eine eigene Erfahrung zum Rahmen.*
:::

# 3. Die Kapitel {{#kapitel}}

## 3.1 Kaffee {{#kaffee}}

{s2}

**Wenn du gleichzeitig mit dem Rauchen aufhörst:** Streich den Kaffee nicht ganz, sondern halbiere ihn etwa. Wer gleich viel trinkt wie vorher, hat nach drei Wochen ohne Zigaretten etwa doppelt so viel Koffein im Blut (PMID 9022872, 15289794). Unruhe, Herzklopfen oder schlechter Schlaf in dieser Zeit können daher vom Kaffee kommen, nicht nur vom Entzug. Ganz ohne Kaffee waren Aufhörende in den ersten Tagen müder, und beim Aufhören half es nicht. Das Halbieren ist aus den Blut-Werten abgeleitet und nicht direkt getestet. <!-- kb: Z1182, Z1185 -->

## 3.2 Essen: Essanfälle und Zucker {{#essen}}

Essen kann dieselbe Aufgabe übernehmen wie das Glas am Abend: Druck ablassen, belohnen, oder es gehört einfach dazu. <!-- kb: E228, E229, E230 -->

**Wie häufig ist das?** Eine Essanfall-Störung haben etwa 1 bis 2 von 100 Frauen und knapp 1 von 100 Männern. Sie bleibt oft unerkannt (PMID 35301358). Regelmäßig nachts aufstehen und essen betrifft in Deutschland etwa 1 von 100 Menschen (PMID 24828066). <!-- kb: Z1029, Z1030 -->

**Was gut belegt ist:** Bei wiederkehrenden Essanfällen hilft eine Gesprächs-Behandlung mit Verhaltens-Übungen am deutlichsten. Der Fachname ist kognitive Verhaltenstherapie. Auch ein strukturiertes Selbsthilfe-Programm nach diesem Muster hilft vielen (81 Versuche, 7 515 Personen; PMID 30570304). <!-- kb: Z1028 -->

**Zucker:** Wer über Monate deutlich weniger Zucker isst, empfindet Süßes stärker. Dass Süßes dadurch weniger lockt, ist bisher ohne Nachweis: In einem kleinen Versuch mit 33 Personen blieb die Vorliebe nach drei Monaten gleich (PMID 26607941). <!-- kb: Z1031 -->

**Wann zur Praxis:** Wenn Essanfälle wiederkehren, sprich es an. Gesprächs-Behandlung ist der erste Weg. <!-- kb: Z1029 -->

*[Lücke für Stefan: Ein erster Schritt für den Alltag bei Zucker und Essanfällen steht noch nicht geprüft in der Wissensbasis.]*

## 3.3 Alkohol {{#alkohol}}

{s3}

## 3.4 Cannabis {{#cannabis}}

Manche wechseln zwischen Cannabis und Alkohol hin und her. Ob Cannabis den Alkohol ersetzt oder dazu verführt, ist nicht eindeutig: Von 65 Studien finden 30 einen Ersatz, 17 ein Mehr von beidem und 14 keines von beiden (PMID 32648806). Wer gerade mit dem Trinken aufhört, hatte mit Cannabis im Mittel etwas weniger alkoholfreie Tage (1 383 Personen; PMID 27865015). <!-- kb: Z1032 -->

**Beides zur selben Zeit:** Wer Alkohol und Cannabis zusammen nimmt, trinkt meist mehr und hat etwa doppelt so oft Folgen wie Fahren unter Einfluss, Streit oder Verletzungen wie mit Alkohol allein (8 626 Erwachsene; PMID 25872596). <!-- kb: Z1033 -->

**Was dich beim Aufhören erwartet:** Wer regelmäßig Cannabis nimmt und aufhört, bekommt oft Entzugs-Zeichen: Gereiztheit, Unruhe, schlechter Schlaf, wenig Appetit. Das ist häufig und geht vorbei (47 Studien; PMID 32271390). Die Zeichen beginnen meist nach 1 bis 3 Tagen, sind nach 2 bis 6 Tagen am stärksten und klingen meist nach 4 bis 14 Tagen ab. Der Schlaf kann länger gestört sein (PMID 12943018, 25893849). <!-- kb: Z1034, Z1035 -->

## 3.5 Rauchen {{#rauchen}}

{s4}

**Kaffee in dieser Zeit halbieren,** siehe Kapitel 3.1. <!-- kb: Z1185 -->

**Dauer-Medikamente:** Sag deiner Praxis, dass du aufhörst. Bei manchen Mitteln steigt danach der Spiegel im Blut. <!-- kb: Z1181 -->

## 3.6 Bildschirm und Spielen {{#bildschirm}}

**Pause von sozialen Medien:** Ob sie hilft, ist nicht eindeutig. Auf die Stimmung wirkte sie in Versuchen leicht günstig, auf Stress und Zufriedenheit bisher nicht (10 Studien; PMID 39280291). <!-- kb: Z1036 -->

**Spielen:** Eine Spiel-Störung betrifft weltweit etwa 2 bis 3 von 100 Menschen, Männer etwa zweieinhalbmal so oft wie Frauen. Wie hoch die Zahl ausfällt, hängt stark vom Fragebogen ab (53 Studien; PMID 33028074). <!-- kb: Z1037 -->

**Bildschirm am Abend und Schlaf:** siehe Protokoll P6 „Schlaf", Abend-Anker.

*[Lücke für Stefan: Was bei Bildschirm und Spielen nachweislich hilft, steht noch nicht geprüft in der Wissensbasis.]*

## 3.7 Glücksspiel: ein Ausblick {{#gluecksspiel}}

Beim Glücksspiel tragen wenige Spieler den größten Teil des Geldes. In Norwegen verloren die obersten 10 von 100 Spielern mehr als die Hälfte aller Einsätze (PMID 40143939). In Finnland brachten 4 von 100 die Hälfte der Ausgaben (PMID 34606033). Darum passt eine niedrige Zahl in der Bevölkerung zu vollen Automaten. <!-- kb: Z1038 -->

Riskanter Alkohol-Konsum, seelische Belastung und harte Lebenslagen gehen oft mit Glücksspiel-Problemen einher (PMID 29312056). Spielhallen, Wettbüros und Alkohol-Läden liegen häufiger in ärmeren Vierteln (PMID 29747132). <!-- kb: Z1039 -->

*[Lücke für Stefan: Eine deutsche Zahl und geprüfte Hilfe-Wege fehlen noch. Das Kapitel bleibt darum ein Ausblick.]*

# 4. Dabeibleiben {{#stufe-5}}

{s5}

# 5. Wo die Belege stehen {{#beste-praxis}}

**Gut belegt**

{tabelle}

**Nicht eindeutig**

- **Bewegung und Trinkmenge:** Ob regelmäßige Bewegung die Trinkmenge senkt, ist nicht eindeutig. Gut belegt ist, dass sie im Moment des Verlangens und bei der Stimmung hilft, und das ist Grund genug. <!-- kb: Z639, Z633 -->
- **Cannabis statt Alkohol:** Studien finden Ersatz und Mehr-Konsum (PMID 32648806). <!-- kb: Z1032 -->
- **Pause von sozialen Medien:** leicht günstig für die Stimmung, für Stress und Zufriedenheit bisher nicht (PMID 39280291). <!-- kb: Z1036 -->
- **Rauchstopp zugleich mit dem Alkohol-Stopp:** meist ohne Nachteil, ein großer Versuch fand es schlechter (PMID 27878808, 15700504). <!-- kb: Z1186 -->

**Bisher ohne Nachweis für dieses Ziel**

- **Regelmäßiger Sport für die Aufhör-Rate beim Rauchen:** In 24 Versuchen mit 7 279 Personen stieg sie dadurch nicht (PMID 31684691). <!-- kb: Z570 -->
- **Kaffee für mehr Leistung:** Bei täglichem Kaffee hebt er vor allem den Entzug über Nacht auf (PMID 23108937). <!-- kb: Z868 -->
- **Weniger Zucker, damit Süßes weniger lockt:** Süßes schmeckt stärker, die Vorliebe blieb in einem kleinen Versuch gleich (PMID 26607941). <!-- kb: Z1031 -->
- **Achtsamkeits-Programme beim Rauchstopp:** In 21 Studien waren sie so gut wie eine gleich aufwendige Begleitung, aber nicht besser (PMID 35420700). <!-- kb: Z573 -->
- **Johanniskraut beim Rauchstopp:** in einem Versuch mit 118 Personen ohne Vorteil (PMID 20590478). **Lobelin:** bisher nicht belegt (PMID 10796490). <!-- kb: Z578, Z580 -->
- **Gewichtszunahme nach dem Rauchstopp verhindern:** Dafür ist bisher keine Maßnahme verlässlich belegt (PMID 34611902). <!-- kb: Z572 -->
- **Ein Selbsthilfe-Heft zum trockenen Monat:** in einem Versuch ohne Zusatznutzen (PMID 38798161). <!-- kb: Z174 -->

**Was Studien anders zeigen, als man oft hört**

- **Scham nach dem Ausrutscher:** In der genauesten Erhebung sagte das schlechte Gefühl nichts voraus. Das Aufgeben sagte den Rückfall voraus (PMID 21787035). <!-- kb: I188, P012 -->
- **„Wer aufhört, rutscht in etwas anderes":** Das ist nicht die Regel. Mehr gefährdet sind Jüngere, Männer, Menschen mit schwerem Verlauf und seelisch Vorbelastete (PMID 34536796). <!-- kb: Z167 -->
- **Der Entzug allein ändert den Verlauf selten.** In einer deutschen Studie war mehr als die Hälfte nach drei Monaten wieder rückfällig (PMID 15021924). Für die Zeit danach gibt es geprüfte Hilfen. Frag danach. <!-- kb: Z190 -->

**Noch nicht untersucht:** Gewürznelke, Baldrian, Ginseng, Süßholz, Ingwer, grüner Tee und Rooibos beim Rauchstopp. Ob entkoffeinierter Kaffee die guten Zusammenhänge von Kaffee behält. Ob schrittweises Koffein-Verringern besser ist als plötzliches. <!-- kb: Z582, Z869, Z863 -->

# Praxiserfahrung: Notiz des Autors {{#notiz-des-autors}}

{autor}

# Was trägt {{#was-traegt}}

{traegt}

# Mit der Praxis sprechen {{#mit-der-praxis}}

{mit}

10. Ich höre mit dem Rauchen auf: Muss eines meiner Dauer-Medikamente angepasst werden? <!-- kb: Z1181 -->

# Für die Praxis {{#fuer-die-praxis}}

{fuer2}

```{{=opendocument}}
<text:p text:style-name="Seitenumbruch"/>
```

# Mein Plan: zum Ausdrucken {{#mein-plan}}

Mein großer Schritt gerade: ......................................................  Start am: ....................

Mein Wenn-dann-Satz: Wenn ............................................................, dann ............................................................

Mein Nein-Satz: ..............................................................................................................................

Meine Begleitung (Name, fester Termin): .........................................................................................

Nach einem Ausrutscher tue ich am selben Tag: ................................................................................

**Woche 1: nur hinschauen, noch nichts ändern**

| Tag | Was und wie viel | Wann und wo | Wozu (wach, Druck, Belohnung, gehört dazu) |
|---|---|---|---|
| Mo | | | |
| Di | | | |
| Mi | | | |
| Do | | | |
| Fr | | | |
| Sa | | | |
| So | | | |

**Woche 2 bis 7: abhaken, wenn der Plan am Tag gehalten hat**

| Woche | Mo | Di | Mi | Do | Fr | Sa | So | Was hat geholfen? |
|---|---|---|---|---|---|---|---|---|
| 2 | | | | | | | | |
| 3 | | | | | | | | |
| 4 | | | | | | | | |
| 5 | | | | | | | | |
| 6 | | | | | | | | |
| 7 | | | | | | | | |

# Zusammenfassung und Ausblick {{#ausblick}}

Jedes Mittel hat eine Aufgabe übernommen. Darum trägt das Wegnehmen allein selten, und der Umbau der Auslöser mehr. Der Weg ist für alle Kapitel gleich: zuerst die Sicherheit klären, eine Woche hinschauen, einen großen Schritt zur Zeit gehen, den Abend vorher vergeben und für den Ausrutscher einen Plan für denselben Tag haben. Das meiste kehrt sich um, oft schon in Wochen.

Für Kaffee, Alkohol und Rauchen folgt je ein eigenes Unter-Protokoll. Bewegung als Stütze steht in Protokoll P5, der Schlaf in den ersten Monaten in Protokoll P6.

# Quellen und Stand {{#quellen-und-stand}}

{quellen2}
'''
open(os.path.join(WURZEL, PFAD), "w", encoding="utf-8").write(neu)
print("geschrieben", len(neu))
