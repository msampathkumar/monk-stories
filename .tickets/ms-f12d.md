---
id: ms-f12d
status: closed
deps: []
links: []
created: 2026-12-17T22:30:26Z
type: task
priority: 2
assignee: Sampath Kumar
parent: ms-3lwv
---
# Daily Story: Sunakkhatta's Departure

Disgruntled employees rejecting systemic guidance because it lacks flash


## Notes

**2026-12-17T22:32:52Z**

Pre-run: moved 3 untracked leftover scratch scripts (scripts/finalize_publish.py, gen_art_today.py, run_today_publish.py) to ~/.openclaw/workspace/tmp/monk-scratch/ to satisfy clean-tree precondition.
Image prompt: standards/art.md §4 monk formula; SCENE = young Indian nobleman of the Buddha's era in dhoti and turban walking away down a forest path, empty alms bowl on flat stone beside seated monk. Route: scripts/publish_daily_story.py generate_illustration (gemini-3-pro-image primary). Gen 1 rejected (Q5: forehead dot resembling tilak); gen 2 appended ', absolutely no forehead mark, absolutely no tilak or dot on the forehead' -> accepted.
PUBLISHED 2026-12-17 the-sunakkhatta-dispute
post: docs/posts/2026-12-17-the-sunakkhatta-dispute.md (1433 words)
image: docs/assets/images/posts/2026-12-17-the-sunakkhatta-dispute.jpg (2752x1536, generations: 2)
queue item: Sunakkhatta's Departure | lore: Buddhist Parables | archetype: monk
Layer A: validate_story PASS; validate_image PASS; check_duplicate PASS; mkdocs build OK
Visual audit (standards/art.md §5): 1 Y 2 Y 3 Y 4 Y 5 Y 6 Y 7 Y 8 Y
Story rubric: 1 Y "Vasabha, master dyer of the weavers' guild of Vesali ... Kumara took two apprentices with him" | 2 Y "the Master, his head cleanly shaved" | 3 Y (departure dialogue, Korakkhattiya, Patikaputta from DN 24; no verse numbers) | 4 Y | 5 Y | 6 Y "Have the terms written on a palm leaf" / "bring three bolts you dyed six years ago" / "Send Kumara a short message by a trusted porter" / "ask that both houses deliver their banners on the same morning" | 7 Y | 8 Y (Sunakkhatta + dyed cloth) | 9 Y (vs false piety, daydreams, indirect leverage)
Follow-up: queue_remaining now 1 -> run workflows/add-queue-items.md.
