# The working model in the Open Relations Graph

9 December 2026 · interface release 0.12.21 · RF-SPATIAL-2026-12-09

The default spatial arrangement expresses Lee Sharks’s Revelation First working model. The recorded relations retain their own source standing. Moving a node changes the display, not the research record.

| Position | Display |
| --- | --- |
| Center | Revelation encloses Thomas, nested in its midst |
| West | Seven Pauline church-address groups: Corinth, Ephesus, Philippi, Colossae, Galatia, Thessalonica, Rome |
| East | Seven proposed Catholic author-name positions: James, Peter, John, Jude, and three visibly open positions |
| Possible occupants | Barnabas? Philip? Hebrews? remain separate and unassigned |
| Gospel quadrants | Mark and Luke on the west; Matthew and John on the east; north/south placement is an adjustable display choice |
| Surround | Philo, Dead Sea Scrolls, LXX, Hebrew Bible, Josephus, Second Temple literature, Greek literature, Nag Hammadi, apostolic/reception literature, rabbinic tradition |

Nine received Pauline church-address letters occupy seven address groups. Seven received Catholic letters have four received author-name groups. Neither count recovers the three missing names. The candidate labels do not silently identify a missing occupant, nor merge the Gospel of Philip with an otherwise unidentified Philip letter. Philip opens the currently registered Gospel of Philip as the available comparandum. Hebrews was added to the visual candidate set at the author’s direction on 9 December; the earlier architecture-scope packet and frozen v0.2 forecasts remain intact.

Select a node to inspect its works. A tradition or multi-letter group opens a work selector. Search reaches every registered work, including those outside the frame. Dashed open positions contain no assigned work and generate no invented relations.

The default relation layer projects the selected work’s passage-record neighbors into the frame. A tradition node can therefore represent multiple neighboring works. Counts remain attached to those works; they are not summed into a single authority score. The alternate whole-work view retains the original lens names. The full neighbor list, source records, unresolved locators, pinned texts and comparison tools remain below the map. No edge is inferred from spatial proximity or enclosure, and the display adds no direction arrows to neutral relations.

Drag the background to pan, drag nodes to try a layout, and use the zoom controls or Ctrl + scroll. Reset restores the display model and fits the full surround. Fullscreen uses the browser API where available, with a full-window fallback and Escape to exit. Keyboard users can tab to positions and edges, press Enter to inspect them, use the work selector, or use the full neighbor list. On narrow screens the map precedes the details and evidence filters.

The four-quadrant drawing gives the Gospels visible positions without turning the unresolved north/south or creature assignments into sealed findings. No research test is rerun by the interface. The passage and methods inventories are unchanged: 11,348 passage evidence records across 198 indexed nodes; 5,084 methods observations across 37 dataset projections.

Reference inspected: [Pessoagraph](https://www.pessoagraph.org/), whose graph-first canvas, search and node-detail interaction informed this interface’s prominence and navigation.

## Verification

Automated model and control-reference checks pass. Live desktop checks on 9 December confirmed: home feature and Relations tab; 34 model positions; Revelation’s 98 passage neighbors and 4,000 matching source records/groups with zero retrieval errors; Thomas’s 43 neighbors and 1,195 records/groups with zero retrieval errors; Philo De vita Mosis search reaching its 31-work tradition and 104 matching records with zero retrieval errors; empty position disabling the work inspector; node dragging and reset; zoom; whole-work view showing Revelation’s 168 populated neighbor cells; relation visibility toggle. Counts are overlapping source records, not independent findings. Native fullscreen was declined in the checking browser, prompting the full-window fallback. Narrow-screen layout is implemented in CSS; this check used the desktop browser.

Final live checks also confirmed the full-window fallback opens and exits, and keyboard inspection of the Revelation–LXX edge exposes its 46 neighboring works. Selecting the active work’s position lists all its neighbors in the details panel; selecting a different position lists only the neighbors there.

## Tentative eastern epistle connections

The home-page static diagram is now generated from the same node positions and candidate-connection functions as the interactive map. Barnabas?, Philip? and Hebrews? each have dashed hypothesis lines to all three open eastern positions. All question marks remain. These nine spatial connections identify possible eastern epistles without pairing any candidate with a particular missing name. They remain visible when recorded evidence edges are hidden, and move with dragged nodes. They are not added to the passage inventory. Run `node relations/explorer/build-preview.mjs` after changing the spatial model to refresh the static preview and machine-readable model together.
