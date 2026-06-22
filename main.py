import flet
from flet import *

def main(page: Page):
    # إعداد الصفحة
    page.title = "📡 اختبار باسوردات الواي فاي"
    page.backgroundColor = "#0a0a14"
    page.horizontalAlignment = "center"
    
    # Variables
    passwords = []
    total_passwords = 0
    current_password = 0
    wifi_networks = []
    selected_wifi = None
    is_testing = False
    successful_passwords = []
    speed_delay = 0.5
    start_time = None
    elapsed_time = 0
    
    # العنوان
    title = Text(
        "📡 اختبار باسوردات الواي فاي ⚡",
        size=24,
        color="#40a0ff",
        bold=True,
        weight="bold"
    )
    
    # زر اختيار ملف
    def select_file():
        nonlocal passwords, total_passwords
        passwords = ['123456', 'password', 'test123', 'admin123', '12345678', 'qwerty', 'abc123']
        total_passwords = len(passwords)
        file_label.value = f"✅ passwords.txt ({total_passwords} باسورد)"
        file_label.color = "#40ff40"
        test_btn.disabled = False
        search_btn.disabled = False
        page.update()
    
    file_btn = Button(
        text="📂 اختيار ملف TXT",
        on_click=select_file,
        background_color="#ff8040",
        color="#ffffff"
    )
    
    file_label = Text(
        "لا يوجد ملف محدد",
        size=14,
        color="#808080"
    )
    
    # بحث عن شبكات
    def scan_wifi():
        nonlocal wifi_networks
        wifi_networks = [
            {'ssid': 'Home_Network', 'signal': -45},
            {'ssid': 'Cafe_Wifi', 'signal': -62},
            {'ssid': 'Office_Guest', 'signal': -75}
        ]
        wifi_list.value = "📡 شبكات (محاكاة):

1. 🟢 Home_Network (-45dBm)
2. 🟡 Cafe_Wifi (-62dBm)
3. 🔴 Office_Guest (-75dBm)
"
        if passwords:
            test_btn.disabled = False
        page.update()
    
    scan_btn = Button(
        text="🔍 بحث عن شبكات",
        on_click=scan_wifi,
        background_color="#40a0ff",
        color="#ffffff"
    )
    
    # عرض الشبكات
    wifi_list = Text(
        "اضغط 'بحث عن شبكات' لظهور الشبكات...
",
        size=15,
        color="#cccccc"
    )
    
    # بحث في الباسوردات
    search_input = TextInput(placeholder="أدخل كلمة للبحث", size=14)
    
    def search_passwords():
        keyword = search_input.value.strip()
        if not keyword:
            result.value = "❌ أدخل كلمة للبحث!"
            result.color = "#ff4040"
            page.update()
            return
        
        found = [pwd for pwd in passwords if keyword in pwd]
        if found:
            result.value = f"✅ وجد {len(found)} باسورد:

" + "
".join(found[:10])
            result.color = "#40ff40"
        else:
            result.value = f"❌ لم يُوجد باسورد يحتوي على: {keyword}"
            result.color = "#ff4040"
        page.update()
    
    search_btn = Button(
        text="🔎 بحث في الباسوردات",
        on_click=search_passwords,
        background_color="#8040ff",
        color="#ffffff",
        disabled=True
    )
    
    # حفظ الناجحات
    def save_successful():
        if not successful_passwords:
            result.value = "❌ لا يوجد باسوردات ناجحة للحفظ!"
            page.update()
            return
        
        try:
            with open('successful_passwords.txt', 'w', encoding='utf-8') as f:
                for pwd in successful_passwords:
                    f.write(pwd + '
')
            result.value = f"✅ تم حفظ {len(successful_passwords)} باسورد ناجح!
📁 الملف: successful_passwords.txt"
            result.color = "#40ff40"
        except Exception as e:
            result.value = f"❌ خطأ في الحفظ: {e}"
            result.color = "#ff4040"
        page.update()
    
    save_btn = Button(
        text="💾 حفظ الناجحات",
        on_click=save_successful,
        background_color="#40ff40",
        color="#ffffff",
        disabled=True
    )
    
    # مسح النتائج
    def clear_results():
        nonlocal current_password, successful_passwords, elapsed_time
        current_password = 0
        successful_passwords = []
        elapsed_time = 0
        count.value = "كودات: 0 / 0"
        percent.value = "التقدم: 0.00%"
        stats.value = "📊 المحاولات: 0 | الوقت: 0:00 | النجاح: 0"
        speed.value = "🚀 السرعة: 0 كود/ثانية"
        avg_speed.value = "📈 متوسط: 0 كود/ثانية"
        result.value = ""
        progress.value = 0
        test_btn.disabled = True
        copy_btn.disabled = True
        save_btn.disabled = True
        search_btn.disabled = True
        result.value = "🗑️ تم مسح كل النتائج!"
        result.color = "#ffff40"
        page.update()
    
    clear_btn = Button(
        text="🗑️ مسح النتائج",
        on_click=clear_results,
        background_color="#ff4040",
        color="#ffffff"
    )
    
    # إعدادات السرعة
    def set_speed(d):
        nonlocal speed_delay
        speed_delay = d
        speed.value = f"🚀 السرعة: {1/d:.0f} كود/ثانية"
        page.update()
    
    speed_settings_btn = Button(
        text="⚙️ إعدادات السرعة",
        background_color="#8040ff",
        color="#ffffff",
        on_click=lambda x: page.show_dialog(
            AlertDialog(
                title=Text("⚙️ اختر السرعة"),
                content=Column([
                    Button(text="🐌 بطيئة (دقيقة)", on_click=lambda x: set_speed(2.0)),
                    Button(text="🐢 معتدلة", on_click=lambda x: set_speed(1.0)),
                    Button(text="⚡ متوسطة", on_click=lambda x: set_speed(0.5)),
                    Button(text="🚀 سريعة", on_click=lambda x: set_speed(0.2)),
                    Button(text="💨 سريعة جدًا", on_click=lambda x: set_speed(0.1)),
                    Button(text="⚡ أسرع (100 كود/ث)", on_click=lambda x: set_speed(0.01)),
                    Button(text="إغلاق", on_click=lambda x: page.close_dialog())
                ])
            )
        )
    )
    
    # بدء الاختبار
    def start_test():
        nonlocal is_testing, current_password, successful_passwords, start_time, elapsed_time
        if not wifi_networks:
            result.value = "❌ اختر شبكة واي فاي أولاً!"
            result.color = "#ff4040"
            page.update()
            return
        
        selected_wifi = wifi_networks[0]
        is_testing = True
        start_time = page.clock.time()
        test_btn.text = "⏹ إيقاف"
        test_btn.background_color = "#ff4040"
        result.value = f"⚡ جاري اختبار على: {selected_wifi['ssid']}
سيتم الاتصال تلقائيًا عند النجاح!
"
        result.color = "#ffff40"
        
        import time
        start_timestamp = time.time()
        
        for pwd in passwords:
            if not is_testing:
                break
            
            current_password += 1
            count.value = f"كودات: {current_password} / {total_passwords}"
            percent.value = f"التقدم: {(current_password/total_passwords)*100:.2f}%"
            progress.value = (current_password/total_passwords)*100
            
            elapsed_time = int(time.time() - start_timestamp)
            minutes = elapsed_time // 60
            seconds = elapsed_time % 60
            speed_val = (current_password) / elapsed_time if elapsed_time > 0 else 0
            
            stats.value = f"📊 المحاولات: {current_password} | الوقت: {minutes}:{seconds:02d} | النجاح: {len(successful_passwords)}"
            speed.value = f"🚀 السرعة: {speed_val:.1f} كود/ثانية"
            
            result.value += f"Testing: {pwd}
"
            page.update()
            
            # محاكاة نجاح (test123 يعمل)
            if pwd == 'test123':
                successful_passwords.append(pwd)
                result.value += f"
🎉🎉🎉 تم الاتصال بنجاح! 🎉🎉🎉
"
                result.value += f"✅ الباسورد الصحيح: {pwd}
"
                result.value += f"✅ الشبكة: {selected_wifi['ssid']}
"
                result.color = "#40ff40"
                
                is_testing = False
                test_btn.text = "⚡ بدء اختبار الباسوردات"
                test_btn.background_color = "#40ff40"
                copy_btn.disabled = False
                save_btn.disabled = False
                
                page.update()
                
                # إظهار نافذة النجاح
                page.show_dialog(
                    AlertDialog(
                        title=Text("🎉 تم الاتصال بنجاح! 🎉", color="#40ff40", size=22),
                        content=Text(f"✅ الشبكة: {selected_wifi['ssid']}
✅ الباسورد: {pwd}", size=16),
                        actions=[
                            Button(text="إغلاق", on_click=lambda x: page.close_dialog())
                        ]
                    )
                )
                break
        
        if is_testing:
            result.value += "
✅ انتهى اختبار جميع الباسوردات!
❌ لم يتم العثور على الباسورد الصحيح
"
            result.color = "#ff4040"
            test_btn.text = "⚡ بدء اختبار الباسوردات"
            test_btn.background_color = "#40ff40"
            page.update()
    
    def stop_test():
        nonlocal is_testing
        is_testing = False
    
    test_btn = Button(
        text="⚡ بدء اختبار الباسوردات",
        on_click=start_test,
        background_color="#40ff40",
        color="#ffffff",
        disabled=True,
        size=18
    )
    
    # شريط التقدم
    progress = Progress(value=0, color="#40e0ff", height=8)
    
    # إحصائيات
    stats = Text(
        "📊 المحاولات: 0 | الوقت: 0:00 | النجاح: 0",
        size=14,
        color="#ffcc40",
        weight="medium"
    )
    
    count = Text("كودات: 0 / 0", size=14, color="#ffff40")
    percent = Text("التقدم: 0.00%", size=14, color="#80ffff")
    
    speed = Text("🚀 السرعة: 0 كود/ثانية", size=16, color="#40ffff")
    avg_speed = Text("📈 متوسط (10 ثانية): 0 كود/ثانية", size=15, color="#ffcc40")
    
    # نسخ الباسورد
    def copy_password():
        if not successful_passwords:
            result.value = "❌ لا يوجد باسورد لنسخه!"
            page.update()
            return
        result.value = f"✅ تم نسخ الباسورد: {successful_passwords[-1]}"
        result.color = "#40ff40"
        page.update()
    
    copy_btn = Button(
        text="📋 نسخ الباسورد",
        on_click=copy_password,
        background_color="#4080ff",
        color="#ffffff",
        disabled=True
    )
    
    # نتيجة
    result = Text(
        "",
        size=15,
        color="#ff4040",
        selectable=True
    )
    
    # ترتيب العناصر في الصفحة
    page.add(
        Container(title, height=70, padding=10),
        Container(file_btn, padding=(10, 5)),
        Container(file_label, padding=(10, 5)),
        Container(scan_btn, padding=(10, 5)),
        Container(wifi_list, padding=(10, 10), height=120),
        Container(search_btn, padding=(10, 5)),
        Container(save_btn, padding=(10, 5)),
        Container(clear_btn, padding=(10, 5)),
        Container(speed_settings_btn, padding=(10, 5)),
        Container(test_btn, padding=(10, 5), height=55),
        Container(progress, padding=(10, 5)),
        Container(stats, padding=(10, 5)),
        Container(count, padding=(10, 3)),
        Container(percent, padding=(10, 3)),
        Container(speed, padding=(10, 5)),
        Container(avg_speed, padding=(10, 5)),
        Container(copy_btn, padding=(10, 5)),
        Container(result, padding=(10, 10), height=80)
    )

# تشغيل التطبيق
if __name__ == "__main__":
    print("=" * 50)
    print("📡 تطبيق اختبار باسوردات الواي فاي")
    print("✅ يعمل على Flet (عبر المنصات)")
    print("⭐ المميزات: 8 مميزات جديدة!")
    print("=" * 50)
    print("
لتشغيل التطبيق:")
    print("1. pip install flet")
    print("2. flet run main.py")
    print("=" * 50)
    
    flet.app(target=main)