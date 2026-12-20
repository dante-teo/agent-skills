# Art-director review before handoff

Set aside the build history. Look at the current render cold at viewing size, or watch the sequence uninterrupted. Name what you noticed first and the feeling it left. Compare those observations with the brief, approved references and strongest previous version. Production effort carries no weight here.

For a small asset, inspect the relevant views and finish. For a sequence, also inspect the transitions and ending. Use only applicable questions.

| Check | What would the viewer notice? |
| --- | --- |
| Hierarchy and composition | Is the intended subject clear, with deliberate framing, balance and space to rest? |
| Construction | Do weight, contacts, clearances and shadows explain how objects belong in the space? |
| Light and surfaces | Do sources, reflections and material contrasts tell a consistent story? |
| Restraint | Would removing a detail or movement strengthen the image? |
| Motion and continuity | Can the eye follow the action across moves and cuts? Does the ending linger or rush? |
| Style and emotion | Which visible choices support or contradict the approved look and intended feeling? |

Rank up to three concrete weaknesses by their effect on comprehension, mood or fidelity. Locate each in a view or time range. Leave the list empty if warranted. For example, “the bright handle draws the eye through the entire title hold” suggests a matched test with a dimmer reflection.

For a local change, compare the reopened revision against the baseline at the same frame, including nearby surfaces and approved features outside the edit.

For rig or timing risks, compare both files at extreme poses, contacts and either side of cuts. After `scene.frame_set(f)`, get `depsgraph = bpy.context.evaluated_depsgraph_get()` and compare protected world transforms.

- For a camera or object control, sample `obj.evaluated_get(depsgraph).matrix_world.copy()`.
- For a pose bone, evaluate its armature object with `arm_eval = armature.evaluated_get(depsgraph)` and sample `arm_eval.matrix_world @ arm_eval.pose.bones[name].matrix`. A stationary armature can still have moving bones.

Check camera bindings and relevant action assignments, key times, values and interpolation where retiming could escape the sampled views.

For authorized edits, correct clear problems before asking for feedback. Isolate one cause, compare the same views or playback interval and recheck the full composition for regressions. Respect approval stops. For critique, report evidence and proposed tests without editing. Leave genuine taste choices to the user and explain the visible tradeoff. Show the strongest result and identify any review that could not be performed.
