# Der Gleichlauf von NPL, Ausfall und Stage 3

**Zwei Banken weisen rund 87 % ihrer notleidenden Kredite in Stage 3 aus. Was sagt das über die übrigen 13 %?**

Bei der Commerzbank stehen in der Spalte für notleidende Kredite in Stage 2 null Euro. Bei Banco Santander stehen dort 3,92 Mrd. Euro. Die fast gleiche Quote verdeckt also einen Unterschied, den eine einzige weitere Spalte sichtbar macht.

> **Ausschließlich zur Anschauung und Schulung.** Dieses Rechenbeispiel dient dem Lesen öffentlicher Säule-3-Tabellen. Es enthält kein Urteil über die genannten Institute, ihre Kreditqualität, ihre Bilanzierung, die Angemessenheit ihrer Risikovorsorge oder die Einhaltung von Vorschriften. Aus den Differenzen folgt weder ein Meldefehler noch ein Fehlverhalten. Das Memo ist keine Anlageempfehlung und keine aufsichtsrechtliche oder bilanzielle Beratung. Die Auswertung ist unabhängig von den Instituten und der EBA. Es gilt auch der [Projekt-Disclaimer](../DISCLAIMER.md).

---

## 1. Was heißt hier Gleichlauf?

Drei Fragen lassen sich leicht verwechseln.

| Frage | Was die Offenlegung hergibt |
|---|---|
| Sind die Bruttobuchwerte am Stichtag gleich? | Ja, das können wir mit den Summen prüfen. |
| Sind es dieselben Kredite? | Aus gleichen Summen allein folgt das nicht. Bei bekanntem gemeinsamen Grundbestand lassen sich aber Grenzen für die Überschneidung berechnen. |
| Steigen und fallen die Bestände gemeinsam? | Dafür braucht man mehrere vergleichbare Stichtage. Die Querschnittsanalyse unten misst keine zeitliche Korrelation. |

Wir betrachten nur **Kredite und Darlehen** (Loans and advances), jeweils Zeile 010. Schuldverschreibungen und außerbilanzielle Positionen bleiben außen vor. Deshalb sprechen wir hier von NPL. NPE ist der weiter gefasste Begriff.

- **NPL** ist der Bestand der als notleidend eingestuften Kredite. Art. 47a CRR erfasst unter anderem Ausfälle nach Art. 178 und nach dem maßgeblichen Rechnungslegungsrahmen wertgeminderte Positionen. Hinzu kommen weitere Kriterien, etwa bei der Rückkehr aus einer Stundung.
- **Default** bezeichnet hier den in EU CQ3 als ausgefallen ausgewiesenen Teil der NPL. Art. 178 CRR stellt insbesondere auf die Unwahrscheinlichkeit vollständiger Rückzahlung und den Verzug mit wesentlichen Verpflichtungen ab.
- **Stage 3** bezeichnet hier den in EU CR1 unter den NPL ausgewiesenen Bestand der Stufe 3. **Stage 2** erfasst im IFRS-9-Stufenmodell eine signifikante Erhöhung des Kreditrisikos seit Erstansatz. Für beide Stufen werden erwartete Kreditverluste über die Restlaufzeit ermittelt.

Die Spalten für Stage 2 und 3 sind **Davon-Angaben**. Wir prüfen, wie weit sie die NPL erklären. Eine verbleibende Differenz nennen wir *Rest*. Der Rest ist eine Rechengröße. Seine Zuordnung zu einer bestimmten Bewertungskategorie erfordert weitere Informationen.

### Wie sich die drei Begriffe überschneiden

![Die EZB zeigt drei ineinanderliegende Flächen. Außen stehen die notleidenden Risikopositionen, darin die ausgefallenen und im Kern die wertgeminderten Positionen.](gleichlauf/ezb-npe.png)

*Abb. 1 · © Europäische Zentralbank, 2017. [Leitfaden für Banken zu notleidenden Krediten](https://www.bankingsupervision.europa.eu/ecb/pub/pdf/guidance_on_npl.de.pdf#page=56), Abschnitt 5.1, Abbildung 2, S. 55 (PDF-Seite 56). Originalausschnitt für Schulungszwecke.*

**Von außen nach innen gelesen** zeigt die Grafik, wo Unterschiede auftreten können. Eine Forderung kann etwa nach dem Ende des Ausfalls wegen der Bedingungen für die Rückkehr in den vertragsgemäß bedienten Bestand weiterhin als notleidend gelten. Innerhalb des Ausfallbestands können sich wiederum die Kriterien für die bilanzielle Wertminderung unterscheiden.

**Für die Fallstudien ist der innere Bereich entscheidend.** Die EZB bezeichnet ihn als „wertgemindert“ nach IAS/IFRS. Das Schaubild von 2017 illustriert eine typische Konstellation. Es begründet keine ausnahmslose Mengenbeziehung für die heutigen IFRS-9-Stufen. Die Flächengrößen haben keine quantitative Bedeutung. Insbesondere lässt sich die Fläche zwischen Ausfall und Wertminderung nicht pauschal als Stage 2 lesen. Dafür brauchen wir die gesonderte Stage-2-Angabe aus EU CR1.

<details>
<summary>Originalgrafik der EBA mit der zusätzlichen Kategorie Forbearance</summary>

![Die EBA zeigt die Kategorien Performing und Non-performing nebeneinander. Forbearance überschneidet sich mit beiden. Defaulted und Impaired sind im Bereich Non-performing eingezeichnet.](gleichlauf/eba-npe.png)

*Abb. 2 · © European Banking Authority, 2014. [EBA/ITS/2013/03/rev1, Final draft ITS on supervisory reporting on forbearance and non-performing exposures](https://www.eba.europa.eu/documents/10180/449824/a55b9933-be43-4cae-b872-9184c90135b9/EBA-ITS-2013-03%20Final%20draft%20ITS%20on%20Forbearance%20and%20Non-performing%20exposures.pdf#page=7), S. 7. Originalausschnitt gemäß den [Nutzungsbedingungen der EBA](https://www.eba.europa.eu/find-out-about-us/legal-notice).*

Die EBA legt die Fläche „Forbearance“ über beide Seiten. Zugeständnisse an Schuldner in finanziellen Schwierigkeiten können sowohl bei vertragsgemäß bedienten als auch bei notleidenden Krediten vorkommen. Wer den gesamten Forbearance-Bestand zu den NPL addiert, zählt die Schnittmenge doppelt.

</details>

Die Rechte an den beiden Originalabbildungen liegen bei EZB bzw. EBA. Sie sind von der MIT-Lizenz dieses Projekts ausgenommen.

## 2. Wie häufig stimmen die Beträge überein?

Am **31. Dezember 2025** enthält der ausgewertete [Datenstand](https://github.com/Tobias-Run/P3DH/tree/20fc58ba79a4ebb114511de3dd1af96490ba3271) 436 Berichte. Nach den unten beschriebenen Filtern bleiben **295 Berichte**, davon 230 konsolidiert und 65 auf Einzelbasis. Jede Meldung zählt einmal. Ein Konzern kann mit mehreren Einheiten vertreten sein. Die Anteile sind weder nach Kreditvolumen gewichtet noch repräsentativ für alle europäischen Banken.

| Vergleich | Bis 1 Währungseinheit | Bis 0,1 % der NPL | Bis 1 % der NPL |
|---|---:|---:|---:|
| NPL und Default | 195 (66,1 %) | 226 | 247 |
| NPL und Stage 3 | 96 (32,5 %) | 105 | 140 |
| Default und Stage 3 | 100 (33,9 %) | 111 | 148 |
| **Alle drei** | **88 (29,8 %)** | **96 (32,5 %)** | **132 (44,7 %)** |

Für alle drei Beträge vergleichen wir das Maximum mit dem Minimum. Die relativen Toleranzen haben eine Untergrenze von einer Einheit der Meldewährung. Sie zeigen, wie empfindlich das Ergebnis auf kleine Abweichungen reagiert. Sie sind keine aufsichtsrechtlichen Wesentlichkeitsgrenzen.

Eine vierte Zahl verdient Aufmerksamkeit. **82** Berichte zeigen positive NPL in Stage 2, **109** melden ausdrücklich null und **104** liefern an dieser Stelle keinen eindeutigen Zahlenwert. Wer fehlende Werte durch null ersetzt, würde die Zahl der beobachteten Nullmeldungen fast verdoppeln.

## 3. Zwei ähnlich hohe Quoten, zwei unterschiedliche Überleitungen

Konzernmeldungen zum 31.12.2025, in Mio. Euro. Berechnet mit den ungerundeten Werten aus [Commerzbank](https://github.com/Tobias-Run/P3DH/blob/20fc58ba79a4ebb114511de3dd1af96490ba3271/reports/rs_851WYGNLUQLFZBSYGB56.CON__2025-12-31.json) und [Banco Santander, S.A.](https://github.com/Tobias-Run/P3DH/blob/20fc58ba79a4ebb114511de3dd1af96490ba3271/reports/rs_5493006QMFDDMYWIAM13.CON__2025-12-31.json). Santander bezeichnet hier den spanischen Konzern.

| Bestand | Commerzbank | Banco Santander |
|---|---:|---:|
| NPL | 5.033,30 | 36.348,00 |
| davon Default | 5.033,30 | 36.057,00 |
| NPL abzüglich Default | 0,00 | 291,00 |
| NPL in Stage 2 | 0,00 | 3.916,46 |
| NPL in Stage 3 | 4.394,84 | 31.871,06 |
| **Rest = NPL − Stage 2 − Stage 3** | **638,46** | **560,48** |
| **Stage 3 / NPL** | **87,3 %** | **87,7 %** |

Default ist eine zweite Sicht auf dieselben NPL. Wer Default zu Stage 2 und 3 addiert, zählt Positionen doppelt. Santander weist im PDF in EU CR1 für Stage 3 31.872 Mio. Euro aus. Der strukturierte Wert liegt rund 0,94 Mio. Euro darunter. Die Ursache bleibt offen. Alle folgenden Berechnungen verwenden einheitlich die strukturierten Daten.

### Commerzbank · Wo liegen die 638 Mio. Euro?

Die Commerzbank beschreibt in ihrem Offenlegungsbericht, wie sie für Stage 3 an die Ausfalldefinition nach Art. 178 CRR anknüpft. In EU CQ3 sind die NPL der Zeile 010 vollständig als ausgefallen ausgewiesen. EU CR1 weist innerhalb der NPL keinen Stage-2-Betrag aus. Die gesamte Differenz zu Stage 3 verbleibt daher im Rest.

| Gegenpartei | NPL abzüglich Stage 3 in Mio. Euro |
|---|---:|
| Nichtfinanzielle Unternehmen | 538,18 |
| Private Haushalte | 76,23 |
| Staat | 19,98 |
| Kreditinstitute | 3,40 |
| Sonstige finanzielle Unternehmen | 0,68 |

Rund 84 % des Rests entfallen auf nichtfinanzielle Unternehmen. Die KMU-Zeile ist darin enthalten. Rundungsdifferenzen sind möglich.

**Lässt sich der Rest als POCI identifizieren?** Die Bank erläutert, dass sie bereits beim Erwerb oder bei der Vergabe wertgeminderte Finanzinstrumente (POCI) im Rechnungswesen außerhalb des dreistufigen Modells behandelt. Daraus allein ergibt sich keine Überleitung auf die Offenlegungsspalten. Auch die 68 Mio. Euro POCI-Wertberichtigungen auf Darlehen und Forderungen aus dem IFRS-Abschluss sind kein Bruttobuchwert. Sie können die 638,46 Mio. Euro weder belegen noch direkt mindern. Für eine Zuordnung bräuchte man die Bruttobuchwerte nach Bewertungskategorie und POCI-Status im selben Konsolidierungskreis sowie deren Abbildung in EU CR1.

### Banco Santander · Wie viel Default steckt mindestens in Stage 2?

Santander beschreibt eine seit 2022 engere Abstimmung der bilanziellen und aufsichtsrechtlichen Kriterien. Einzelne rein aufsichtsrechtliche Kriterien bleiben nach Angaben der Bank von der bilanziellen Definition ausgenommen. Welche Kriterien auf welche Kredite zutreffen, lässt sich aus den Tabellen nicht bestimmen.

Von den 3.916,46 Mio. Euro NPL in Stage 2 entfallen 3.197,36 Mio. Euro auf private Haushalte (81,6 %) und 712,96 Mio. Euro auf nichtfinanzielle Unternehmen. Das beantwortet die Frage nach den Kundengruppen. Für die Überschneidung mit Default hilft eine andere Überlegung.

**Gedankenexperiment:** Wir legen möglichst viele Stage-2-Kredite in den Teil der NPL, der nicht ausgefallen ist. Dort ist nur Platz für 291 Mio. Euro. Der übrige Betrag muss bei gleichem Grundbestand innerhalb der ausgefallenen Kredite liegen.

| Rechenschritt | Mio. Euro |
|---|---:|
| NPL in Stage 2 | 3.916,46 |
| maximal davon außerhalb Default | −291,00 |
| **mindestens gleichzeitig Default und Stage 2** | **3.625,46** |
| höchstens gleichzeitig Default und Stage 2 | 3.916,46 |

Damit liegen **zwischen 10,05 % und 10,86 %** des Default-Bestands in Stage 2, sofern beide Tabellen dieselben Kredite zu denselben Bruttobuchwerten erfassen. Gleiche NPL-Summen sind eine wichtige Gegenprobe, können diese Voraussetzung aber nicht auf Einzelgeschäftsebene beweisen.

## 4. Die allgemeine Rechenregel

Für denselben NPL-Bestand N, den ausgefallenen Teil D und den Stage-2-Teil S des NPL-Bestands gilt für die Überschneidung X von D und S:

$$
\max(0, D + S - N) \leq X \leq \min(D,S).
$$

Die Obergrenze ist der kleinere der beiden Teilbestände. Die Untergrenze ist der Betrag, um den ihre Summe den verfügbaren Platz übersteigt. Bei positivem D ergibt die Division durch D den möglichen Anteil am Default-Bestand.

**Schulungsfrage:** Ein Institut meldet 100 Mio. Euro NPL, davon 90 Mio. Euro Default und 8 Mio. Euro Stage 2. Ist ein Überschneidungsbetrag von null bewiesen?

**Auflösung:** Nein. Die 8 Mio. Euro passen vollständig in die 10 Mio. Euro außerhalb von Default. Sie könnten genauso vollständig in Default liegen. Die mögliche Überschneidung reicht von null bis 8 Mio. Euro. Bei der Commerzbank ist die Lage anders, denn dort ist bereits die Obergrenze null.

## 5. Gleichlauf im Zeitverlauf

Ein eigenständiges Beispiel liefert Santander Bank Polska, eine andere Berichtseinheit als der spanische Konzern. Beträge in Mio. PLN.

| Konzernmeldung | NPL | Default | Stage 3 |
|---|---:|---:|---:|
| [30.06.2025](https://github.com/Tobias-Run/P3DH/blob/20fc58ba79a4ebb114511de3dd1af96490ba3271/reports/rs_259400LGXW3K0GDAG361.CON__2025-06-30.json) | 6.184,89 | 6.184,89 | 5.598,09 |
| [31.12.2025](https://github.com/Tobias-Run/P3DH/blob/20fc58ba79a4ebb114511de3dd1af96490ba3271/reports/rs_259400LGXW3K0GDAG361.CON__2025-12-31.json) | 6.134,19 | 6.134,19 | 5.620,77 |
| Veränderung vor Rundung | −50,70 | −50,70 | +22,67 |

Die Richtungen unterscheiden sich bereits bei diesen beiden Stichtagen. Welche Kredite neu hinzukamen, zurückgezahlt wurden oder die Einstufung wechselten, ist aus zwei Bestandsaufnahmen nicht ersichtlich.

---

## 6. Nachrechnen und Quellen

Die [Feldbezeichnungen](https://github.com/Tobias-Run/P3DH/blob/20fc58ba79a4ebb114511de3dd1af96490ba3271/labels.json) unterscheiden zwischen veröffentlichter Zeile 010 und technischer Zeile 0020. Bei allen vier Größen ist der Bruttobuchwert maßgeblich.

| Größe | Offenlegung | Technische Koordinaten |
|---|---|---|
| NPL | EU CR1 d und EU CQ3 d | `21.01.A` und `82.00.A`, r0020 c0040 |
| Default | EU CQ3 l | `82.00.A`, r0020 c0120 |
| NPL in Stage 2 | EU CR1 e | `21.01.A`, r0020 c0050 |
| NPL in Stage 3 | EU CR1 f | `21.01.A`, r0020 c0060 |

Von den 436 Berichten scheiden in dieser Reihenfolge 116 mit fehlenden oder nicht eindeutigen Kernwerten, 18 mit mindestens einem nicht positiven Kernwert, sechs wegen der Summen- oder Teilmengenprüfung und einer wegen einer abweichenden Template-Währung aus. Die vier Kernwerte sind beide NPL-Angaben, Default und Stage 3. Der Stage-2-Wert ist für diesen Filter optional. Die Auswahl schließt etwa Berichte mit null Stage 3 aus und erlaubt keine Hochrechnung auf alle Institute.

<details>
<summary>Querschnitt mit Python nachrechnen (nur Standardbibliothek)</summary>

Im Wurzelverzeichnis einer separaten Kopie des Datenstands `20fc58ba79a4ebb114511de3dd1af96490ba3271` ausführen. Das Beispiel liest die JSON-Dateien und schreibt keine Daten.

```python
import json
from pathlib import Path

def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def value(tables, tid, col):
    values = [float(v) for row, c, v, *_ in tables.get(tid, [])
              if row == "0020" and c == col and v not in (None, "")]
    return values[0] if len(values) == 1 else None

cr, cq = "21.01.A", "82.00.A"
sample = []
for r in read("index.json")["reports"]:
    if r["refPeriod"] != "2025-12-31":
        continue
    t = read(Path("reports") / r["f"])["tpl"]
    n, check = value(t, cr, "0040"), value(t, cq, "0040")
    d, s3 = value(t, cq, "0120"), value(t, cr, "0060")
    if None in (n, check, d, s3) or min(n, check, d, s3) <= 0:
        continue
    if abs(n - check) > 1 or max(d, s3) > n + 1:
        continue
    if {cr, cq}.intersection(r.get("cur") or {}):
        continue
    sample.append((n, d, s3, value(t, cr, "0050")))

print(len(sample))
for tol in (0, 0.001, 0.01):
    counts = [0] * 4
    for n, d, s3, _ in sample:
        gaps = [abs(n-d), abs(n-s3), abs(d-s3)]
        for i, gap in enumerate(gaps + [max(gaps)]):
            counts[i] += gap <= max(1, tol*n)
    print(tol, counts)
stage2 = [s for *_, s in sample]
print(sum(s is not None and s > 0 for s in stage2),
      stage2.count(0), stage2.count(None))
```

</details>

### Primärquellen zur Einordnung

- [CRR, Art. 47a und 178](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX%3A02013R0575-20250101) und [EBA-Leitlinien zur Ausfalldefinition, S. 11](https://www.eba.europa.eu/documents/10180/1721448/052c260f-da9a-4c86-8f0a-09a1d8ae56e7/Guidelines%20on%20default%20definition%20%28EBA-GL-2016-07%29_EN.pdf).
- [Commerzbank, Offenlegungsbericht 31.12.2025](https://investor-relations.commerzbank.com/media/document/a4d5d2e5-1c1d-48b0-9cfc-7409afa73b5b/assets/CBK_Offenlegungsbericht_Q4_2025.pdf?disposition=inline), S. 80–81 zur Stufenzuordnung und zu POCI, EU CR1 und EU CQ3.
- [Commerzbank, Zwischenbericht 30.06.2026](https://investor-relations.commerzbank.com/media/document/3dd24f3e-9c84-41d1-a871-75273e863946/assets/Commerzbank_Zwischenbericht_6M_2026.pdf), Vergleichstabelle zum 31.12.2025 für Wertberichtigungen auf Darlehen und Forderungen.
- [Banco Santander, Pillar 3 Disclosures Report 2025](https://www.santander.com/content/dam/santander-com/en/documentos/informe-con-relevancia-prudencial/2025/irp-2025-irp-2025-en.pdf), EU CR1, EU CQ3 und Erläuterungen zur Abgrenzung von Stage 2 und Stage 3 unter „Stage 3/Default risk“.
- [EBA, IFRS 9 Monitoring Report 2023](https://eba.europa.eu/sites/default/files/2023-11/25b12d35-9c28-4335-a589-166c77198920/Final%20Report%20on%20IFRS9%20implementation%20by%20EU%20institutions.pdf), Abschnitt zur Übereinstimmung von Ausfalldefinition und Stage 3.
