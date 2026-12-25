from pathlib import Path

main_path = Path("app/src/main/java/com/srvr/mobile/MainActivity.java")
text = main_path.read_text(encoding="utf-8")

# 1. Exact one-swipe left to delete (no 280ms long-press needed)
old_mode_none = """                        if (mode == MODE_NONE) {
                            if (Math.hypot(dx, dy) > slop) {
                                movedBeforeLongPress = true;
                                uiHandler.removeCallbacks(triggerLongPress);
                                return false;
                            }
                            return true;
                        }"""

new_mode_none = """                        if (mode == MODE_NONE) {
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
                        }"""

if old_mode_none in text:
    text = text.replace(old_mode_none, new_mode_none, 1)
    print("Patched: one-swipe delete enabled")
else:
    print("WARNING: old_mode_none block not found")

# Lower snap-open threshold from 42% to 28% so short swipes stay open
text = text.replace("-deleteWidth * 0.42f", "-deleteWidth * 0.28f")

# 2. Translate MainActivity.java UI strings (longest first)
replacements = [
    ('"点击上方组名可改名或删组 · 选中扇区后可在下方调参"', '"اضغط على اسم المجموعة لإعادة التسمية أو الحذف · اختر خانة لضبطها بالأسفل"'),
    ('"长按上下拖动可排序 · 长按左滑可显示删除"', '"اسحب لليسار لحذف المقطع · اضغط مطوّلاً لإعادة الترتيب"'),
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
    ('"创建播放集"', '"إنشاء قائمة تشغيل"'),
    ('"导入音频 +"', '"استيراد صوت +"'),
    ('"SR 音效轮盘"', '"لوحة أصوات SR"'),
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

for old, new in replacements:
    text = text.replace(old, new)

main_path.write_text(text, encoding="utf-8")
print("Done patching MainActivity.java")
