from pathlib import Path
import re

# Auto-fix uploaded icon name (e.g. 1798169972693.png -> ic_app_logo.png)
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
    for old, new in pairs:
        content = content.replace(old, new)
    p.write_text(content, encoding="utf-8")
    print(f"Done patching {file_path}")

# ==========================================================
# 0. RENAME APP TO "fawaz soundboreds" & SAUDI ABOUT.XML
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
    <string name="about_ai_process">تعريب وتعديلات الواجهة (زر الصوت لكل مقطع، الحذف المتعدد، والمايك المدمج): Li Fawaz.</string>
    <string name="about_updates_title">التحديثات</string>
    <string name="about_updates">تنزل التحديثات مباشرة على GitHub في صفحة Releases كل ما أضفنا تعديل جديد.</string>
    <string name="about_feedback_title">الملاحظات</string>
    <string name="about_feedback">إذا واجهتك مشكلة أو تبي ميزة، اكتبها في ريبو GitHub: LiFawaz/soundbored</string>
</resources>
''', encoding="utf-8")
    print("Done patching about.xml (Saudi Arabic)")

# ==========================================================
# 1. PATCH MainActivity.java (Saudi Arabic + Volume btn + Bulk Delete + 1-Swipe)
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
        int[] presetValues = {25, 50, 100, 150, 200};
        for (int p : presetValues) {
            Button b = compactActionButton(p + "%", false);
            b.setOnClickListener(v -> bar.setProgress(p));
            LinearLayout.LayoutParams bLp = new LinearLayout.LayoutParams(Ui.WRAP, Ui.WRAP);
            bLp.setMarginStart(dp(3));
            bLp.setMarginEnd(dp(3));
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

for old, new in main_replacements:
    text = text.replace(old, new)

main_path.write_text(text, encoding="utf-8")
print("Done patching MainActivity.java")

# ==========================================================
# 2. PATCH VirtuMicPanel.java (Saudi Arabic)
# ==========================================================
apply_replacements("app/src/main/java/com/srvr/mobile/VirtuMicPanel.java", [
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
    ('"无法开始播放测试音。"', '"ما اشتغلت تجربة الصوت."'),
    ('"Shizuku 权限状态"', '"حالة Shizuku"'),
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
    ('"取消"', '"إلغاء"'),
])

# ==========================================================
# 3. PATCH SettingsPanel.java, SettingsActivity.java, SoundSettingsPanel.java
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
    ('"每次变化（半音）"', '"قدار التغيير"'),
    ('"固定变调（半音）"', '"حدة ثابتة"'),
    ('"每次速度变化百分比"', '"نسبة تغيّر السرعة"'),
    ('"音效音量，百分比"', '"صوت المقطع %"'),
    ('"连续播放时升调"', '"يرفع الصوت مع التكرار"'),
    ('"连续播放时降调"', '"ينزّل الصوت مع التكرار"'),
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
# 4. PATCH SoundSetActivity.java (Playlist screen)
# ==========================================================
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

# ==========================================================
# 5. PATCH AboutActivity.java (Storage settings inside About)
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

# ==========================================================
# 6. PATCH VirtualMicForegroundService.java (Notifications)
# ==========================================================
apply_replacements("app/src/main/java/com/srvr/mobile/VirtualMicForegroundService.java", [
    ('"点击轮盘或悬浮球播放音效将实时送入虚拟麦克风"', '"اضغط أي صوت ويوصل للمايك مباشرة"'),
    ('"保持 Shizuku 虚拟麦克风在游戏后台持续接收轮盘音效"', '"يخلّي المايك شغّال وأنت باللعبة"'),
    ('"SR 虚拟麦克风已开启"', '"fawaz soundboreds — المايك شغّال"'),
    ('"虚拟麦克风"', '"المايك الوهمي"'),
    ('"关闭虚拟麦"', '"طفّ المايك"'),
])

# ==========================================================
# 7. PATCH VirtualMicController.java (Live status text)
# ==========================================================
apply_replacements("app/src/main/java/com/srvr/mobile/VirtualMicController.java", [
    ('"运行中（直连）· "', '"شغّال (مباشر) · "'),
    ('"运行中 · "', '"شغّال · "'),
    ('已注册', 'شغّال'),
    ('已排除自环', 'بدون صدى'),
])
