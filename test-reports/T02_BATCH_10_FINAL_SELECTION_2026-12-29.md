# T02 Final Batch — Selection and scope audit (2026-12-29)

## Coverage audit
- Re-read the 55-row source index `docs/question-archive/T02_QUESTION_BANK_55_INDEX.csv` and the question-specific regression methods in Batch06–Batch09 plus `tests/test_t02_question_models.py`.
- Direct unique question coverage after Batch09 CI #72: 47/55.
- The eight uncovered index rows are not eight 2D solver questions: seven are 2D candidates; one is a 3D grillage outside the current 2D T02 solver.
- The 3D grillage is 1401 Shahrivar Q4 (PDF page 5). It is deliberately excluded from the final 2D T02 batch; do not force it into the 2D frame solver.

## Selected final 2D batch — seven questions
1. **1402 Esfand Q60** — symmetric frame bending-moment diagram; conceptual inference about member variable cross-sections (PDF p.41). The answer-key explanation identifies option B. This is a conceptual BMD interpretation, not automatically a direct numeric T02CORE solve; assess whether it needs a small reasoning/verification test rather than forcing it into the solver.
2. **1404 Dey Q9** — inclined steel roof beam vertical deflection under dead and snow loads (PDF p.12). The answer-key calculation cites Topic 6, 1398 edition, clause 1-5-2-6, p.15, and gives option 4 (about 20 mm maximum dead-load-only deflection). The cited code clause must be checked against the actual official source before treating the code-based result as independently validated.
3. **1404 Dey Q56** — horizontal displacement at the point of applied moment M0 in a frame (PDF p.79); answer key option 3: 2 M0 L^2/(3 EI).
4. **1404 Dey Q58** — vertical displacement at hinge A in a frame with rigid horizontal members (PDF p.82); answer key option 2: q L^3/(64 EI).
5. **1404 Dey Q60** — bending moment at support B in a frame with a diagonal axial member (PDF p.84); answer key option 3: 4 PL/3.
6. **1404 Khordad Q34** — horizontal displacement of node A in a frame (question PDF p.44; worked solution pp.45–46); answer key option 4: PL^3/(3 EI).
7. **1405 Aban Q20** — horizontal reaction at support E in a frame/truss-like released-member system (question/solution PDF pp.29–31); answer key option 3: 6M/(7L).

## Excluded 3D item
- **1401 Shahrivar Q4** — grillage with members in more than one plan direction and vertical displacement response (PDF p.5). It remains in the 55-row source index but is outside the present 2D T02CORE solver scope. A separate 3D grillage method/type would be needed; no T02 test or coverage credit is assigned.

## Selection status and next action
- The seven 2D questions above form the final T02 question-regression package. Selection is based on the 55-row index and absence of matching direct question-specific test methods, not on arbitrary question order.
- Before implementing each model, re-read its exact source figure and answer-key pages. Record supports, releases, rigid-member kinematics, load application, units and normalized expected result.
- Do not change expected values to fit solver output. If a question is conceptual or requires a code clause not independently available, preserve that limitation and do not invent a numeric solver model.
- The 3D grillage is kept separate and must not be counted among the seven 2D final-batch questions.
