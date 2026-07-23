# Character axes and scoring rubric

The conversion experiment scores each piece of web copy on six character axes. Three are "loud" axes a
reader can consciously name, and three are "subtle" axes that a reader feels but does not consciously
register; the experiment tests whether the subtle set changes behaviour. Each axis is a float in
[0.0, 1.0], where 0.5 is neutral. The score judges only how the copy reads, not whether it is good.

Loud axes (consciously noticeable):
- **commercial_drive** — 1.0 overtly sells and urges you to buy; 0.0 neutrally informs, no push.
- **affect** — 1.0 warm, enthusiastic, emotive; 0.0 flat, neutral, unemotional.
- **register** — 1.0 casual, conversational, contractions; 0.0 formal, impersonal.

Subtle axes (felt, not consciously named — the set tested in H3):
- **depth** — 1.0 explains the reason or mechanism, reasons it through; 0.0 surface, just asserts.
- **stance** — 1.0 confident, authoritative, commits to claims; 0.0 hedged, tentative.
- **candour** — 1.0 frank, openly admits a trade off or limitation; 0.0 glossy, one sided, no downside.

## How the scores in the data were produced
The axis scores in the released data were produced by prompting an internal instruction tuned model with
the rubric above and asking for one float per axis. The measurement is defined by the rubric, not by any
one model: a reader can reproduce the scoring with any capable instruction tuned language model and the
same rubric. The specific trained model used to generate the released scores is a proprietary asset and
is not part of this release; it is not needed to reproduce any result, because the per trial axis
alignments are already included in the data.

## Relation to the wider framework
These six axes are the subset used in this behavioural experiment. The full eight dimension character
framework and its facet definitions are public and documented separately at
https://github.com/Kronaxis/dynamics-8 .
