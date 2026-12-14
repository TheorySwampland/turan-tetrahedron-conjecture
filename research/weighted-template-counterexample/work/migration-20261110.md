# Migration 2026-11-10

The repository moved from `$HOME/Project/Research/turan-tetrahedron-conjecture/` to `$HOME/Project/Research/Topic/turan-tetrahedron-conjecture/` on 2026-11-10, when `$HOME/Project/Research/` was split into category directories. The full mapping is `$HOME/Project/Research/.archive/migration/migration.yaml`.

38 files in this unit still record the old path: 26 JSON and 12 log, under `work/`. They are pinned by hashes in other records, so they keep their original bytes.

Read `$HOME/Project/Research/turan-tetrahedron-conjecture/` in them as `$HOME/Project/Research/Topic/turan-tetrahedron-conjecture/`.

A check that opens the recorded paths runs after temporarily linking the old location; remove the link afterwards:

```sh
ln -s "$HOME/Project/Research/Topic/turan-tetrahedron-conjecture" "$HOME/Project/Research/turan-tetrahedron-conjecture"
# run the check
rm "$HOME/Project/Research/turan-tetrahedron-conjecture"
```
