# Exact Patch Plan: One-Swipe Delete + Confirmation

These notes map directly to the verified code in `assdazz/SR-Voiceover-Roulette--`:

## 1. `app/src/main/java/com/srvr/mobile/MainActivity.java`

### Current behavior (verified)
- **`buildSoundRow(...)` (lines 872–939):**
  - Renders a hidden `86dp` red (`0xffd93b3b`) `"删除"` `TextView` aligned to `Gravity.END` (`View.INVISIBLE`) behind `contentWrap`.
  - Tapping it calls `closeOpenDeleteRow()` then `confirmRemoval(sound)`.
- **`attachLibraryRowGestures(...)` (lines 959–1170):**
  - Uses `MODE_NONE = 0`, `MODE_ARMED = 1`, `MODE_SWIPE_DELETE = 2`, `MODE_REORDER = 3`.
  - Requires waiting `longPressTimeout = 280` ms before entering `MODE_ARMED`.
  - Only after long-pressing can the user swipe left (`dx < 0 && Math.abs(dx) > Math.abs(dy) * 1.15f`) to enter `MODE_SWIPE_DELETE`.
  - On release, snaps open only if `translationX <= -deleteWidth * 0.42f`; otherwise snaps back to `0f` and hides `deleteAction`.
- **`confirmRemoval(SoundLibrary.Sound sound)` (lines 1335–1343):**
  - Opens an `AlertDialog` with `"删除「" + sound.title() + "」？"` and `"轮盘和播放集里使用这个音效的位置也会清除。"`.
  - Positive button `"删除"` calls:
    ```java
    SoundPlayer.stopIfPlaying(sound);
    library.remove(sound);
    ```

### What we will change when you paste `MainActivity.java`
1. **Allow immediate one-swipe left** (without waiting 280 ms): on `ACTION_MOVE`, if `dx < -slop && Math.abs(dx) > Math.abs(dy) * 1.15f`, cancel `triggerLongPress` and jump straight into `MODE_SWIPE_DELETE`.
2. **Keep long-press strictly for vertical reordering** (`MODE_REORDER`).
3. **Lower the snap-open threshold** (e.g. `0.30f` of `deleteWidth`) and keep the red `حذف` button visible while swiping.
4. **Replace all hardcoded Chinese strings** in `MainActivity.java` with Arabic (or `getString(R.string.*)` from `values-ar/strings.xml`).
5. **Confirm dialog stays in place** (`confirmRemoval`) translated to Arabic: `"حذف «...»؟"` with `"حذف"` / `"إلغاء"`.

## 2. Keep `SoundLibrary.java` deletion logic intact
`SoundLibrary.remove(sound)` already correctly handles:
- Bundled sounds: adds ID to `HIDDEN_BUNDLED`, cleans `SOUND_ORDER`, `SETS`, `triggerPoints`, and deletes the mirrored file in `externalBuiltinDir()`.
- Imported sounds: removes from `IMPORTS`, deletes the internal audio file **and** the mirrored file in `externalImportedDir()`.
