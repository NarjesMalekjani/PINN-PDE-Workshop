# Maintaining the participant notebooks

The notebooks in the five module folders are the reference versions. Edit and
execute those notebooks, then save them with their outputs for GitHub readers.

Run this command from the repository root:

~~~bash
python scripts/build_colab_notebooks.py
~~~

The script regenerates the five files in **colab/**. It clears code-cell outputs
and execution counts, removes cells tagged **github-only**, and embeds the two
static concept diagrams directly in the participant notebook. It uses only
Python's standard library.

Use the **github-only** cell tag for any future recorded-result Markdown, saved
result image or precomputed numerical summary that should be visible only in
the reference notebook. All remaining code is copied without modification.

Keep all **Open in Colab** links pointed at **colab/**. Commit the updated
reference notebooks and regenerated participant notebooks together.

Participants can run their notebook without this script or a local copy of the
repository. They can save their own outputs to their personal working copy.
