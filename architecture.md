BHIV_GEN — Sprint Architecture Notes

Flow (no architectural changes to TANTRA contracts):

Core -> Sarathi -> TTV -> BHIV_GEN -> Bucket -> Replay -> Observability

BHIV_GEN internal:
- Frontend (UNIGURU request parser) -> Scene IR (canonical scene grammar) -> Generator -> Assembler -> Evidence
- RL Evaluator reads evidence and produces readiness scores only

This sprint keeps integrations plug-and-play by consuming and producing the same artifact contracts (frames, mp4, subtitles, metadata, evidence).
