# The Great Loop
## A Field Guide to America's Greatest Boating Adventure

An Adventure Collective publication

[Manuscript](manuscript/) · [Voice agent manifest](narration/manifest.json) · [Editorial standards](editorial/standard.md) · [Chapter plan](editorial/chapters.md)

## Recording order

1. Read `narration/manifest.json` from the same commit as the transcripts. Follow the tracks array in order. All paths are relative to the repository root.
2. Narrate only the contents of each listed UTF-8 text file. Do not speak headings, IDs, file names, or editorial notes. Retain paragraph pauses. The introduction plays once before departure.
3. Use the suggested audio filenames for rendered MP3s. These are output targets. Record the transcript SHA-256 with each render so unchanged tracks can be reused.
4. Check names and waterway mile numbers by ear. Geographic playback cues require separate route verification.

## Adding chapters

The numbered Markdown files in `manuscript/` are the source of truth. Use one H1, an italic reach if applicable, and one descriptive H2 per essay. Separate essays with a line containing three asterisks. Keep research and production notes in `editorial/`.

Run `python3 tools/build_narration.py` from the repository root. Review the changed transcripts and manifest with the manuscript. Keep chapter and essay numbers stable once recorded. The script does not delete retired files. Only manifest entries belong in the current listening sequence.
