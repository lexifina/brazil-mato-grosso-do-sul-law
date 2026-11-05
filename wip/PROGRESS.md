# brazil-mato-grosso-do-sul-law (gitlaw-scraper-dell, 2026-10-30)

Private. Source: Governo do Estado de MS, Consultar Legislação (aacpdappls.net.ms.gov.br/appls/legislacao/secoge/
govato.nsf, Lotus Notes; robots 404). al.ms.gov.br (ALEMS) has no legislation base. Gate: pass, no challenge.
- Done: Constituição (10-constituicao) PUBLISHed 12:42 (main dd213e5); re-parsed after keeping lone struck º
  ("n<s>º</s>" typography) -> verified rebuild on the next pass.
- LCs: fetch.py walks the view "Lei Complementar" by year (ExpandView&Start=k, k.n inside a long year), 356 documents,
  3 s apart (PID 12780; the first run, PID 40708, listed only 51). parse.py writes 20-lc-NN once fetch-done exists.
- Rules: earlier wordings = struck (<s>), but a lone struck º/°/ª is typography and kept; red text = publisher remarks
  ("Obs: O Plenário do STF ..."), left out; notes = parentheses "(redação dada pela ...)", "(acrescentado ...)",
  "(revogado ...)", "(declarado inconstitucional ...)", "(expressão ...)", "(Obs ...)"; "(VETADO)" is text. Dated by
  the latest note date not after the retrieval day ("revogado a partir de 1º de janeiro de 2027" does not date: the
  page still shows the text, "OBS: Dispositivo vigente até 31 de dezembro de 2026"). LC pages: number/ementa/D.O. from
  the hidden fields Ato_DspNum, Ato_DspEmenta, Ato_DspNumDO; an LC with every article struck = wholly revoked, left out.
- br_lib.py here: ADT regex also takes "Disposições Constitucionais Gerais e Transitórias", HEAD takes "Ato das Disposi".
- 13:28: Constituição + 287 LCs (20-lc-01..06) verified (check.py 288 clean, check_letters 0, audit []) and PUBLISHed; 67 LCs wholly revoked and 2 altered with undated notes left out. Next: Leis Estaduais (view "Lei Estadual"), Emendas.
- 13:45: main 93d48a3 (289 commits). Claim deleted.

- 2026-11-05, queue job 133: added `90-q133-ordinary-2026.json` with 44 ordinary-law current texts and `.PUBLISH.pending` only; independent review still required. No existing parts or publication markers changed; no push.
- Official first expanded listing: 994 distinct ordinary laws; 50 candidate pages obtained, six held (placeholder preservation, commencement review, linked PDF annex). No exhaustive statewide coverage claim or reconstructed history. Full scratch append check: 332 acts / 341 versions, zero error counters; 44/44 new built texts independently match official HTML; literal --compare identical; privacy audits empty.
- Evidence and next steps: `scripts/gpt-workers/jobs/q-133/report.md`, `result.json`, and `evidence/`. Static README/jurisdiction changes remain staged for coordinated review. Scratch repositories removed; continue the six holds, remaining listings and dated history.

- 2026-11-05T23:08:02+00:00, q-133 review rework: fixed ordinary-law coverage and jurisdiction descriptions in live repo/ inputs. Pending 44-act law bytes/markers unchanged. Fresh clone baseline 1cb5e0e0a6298551fecdbb2bfda925f0308d65ed, re-gated scratch head 5d9fd173bfc68f3aeee45eab28a2e77cda14e373; all reconstruction/source/determinism/preservation checks pass. Full audit retains identical inherited tools/build.py marker; added-range audit empty. Report/result rewritten; candidate scratch retained for independent re-review, no push.
