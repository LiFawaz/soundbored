from pathlib import Path
import re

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
# 0. RENAME APP TO "fawaz soundboreds" (launcher + titles)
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
    print("Done patching virtumic.xml (app name -> fawaz soundboreds)")

about_xml = Path("app/src/main/res/values/about.xml")
if about_xml.exists():
    ab_text = about_xml.read_text(encoding="utf-8")
    ab_text = re.sub(
        r'(<string\s+name="about_title"[^>]*>).*?(</string>)',
        r'\1حول التطبيق\2',
        ab_text,
        flags=re.S,
    )
    about_xml.write_text(ab_text, encoding="utf-8")
    print("Done patching about.xml")

# ==========================================================
# 1. PATCH MainActivity.java
#    - App name: fawaz soundboreds
#    - Full Arabic UI
#    - One-swipe left to delete (no 280ms long-press wait)
#    - Per-sound volume button ("100%") + dialog with slider & presets
#    - Bulk delete button ("حذف متعدد") at top of library + confirm dialog
# ==========================================================
main_path = Path("app/src/main/java/com/srvr/mobile/MainActivity.java")
text = main_path.read_text(encoding="utf-8")

# 1A. Add "حذف متعدد" bulk delete button next to "导入音频 +"
old_header = '''        Button importButton = compactActionButton("导入音频 +", true);
        importButton.setOnClickListener(view -> SoundImport.open(this));
        LinearLayout.LayoutParams importLayout = new LinearLayout.LayoutParams(Ui.WRAP, Ui.WRAP);
        importLayout.setMarginStart(dp(8));
        header.addView(importButton, importLayout);'''

new_header = '''        Button bulkDeleteBtn = compactActionButton("حذف متعدد", false);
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
    print("Patched: bulk delete button added")

# 1B. Add per-sound volume button ("100%") next to "试听" on every sound row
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
        volBtn.setContentDescription("قوة صوت " + sound.title());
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
    print("Patched: per-sound volume button added")

# 1C. Enable instant one-swipe left to delete (no 280ms long-press wait)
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
    print("Patched: one-swipe delete enabled")

text = text.replace("-deleteWidth * 0.42f", "-deleteWidth * 0.28f")

# 1D. Inject showQuickVolumeDialog & showBulkDeleteDialog right before confirmRemoval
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
                .setTitle("صوت: " + sound.title())
                .setView(panel)
                .setPositiveButton("حفظ", (dialog, which) -> {
                    current.volume = bar.getProgress();
                    library.saveSettings(sound, current);
                    volBtn.setText(current.volume + "%");
                })
                .setNegativeButton("إلغاء", null)
                .show();
    }

    private void showBulkDeleteDialog(List<SoundLibrary.Sound> sounds) {
        if (sounds == null || sounds.isEmpty()) return;
        String[] labels = new String[sounds.size()];
        boolean[] checked = new boolean[sounds.size()];
        for (int i = 0; i < sounds.size(); i++) {
            SoundLibrary.Sound s = sounds.get(i);
            labels[i] = s.title() + (s.bundled() ? " (مُدمج)" : " (مُستورد)");
        }
        new AlertDialog.Builder(this)
                .setTitle("اختر المقاطع التي تريد حذفها")
                .setMultiChoiceItems(labels, checked, (dialog, which, isChecked) -> checked[which] = isChecked)
                .setPositiveButton("حذف المحدد", (dialog, which) -> {
                    java.util.List<SoundLibrary.Sound> toDelete = new java.util.ArrayList<>();
                    for (int i = 0; i < sounds.size(); i++) {
                        if (checked[i]) toDelete.add(sounds.get(i));
                    }
                    if (toDelete.isEmpty()) return;
                    new AlertDialog.Builder(this)
                            .setTitle("تأكيد الحذف")
                            .setMessage("هل أنت متأكد من حذف " + toDelete.size() + " مقطع؟\\nسيتم حذفها نهائياً وإزالتها من العجلة وقوائم التشغيل.")
                            .setPositiveButton("نعم، احذفها", (d2, w2) -> {
                                for (SoundLibrary.Sound s : toDelete) {
                                    SoundPlayer.stopIfPlaying(s);
                                    library.remove(s);
                                }
                            })
                            .setNegativeButton("إلغاء", null)
                            .show();
                })
                .setNegativeButton("إلغاء", null)
                .show();
    }

'''

if target_confirm in text and "showQuickVolumeDialog(" not in text.split(target_confirm)[1]:
    text = text.replace(target_confirm, helper_methods + target_confirm, 1)

main_replacements = [
    ('"点击上方组名可改名或删组 · 选中扇区后可在下方调参"', '"اضغط على اسم المجموعة لإعادة التسمية أو الحذف · اختر خانة لضبطها بالأسفل"'),
    ('"长按上下拖动可排序 · 长按左滑可显示删除"', '"اضغط النسبة لتعديل صوت المقطع · أو زر حذف متعدد بالأعلى"'),
    ('"该组内的槽位配置会一并移除，不会删除音效库中的音频文件。"', '"ستتم إزالة توزيع الخانات داخل المجموعة دون حذف الملفات الصوتية."'),
    ('"轮盘和播放集里使用这个音效的位置也会清除。"', '"سيتم إزالة المقطع من العجلة وقوائم التشغيل أيضاً."'),
    ('"音效固定触发点（实验性）"', '"نقاط التشغيل الثابتة (تجريبي)"'),
    ('"点击自定义当前轮盘组名称"', '"اضغط لتسمية المجموعة الحالية"'),
    ('"自定义组名（留空默认「第"', '"اسم المجموعة (اتركه فارغاً لـ «"'),
    ('"组（留空恢复默认）"', '"» (اتركه فارغاً للافتراضي)"'),
    ('"删除选中音效配置"', '"إزالة المقطع المحدد"'),
    ('"新增新的轮盘组"', '"إضافة مجموعة جديدة"'),
    ('"已新增并切换到「"', '"تمت الإضافة والتبديل إلى «"'),
    ('"轮盘组名称（第 "', '"اسم المجموعة ("'),
    ('"编辑播放集"', '"تعديل قائمة التشغيل"'),
    ('"创建播放集"', '"قائمة تشغيل"'),
    ('"导入音频 +"', '"استيراد +"'),
    ('"SR 音效轮盘"', '"fawaz soundboreds"'),
    ('"第三圈厚度"', '"سُمك الحلقة الخارجية"'),
    ('"新增轮盘组"', '"مجموعة جديدة"'),
    ('"虚拟麦克风"', '"المايك الوهمي"'),
    ('"中空比例"', '"حجم الفراغ الأوسط"'),
    ('"轮盘大小"', '"حجم العجلة"'),
    ('"管理槽位"', '"إدارة الخانات"'),
    ('"删除此组"', '"حذف هذه المجموعة"'),
    ('"清空槽位"', '"تفريغ الخانة"'),
    ('"停止播放"', '"إيقاف التشغيل"'),
    ('" · 播放集"', '" · قائمة تشغيل"'),
    ('"播放集 · "', '"قائمة تشغيل · "'),
    ('" · 已导入"', '" · مُستورد"'),
    ('"触发热区"', '"نقطة اللمس"'),
    ('"● 运行中"', '"● يعمل"'),
    ('"● 未开启"', '"● متوقف"'),
    ('"已删除「"', '"تم حذف «"'),
    ('"选择音效"', '"اختيار مقطع"'),
    ('" 个音效"', '" مقطع"'),
    ('" · 内置"', '" · مُدمج"'),
    ('"音效库"', '"مكتبة الأصوات"'),
    ('"上一组"', '"السابقة"'),
    ('"下一组"', '"التالية"'),
    ('"＋新组"', '"＋ مجموعة"'),
    ('"管理「"', '"إدارة «"'),
    ('"」槽位"', '"»"'),
    ('"空槽位"', '"خانة فارغة"'),
    ('"试听 "', '"معاينة "'),
    ('"删除 "', '"حذف "'),
    ('"删除「"', '"حذف «"'),
    ('"默认：第"', '"الافتراضي: "'),
    ('" 组）"', '")"'),
    ('"组」）"', '"»)"'),
    ('"试听"', '"معاينة"'),
    ('"删除"', '"حذف"'),
    ('"轮盘"', '"العجلة"'),
    ('"设置"', '"الإعدادات"'),
    ('"创建"', '"إنشاء"'),
    ('"保存"', '"حفظ"'),
    ('"取消"', '"إلغاء"'),
    ('"关闭"', '"إغلاق"'),
    ('"为"', '"اختر لـ "'),
]

for old, new in main_replacements:
    text = text.replace(old, new)

main_path.write_text(text, encoding="utf-8")
print("Done patching MainActivity.java")

# ==========================================================
# 2. PATCH VirtuMicPanel.java (Full Arabic UI + Talk while playing mode)
# ==========================================================
apply_replacements("app/src/main/java/com/srvr/mobile/VirtuMicPanel.java", [
    ('"将停止虚拟麦克风、穿透热区与 Shizuku 守护进程，并自动关闭系统「无线调试」开关（不影响有线 USB 调试）。\\n\\n下次使用时，打开无线调试并在 Shizuku 点启动即可。"',
     '"سيتم إيقاف المايك الوهمي ونقاط اللمس وخدمة Shizuku وإغلاق التصحيح اللاسلكي.\\n\\nعند الاستخدام القادم، شغّل التصحيح اللاسلكي واضغط بدء في Shizuku."'),
    ('"先开启虚拟麦克风，再打开微信/QQ录音或游戏开麦即可验证。"', '"شغّل المايك الوهمي أولاً ثم افتح المايك في اللعبة أو التطبيق للتجربة."'),
    ('"尝试同时采集真麦与轮盘混音（Android 13+ 受后台录音限制）。"', '"يمزج صوتك الحقيقي مع الساوند بورد معاً (قد تقيّده بعض الأنظمة في Android 13+)."'),
    ('"持续接管麦克风通道，微信/QQ/游戏一开麦就能清晰收到轮盘音效。"', '"يمرر الساوند بورد فقط عبر المايك بوضوح تام بدون صوت المايك الحقيقي."'),
    ('"平时用原机真麦说话，播放轮盘音效时自动接管并播完恢复。"', '"تتكلم بالمايك الطبيعي، وعند تشغيل صوت يتحول تلقائياً ثم يرجع لمايكك."'),
    ('"常驻 + 混入真麦（实验性，受系统隐私限制）"', '"تتكلم والساوند بورد شغال (دمج المايك - تجريبي)"'),
    ('"仅放音效时接管（平时用手机原麦说话）"', '"تحويل تلقائي عند تشغيل صوت فقط"'),
    ('"常驻纯音效（微信/QQ/语音包推荐）"', '"أصوات فقط (بدون المايك الحقيقي)"'),
    ('"是否收到音效，以录音回听或队友听感为准。"', '"تأكد من سماع الصوت عبر التسجيل أو سؤال أصدقائك."'),
    ('"关闭无线调试与 Shizuku 后台？"', '"إيقاف التصحيح اللاسلكي و Shizuku؟"'),
    ('"真实麦克风音量（仅混入真麦生效）"', '"صوت المايك الحقيقي (في وضع الدمج)"'),
    ('"正在关闭无线调试与 Shizuku 后台…"', '"جاري إيقاف التصحيح اللاسلكي و Shizuku…"'),
    ('"（虚拟麦未开启，仅本地试听）"', '" (المايك الوهمي متوقف - استماع محلي فقط)"'),
    ('"测试播放已结束，请检查录音或队友听感。"', '"انتهى اختبار الصوت."'),
    ('"系统回环输入 (REMOTE_SUBMIX)"', '"إدخال النظام (REMOTE_SUBMIX)"'),
    ('"仅「常驻 + 混入真麦」模式生效"', '"يعمل فقط عند تفعيل وضع الدمج (تتكلم والساوند بورد شغال)"'),
    ('"关闭则手机静音、仅发往虚拟麦"', '"عند الإغلاق يُكتم الصوت على جوالك ويُرسل للمايك فقط"'),
    ('"开启或关闭内置虚拟麦克风"', '"تشغيل أو إيقاف المايك الوهمي"'),
    ('"选择虚拟麦克风工作模式"', '"اختر وضع المايك الوهمي"'),
    ('"（已同步推入虚拟麦）"', '" (يُرسل الآن للمايك الوهمي)"'),
    ('"无法打开 Shizuku 下载页"', '"تعذّر فتح صفحة تحميل Shizuku"'),
    ('"系统找不到 Shizuku 启动入口"', '"لم يُعثر على تطبيق Shizuku"'),
    ('"无法开始播放测试音。"', '"تعذّر تشغيل اختبار الصوت."'),
    ('"Shizuku 权限状态"', '"حالة صلاحيات Shizuku"'),
    ('"常驻 + 混入真麦"', '"دمج المايك + الأصوات"'),
    ('"正在连接 Shizuku…"', '"جاري الاتصال بـ Shizuku…"'),
    ('"虚拟麦克风尚未启动"', '"المايك الوهمي غير مشغّل"'),
    ('"虚拟麦音效音量"', '"صوت الساوند بورد في المايك"'),
    ('"正在准备测试音…"', '"جاري تجهيز الاختبار…"'),
    ('"正在播放测试音…"', '"جاري تشغيل الاختبار…"'),
    ('"未安装 Shizuku"', '"Shizuku غير مثبت"'),
    ('"测试播放已停止。"', '"تم إيقاف الاختبار."'),
    ('"放音效时压低真麦"', '"خفض صوت المايك أثناء المقطع"'),
    ('"无法打开 Shizuku"', '"تعذّر فتح Shizuku"'),
    ('"内置虚拟麦克风"', '"المايك الوهمي المدمج"'),
    ('"工作模式与音量"', '"وضع العمل ومستوى الصوت"'),
    ('"发送测试与诊断"', '"اختبار الصوت والتشخيص"'),
    ('"打开 Shizuku"', '"فتح Shizuku"'),
    ('"下载 Shizuku"', '"تحميل Shizuku"'),
    ('"关闭调试与后台"', '"إيقاف التصحيح والخلفية"'),
    ('"本机同时监听"', '"سماع الصوت على جوالك"'),
    ('"仅放音效接管"', '"تحويل تلقائي"'),
    ('"系统录音设备"', '"أجهزة المايك"'),
    ('"远端服务诊断"', '"معلومات التشخيص"'),
    ('"未报告输入设备"', '"لا توجد أجهزة إدخال"'),
    ('"等待服务启动"', '"بانتظار التشغيل"'),
    ('"测试音效缺失"', '"لا يوجد صوت اختبار"'),
    ('"测试音效 · "', '"صوت الاختبار · "'),
    ('"USB 音频输入"', '"مايك USB"'),
    ('"常驻纯音效"', '"أصوات فقط"'),
    ('"内置麦克风"', '"مايك الجوال"'),
    ('"发送测试音"', '"تجربة الصوت"'),
    ('"停止测试音"', '"إيقاف الاختبار"'),
    ('"系统版本"', '"إصدار النظام"'),
    ('"安装状态"', '"التثبيت"'),
    ('"服务状态"', '"حالة الخدمة"'),
    ('"应用授权"', '"الصلاحية"'),
    ('"申请授权"', '"منح الصلاحية"'),
    ('"刷新状态"', '"تحديث"'),
    ('"工作模式"', '"وضع العمل"'),
    ('"确认关闭"', '"تأكيد الإيقاف"'),
    ('"有线耳麦"', '"سماعة سلكية"'),
    ('"蓝牙耳麦"', '"سماعة بلوتوث"'),
    ('"已安装"', '"مثبت"'),
    ('"已运行 · "', '"يعمل · "'),
    ('"未运行"', '"متوقف"'),
    ('"已授权"', '"مُصرح"'),
    ('"未授权"', '"غير مصرح"'),
    ('"取消"', '"إلغاء"'),
])

# ==========================================================
# 3. PATCH SettingsPanel.java, SettingsActivity.java, SoundSettingsPanel.java
# ==========================================================
apply_replacements("app/src/main/java/com/srvr/mobile/SettingsPanel.java", [
    ('"固定触发热区"', '"نقاط التشغيل الثابتة"'),
    ('"悬浮窗"', '"النافذة العائمة"'),
    ('"已开启"', '"مُفعّل"'),
    ('"未开启"', '"متوقف"'),
    ('"总音量 "', '"الصوت العام "'),
    ('"手势"', '"الإيماءات"'),
    ('"播放"', '"التشغيل"'),
])

apply_replacements("app/src/main/java/com/srvr/mobile/SettingsActivity.java", [
    ('"在系统设置中找到「SR 音效轮盘」，开启「允许在其他应用上层显示」，然后返回。"',
     '"ابحث عن «fawaz soundboreds» في إعدادات النظام وفعّل «العرض فوق التطبيقات الأخرى» ثم ارجع."'),
    ('"已关闭，开启后在其他应用中触发已配置的热区"', '"متوقف — فعّله لتشغيل نقاط اللمس فوق التطبيقات الأخرى"'),
    ('"请先进入「编辑触发热区」框选热区并绑定音效"', '"ادخل أولاً إلى «تعديل نقاط اللمس» وأضف نقطة مربوطة بصوت"'),
    ('"关闭后保持隐形触发（仅穿透模式生效）"', '"عند الإغلاق تكون النقطة مخفية (وضع الاختراق فقط)"'),
    ('"无法启动固定触发热区，请在应用内重试"', '"تعذّر تشغيل نقاط التشغيل الثابتة، أعد المحاولة"'),
    ('"无法启动悬浮窗，请在应用内重试"', '"تعذّر تشغيل النافذة العائمة، أعد المحاولة"'),
    ('"允许触发热区显示在其他应用上方"', '"السماح بعرض نقاط اللمس فوق التطبيقات"'),
    ('"底层直连监听触摸，不阻挡游戏点击"', '"يلتقط اللمس مباشرة بدون ما يعطل اللعب"'),
    ('"Shizuku 直连零拦截穿透运行中"', '"وضع الاختراق عبر Shizuku يعمل"'),
    ('"请先进入下方编辑并绑定热区音效"', '"ادخل بالأسفل لربط نقطة اللمس بصوت"'),
    ('"需要允许在其他应用上层显示权限"', '"يلزم تفعيل صلاحية الظهور فوق التطبيقات"'),
    ('"此设备没有提供悬浮窗权限页面"', '"هذا الجهاز لا يوفر صفحة صلاحية النافذة العائمة"'),
    ('"Shizuku 零拦截穿透运行中"', '"اختراق Shizuku يعمل"'),
    ('"普通悬浮触发区运行中"', '"نقطة اللمس العائمة تعمل"'),
    ('"编辑触发热区与对齐截图"', '"تعديل نقاط اللمس ومحاذاة الصورة"'),
    ('"开启或关闭固定触发热区"', '"تشغيل أو إيقاف نقاط اللمس"'),
    ('"在其他应用中呼出轮盘"', '"إظهار العجلة فوق التطبيقات"'),
    ('"Shizuku 零拦截穿透"', '"اختراق Shizuku بدون حظر"'),
    ('"游戏中显示热区边框"', '"إظهار حدود النقطة في اللعبة"'),
    ('"开启固定触发热区"', '"تشغيل نقاط اللمس الثابتة"'),
    ('"跨应用悬浮窗开关"', '"تفعيل النافذة العائمة"'),
    ('"锁定悬浮窗位置"', '"قفل مكان النافذة العائمة"'),
    ('"调整悬浮窗位置"', '"تعديل مكان النافذة العائمة"'),
    ('"允许显示悬浮窗"', '"السماح بالنافذة العائمة"'),
    ('"悬浮按钮透明度"', '"شفافية الزر العائم"'),
    ('"悬浮按钮大小"', '"حجم الزر العائم"'),
    ('"跨应用悬浮窗"', '"النافذة العائمة"'),
    ('"默认「冰冰冰」"', '"الافتراضي «冰冰冰»"'),
    ('"长按打开轮盘"', '"الضغط المطول لفتح العجلة"'),
    ('"轻点悬浮按钮"', '"لمس الزر العائم"'),
    ('"连续触发间隔"', '"الفاصل بين التشغيل المتتالي"'),
    ('"固定触发热区"', '"نقاط التشغيل الثابتة"'),
    ('" 个热区"', '" نقطة"'),
    ('"链路测试"', '"اختبار الاتصال"'),
    ('"悬浮窗"', '"النافذة العائمة"'),
    ('"去设置"', '"للإعدادات"'),
    ('"总音量"', '"الصوت العام"'),
    ('"未配置"', '"غير مضبوط"'),
    ('"手势"', '"الإيماءات"'),
    ('"播放"', '"التشغيل"'),
    ('"设置"', '"الإعدادات"'),
    ('"返回"', '"رجوع"'),
    ('"取消"', '"إلغاء"'),
])

apply_replacements("app/src/main/java/com/srvr/mobile/SoundSettingsPanel.java", [
    ('"打断（连续播放时打断上一次的播放）"', '"قطع الصوت السابق عند التشغيل المتتالي"'),
    ('"轻点播放一次，松手后继续播放。"', '"لمسة واحدة تشغّل المقطع ويكمل حتى ينتهي."'),
    ('"按住扇区播放，松手即停。"', '"يعمل طالما إصبعك ضاغط، ويتوقف إذا رفعته."'),
    ('"按下时保持安静，松手时播放一次。"', '"يشتغل المقطع مرة واحدة عند رفع إصبعك."'),
    ('"内再次播放算连续播放"', '"يُحسب تشغيل متتالي إذا تكرر خلال"'),
    ('"修改音量，当前 "', '"تعديل الصوت، الحالي "'),
    ('"随机范围（± 半音）"', '"نطاق عشوائي (± نصف نغمة)"'),
    ('"每次变化（半音）"', '"مقدار التغيير (نصف نغمة)"'),
    ('"固定变调（半音）"', '"تغيير حدة ثابت (نصف نغمة)"'),
    ('"每次速度变化百分比"', '"نسبة تغيّر السرعة كل مرة"'),
    ('"音效音量，百分比"', '"صوت المقطع (%)"'),
    ('"连续播放时升调"', '"رفع الحدة عند التكرار"'),
    ('"连续播放时降调"', '"خفض الحدة عند التكرار"'),
    ('"连续播放时变快"', '"تسريع عند التكرار"'),
    ('"连续播放时变慢"', '"تبطيء عند التكرار"'),
    ('"请输入 0–"', '"أدخل نسبة بين 0 و "'),
    ('" 之间的百分比"', '"%"'),
    ('" 之间的数值"', '" "'),
    ('"不改变音调"', '"بدون تغيير الحدة"'),
    ('"每次随机变调"', '"حدة عشوائية كل مرة"'),
    ('"不改变速度"', '"بدون تغيير السرعة"'),
    ('"未选择音效"', '"لم يتم اختيار مقطع"'),
    ('"点击触发"', '"باللمس"'),
    ('"长按触发"', '"بالضغط المطول"'),
    ('"松手触发"', '"عند الرفع"'),
    ('"固定半音"', '"حدة ثابتة"'),
    ('"固定变调"', '"حدة ثابتة"'),
    ('"随机范围"', '"نطاق عشوائي"'),
    ('"每次变化"', '"مقدار التغيير"'),
    ('"音量（%）"', '"الصوت (%)"'),
    ('"音效参数"', '"إعدادات المقطع"'),
    ('"播放速度"', '"السرعة"'),
    ('"变调 · "', '"الحدة · "'),
    ('"速度 · "', '"السرعة · "'),
    ('"触发 · "', '"التشغيل · "'),
    ('"请输入 "', '"أدخل رقماً بين "'),
    ('" 半音"', '" نصف نغمة"'),
    ('"试听 "', '"معاينة "'),
    ('" 到 "', '" و "'),
    ('"试听"', '"معاينة"'),
    ('"变调"', '"الحدة"'),
    ('"触发"', '"التشغيل"'),
    ('"音量"', '"الصوت"'),
    ('"确定"', '"موافق"'),
    ('"取消"', '"إلغاء"'),
])

# ==========================================================
# 4. PATCH SoundSetActivity.java (Playlist screen)
# ==========================================================
apply_replacements("app/src/main/java/com/srvr/mobile/SoundSetActivity.java", [
    ('"这会清除该播放集的轮盘绑定。音效文件仍在音效库。"', '"سيؤدي هذا لإزالة ربط القائمة بالعجلة. ستبقى الملفات داخل مكتبة الأصوات."'),
    ('"导入音频或从音效库添加"', '"استورد صوتاً أو أضف من مكتبة الأصوات"'),
    ('"同一播放集再次触发时"', '"عند تكرار تشغيل نفس القائمة"'),
    ('"同一播放集再次触发"', '"عند تكرار تشغيل نفس القائمة"'),
    ('"，由播放数量决定"', '"، يُحدد حسب عدد المقاطع"'),
    ('"删除选中音效配置"', '"حذف المقطع المحدد"'),
    ('"播放集触发方式"', '"طريقة تشغيل القائمة"'),
    ('"播放集音效参数"', '"إعدادات مقاطع القائمة"'),
    ('"每次播放的数量"', '"عدد المقاطع بكل ضغطة"'),
    ('"每次播放数量，"', '"عدد المقاطع، "'),
    ('"每次播放数量"', '"عدد المقاطع"'),
    ('"从音效库添加"', '"إضافة من المكتبة"'),
    ('"，点击重命名"', '"، اضغط لإعادة التسمية"'),
    ('"播放方式，"', '"طريقة التشغيل، "'),
    ('"%，变调 "', '"%، الحدة "'),
    ('"导入音频 +"', '"استيراد +"'),
    ('"试听播放集"', '"تجربة القائمة"'),
    ('"删除播放集？"', '"حذف القائمة؟"'),
    ('"删除播放集"', '"حذف القائمة"'),
    ('"不打断音效"', '"لا تقطع الصوت"'),
    ('"播放集名称"', '"اسم القائمة"'),
    ('"请输入名称"', '"أدخل اسماً"'),
    ('"，音量 "', '"، الصوت "'),
    ('"，速度 "', '"، السرعة "'),
    ('"连播升调\\n+"', '"رفع\\n+"'),
    ('"连续降调\\n−"', '"خفض\\n−"'),
    ('"随机变调\\n±"', '"عشوائي\\n±"'),
    ('"固定变调\\n"', '"ثابت\\n"'),
    ('"播放方式"', '"طريقة التشغيل"'),
    ('"触发方式"', '"طريقة الضغط"'),
    ('"打断音效"', '"اقطع الصوت السابق"'),
    ('"音效缺失"', '"صوت مفقود"'),
    ('"连播变快"', '"أسرع"'),
    ('"连播变慢"', '"أبطأ"'),
    ('" 半音"', '" نصف"'),
    ('"音效名"', '"الاسم"'),
    ('"音效"', '"الأصوات"'),
    ('"停止"', '"إيقاف"'),
    ('"音量"', '"الصوت"'),
    ('"变调"', '"الحدة"'),
    ('"速度"', '"السرعة"'),
    ('"不变"', '"ثابت"'),
    ('"添加"', '"إضافة"'),
    ('"完成"', '"تم"'),
    ('"上移"', '"لأعلى"'),
    ('"下移"', '"لأسفل"'),
    ('"保存"', '"حفظ"'),
    ('"删除"', '"حذف"'),
    ('"取消"', '"إلغاء"'),
])

# ==========================================================
# 5. PATCH VirtualMicForegroundService.java (Notifications)
# ==========================================================
apply_replacements("app/src/main/java/com/srvr/mobile/VirtualMicForegroundService.java", [
    ('"点击轮盘或悬浮球播放音效将实时送入虚拟麦克风"', '"اضغط على أي صوت لإرساله مباشرة عبر المايك الوهمي"'),
    ('"保持 Shizuku 虚拟麦克风在游戏后台持续接收轮盘音效"', '"يبقي المايك الوهمي عبر Shizuku يعمل في الخلفية"'),
    ('"SR 虚拟麦克风已开启"', '"fawaz soundboreds — المايك الوهمي يعمل"'),
    ('"虚拟麦克风"', '"المايك الوهمي"'),
    ('"关闭虚拟麦"', '"إيقاف المايك الوهمي"'),
])

# ==========================================================
# 6. PATCH VirtualMicController.java (Live status text)
# ==========================================================
apply_replacements("app/src/main/java/com/srvr/mobile/VirtualMicController.java", [
    ('"运行中（直连）· "', '"يعمل (مباشر) · "'),
    ('"运行中 · "', '"يعمل · "'),
    ('已注册', 'مُسجّل'),
    ('已排除自环', 'بدون صدى'),
])
