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
