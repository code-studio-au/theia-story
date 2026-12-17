# Covenant Q129–Q157 continuity and reveal audit — 17 December 2026

**Status:** Source-level review, not final approval or runtime certification. Compared dependency reference, Rust authoring review, and Human 55–70 dialogue.

## Confirmed consistent
- All 29 main quests Q129–Q157 have sequential prerequisites, with Q129 after Q128.
- Q129 authenticates Khor'vun through signed orders; Q134 interrupts only one branch, and Q135 establishes the surviving network.
- Q138/Q140 avoid naming Nhal; Q143 first authenticates the name from independent records.
- Q145 ends with Vaer'uun permanently dead.
- Q149 demonstrates Keeper's deliberate concealment; Q150 establishes Guardian learned the truth **after** the Binding; Q151 distinguishes Binding, Shroud, Veil, and Anchors.
- Q155 states the irreversible threshold has already passed; Q156 defeats Khor'vun but cannot save the Veil. Veil destruction, Binding dissolution and release of the Seven are one canonical causal event; Q157 observes the Shroud's continued fade.

## Editorial flag — Q145 dialogue chronology
Q145 Vaer'uun opening says: “You have seen what Keeper concealed.” The explicit independent proof of Keeper's deliberate concealment is not obtained until Q149, with Guardian's testimony in Q150. This line risks implying that the player has already established the later finding. **Proposed minimal wording:** “You have seen evidence the old accounts left unexplained.” Keep Vaer'uun manipulative and avoid presenting his assertion as authenticated truth. Do not mark this line approved until checked against Q141–Q145 scene context.

## Runtime/journal acceptance boundaries
- Q130 three independent relay readings; Q131 evacuation and restricted Passage capacity; Q133–Q135 checkpoint and partial victory persistence.
- Q143 reveal-gated nameplates, journal/UI labels and idempotent authenticated Nhal-name flag.
- Q145 boss death and Keeper clue separately persisted; Q149 and Q150 testimony provenance independently authenticated.
- Q155 threshold already crossed; Q156 single idempotent transition with no successful-shutdown flag; reconnect/retry must not replay a realm-level event. Q157 continuation, not new onset.
- Q134–Q135 may appear repetitive but each has a distinct strategic function; no deletion proposed.

No gameplay code changed. Covenant 40–80 final sign-off remains pending.
