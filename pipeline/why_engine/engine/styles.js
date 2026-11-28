/* WHY? engine — the four visual styles. One channel identity, four techniques; pick per scene.
   Shared by all four: WHY? palette (ink / cream / amber as the "follow this" colour), Archivo Black +
   Space Mono + WHY Telugu, brand chips with leader lines, burnt-in WHY? captions, warm key light from
   the upper left, grain + vignette finish, motivated camera moves (never decorative).
     A  story      Premium illustrated human storytelling: rig people, lit 2.5D/perspective sets,
                   depth layers + DOF, handheld drift. Use for people, places, emotion, scale.
     B  technical  Isometric / 2.5D engineering: WHY.Iso, mech components, cutaways, hinge/rotation
                   callouts, steady camera. Use for "how the machine works" beats.
     C  evidence   WHY? information graphics: ink panel, numbers, sources, maps, comparisons.
                   Use for facts, statistics and the source on screen.
     D  cinematic  Selective AI video or 3D render, placed as a clip scene ({clip:{src, from}}),
                   graded by the same finish and overlaid with the same chips and captions.
                   Use only where code can't reach the needed realism (budget-gated, CR rules).
   Usage: WHY.look.finish(root, D, st, WHY.style('B'))  → the style's finish settings. */
(function (W) {
  const WHY = W.WHY;
  WHY.STYLES = {
    A: { key: 'A', name: 'Illustrated story', vignette: .5, grain: .07, handheld: .7, dof: true },
    B: { key: 'B', name: 'Technical isometric', vignette: .5, grain: .07, handheld: .4, dof: false },
    C: { key: 'C', name: 'Evidence graphics', vignette: .55, grain: .06, handheld: 0, dof: false },
    D: { key: 'D', name: 'Cinematic clip', vignette: .45, grain: .05, handheld: 0, dof: false, grade: '#FFB224', gradeK: .05 }
  };
  WHY.style = k => Object.assign({}, WHY.STYLES[k] || WHY.STYLES.A);
})(window);
