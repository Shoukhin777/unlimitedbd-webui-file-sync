# UnlimitedBD WebUI File Sync

Created and owned by Shoukhin.

Compare portable Open WebUI export directory snapshots with three-way digest reconciliation to identify safe one-way additions, edits and conflicts.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

The fixture shows three-way decisions. Obtain an inventory of an explicitly selected export directory with python tool.py example.json --inventory EXPORT_DIRECTORY. Save snapshots separately. Review proposed copy actions before using your own sync mechanism.

```sh
python tool.py example.json
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: Baseline, local and backup maps of relative portable file paths to SHA-256 digests.

Output: Explicit copy/review/conflict actions; optional read-only inventory of one export directory.

Limitations: No automatic deletion, overwrite, live database access or remote sync. Inventory is read-only and must target an authorized export directory. All decisions are advisory; reconcile conflicts manually.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#OpenWebui #FileSync #Backup #Reconciliation #Sha256 #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
