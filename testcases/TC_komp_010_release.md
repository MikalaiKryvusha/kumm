# KOMP 0.1.0 Windows release cases

Basis: [approved profile contents](../games/OblivionRemastered/PACK_BASELINE.md#approved-inventory-for-010), [release plan](../plans/68_epic65_komp_first_delivery.md).

| Case | Preparation and action | Observable result |
|---|---|---|
| Detect | Open Launcher 0.1.0 with the 0.1.0 catalog and select the isolated Deluxe game. | The known build is offered. A different executable fingerprint or missing Deluxe plugin is rejected. |
| English | Apply Full in English from the published executable directory. | UORP, UORP Deluxe and PerfFix are installed with Timescale 10 and No Hit Marker. The three stock voice hashes are identical and the order has no All Original Voices entry. |
| Russian | Apply Full in Russian using the exact author archives. | Source hashes match and the game tree receives the four text files, All Original Voices, three voice BSAs and the voice PAK. Check Russian menus, subtitles and a voiced line in the game. Compare stock and Russian voice hashes. |
| Switch and remove | Move Full to Fixed, select English and then remove the build. | Fixed retains the selected language. English restores the three original voice hashes and drops the language assets. Removal restores exact original plugin order and preserves unrelated data. |
| Interrupted operation | Use a partially applied fixture with a valid recovery record. Attempt recovery again with missing and corrupt originals. | The valid fixture recovers. The damaged fixtures remain interrupted, retain their files and show a diagnostic. |
| Start and reload | Use the supported game startup path with a separate playthrough. Reach the menu, enter the game, save, exit and reload. | Observe the active game build and PerfFix logs, the selected language in game and a readable save after restart. |
