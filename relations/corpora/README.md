# Executable corpus seats

The 13 seat families in seats.json bind directly to Alexanarch's repaired corpus snapshot bb9ae0e293d08e107b0f12eb0b51258dabebc863. Their source metadata, license and edition are distinct. The actual searchable text is fetched from the pinned archive or read from a local checkout; it is not duplicated or relicensed here. The two repaired Greek seats remain distinguishable from pre-repair experiment inputs.

```sh
python relations/corpora/search.py index --seat gnt-nestle1904 --file John.txt --file Rev.txt
python relations/corpora/search.py search --q λόγος --seat gnt-nestle1904
python relations/corpora/search.py search --ref 'John 1:1' --seat gnt-nestle1904
python relations/corpora/search.py compare gnt-nestle1904 'John 1:1' gnt-nestle1904 'Rev 19:13'
```

Use --repo /path/to/alexanarch to read the pinned commit locally. File filters are substring filters against the seat's own manifest paths. The tool preserves the original row and address and uses accent-insensitive surface search only. It checks every downloaded file against its SHA-256 manifest. DSS requires --noncommercial; its text or derived search DB must not be redistributed in violation of CC BY-NC. Preserve CC BY-SA and GPL obligations for derivative exports. OCR and annotation TSV are registered but require separate adapters. Thomas's Coptic SCRIPTORIUM, Marcion Coptic and Greek papyri must remain separate witnesses. The GTH-02 generated Greek proxy is a derived analytical object, not a textual witness, and its restricted inputs must not be redistributed.

Next: canonical address crosswalk, original-language lemma and morphological index, text span comparisons, witness alignment, reconstructed letters and fragment flags, per-file coverage and license-aware release manifests. No claim that all relation addresses are already resolved to text.
