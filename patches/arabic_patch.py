from pathlib import Path
import re

# ==========================================================
# 0. AUTO-FIX UPLOADED ICON NAME (e.g. 1798169972693.png -> ic_app_logo.png)
# ==========================================================
icon_dir = Path("app/src/main/res/drawable-nodpi")
target_icon = icon_dir / "ic_app_logo.png"
if icon_dir.exists() and not target_icon.exists():
    for f in icon_dir.iterdir():
        if f.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp"):
            f.rename(target_icon)
            print(f"Renamed icon {f.name} -> ic_app_logo.png")
            break

def apply_replacements(file_path, pairs):
    p = Path(file_path)
    if not p.exists():
        print(f"WARNING: {file_path} not found")
        return
    content = p.read_text(encoding="utf-8")
    # Longest matches first so shorter substrings never break longer literals
    for old, new in sorted(pairs, key=lambda x: len(x[0]), reverse=True):
        content = content.replace(old, new)
    p.write_text(content, encoding="utf-8")
    print(f"Done patching {file_path}")

# ==========================================================
# 1. APP NAME & RESOURCES (virtumic.xml, values-ar/strings.xml, about.xml)
# ==========================================================
vmic_xml = Path("app/src/main/res/values/virtumic.xml")
if vmic_xml.exists():
    xml_text = vmic_xml.read_text(encoding="utf-8")
    xml_text = re.sub(
        r'(<string\s+name="vmic_app_name"[^>]*>).*?(</string>)',
        r'\1fawaz soundboreds\2',
        xml_text,
        flags=re.S,
    )
    xml_text = re.sub(
        r'(<string\s+name="virtumic_title"[^>]*>).*?(</string>)',
        r'\1المايك الوهمي\2',
        xml_text,
        flags=re.S,
    )
    vmic_xml.write_text(xml_text, encoding="utf-8")
    print("Done patching virtumic.xml")

ar_strings = Path("app/src/main/res/values-ar/strings.xml")
if ar_strings.exists():
    ar_strings.write_text('''<?xml version="1.0" encoding="utf-8"?>
<resources>
    <string name="app_name">fawaz soundboreds</string>
    <string name="nav_wheel">العجلة</string>
    <string name="nav_library">الأصوات</string>
    <string name="nav_virtumic">المايك</string>
    <string name="nav_settings">الإعدادات</string>
    <string name="lib_title">الأصوات</string>
    <string name="lib_hint">اسحب لليسار عشان تحذف أو اضغط زر حذف فوق</string>
    <string name="lib_preview">اسمع</string>
    <string name="lib_stop">وقّف الصوت</string>
    <string name="lib_bundled">أصلي</string>
    <string name="lib_imported">مضاف</string>
    <string name="lib_import_btn">أضف صوت</string>
    <string name="lib_section_bundled">الأصوات الأصلية</string>
    <string name="lib_section_imported">الأصوات اللي أضفتها</string>
    <string name="action_delete">احذف</string>
    <string name="action_cancel">إلغاء</string>
    <string name="delete_confirm_title">تحذف «%1$s»؟</string>
    <string name="delete_confirm_message">بينحذف الصوت وينشال من العجلة والقوائم بعد.</string>
    <string name="vm_mode_always">أصوات بس (بدون مايك)</string>
    <string name="vm_mode_auto">تلقائي عند التشغيل</string>
    <string name="vm_mode_mix">تتكلم والساوند بورد شغّال (تجريبي)</string>
    <string name="vm_stop_all">طفّ Shizuku والخلفية</string>
    <string name="sound_settings_title">تعديل الصوت</string>
    <string name="sound_volume">قوة الصوت (0%%–200%%)</string>
    <string name="sound_pitch">النغمة</string>
    <string name="sound_speed">السرعة</string>
    <string name="about_credits_title">الحقوق والمطورين</string>
    <string name="about_credits_body">صاحب الفكرة الأصلية (ويندوز): 迟昼 (ChiZhou6/SR-Voiceover-Roulette)\nنسخة الأندرويد: 于羽悠布德 (assdazz/SR-Voiceover-Roulette--)\nالتعريب والتعديلات: Li Fawaz\nالترخيص: MIT (حقوق الأصوات الأصلية لأصحابها).</string>
</resources>
''', encoding="utf-8")
    print("Done patching values-ar/strings.xml")

about_xml = Path("app/src/main/res/values/about.xml")
if about_xml.exists():
    about_xml.write_text('''<?xml version="1.0" encoding="utf-8"?>
<resources>
    <string name="about_title">عن التطبيق</string>
    <string name="about_version">الإصدار %1$s</string>
    <string name="about_version_unavailable">إصدار غير معروف</string>
    <string name="about_safety">1. وش يسوي التطبيق والأمان</string>
    <string name="about_developer">2. الحقوق والمطورين</string>
    <string name="about_expanded">مفتوح</string>
    <string name="about_collapsed">مقفل</string>
    <string name="about_behaviour_title">وش يسوي البرنامج؟</string>
    <string name="about_behaviour">هذا برنامج ساوند بورد للأندرويد (fawaz soundboreds) يشتغل بـ Shizuku بدون روت. يخليك تشغل مقاطعك من العجلة أو الزر العائم فوق الألعاب والتطبيقات، ويدخل الصوت مباشرة للمايك الوهمي (REMOTE_SUBMIX) عشان يسمعونه خوياك.</string>
    <string name="about_permissions">· صلاحية العرض فوق التطبيقات: عشان يطلع الزر العائم والعجلة فوق اللعبة.\n· الإشعارات والخدمة بالخلفية: عشان ما يقفل النظام المايك وأنت تلعب.\n· صلاحية Shizuku (بدون روت): لتشغيل المايك الوهمي وإيقاف التصحيح اللاسلكي إذا خلصت.\n· التطبيق ما يطلب إنترنت ولا يعدّل ملفات الألعاب ولا يلمس ذاكرتها.</string>
    <string name="about_files_title">وين يحفظ الملفات؟</string>
    <string name="about_preferences">· إعداداتك وترتيب العجلة وأصوات المقاطع تنحفظ داخل التطبيق فقط.</string>
    <string name="about_imports">· الأصوات اللي تضيفها تنحفظ داخل مجلد خاص بالتطبيق وتنمسح إذا حذفتها.</string>
    <string name="about_logs">كل الملفات على جوالك وما تنرفع لأي سيرفر.</string>
    <string name="about_notice_title">تنبيه مهم</string>
    <string name="about_notice_third_party">· التطبيق غير رسمي وما له علاقة بأي لعبة أو شركة.</string>
    <string name="about_notice_account">· تشغيل التصحيح اللاسلكي وShizuku أو المايك الوهمي ممكن تلاحظه بعض الألعاب اللي فيها حماية قوية، فخلك حذر ولا تستخدمه إلا على مسؤوليتك، وطفي التصحيح إذا خلصت.</string>
    <string name="about_notice_fair_play">· استخدام الأصوات مع الناس أو بالألعاب يرجع لك ولقوانين اللعبة.</string>
    <string name="about_original_author">صاحب الفكرة والنسخة الأصلية (ويندوز): 迟昼 (ChiZhou6/SR-Voiceover-Roulette)</string>
    <string name="about_mobile_author">نسخة الأندرويد وShizuku: 于羽悠布德 (assdazz/SR-Voiceover-Roulette--)</string>
    <string name="about_ai_title">النسخة السعودية</string>
    <string name="about_ai_process">تعريب وتعديلات الواجهة (زر الصوت لكل مقطع، الحذف المتعدد، وزن الصوت، والمايك المدمج): Li Fawaz.</string>
    <string name="about_updates_title">التحديثات</string>
    <string name="about_updates">تنزل التحديثات مباشرة على GitHub في صفحة Releases كل ما أضفنا تعديل جديد.</string>
    <string name="about_feedback_title">الملاحظات</string>
    <string name="about_feedback">إذا واجهتك مشكلة أو تبي ميزة، اكتبها في ريبو GitHub: LiFawaz/soundbored</string>
</resources>
''', encoding="utf-8")
    print("Done patching about.xml")

# ==========================================================
# 2. FIX VOLUME CURVE (LOW IS TRULY QUIET, 200% IS TRULY LOUD!)
# ==========================================================
sp_path = Path("app/src/main/java/com/srvr/mobile/SoundPlayer.java")
if sp_path.exists():
    sp = sp_path.read_text(encoding="utf-8")
    old_gain = "        float gain = (voice.volume / 100f) * (masterVolume / 100f);"
    new_gain = "        float gain = Math.min(4f, volumeCurve(voice.volume) * volumeCurve(masterVolume));"
    if old_gain in sp:
        sp = sp.replace(old_gain, new_gain, 1)
    if "volumeCurve(int percent)" not in sp:
        curve_fn = '''    private static float volumeCurve(int percent) {
        if (percent <= 0) return 0f;
        float p = percent / 100f;
        if (p <= 1f) {
            return p * p; // منحنى حقيقي: 50%=-12dB، 30%=-21dB، 20%=-28dB، 10%=-40dB
        }
        float t = Math.min(p - 1f, 1f);
        return 1f + 3f * t; // من 100% إلى 200% يرفع الصوت حتى 4x (+12dB)
    }

    private static void applyVolume('''
        sp = sp.replace("    private static void applyVolume(", curve_fn, 1)
    sp = sp.replace('"播放集还没有可播放的音效"', '"ما فيها أصوات بعد"')
    sp = sp.replace('"此设备无法应用音量增益，按 100% 播放"', '"جوالك ما يدعم رفع الصوت فوق 100%"')
    sp = sp.replace('"无法播放「"', '"ما اشتغل «"')
    sp_path.write_text(sp, encoding="utf-8")
    print("Done patching SoundPlayer.java (volume curve + Arabic)")

pcm_path = Path("app/src/main/java/com/srvr/mobile/VirtualMicPcmEngine.java")
if pcm_path.exists():
    pcm = pcm_path.read_text(encoding="utf-8")
    pcm = pcm.replace("Math.max(0f, Math.min(2f, gain))", "Math.max(0f, Math.min(4f, gain))")
    pcm = pcm.replace('private volatile String lastClipInfo = "暂无";', 'private volatile String lastClipInfo = "ما فيه";')
    pcm_path.write_text(pcm, encoding="utf-8")
    print("Done patching VirtualMicPcmEngine.java (4x boost headroom + Arabic)")

# ==========================================================
# 3. MainActivity.java (Saudi Arabic + Volume Btn + Bulk Delete + 1-Swipe)
# ==========================================================
main_path = Path("app/src/main/java/com/srvr/mobile/MainActivity.java")
text = main_path.read_text(encoding="utf-8")

old_header = '''        Button importButton = compactActionButton("导入音频 +", true);
        importButton.setOnClickListener(view -> SoundImport.open(this));
        LinearLayout.LayoutParams importLayout = new LinearLayout.LayoutParams(Ui.WRAP, Ui.WRAP);
        importLayout.setMarginStart(dp(8));
        header.addView(importButton, importLayout);'''

new_header = '''        Button bulkDeleteBtn = compactActionButton("حذف", false);
        bulkDeleteBtn.setTextColor(0xffffffff);
        bulkDeleteBtn.setBackground(Ui.shape(this, 0xffd93b3b, 6, 0x00000000));
        bulkDeleteBtn.setOnClickListener(view -> {
            closeOpenDeleteRow();
            showBulkDeleteDialog(sounds);
        });
        LinearLayout.LayoutParams bulkDelLayout = new LinearLayout.LayoutParams(Ui.WRAP, Ui.WRAP);
        bulkDelLayout.setMarginStart(dp(6));
        header.addView(bulkDeleteBtn, bulkDelLayout);

        Button importButton = compactActionButton("导入音频 +", true);
        importButton.setOnClickListener(view -> SoundImport.open(this));
        LinearLayout.LayoutParams importLayout = new LinearLayout.LayoutParams(Ui.WRAP, Ui.WRAP);
        importLayout.setMarginStart(dp(6));
        header.addView(importButton, importLayout);'''

if old_header in text:
    text = text.replace(old_header, new_header, 1)

old_preview = '''        Button preview = compactActionButton("试听", false);
        preview.setContentDescription("试听 " + sound.title());
        preview.setOnClickListener(view -> {
            closeOpenDeleteRow();
            row.triggerCenterSweep();
            SoundPlayer.play(this, sound);
        });
        LinearLayout.LayoutParams previewLp = new LinearLayout.LayoutParams(Ui.WRAP, Ui.WRAP);
        previewLp.setMarginStart(dp(8));
        row.addView(preview, previewLp);'''

new_preview = '''        Button volBtn = compactActionButton(library.settings(sound).volume + "%", false);
        volBtn.setContentDescription("صوت " + sound.title());
        volBtn.setOnClickListener(view -> {
            closeOpenDeleteRow();
            showQuickVolumeDialog(sound, volBtn);
        });
        LinearLayout.LayoutParams volLp = new LinearLayout.LayoutParams(Ui.WRAP, Ui.WRAP);
        volLp.setMarginStart(dp(6));
        row.addView(volBtn, volLp);

        Button preview = compactActionButton("试听", false);
        preview.setContentDescription("试听 " + sound.title());
        preview.setOnClickListener(view -> {
            closeOpenDeleteRow();
            row.triggerCenterSweep();
            SoundPlayer.play(this, sound);
        });
        LinearLayout.LayoutParams previewLp = new LinearLayout.LayoutParams(Ui.WRAP, Ui.WRAP);
        previewLp.setMarginStart(dp(6));
        row.addView(preview, previewLp);'''

if old_preview in text:
    text = text.replace(old_preview, new_preview, 1)

old_mode_none = '''                        if (mode == MODE_NONE) {
                            if (Math.hypot(dx, dy) > slop) {
                                movedBeforeLongPress = true;
                                uiHandler.removeCallbacks(triggerLongPress);
                                return false;
                            }
                            return true;
                        }'''

new_mode_none = '''                        if (mode == MODE_NONE) {
                            if (dx < -slop && Math.abs(dx) > Math.abs(dy) * 1.15f) {
                                uiHandler.removeCallbacks(triggerLongPress);
                                mode = MODE_SWIPE_DELETE;
                                if (openDeleteRow != null && openDeleteRow != holder) {
                                    closeOpenDeleteRow();
                                }
                                scroll.requestDisallowInterceptTouchEvent(true);
                                holder.deleteAction.setVisibility(View.VISIBLE);
                                float maxSlide = deleteWidth + dp(10);
                                float nextX = Math.min(0f, Math.max(-maxSlide, startContentX + dx));
                                holder.contentWrap.setTranslationX(nextX);
                                return true;
                            }
                            if (Math.hypot(dx, dy) > slop) {
                                movedBeforeLongPress = true;
                                uiHandler.removeCallbacks(triggerLongPress);
                                return false;
                            }
                            return true;
                        }'''

if old_mode_none in text:
    text = text.replace(old_mode_none, new_mode_none, 1)

text = text.replace("-deleteWidth * 0.42f", "-deleteWidth * 0.28f")

target_confirm = "    private void confirmRemoval(SoundLibrary.Sound sound) {"
helper_methods = '''    private void showQuickVolumeDialog(SoundLibrary.Sound sound, Button volBtn) {
        SoundSettings current = library.settings(sound);
        LinearLayout panel = Ui.column(this);
        panel.setPadding(dp(20), dp(14), dp(20), dp(8));

        TextView valueLabel = Ui.text(this, "قوة الصوت: " + current.volume + "%", 16, Ui.ACCENT, true);
        valueLabel.setGravity(Gravity.CENTER);
        panel.addView(valueLabel, new LinearLayout.LayoutParams(Ui.MATCH, Ui.WRAP));

        android.widget.SeekBar bar = new android.widget.SeekBar(this);
        bar.setMax(SoundSettings.MAX_VOLUME);
        bar.setProgress(Math.max(0, Math.min(SoundSettings.MAX_VOLUME, current.volume)));
        bar.setOnSeekBarChangeListener(new android.widget.SeekBar.OnSeekBarChangeListener() {
            @Override public void onProgressChanged(android.widget.SeekBar seekBar, int progress, boolean fromUser) {
                valueLabel.setText("قوة الصوت: " + progress + "%");
            }
            @Override public void onStartTrackingTouch(android.widget.SeekBar seekBar) {}
            @Override public void onStopTrackingTouch(android.widget.SeekBar seekBar) {}
        });
        LinearLayout.LayoutParams barLp = new LinearLayout.LayoutParams(Ui.MATCH, Ui.WRAP);
        barLp.topMargin = dp(12);
        barLp.bottomMargin = dp(12);
        panel.addView(bar, barLp);

        LinearLayout presets = Ui.row(this);
        presets.setGravity(Gravity.CENTER);
        int[] presetValues = {10, 25, 50, 100, 150, 200};
        for (int p : presetValues) {
            Button b = compactActionButton(p + "%", false);
            b.setOnClickListener(v -> bar.setProgress(p));
            LinearLayout.LayoutParams bLp = new LinearLayout.LayoutParams(Ui.WRAP, Ui.WRAP);
            bLp.setMarginStart(dp(2));
            bLp.setMarginEnd(dp(2));
            presets.addView(b, bLp);
        }
        panel.addView(presets, new LinearLayout.LayoutParams(Ui.MATCH, Ui.WRAP));

        new AlertDialog.Builder(this)
                .setTitle("صوت " + sound.title())
                .setView(panel)
                .setPositiveButton("احفظ", (dialog, which) -> {
                    current.volume = bar.getProgress();
                    library.saveSettings(sound, current);
                    volBtn.setText(current.volume + "%");
                })
                .setNegativeButton("خلها", null)
                .show();
    }

    private void showBulkDeleteDialog(List<SoundLibrary.Sound> sounds) {
        if (sounds == null || sounds.isEmpty()) return;
        String[] labels = new String[sounds.size()];
        boolean[] checked = new boolean[sounds.size()];
        for (int i = 0; i < sounds.size(); i++) {
            SoundLibrary.Sound s = sounds.get(i);
            labels[i] = s.title() + (s.bundled() ? " (أصلي)" : " (مضاف)");
        }
        new AlertDialog.Builder(this)
                .setTitle("اختر الأصوات اللي تبي تحذفها")
                .setMultiChoiceItems(labels, checked, (dialog, which, isChecked) -> checked[which] = isChecked)
                .setPositiveButton("احذف اللي اخترتها", (dialog, which) -> {
                    java.util.List<SoundLibrary.Sound> toDelete = new java.util.ArrayList<>();
                    for (int i = 0; i < sounds.size(); i++) {
                        if (checked[i]) toDelete.add(sounds.get(i));
                    }
                    if (toDelete.isEmpty()) return;
                    new AlertDialog.Builder(this)
                            .setTitle("متأكد؟")
                            .setMessage("تبي تحذف " + toDelete.size() + " صوت نهائياً؟ بتنشال من العجلة والقوائم بعد.")
                            .setPositiveButton("إيه، احذفها", (d2, w2) -> {
                                for (SoundLibrary.Sound s : toDelete) {
                                    SoundPlayer.stopIfPlaying(s);
                                    library.remove(s);
                                }
                            })
                            .setNegativeButton("لا", null)
                            .show();
                })
                .setNegativeButton("إلغاء", null)
                .show();
    }

'''

if target_confirm in text and "showQuickVolumeDialog(" not in text.split(target_confirm)[1]:
    text = text.replace(target_confirm, helper_methods + target_confirm, 1)

main_replacements = [
    ('"点击上方组名可改名或删组 · 选中扇区后可在下方调参"', '"اضغط اسم المجموعة للتعديل أو الحذف · اختر صوت لتعديله تحت"'),
    ('"长按上下拖动可排序 · 长按左滑可显示删除"', '"اضغط على النسبة عشان تعلّي أو توطّي الصوت · أو زر حذف فوق"'),
    ('"该组内的槽位配置会一并移除，不会删除音效库中的音频文件。"', '"بنشيل ترتيب المجموعة بس، الأصوات نفسها تبقى بالمكتبة."'),
    ('"轮盘和播放集里使用这个音效的位置也会清除。"', '"وبينشال من العجلة والقوائم بعد."'),
    ('"音效固定触发点（实验性）"', '"أزرار الشاشة الثابتة (تجريبي)"'),
    ('"点击自定义当前轮盘组名称"', '"اضغط لتغيير اسم المجموعة"'),
    ('"自定义组名（留空默认「第"', '"اسم المجموعة (خلّه فاضي لـ «"'),
    ('"组（留空恢复默认）"', '"» (خلّه فاضي للافتراضي)"'),
    ('"删除选中音效配置"', '"شيل الصوت المحدد"'),
    ('"新增新的轮盘组"', '"مجموعة جديدة"'),
    ('"已新增并切换到「"', '"أضفناها وحولنا على «"'),
    ('"轮盘组名称（第 "', '"اسم المجموعة ("'),
    ('"编辑播放集"', '"تعديل القائمة"'),
    ('"创建播放集"', '"قائمة جديدة"'),
    ('"导入音频 +"', '"أضف صوت +"'),
    ('"SR 音效轮盘"', '"fawaz soundboreds"'),
    ('"第三圈厚度"', '"عرض الحلقة الخارجية"'),
    ('"新增轮盘组"', '"مجموعة جديدة"'),
    ('"虚拟麦克风"', '"المايك"'),
    ('"中空比例"', '"الفتحة اللي بالنص"'),
    ('"轮盘大小"', '"حجم العجلة"'),
    ('"管理槽位"', '"ترتيب الخانات"'),
    ('"删除此组"', '"احذف المجموعة"'),
    ('"清空槽位"', '"فضّ الخانة"'),
    ('"停止播放"', '"وقّف الصوت"'),
    ('" · 播放集"', '" · قائمة"'),
    ('"播放集 · "', '"قائمة · "'),
    ('" · 已导入"', '" · مضاف"'),
    ('"触发热区"', '"أزرار الشاشة"'),
    ('"● 运行中"', '"● شغّال"'),
    ('"● 未开启"', '"● طافي"'),
    ('"已删除「"', '"انحذف «"'),
    ('"选择音效"', '"اختر صوت"'),
    ('" 个音效"', '" صوت"'),
    ('" · 内置"', '" · أصلي"'),
    ('"音效库"', '"الأصوات"'),
    ('"上一组"', '"اللي قبل"'),
    ('"下一组"', '"اللي بعد"'),
    ('"＋新组"', '"＋ مجموعة"'),
    ('"管理「"', '"تعديل «"'),
    ('"」槽位"', '"»"'),
    ('"空槽位"', '"فاضية"'),
    ('"试听 "', '"اسمع "'),
    ('"删除 "', '"احذف "'),
    ('"删除「"', '"تحذف «"'),
    ('"默认：第"', '"الافتراضي: "'),
    ('" 组）"', '")"'),
    ('"组」）"', '"»)"'),
    ('"试听"', '"اسمع"'),
    ('"删除"', '"احذف"'),
    ('"轮盘"', '"العجلة"'),
    ('"设置"', '"الإعدادات"'),
    ('"创建"', '"سوّها"'),
    ('"保存"', '"احفظ"'),
    ('"取消"', '"إلغاء"'),
    ('"关闭"', '"قفل"'),
    ('"为"', '"اختر لـ "'),
]
for old, new in sorted(main_replacements, key=lambda x: len(x[0]), reverse=True):
    text = text.replace(old, new)
main_path.write_text(text, encoding="utf-8")
print("Done patching MainActivity.java")

# ==========================================================
# 4. VirtuMicPanel.java & VirtuMicActivity.java
# ==========================================================
vmic_pairs = [
    ('"将停止虚拟麦克风、穿透热区与 Shizuku 守护进程，并自动关闭系统「无线调试」开关（不影响有线 USB 调试）。\\n\\n下次使用时，打开无线调试并在 Shizuku 点启动即可。"',
     '"بنطفي المايك الوهمي وأزرار الشاشة وShizuku ونقفل التصحيح اللاسلكي.\\n\\nإذا بغيت ترجع تشغله بعدين، افتح التصحيح اللاسلكي واضغط بدء في Shizuku."'),
    ('"先开启虚拟麦克风，再打开微信/QQ录音或游戏开麦即可验证。"', '"شغّل المايك أول وبعدها جرّب تسجل أو تفتح المايك باللعبة."'),
    ('"尝试同时采集真麦与轮盘混音（Android 13+ 受后台录音限制）。"', '"يخلط صوتك مع الساوند بورد مع بعض (بعض الجوالات تمنعه بالخلفية)."'),
    ('"持续接管麦克风通道，微信/QQ/游戏一开麦就能清晰收到轮盘音效。"', '"يرسل الساوند بورد بس بدون صوتك."'),
    ('"平时用原机真麦说话，播放轮盘音效时自动接管并播完恢复。"', '"تتكلم بمايكك عادي، ويوم تشغل صوت يدخل الساوند بورد ويرجع مايكك بعده."'),
    ('"常驻 + 混入真麦（实验性，受系统隐私限制）"', '"تتكلم والساوند بورد شغّال (تجريبي)"'),
    ('"仅放音效时接管（平时用手机原麦说话）"', '"يشغل الصوت ويرجع لمايكك لحاله"'),
    ('"常驻纯音效（微信/QQ/语音包推荐）"', '"ساوند بورد بس (بدون مايك)"'),
    ('"是否收到音效，以录音回听或队友听感为准。"', '"جرّب بالتسجيل أو اسأل خوياك يسمعونك."'),
    ('"关闭无线调试与 Shizuku 后台？"', '"تبي تطفي Shizuku والتصحيح؟"'),
    ('"关闭无线调试与 Shizuku 后台"', '"طفّ Shizuku والتصحيح اللاسلكي"'),
    ('"真实麦克风音量（仅混入真麦生效）"', '"صوتك أنت (في وضع الدمج)"'),
    ('"正在关闭无线调试与 Shizuku 后台…"', '"جاري إيقاف Shizuku والتصحيح…"'),
    ('"（虚拟麦未开启，仅本地试听）"', '" (المايك طافي - تسمعه لحالك بس)"'),
    ('"测试播放已结束，请检查录音或队友听感。"', '"خلصت التجربة."'),
    ('"系统回环输入 (REMOTE_SUBMIX)"', '"مسار النظام (REMOTE_SUBMIX)"'),
    ('"仅「常驻 + 混入真麦」模式生效"', '"يشتغل بس في وضع (تتكلم والساوند بورد شغّال)"'),
    ('"关闭则手机静音、仅发往虚拟麦"', '"إذا طفيته ما تسمعه بجوالك، يوصل للمايك بس"'),
    ('"开启或关闭内置虚拟麦克风"', '"شغّل أو طفي المايك الوهمي"'),
    ('"选择虚拟麦克风工作模式"', '"اختر وضع المايك"'),
    ('"（已同步推入虚拟麦）"', '" (يوصل للمايك الحين)"'),
    ('"无法打开 Shizuku 下载页"', '"ما قدرنا نفتح صفحة Shizuku"'),
    ('"系统找不到 Shizuku 启动入口"', '"تطبيق Shizuku مو موجود"'),
    ('"申请 Shizuku 授权"', '"عطِ Shizuku صلاحية"'),
    ('"无法开始播放测试音。"', '"ما اشتغلت تجربة الصوت."'),
    ('"Shizuku 权限状态"', '"حالة Shizuku"'),
    ('"刷新权限状态"', '"حدّث الحالة"'),
    ('"常驻 + 混入真麦"', '"تتكلم + ساوند بورد"'),
    ('"正在连接 Shizuku…"', '"جاري الاتصال بـ Shizuku…"'),
    ('"虚拟麦克风尚未启动"', '"المايك طافي"'),
    ('"虚拟麦音效音量"', '"صوت الساوند بورد بالمايك"'),
    ('"正在准备测试音…"', '"نجهز التجربة…"'),
    ('"正在播放测试音…"', '"قاعد يشتغل التجربة…"'),
    ('"未安装 Shizuku"', '"Shizuku مو محمّل"'),
    ('"测试播放已停止。"', '"وقفنا التجربة."'),
    ('"放音效时压低真麦"', '"وطّ صوتي إذا اشتغل مقطع"'),
    ('"无法打开 Shizuku"', '"ما فتح Shizuku"'),
    ('"内置虚拟麦克风"', '"المايك الوهمي"'),
    ('"工作模式与音量"', '"وضع المايك والأصوات"'),
    ('"发送测试与诊断"', '"تجربة الصوت والتشخيص"'),
    ('"打开 Shizuku"', '"افتح Shizuku"'),
    ('"下载 Shizuku"', '"حمّل Shizuku"'),
    ('"关闭调试与后台"', '"طفّ Shizuku والخلفية"'),
    ('"本机同时监听"', '"اسمعه بجوالك بعد"'),
    ('"仅放音效接管"', '"تلقائي عند التشغيل"'),
    ('"系统录音设备"', '"أجهزة المايك"'),
    ('"远端服务诊断"', '"تفاصيل الاتصال"'),
    ('"未报告输入设备"', '"ما في مايك ظاهر"'),
    ('"等待服务启动"', '"ينتظر التشغيل"'),
    ('"测试音效缺失"', '"ما في صوت للتجربة"'),
    ('"测试音效 · "', '"التجربة · "'),
    ('"USB 音频输入"', '"مايك USB"'),
    ('"常驻纯音效"', '"أصوات بس"'),
    ('"内置麦克风"', '"مايك الجوال"'),
    ('"发送测试音"', '"جرّب الصوت"'),
    ('"停止测试音"', '"وقّف التجربة"'),
    ('"测试说明"', '"كيف تجرّب"'),
    ('"系统版本"', '"إصدار أندرويد"'),
    ('"安装状态"', '"التثبيت"'),
    ('"服务状态"', '"الحالة"'),
    ('"应用授权"', '"الصلاحية"'),
    ('"申请授权"', '"عطِه صلاحية"'),
    ('"刷新状态"', '"حدّث"'),
    ('"工作模式"', '"وضع المايك"'),
    ('"确认关闭"', '"إيه، طفّه"'),
    ('"有线耳麦"', '"سماعة سلك"'),
    ('"蓝牙耳麦"', '"سماعة بلوتوث"'),
    ('"已安装"', '"موجود"'),
    ('"已运行 · "', '"شغّال · "'),
    ('"未运行"', '"طافي"'),
    ('"已授权"', '"مُصرح"'),
    ('"未授权"', '"بدون صلاحية"'),
    ('"返回"', '"رجوع"'),
    ('"取消"', '"إلغاء"'),
    ('"，"', '"، "'),
    ('"、"', '"، "'),
    ('"（"', '" ("'),
    ('"）"', '")"'),
]
apply_replacements("app/src/main/java/com/srvr/mobile/VirtuMicPanel.java", vmic_pairs)
apply_replacements("app/src/main/java/com/srvr/mobile/VirtuMicActivity.java", vmic_pairs)

# ==========================================================
# 5. SettingsPanel.java, SettingsActivity.java, SoundSettingsPanel.java
# ==========================================================
apply_replacements("app/src/main/java/com/srvr/mobile/SettingsPanel.java", [
    ('"固定触发热区"', '"أزرار الشاشة الثابتة"'),
    ('"悬浮窗"', '"الزر العائم"'),
    ('"已开启"', '"شغّال"'),
    ('"未开启"', '"طافي"'),
    ('"总音量 "', '"الصوت العام "'),
    ('"手势"', '"الإيماءات"'),
    ('"播放"', '"التشغيل"'),
])

apply_replacements("app/src/main/java/com/srvr/mobile/SettingsActivity.java", [
    ('"在系统设置中找到「SR 音效轮盘」，开启「允许在其他应用上层显示」，然后返回。"',
     '"دوّر على «fawaz soundboreds» في الإعدادات وفعّل «العرض فوق التطبيقات الأخرى» وارجع."'),
    ('"已关闭，开启后在其他应用中触发已配置的热区"', '"طافي — شغّله عشان تطلع الأزرار فوق الألعاب"'),
    ('"请先进入「编辑触发热区」框选热区并绑定音效"', '"ادخل أول لـ «تعديل الأزرار» وضف زر مع صوت"'),
    ('"关闭后保持隐形触发（仅穿透模式生效）"', '"إذا طفيته يكون مخفي (وضع الاختراق بس)"'),
    ('"无法启动固定触发热区，请在应用内重试"', '"ما اشتغلت الأزرار، جرّب مرة ثانية"'),
    ('"无法启动悬浮窗，请在应用内重试"', '"ما اشتغل الزر العائم، جرّب مرة ثانية"'),
    ('"允许触发热区显示在其他应用上方"', '"اسمح للأزرار تطلع فوق التطبيقات"'),
    ('"底层直连监听触摸，不阻挡游戏点击"', '"يلقط اللمس بدون ما يعطلك باللعب"'),
    ('"Shizuku 直连零拦截穿透运行中"', '"اختراق Shizuku شغّال"'),
    ('"请先进入下方编辑并绑定热区音效"', '"ادخل تحت واربط الزر بصوت"'),
    ('"需要允许在其他应用上层显示权限"', '"لازم تعطي صلاحية الظهور فوق التطبيقات"'),
    ('"此设备没有提供悬浮窗权限页面"', '"جوالك ما فيه صفحة لهذه الصلاحية"'),
    ('"Shizuku 零拦截穿透运行中"', '"اختراق Shizuku شغّال"'),
    ('"普通悬浮触发区运行中"', '"الأزرار العائمة شغّالة"'),
    ('"编辑触发热区与对齐截图"', '"تعديل الأزرار ومكانها على الشاشة"'),
    ('"开启或关闭固定触发热区"', '"شغّل أو طفي أزرار الشاشة"'),
    ('"在其他应用中呼出轮盘"', '"يطلع العجلة فوق الألعاب"'),
    ('"Shizuku 零拦截穿透"', '"اختراق Shizuku بدون حظر"'),
    ('"游戏中显示热区边框"', '"بيّن حدود الزر باللعبة"'),
    ('"开启固定触发热区"', '"شغّل أزرار الشاشة"'),
    ('"跨应用悬浮窗开关"', '"شغّل الزر العائم"'),
    ('"锁定悬浮窗位置"', '"ثبّت مكان الزر"'),
    ('"调整悬浮窗位置"', '"حرّك مكان الزر"'),
    ('"允许显示悬浮窗"', '"اسمح بالزر العائم"'),
    ('"悬浮按钮透明度"', '"شفافية الزر"'),
    ('"悬浮按钮大小"', '"حجم الزر"'),
    ('"跨应用悬浮窗"', '"الزر العائم"'),
    ('"默认「冰冰冰」"', '"الافتراضي «冰冰冰»"'),
    ('"长按打开轮盘"', '"اضغط مطول لفتح العجلة"'),
    ('"轻点悬浮按钮"', '"لمسة على الزر"'),
    ('"连续触发间隔"', '"الوقت بين كل ضغطة"'),
    ('"固定触发热区"', '"أزرار الشاشة الثابتة"'),
    ('" 个热区"', '" زر"'),
    ('"链路测试"', '"فحص الاتصال"'),
    ('"悬浮窗"', '"الزر العائم"'),
    ('"去设置"', '"للإعدادات"'),
    ('"总音量"', '"الصوت العام"'),
    ('"未配置"', '"مو مضبوط"'),
    ('"手势"', '"الإيماءات"'),
    ('"播放"', '"التشغيل"'),
    ('"设置"', '"الإعدادات"'),
    ('"返回"', '"رجوع"'),
    ('"取消"', '"إلغاء"'),
])

apply_replacements("app/src/main/java/com/srvr/mobile/SoundSettingsPanel.java", [
    ('"打断（连续播放时打断上一次的播放）"', '"يقص الصوت اللي قبله إذا ضغطت ثاني"'),
    ('"轻点播放一次，松手后继续播放。"', '"ضغطة وحدة تشغّل المقطع ويكمل."'),
    ('"按住扇区播放，松手即停。"', '"يشتغل وأنت ضاغط ويوقف إذا فكيت."'),
    ('"按下时保持安静，松手时播放一次。"', '"يشتغل أول ما ترفع إصبعك."'),
    ('"内再次播放算连续播放"', '"يُحسب تكرار خلال"'),
    ('"修改音量，当前 "', '"غيّر الصوت (الحالي "'),
    ('"随机范围（± 半音）"', '"نطاق عشوائي (± نصف نغمة)"'),
    ('"每次变化（半音）"', '"مقدار التغيير"'),
    ('"固定变调（半音）"', '"حدة ثابتة"'),
    ('"每次速度变化百分比"', '"نسبة تغيّر السرعة"'),
    ('"音效音量，百分比"', '"صوت المقطع %"'),
    ('"连续播放时升调"', '"يرفع النغمة مع التكرار"'),
    ('"连续播放时降调"', '"ينزّل النغمة مع التكرار"'),
    ('"连续播放时变快"', '"يسرّع مع التكرار"'),
    ('"连续播放时变慢"', '"يبطّئ مع التكرار"'),
    ('"请输入 0–"', '"اكتب رقم بين 0 و "'),
    ('" 之间的百分比"', '"%"'),
    ('" 之间的数值"', '" "'),
    ('"不改变音调"', '"نغمة عادية"'),
    ('"每次随机变调"', '"نغمة عشوائية"'),
    ('"不改变速度"', '"سرعة عادية"'),
    ('"未选择音效"', '"ما اخترت صوت"'),
    ('"点击触发"', '"باللمس"'),
    ('"长按触发"', '"ضغط مطول"'),
    ('"松手触发"', '"إذا فكيت"'),
    ('"固定半音"', '"ثابت"'),
    ('"固定变调"', '"ثابت"'),
    ('"随机范围"', '"عشوائي"'),
    ('"每次变化"', '"كل مرة"'),
    ('"音量（%）"', '"الصوت (%)"'),
    ('"音效参数"', '"تعديل الصوت"'),
    ('"播放速度"', '"السرعة"'),
    ('"变调 · "', '"النغمة · "'),
    ('"速度 · "', '"السرعة · "'),
    ('"触发 · "', '"الضغط · "'),
    ('"请输入 "', '"اكتب رقم بين "'),
    ('" 半音"', '" نصف"'),
    ('"试听 "', '"اسمع "'),
    ('" 到 "', '" و "'),
    ('"试听"', '"اسمع"'),
    ('"变调"', '"النغمة"'),
    ('"触发"', '"الضغط"'),
    ('"音量"', '"الصوت"'),
    ('"确定"', '"تم"'),
    ('"取消"', '"إلغاء"'),
])

# ==========================================================
# 6. SoundSet.java, SoundSetActivity.java, SoundLibrary.java, SoundImport.java
# ==========================================================
apply_replacements("app/src/main/java/com/srvr/mobile/SoundSet.java", [
    ('"一次随机不重复播放一条"', '"يشغّل واحد عشوائي بدون تكرار"'),
    ('"一次播放全部"', '"يشغّل الكل مرة وحدة"'),
    ('"一次播放一条"', '"يشغّل صوت واحد"'),
    ('"顺序播放"', '"بالترتيب"'),
    ('"随机播放"', '"عشوائي"'),
])

apply_replacements("app/src/main/java/com/srvr/mobile/SoundSetActivity.java", [
    ('"这会清除该播放集的轮盘绑定。音效文件仍在音效库。"', '"بنشيل القائمة من العجلة بس. الأصوات نفسها تبقى بالمكتبة."'),
    ('"导入音频或从音效库添加"', '"أضف صوت أو اختر من المكتبة"'),
    ('"同一播放集再次触发时"', '"إذا ضغطت نفس القائمة ثاني"'),
    ('"同一播放集再次触发"', '"إذا ضغطت نفس القائمة ثاني"'),
    ('"，由播放数量决定"', '"، على حسب العدد"'),
    ('"删除选中音效配置"', '"شيل الصوت المحدد"'),
    ('"播放集触发方式"', '"طريقة الضغط"'),
    ('"播放集音效参数"', '"إعدادات أصوات القائمة"'),
    ('"每次播放的数量"', '"كم صوت يشتغل"'),
    ('"每次播放数量，"', '"العدد، "'),
    ('"每次播放数量"', '"العدد"'),
    ('"从音效库添加"', '"أضف من المكتبة"'),
    ('"，点击重命名"', '"، اضغط تغيّر الاسم"'),
    ('"播放方式，"', '"طريقة التشغيل، "'),
    ('"%，变调 "', '"%، النغمة "'),
    ('"导入音频 +"', '"أضف +"'),
    ('"试听播放集"', '"جرّب القائمة"'),
    ('"删除播放集？"', '"تحذف القائمة؟"'),
    ('"删除播放集"', '"احذف القائمة"'),
    ('"不打断音效"', '"خل الصوت يكمل"'),
    ('"播放集名称"', '"اسم القائمة"'),
    ('"请输入名称"', '"اكتب اسم"'),
    ('"，音量 "', '"، الصوت "'),
    ('"，速度 "', '"، السرعة "'),
    ('"连播升调\\n+"', '"رفع\\n+"'),
    ('"连续降调\\n−"', '"خفض\\n−"'),
    ('"随机变调\\n±"', '"عشوائي\\n±"'),
    ('"固定变调\\n"', '"ثابت\\n"'),
    ('"播放方式"', '"الترتيب"'),
    ('"触发方式"', '"طريقة الضغط"'),
    ('"打断音效"', '"اقص الصوت اللي قبله"'),
    ('"音效缺失"', '"صوت مو موجود"'),
    ('"连播变快"', '"أسرع"'),
    ('"连播变慢"', '"أبطأ"'),
    ('" 半音"', '" نصف"'),
    ('"音效名"', '"الاسم"'),
    ('"音效"', '"الأصوات"'),
    ('"停止"', '"وقّف"'),
    ('"音量"', '"الصوت"'),
    ('"变调"', '"النغمة"'),
    ('"速度"', '"السرعة"'),
    ('"不变"', '"عادي"'),
    ('"添加"', '"أضف"'),
    ('"完成"', '"تم"'),
    ('"上移"', '"فوق"'),
    ('"下移"', '"تحت"'),
    ('"保存"', '"احفظ"'),
    ('"删除"', '"احذف"'),
    ('"取消"', '"إلغاء"'),
])

# IMPORTANT: Never touch bundled .wav/.mp3 filenames in SoundLibrary.java lines 51-52!
apply_replacements("app/src/main/java/com/srvr/mobile/SoundLibrary.java", [
    ('"内置音效"', '"الأصوات الأصلية"'),
    ('"已导入音效"', '"الأصوات المضافة"'),
    ('"播放集 "', '"قائمة "'),
    ('"内部存储/"', '"ذاكرة الجوال/"'),
    ('"导入音效"', '"صوت مضاف"'),
    ('"内圈 "', '"الحلقة الداخلية "'),
    ('"中圈 "', '"الحلقة الوسطى "'),
    ('"音频"', '"صوت"'),
    ('"第"', '"مجموعة "'),
    ('"组"', '""'),
])

apply_replacements("app/src/main/java/com/srvr/mobile/SoundImport.java", [
    ('"此设备没有可用的文件选择器"', '"ما فيه مدير ملفات على جوالك"'),
    ('"正在导入音频…"', '"نضيف الأصوات…"'),
    ('" 个文件读取失败"', '" ملف ما قدرنا نقراه"'),
    ('"已导入 "', '"أضفنا "'),
    ('" 个音效"', '" صوت"'),
    ('"，"', '"، "'),
])

# ==========================================================
# 7. AboutActivity.java, SoundDocumentsProvider.java, Ui.java, WheelView.java
# ==========================================================
apply_replacements("app/src/main/java/com/srvr/mobile/AboutActivity.java", [
    ('"未找到可用的文件管理器，已复制真实路径"', '"ما لقينا مدير ملفات، نسخنا المسار لك"'),
    ('"直达真实目录 · 双栏可返回上级"', '"يفتح المجلد مباشرة"'),
    ('"直达真实目录 · 可返回上级"', '"يفتح المجلد مباشرة"'),
    ('"系统文件浏览 · 可返回上级"', '"ملفات النظام"'),
    ('" 打开该目录，已尝试系统方式"', '" — جربنا طريقة النظام"'),
    ('"更多系统应用打开…"', '"افتح بتطبيق ثاني…"'),
    ('"调用系统应用选择器"', '"اختر تطبيق الملفات"'),
    ('"音效存储总文件夹"', '"كل الأصوات"'),
    ('"已导入音效文件夹"', '"الأصوات اللي أضفتها"'),
    ('"内置音效文件夹"', '"الأصوات الأصلية"'),
    ('"内置 + 已导入"', '"أصلية + مضافة"'),
    ('"文件管理器打开"', '"افتح بمدير الملفات"'),
    ('"已复制目录路径："', '"نسخنا المسار: "'),
    ('"选择软件打开 · "', '"افتح بـ · "'),
    ('"选择应用打开 · "', '"افتح بـ · "'),
    ('"SRVR 音效目录"', '"مجلد fawaz soundboreds"'),
    ('"复制目录路径"', '"انسخ المسار"'),
    ('"系统文件 ("', '"ملفات النظام ("'),
    ('"存储设置"', '"مجلدات الأصوات"'),
    ('"无法使用 "', '"ما فتح بـ "'),
    ('"暂无导入"', '"ما أضفت شي بعد"'),
    ('" 个音效"', '" صوت"'),
    ('"目录："', '"المسار: "'),
    ('"复制"', '"انسخ"'),
    ('"返回"', '"رجوع"'),
])

apply_replacements("app/src/main/java/com/srvr/mobile/SoundDocumentsProvider.java", [
    ('" · 已导入 "', '" · مضاف "'),
    ('"SR 音效轮盘"', '"fawaz soundboreds"'),
    ('"已导入音效"', '"الأصوات المضافة"'),
    ('"内置音效"', '"الأصوات الأصلية"'),
    ('"内置 "', '"أصلي "'),
])

apply_replacements("app/src/main/java/com/srvr/mobile/Ui.java", [
    ('" 秒"', '" ثانية"'),
    ('"，"', '"، "'),
])

apply_replacements("app/src/main/java/com/srvr/mobile/WheelView.java", [
    ('"取消当前播放"', '"وقّف الصوت الحالي"'),
    ('"，停止播放"', '"، وقّف الصوت"'),
    ('"上一组"', '"اللي قبل"'),
    ('"下一组"', '"اللي بعد"'),
    ('"空槽位"', '"فاضية"'),
    ('"取消"', '"إلغاء"'),
    ('"当前"', '"الحالي"'),
    ('"播放"', '"شغّل"'),
    ('"第"', '""'),
    ('"组"', '""'),
    ('"，"', '"، "'),
])

# ==========================================================
# 8. FloatingPositionEditor.java, FloatingSettings.java, OverlayService.java
# ==========================================================
apply_replacements("app/src/main/java/com/srvr/mobile/FloatingPositionEditor.java", [
    ('"拖动悬浮按钮，再确认当前位置。"', '"اسحب الزر للمكان اللي تبيه وبعدها احفظ."'),
    ('"调整悬浮窗位置"', '"حرّك مكان الزر"'),
    ('"拖动悬浮按钮"', '"اسحب الزر"'),
    ('"保存位置"', '"احفظ المكان"'),
    ('"取消"', '"إلغاء"'),
])

apply_replacements("app/src/main/java/com/srvr/mobile/FloatingSettings.java", [
    ('"，长按打开轮盘"', '"، اضغط مطول لفتح العجلة"'),
    ('"重播上次音效"', '"عيد آخر صوت"'),
    ('"长按打开轮盘"', '"اضغط مطول لفتح العجلة"'),
    ('"打开轮盘"', '"افتح العجلة"'),
    ('"无操作"', '"ولا شي"'),
    ('"点按"', '"اضغط"'),
])

apply_replacements("app/src/main/java/com/srvr/mobile/OverlayService.java", [
    ('"系统无法显示悬浮窗，请检查悬浮窗权限"', '"النظام ما سمح بالزر العائم، شيك على الصلاحية"'),
    ('"还没有播放记录，可长按打开轮盘"', '"ما شغلت شي بعد، اضغط مطول لفتح العجلة"'),
    ('"空槽位，可在应用内分配音效"', '"خانة فاضية، حط فيها صوت من التطبيق"'),
    ('"可用空间不足，无法打开悬浮轮盘"', '"المساحة ما تكفي تفتح العجلة هنا"'),
    ('"SR 音效轮盘悬浮窗已开启"', '"fawaz soundboreds — الزر العائم شغّال"'),
    ('"SR 音效轮盘悬浮按钮"', '"زر fawaz soundboreds العائم"'),
    ('"SR 调整悬浮窗位置"', '"حرّك مكان الزر"'),
    ('"无法打开位置调整界面"', '"ما فتحت شاشة تحريك الزر"'),
    ('"音效轮盘悬浮窗"', '"الزر العائم"'),
    ('"无法打开悬浮轮盘"', '"ما فتحت العجلة"'),
    ('"SR 音效轮盘"', '"fawaz soundboreds"'),
    ('"关闭悬浮窗"', '"قفل الزر العائم"'),
])

# ==========================================================
# 9. Notifications & Live Virtual Mic / Shizuku Status Strings
# ==========================================================
apply_replacements("app/src/main/java/com/srvr/mobile/VirtualMicForegroundService.java", [
    ('"点击轮盘或悬浮球播放音效将实时送入虚拟麦克风"', '"اضغط أي صوت ويوصل للمايك مباشرة"'),
    ('"保持 Shizuku 虚拟麦克风在游戏后台持续接收轮盘音效"', '"يخلّي المايك شغّال وأنت باللعبة"'),
    ('"SR 虚拟麦克风已开启"', '"fawaz soundboreds — المايك شغّال"'),
    ('"虚拟麦克风"', '"المايك الوهمي"'),
    ('"关闭虚拟麦"', '"طفّ المايك"'),
])

apply_replacements("app/src/main/java/com/srvr/mobile/VirtualMicController.java", [
    ('"连接 Shizuku 虚拟麦子服务超时（8 秒未收到响应），请按顺序排查：\\n"', '"طوّل الاتصال بـ Shizuku (أكثر من 8 ثواني). جرّب تشيك على:\\n"'),
    ('"：该版本在部分 Android 15/16 机型存在 UserService 绑定卡死 Bug。请先彻底卸载 Shizuku 13.6，改装 13.5.4 后重新激活并授权。\\n"', '" فيه مشكلة مع بعض جوالات أندرويد 15/16. جرّب تمسح Shizuku 13.6 وتنزل 13.5.4.\\n"'),
    ('"1. 检查 Shizuku 版本：若使用 13.6.x 出现卡死，请卸载后改装稳定的 13.5.4 并重新激活。\\n"', '"1. شيك إصدار Shizuku (إذا 13.6 يعلق، جرّب 13.5.4).\\n"'),
    ('"2. 厂商开发者权限：OPPO/一加/真我(ColorOS) 需开启「禁止权限监控」（若中文下被隐藏，可临时切英文在开发者选项开启 Disable system optimization 后切回中文）；小米/红米需开启「USB 调试（安全设置）」。\\n"', '"2. تأكد من خيارات المطور إذا جوالك شاومي أو أوبو.\\n"'),
    ('"3. 后台与空间限制：将 Shizuku 与本软件均设为「电池无限制」并允许后台运行/自启动；切勿安装在应用分身/双开空间。\\n"', '"3. خلّ Shizuku والتطبيق بدون تقييد بطارية.\\n"'),
    ('"4. 重启服务：打开 Shizuku 点停止后再重新启动无线调试服务，然后返回重试。"', '"4. أعد تشغيل Shizuku وارجع جرّب."'),
    ('"连接 Shizuku 执行关闭超时（8 秒未响应）。请点上方「打开 Shizuku」手动停止服务，并在系统开发者选项关闭无线调试。"', '"طوّل الإيقاف. افتح Shizuku وطفّه بنفسك واقفل التصحيح اللاسلكي."'),
    ('"Shizuku 虚拟麦克风建议在 Android 10+（推荐 Android 13+）运行"', '"المايك الوهمي يحتاج أندرويد 10 وفوق (يفضّل 13+)"'),
    ('"当前未获 Shizuku 授权，请点「打开 Shizuku」手动停止"', '"ما في صلاحية Shizuku، افتحه وطفّه بنفسك"'),
    ('"正在通过 Shizuku 直连通道启动虚拟麦…"', '"جاري تشغيل المايك بـ Shizuku…"'),
    ('"Shizuku 虚拟麦服务未返回有效 Binder"', '"Shizuku ما رد على الاتصال"'),
    ('"Shizuku 未运行，请先打开 Shizuku 并激活服务"', '"Shizuku طافي — افتحه وشغّله أول"'),
    ('"请先安装并启动 Shizuku（v11 及以上）"', '"حمّل وشغّل Shizuku (v11 أو أعلى)"'),
    ('"正在关闭无线调试与 Shizuku 后台…"', '"جاري إيقاف Shizuku والتصحيح…"'),
    ('"直连失败，正在回退 Shizuku 服务绑定…"', '"الاتصال المباشر ما ضبط، نجرب الطريقة الثانية…"'),
    ('"Shizuku 虚拟麦服务连接已断开"', '"فصل اتصال خدمة المايك"'),
    ('"1.【最可能原因】检测到 Shizuku 为 "', '"1. إصدار Shizuku عندك "'),
    ('"Shizuku 版本过低，请升级到最新版本"', '"إصدار Shizuku قديم، حدّثه"'),
    ('"连接超时（点击按钮可重试）"', '"انتهى الوقت (اضغط للتجربة ثاني)"'),
    ('"正在初始化虚拟麦克风通道…"', '"نجهز المايك الوهمي…"'),
    ('"\\n--- 本地推流 ---\\n"', '"\\n--- البث المحلي ---\\n"'),
    ('"\\n[直连通道诊断] "', '"\\n[تشخيص الاتصال] "'),
    ('"无法连接 Shizuku 执行关闭："', '"ما قدرنا نقفل Shizuku: "'),
    ('"未获得 Shizuku 授权"', '"بدون صلاحية Shizuku"'),
    ('"虚拟麦克风服务返回异常："', '"خدمة المايك طلعت خطأ: "'),
    ('"Shizuku 服务已断开"', '"Shizuku فصل"'),
    ('"请求 Shizuku 授权失败："', '"ما طلبت صلاحية Shizuku: "'),
    ('"绑定 Shizuku 服务失败："', '"ما اتصلت بخدمة Shizuku: "'),
    ('"启动虚拟麦克风失败："', '"ما اشتغل المايك: "'),
    ('"等待 Shizuku 授权…"', '"ننتظر صلاحية Shizuku…"'),
    ('"读取远端状态失败："', '"ما قرينا الحالة: "'),
    ('"运行中（直连）· "', '"شغّال (مباشر) · "'),
    ('"\\n直连诊断："', '"\\nتشخيص: "'),
    ('"音频管道已断开"', '"انقطع مسار الصوت"'),
    ('"运行中 · "', '"شغّال · "'),
    ('"本地推流："', '"البث: "'),
    ('"连接超时"', '"انتهى الوقت"'),
    ('"启动失败"', '"ما اشتغل"'),
    ('"未开启"', '"طافي"'),
])

apply_replacements("app/src/main/java/com/srvr/mobile/ShizukuVirtualMicService.java", [
    ('"系统拒绝注册虚拟麦（registerAudioPolicy=-1）：当前 Shizuku 未具备 MODIFY_AUDIO_ROUTING 权限 · "',
     '"النظام رفض المايك الوهمي: Shizuku ما عنده صلاحية MODIFY_AUDIO_ROUTING · "'),
    ('"。\\n常见于 Android 11 及以下或部分定制系统（如鸿蒙/旧版系统）；需 Android 12+ 且系统开放该权限，或使用 Root 模式启动 Shizuku。"',
     '".\\nيحتاج أندرويد 12 وفوق مع صلاحية Shizuku."'),
    ('"系统拒绝注册虚拟麦（registerAudioPolicy=-1，路由权限已具备）· "',
     '"النظام رفض المايك الوهمي مع أن الصلاحية موجودة · "'),
    ('"。\\n请先关闭系统录屏、投屏、游戏变声器、AI 字幕或其他虚拟麦软件，再重启一次 Shizuku 服务后重试；若仍失败，说明当前系统 ROM 限制或裁剪了 REMOTE_SUBMIX 音频策略。"',
     '".\\nطفّ تسجيل الشاشة أو برامج تغيير الصوت وأعد تشغيل Shizuku وجرّب ثاني."'),
    ('"后台真麦被系统静音（前台录音并发限制），建议用「常驻纯音效」或「仅放音效时接管」"',
     '"النظام كتم مايكك بالخلفية، جرّب وضع (أصوات بس) أو (تلقائي عند التشغيل)"'),
    ('"待命中（平时使用原机真麦，放音效时自动接管）"', '"جاهز (يتكلم بمايكك ويحوّل للساوند بورد عند التشغيل)"'),
    ('"按需模式（不放音效时用手机原麦）"', '"وضع تلقائي (مايكك العادي لين تشغل صوت)"'),
    ('"AudioPolicy 已注册 · 48kHz/"', '"AudioPolicy شغّال · 48kHz/"'),
    ('"未启用（保留原麦通道）"', '"طافي (مايكك العادي شغّال)"'),
    ('"无法排除自环，已禁用真麦"', '"ما قدرنا نمنع الصدى، طفّينا مايكك"'),
    ('"已关闭（纯音效模式）"', '"طافي (أصوات بس)"'),
    ('"真麦混音正常（有信号）"', '"الدمج شغّال (فيه صوت)"'),
    ('"真麦混音运行中（音源 "', '"الدمج شغّال (المصدر "'),
    ('"无法获取系统 Context（UID="', '"ما لقينا سياق النظام (UID="'),
    ('"无法获取 AudioManager"', '"ما لقينا AudioManager"'),
    ('"AudioPolicy 注册失败"', '"فشل تسجيل AudioPolicy"'),
    ('"AudioTrack.write 失败 ("', '"خطأ في AudioTrack ("'),
    ('"真麦读取中断（错误 "', '"انقطع مايكك (خطأ "'),
    ('"仅放音效时接管"', '"تلقائي عند التشغيل"'),
    ('"常驻+混入真麦"', '"تتكلم + ساوند بورد"'),
    ('" · 已排除自环"', '" · بدون صدى"'),
    ('" · 兼容模式"', '" · وضع التوافق"'),
    ('"动态接管失败："', '"ما ضبط التحويل: "'),
    ('"真麦采集不可用："', '"مايكك غير متاح: "'),
    ('"准备采集真麦"', '"نجهز مايكك"'),
    ('"常驻纯音效"', '"أصوات بس"'),
    ('"无法初始化"', '"ما تهيّأ"'),
    ('"启动失败"', '"ما اشتغل"'),
    ('"已停止"', '"واقف"'),
    ('"未启用"', '"طافي"'),
    ('"未启动"', '"طافي"'),
])

apply_replacements("app/src/main/java/com/srvr/mobile/DirectProcessMicClient.java", [
    ('"Shizuku 直连虚拟麦进程已退出"', '"عملية المايك في Shizuku وقفت"'),
    ('"ERR:直连进程未返回结果"', '"ERR:ما وصل رد من Shizuku"'),
    ('"Shizuku.newProcess 返回空进程"', '"Shizuku ما فتح العملية"'),
    ('"Shizuku.newProcess 调用失败："', '"فشل تشغيل Shizuku: "'),
    ('"ERR:初始化虚拟麦超时"', '"ERR:انتهى وقت تجهيز المايك"'),
    ('"无法获取 IShizukuService"', '"ما لقينا خدمة Shizuku"'),
    ('"Shizuku Binder 不可用"', '"اتصال Shizuku غير متاح"'),
    ('"无法获取远端进程管道："', '"ما فتح مسار الاتصال: "'),
    ('"直连虚拟麦进程退出："', '"وقفت عملية المايك: "'),
    ('"直连子进程启动超时"', '"انتهى وقت تشغيل Shizuku"'),
    ('"远端进程管道为空"', '"مسار الاتصال فاضي"'),
    ('"直连启动失败："', '"فشل التشغيل المباشر: "'),
])

apply_replacements("app/src/main/java/com/srvr/mobile/DirectProcessTouchClient.java", [
    ('"Shizuku 直连触控监听进程已退出"', '"مراقبة اللمس وقفت"'),
    ('"Shizuku.newProcess 返回空进程"', '"Shizuku ما فتح العملية"'),
    ('"Shizuku.newProcess 调用失败："', '"فشل تشغيل Shizuku: "'),
    ('"直连触控监听进程异常退出"', '"مراقبة اللمس وقفت فجأة"'),
    ('"无法获取 IShizukuService"', '"ما لقينا خدمة Shizuku"'),
    ('"Shizuku Binder 不可用"', '"اتصال Shizuku غير متاح"'),
    ('"直连触控监听启动被中断"', '"انقطع تشغيل مراقبة اللمس"'),
    ('"直连触控监听启动超时"', '"انتهى وقت تشغيل مراقبة اللمس"'),
    ('"无法获取远端进程管道："', '"ما فتح مسار الاتصال: "'),
    ('"远端进程输出管道为空"', '"مسار الاتصال فاضي"'),
    ('"直连触控监听退出："', '"وقفت مراقبة اللمس: "'),
])

apply_replacements("app/src/main/java/com/srvr/mobile/ShizukuTouchMonitorService.java", [
    ('"未找到触摸屏输入设备（getevent -p 无有效坐标轴）"', '"ما لقينا شاشة اللمس في النظام"'),
    ('"无法打开触摸设备 "', '"ما انفتح جهاز اللمس "'),
    ('"未启动"', '"طافي"'),
    ('"已停止"', '"واقف"'),
])

# ==========================================================
# 10. Trigger Screens
# ==========================================================
apply_replacements("app/src/main/java/com/srvr/mobile/TriggerPointView.java", [
    ('"触发热区 "', '"زر "'),
])

apply_replacements("app/src/main/java/com/srvr/mobile/TriggerOverlayService.java", [
    ('"Shizuku 穿透监听连接超时，已回退普通模式（建议检查 Shizuku 服务状态）"', '"Shizuku تأخر، حولنا للوضع العادي"'),
    ('"Shizuku 直连零拦截穿透运行中（不阻挡游戏触摸）"', '"اختراق Shizuku شغّال بدون ما يعطل لمسك"'),
    ('"Shizuku 零拦截穿透运行中（不阻挡游戏触摸）"', '"اختراق Shizuku شغّال بدون ما يعطل لمسك"'),
    ('"Shizuku 穿透监听启动失败，已回退普通模式："', '"ما ضبط اختراق Shizuku، حولنا للوضع العادي: "'),
    ('"无法显示触发热区，请检查悬浮窗或 Shizuku 权限"', '"ما طلعت الأزرار، شيك الصلاحيات"'),
    ('"连接 Shizuku 触控监听服务超时（"', '"تأخر اتصال مراقبة اللمس ("'),
    ('"ERR:无法写入Shizuku触控管道"', '"ERR:ما قدرنا نرسل اللمسة"'),
    ('"OK:Shizuku直连通道注入点击("', '"OK:تمت الضغطة عبر Shizuku ("'),
    ('"OK:Shizuku兼容通道注入点击("', '"OK:تمت الضغطة عبر وضع التوافق ("'),
    ('"OK:普通悬浮窗模拟点击("', '"OK:تمت الضغطة بالوضع العادي ("'),
    ('"请在触发热区设置中选择音效"', '"اختر صوت للزر أول"'),
    ('"ERR:未找到测试热区坐标"', '"ERR:ما لقينا مكان الزر"'),
    ('"ERR:屏幕尺寸尚未就绪"', '"ERR:مقاس الشاشة مو جاهز"'),
    ('"ERR:热区服务未运行"', '"ERR:خدمة الأزرار طافية"'),
    ('"Shizuku 直连触控监听断开"', '"انقطع اختراق اللمس"'),
    ('"SR 音效触发热区 "', '"زر fawaz soundboreds "'),
    ('"远端触控服务调用异常："', '"خطأ بخدمة اللمس: "'),
    ('"普通悬浮触发区运行中"', '"الأزرار العادية شغّالة"'),
    ('"SR 音效触发热区"', '"أزرار fawaz soundboreds"'),
    ('"触控服务返回空结果"', '"خدمة اللمس ما ردت"'),
    ('"音效固定触发热区"', '"أزرار الشاشة الثابتة"'),
    ('"触控设备拒绝打开"', '"النظام رفض فتح جهاز اللمس"'),
    ('"直连通道失败"', '"فشل الاتصال المباشر"'),
    ('"关闭触发热区"', '"قفل الأزرار"'),
    ('"s）"', '" ث)"'),
])

apply_replacements("app/src/main/java/com/srvr/mobile/TriggerPointActivity.java", [
    ('"Shizuku 运行中但未授权，请先授权（或去麦克风页授权）。"', '"Shizuku شغّال بس بدون صلاحية، عطِه صلاحية من صفحة المايك."'),
    ('"授予悬浮窗权限后，热区边框才能显示在其他应用上方"', '"لازم صلاحية الظهور فوق التطبيقات عشان تبان الأزرار"'),
    ('"未检测到 Shizuku，退出后将自动回退为普通悬浮窗。"', '"Shizuku مو شغّال، بنستخدم الوضع العادي."'),
    ('"当前为普通实体悬浮窗模式（框内触摸由本应用拦截）。"', '"الوضع العادي (ممكن يمنع اللمس مكان الزر)."'),
    ('"Shizuku 已就绪：退出后热区不阻挡任何游戏操作。"', '"Shizuku جاهز: الأزرار ما تعطل لعبك."'),
    ('"在系统设置中为「SR 音效轮盘」开启悬浮窗权限。"', '"فعّل الظهور فوق التطبيقات لـ fawaz soundboreds"'),
    ('"Shizuku 零拦截穿透（不挡游戏触摸）"', '"اختراق Shizuku (ما يعطل لمسك)"'),
    ('"游戏中显示热区边框（取消则隐形）"', '"بيّن حدود الزر باللعبة"'),
    ('"辅助拖动球（选中热区时出现）"', '"كرة مساعدة لسحب الزر"'),
    ('"固定触发热区：已开启（点此关闭）"', '"الأزرار: شغّالة (اضغط لإقفالها)"'),
    ('"固定触发热区：已关闭（点此开启）"', '"الأزرار: طافية (اضغط لتشغيلها)"'),
    ('"已开启，请先框选热区并绑定音效"', '"شغّلناه — الحين ارسم زر واربطه بصوت"'),
    ('"允许触发热区显示在其他应用上方"', '"اسمح للأزرار تطلع فوق الألعاب"'),
    ('"此设备没有提供悬浮窗权限页面"', '"جوالك ما فيه صفحة لهذه الصلاحية"'),
    ('"无法打开系统相册/文件选择器"', '"ما انفتح الاستوديو أو الملفات"'),
    ('"框选一个新的触发热区"', '"ارسم زر جديد"'),
    ('"无法启动音效触发热区"', '"ما اشتغلت الأزرار"'),
    ('"允许跨应用显示边框"', '"تطلع الحدود فوق الألعاب"'),
    ('"  按住左右拖动面板  "', '"  اسحب اللوحة يمين ويسار  "'),
    ('"已开启固定触发热区"', '"شغّلنا الأزرار"'),
    ('"已关闭固定触发热区"', '"طفّينا الأزرار"'),
    ('"展开热区设置面板"', '"افتح إعدادات الأزرار"'),
    ('"收起热区设置面板"', '"قفل إعدادات الأزرار"'),
    ('"已清除对齐背景图"', '"شِلنا صورة الخلفية"'),
    ('"无法读取所选图片"', '"ما قدرنا نقرا الصورة"'),
    ('"导入背景图失败："', '"ما ضبطت الصورة: "'),
    ('"无法解析该图片格式"', '"صيغة الصورة ما تنقرأ"'),
    ('"已设置对齐背景图"', '"حطينا صورة الخلفية"'),
    ('"切换音效，当前 "', '"غيّر الصوت، الحالي "'),
    ('"保存背景图失败"', '"ما انحفظت الصورة"'),
    ('"更换对齐截图"', '"غيّر صورة الخلفية"'),
    ('"放置对齐截图"', '"حط صورة للمقاس"'),
    ('"解锁热区位置"', '"فك تثبيت الزر"'),
    ('"固定热区位置"', '"ثبّت مكان الزر"'),
    ('"选择音效 ▾"', '"اختر صوت ▾"'),
    ('"调整音效参数"', '"تعديل الصوت"'),
    ('"清除音效绑定"', '"فضّ الزر"'),
    ('"选择热区音效"', '"اختر صوت للزر"'),
    ('" · 播放集"', '" · قائمة"'),
    ('"链路测试"', '"فحص الاتصال"'),
    ('"热区宽度"', '"عرض الزر"'),
    ('"热区高度"', '"طول الزر"'),
    ('"删除热区"', '"احذف الزر"'),
    ('"删除热区 "', '"تحذف زر "'),
    ('"选择音效"', '"اختر صوت"'),
    ('" · 参数"', '" · تعديل"'),
    ('"热区 "', '"زر "'),
    ('"去设置"', '"للإعدادات"'),
    ('"清除"', '"امسح"'),
    ('"返回"', '"رجوع"'),
    ('"完成"', '"تم"'),
    ('"删除"', '"احذف"'),
    ('"取消"', '"إلغاء"'),
    ('"稍后"', '"بعدين"'),
    ('"？"', '"؟"'),
])

apply_replacements("app/src/main/java/com/srvr/mobile/TriggerPipelineTester.java", [
    ('"请先打开 Shizuku 并通过无线调试或 Root 启动服务；若不想用 Shizuku，可关闭「Shizuku 零拦截穿透」改用普通悬浮窗模式。"',
     '"افتح Shizuku وشغّله أول، أو طفّ وضع الاختراق وجرّب الوضع العادي."'),
    ('"该安卓 14/厂商系统的 SELinux 限制了无线调试 Shizuku (UID 2000) 直接读取 /dev/input 触摸设备。"',
     '"النظام يمنع Shizuku يقرا شاشة اللمس مباشرة."'),
    ('"建议关闭「Shizuku 零拦截穿透」，使用普通悬浮窗模式（或在 Root 模式下启动 Shizuku）。"',
     '"طفّ وضع الاختراق وجرّب الوضع العادي."'),
    ('"未在 getevent -p 中识别到触摸屏节点，请点击「复制报告」并反馈机型信息以便适配。"',
     '"ما لقينا شاشة اللمس على جهازك."'),
    ('"Shizuku 响应超时，请打开 Shizuku 确认服务正常并重新启动 Shizuku 后再试。"',
     '"Shizuku تأخر، أعد تشغيله وجرّب ثاني."'),
    ('"请检查 Shizuku 是否正常运行并已授权，或暂时关闭「Shizuku 零拦截穿透」切换为普通悬浮窗模式。"',
     '"تأكد إن Shizuku شغّال ومصرح، أو جرّب الوضع العادي."'),
    ('"可能是屏幕旋转坐标映射偏差或悬浮窗被系统拦截，请复制报告反馈给开发者。"',
     '"يمكن مكان الزر تغيّر مع دوران الشاشة."'),
    ('"普通悬浮窗模式必须开启悬浮窗权限；请先授予悬浮窗权限，或开启「Shizuku 零拦截穿透」。"',
     '"الوضع العادي يحتاج صلاحية الظهور فوق التطبيقات."'),
    ('"请前往底部「虚拟麦克风」页点击「申请授权」并允许，然后重新运行链路测试。"',
     '"روح لصفحة المايك واضغط عطِه صلاحية."'),
    ('"请检查虚拟麦克风音频通道状态或媒体播放器是否被其他应用占用。"',
     '"شيك على المايك أو يمكن تطبيق ثاني ماسك الصوت."'),
    ('"请检查系统是否限制了本应用的后台/前台服务或通知权限。"',
     '"شيك على صلاحية الإشعارات والعمل بالخلفية."'),
    ('"请确认已授予通知/悬浮窗权限，或重启应用后重试。"',
     '"تأكد من الصلاحيات وأعد تشغيل التطبيق."'),
    ('"未找到可用的测试音效（请确保音效库不为空）"', '"ما لقينا صوت للتجربة"'),
    ('"请先导入任意音效或在关于设置中检查内置音效。"', '"أضف أي صوت أول."'),
    ('"临时测试热区已自动移除，原有热区配置未受影响"', '"شلنا زر التجربة المؤقت"'),
    ('"正在自动执行全链路测试，请稍候…"', '"قاعد يفحص الاتصال، اصبر شوي…"'),
    ('"Shizuku 穿透监听连接超时"', '"Shizuku تأخر"'),
    ('"未授予「在其他应用上层显示」悬浮窗权限"', '"ناقص صلاحية الظهور فوق التطبيقات"'),
    ('"Shizuku 已运行但尚未授权给本软件"', '"Shizuku شغّال بس ما عطيته صلاحية"'),
    ('" · 无悬浮窗权限（纯隐形穿透）"', '" · بدون حدود (مخفي)"'),
    ('"3. 连接 Shizuku 底层触控监听（/dev/input）"', '"3. نتصل بمراقبة اللمس في Shizuku"'),
    ('"✅ 全链路测试通过！已自动创建热区、模拟点击并播放「"', '"✅ الفحص نجح! اشتغل الصوت «"'),
    ('"⚠ 链路全部打通（已触发「"', '"⚠ وصلت الضغطة («"'),
    ('"」）"', '"»)"'),
    ('"」），但当前音量为 0%"', '"»)، بس الصوت الحين 0%"'),
    ('"热区服务启动超时或未生成测试热区坐标"', '"تأخرت خدمة الأزرار"'),
    ('"请重试或重启 Shizuku 后再次测试。"', '"أعد تشغيل Shizuku وجرّب ثاني."'),
    ('"普通实体悬浮窗已挂载，准备模拟点击"', '"الزر العادي جاهز للتجربة"'),
    ('"1. 检查测试音效与权限环境"', '"1. نفحص الصوت والصلاحيات"'),
    ('"2. 后台创建临时测试热区（「"', '"2. نسوي زر تجربة («"'),
    ('"3. 检查普通实体悬浮窗窗口"', '"3. نفحص الزر العادي"'),
    ('"4. 自动点击测试热区中心 ("', '"4. نجرب نضغط الزر ("'),
    ('"固定触发热区 · 链路测试"', '"فحص اتصال الأزرار"'),
    ('"SRVR 固定热区链路测试报告"', '"تقرير فحص fawaz soundboreds"'),
    ('"」就绪 · 悬浮窗权限已授予"', '"» جاهز · الصلاحية موجودة"'),
    ('"」未能在 2.5 秒内起播"', '"» ما اشتغل بسرعة"'),
    ('"已成功触发并播放「"', '"اشتغل بنجاح «"'),
    ('"」已成功触发播放，但当前"', '"» اشتغل، بس "'),
    ('"Shizuku 零拦截穿透"', '"اختراق Shizuku"'),
    ('"Shizuku 穿透模式"', '"وضع اختراق Shizuku"'),
    ('"无法启动热区前台服务："', '"ما اشتغلت خدمة الأزرار: "'),
    ('"触控监听连接超时或启动失败"', '"ما اتصلت مراقبة اللمس"'),
    ('"Shizuku 触控监听未就绪："', '"مراقبة اللمس مو جاهزة: "'),
    ('"6. 清理临时测试热区"', '"6. نشيل زر التجربة"'),
    ('"Shizuku 服务未运行"', '"Shizuku طافي"'),
    ('" · 悬浮窗已授权"', '" · الصلاحية موجودة"'),
    ('"」就绪 · Shizuku 已授权"', '"» جاهز · Shizuku مصرح"'),
    ('"5. 验证「"', '"5. نتأكد من تشغيل «"'),
    ('"」音效触发播放"', '"»"'),
    ('"已复制链路测试报告"', '"نسخنا التقرير"'),
    ('"为 0%，请调大音量"', '" على 0%، ارفعه"'),
    ('"普通悬浮窗模式"', '"الوضع العادي"'),
    ('"测试过程发生异常："', '"صار خطأ بالفحص: "'),
    ('"直连通道已就绪："', '"الاتصال المباشر جاهز: "'),
    ('"兼容通道已就绪："', '"وضع التوافق جاهز: "'),
    ('"模拟点击发送失败："', '"ما ضبطت الضغطة: "'),
    ('"已创建临时热区 #"', '"سوينا زر تجربة #"'),
    ('"热区成功命中（"', '"الزر لقط الضغطة ("'),
    ('"），但热区未命中"', '")، بس ما لقطها الزر"'),
    ('"点击已发送（"', '"أرسلنا الضغطة ("'),
    ('"热区已命中，但「"', '"الزر لقط بس «"'),
    ('" | 建议: "', '" | الحل: "'),
    ('" | 模式: "', '" | الوضع: "'),
    ('"普通悬浮窗"', '"الوضع العادي"'),
    ('"手机媒体音量"', '"صوت الجوال"'),
    ('"软件总音量"', '"الصوت العام"'),
    ('"测试音效「"', '"صوت التجربة «"'),
    ('"无法打开"', '"ما انفتح"'),
    ('"未找到触摸屏"', '"ما لقينا شاشة اللمس"'),
    ('"超时"', '"تأخر"'),
    ('"重新测试"', '"أعد الفحص"'),
    ('"复制报告"', '"انسخ التقرير"'),
    ('"，坐标 ["', '"، المكان ["'),
    ('"」）（总音量 "', '"» (الصوت "'),
    ('"设备: "', '"الجهاز: "'),
    ('"链路卡住："', '"وقف عند: "'),
    ('"已连接"', '"متصل"'),
    ('"关闭"', '"قفل"'),
    ('"原因："', '"السبب: "'),
    ('"建议："', '"الحل: "'),
])

print("=== ALL PATCHES APPLIED SUCCESSFULLY ===")
