import flet
from flet import *

def main(page: Page):
    # إعداد الصفحة
    page.title = "📡 اختبار باسوردات الواي فاي"
    page.backgroundColor = "#0a0a14"
    page.windowWidth = 360
    page.windowHeight = 780
    
    #Variables
    passwords = []
    total_passwords = 0
    current_password = 0
    wifi_networks = []
    selected_wifi = None
    is_testing = False
    successful_passwords = []
    speed_delay = 0.5
    
    # العنوان
    title = Text(
        "📡 اختبار باسوردات الواي فاي ⚡",
        size=22,
        color="#40a0ff",
        bold=True
    )
    
    # زر اختيار ملف
    def select_file():
        nonlocal passwords, total_passwords
        # محاكاة اختيار ملف (في Flet لا يوجد اختيار ملف مباشر)
        passwords = ['123456', 'password', 'test123', 'admin123', '12345678']
        total_passwords = len(passwords)
        file_label.text = f"✅ passwords.txt ({total_passwords} باسورد)"
        file_label.color = "#40ff40"
        test_btn.disabled = False
        search_btn.disabled = False
        page.update()
    
    file_btn = Button(
        text="📂 اختيار ملف TXT",
        on_click=select_file,
        background_color="#ff8040"
    )
    
    file_label = Text(
        "لا يوجد ملف محدد",
        size=13,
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
        wifi_list.text = "📡 شبكات (محاكاة):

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
        background_color="#40a0ff"
    )
    
    # عرض الشبكات
    wifi_list = Text(
        "اضغط 'بحث عن شبكات' لظهور الشبكات...
",
        size=14,
        color="#cccccc"
    )
    
    # بحث في الباسوردات
    def show_search():
        if not passwords:
            result.text = "❌ لا يوجد باسوردات للبحث!"
            page.update()
            return
        
        search_dialog = AlertDialog(
            title=Text("🔎 ابحث عن باسورد"),
            content=TextInput(placeholder="أدخل كلمة للبحث"),
            actions=[
                Button(text="بحث", on_click=lambda x: search_passwords()),
                Button(text="إغلاق", on_click=lambda x: page.close_dialog())
            ]
        )
        page.show_dialog(search_dialog)
    
    def search_passwords():
        keyword = page.dialog.content.text.strip()
        if not keyword:
            result.text = "❌ أدخل كلمة للبحث!"
            page.update()
            return
        
        found = [pwd for pwd in passwords if keyword in pwd]
        if found:
            result.text = f"✅ وجد {len(found)} باسورد:

" + "
".join(found[:10])
            result.color = "#40ff40"
        else:
            result.text = f"❌ لم يُوجد باسورد يحتوي على: {keyword}"
            result.color = "#ff4040"
        page.close_dialog()
        page.update()
    
    search_btn = Button(
        text="🔎 بحث في الباسوردات",
        on_click=show_search,
        background_color="#8040ff",
        disabled=True
    )
    
    # حفظ الناجحات
    def save_successful():
        if not successful_passwords:
            result.text = "❌ لا يوجد باسوردات ناجحة للحفظ!"
            page.update()
            return
        
        try:
            with open('successful_passwords.txt', 'w') as f:
                for pwd in successful_passwords:
                    f.write(pwd + '
')
            result.text = f"✅ تم حفظ {len(successful_passwords)} باسورد!
📁 successful_passwords.txt"
            result.color = "#40ff40"
        except Exception as e:
            result.text = f"❌ خطأ: {e}"
            result.color = "#ff4040"
        page.update()
    
    save_btn = Button(
        text="💾 حفظ الناجحات",
        on_click=save_successful,
        background_color="#40ff40",
        disabled=True
    )
    
    # مسح النتائج
    def clear_results():
        nonlocal current_password, successful_passwords
        current_password = 0
        successful_passwords = []
        count.text = "كودات: 0 / 0"
        percent.text = "التقدم: 0.00%"
        stats.text = "📊 المحاولات: 0 | الوقت: 0:00 | النجاح: 0"
        speed.text = "0 كود/ثانية"
        avg_speed.text = "0 كود/ثانية"
        result.text = ""
        progress.value = 0
        test_btn.disabled = True
        copy_btn.disabled = True
        save_btn.disabled = True
        search_btn.disabled = True
        result.text = "🗑️ تم مسح النتائج!"
        result.color = "#ffff40"
        page.update()
    
    clear_btn = Button(
        text="🗑️ مسح النتائج",
        on_click=clear_results,
        background_color="#ff4040"
    )
    
    # إعدادات السرعة
    def show_speed_settings():
        nonlocal speed_delay
        def set_speed(d):
            speed_delay = d
            speed.text = f"{1/d:.0f} كود/ثانية"
            page.close_dialog()
            page.update()
        
        speed_dialog = AlertDialog(
            title=Text("⚙️ اختيار السرعة"),
            content=Column([
                Button(text="🐌 بطيئة", on_click=lambda x: set_speed(2.0)),
                Button(text="🐢 معتدلة", on_click=lambda x: set_speed(1.0)),
                Button(text="⚡ متوسطة", on_click=lambda x: set_speed(0.5)),
                Button(text="🚀 سريعة", on_click=lambda x: set_speed(0.2)),
                Button(text="💨 سريعة جدًا", on_click=lambda x: set_speed(0.1)),
                Button(text="إغلاق", on_click=lambda x: page.close_dialog())
            ])
        )
        page.show_dialog(speed_dialog)
    
    speed_settings_btn = Button(
        text="⚙️ إعدادات السرعة",
        on_click=show_speed_settings,
        background_color="#8040ff"
    )
    
    # بدء الاختبار
    def start_test():
        nonlocal is_testing, current_password, successful_passwords
        if not wifi_networks:
            result.text = "❌ اختر شبكة!"
            page.update()
            return
        
        selected_wifi = wifi_networks[0]
        is_testing = True
        test_btn.text = "⏹ إيقاف"
        test_btn.background_color = "#ff4040"
        result.text = f"⚡ اختبار على: {selected_wifi['ssid']}
"
        result.color = "#ffff40"
        
        # اختبار الباسوردات
        for pwd in passwords:
            if not is_testing:
                break
            current_password += 1
            count.text = f"كودات: {current_password} / {total_passwords}"
            percent.text = f"التقدم: {(current_password/total_passwords)*100:.2f}%"
            progress.value = (current_password/total_passwords)*100
            
            result.text += f"Testing: {pwd}
"
            
            # محاكاة نجاح (test123 يعمل)
            if pwd == 'test123':
                successful_passwords.append(pwd)
                result.text += f"
🎉 تم الاتصال! ✅ الباسورد: {pwd}
"
                result.color = "#40ff40"
                is_testing = False
                test_btn.text = "⚡ بدء اختبار"
                test_btn.background_color = "#40ff40"
                copy_btn.disabled = False
                save_btn.disabled = False
                page.update()
                break
            
            page.update()
        
        if is_testing:
            result.text += "
✅ انتهى! ❌ لم يُوجد الباسورد
"
            result.color = "#ff4040"
            test_btn.text = "⚡ بدء اختبار"
            test_btn.background_color = "#40ff40"
            page.update()
    
    def stop_test():
        nonlocal is_testing
        is_testing = False
    
    test_btn = Button(
        text="⚡ بدء اختبار الباسوردات",
        on_click=start_test,
        background_color="#40ff40",
        disabled=True
    )
    
    # شريط التقدم
    progress = Progress(value=0, color="#40e0ff")
    
    # إحصائيات
    stats = Text(
        "📊 المحاولات: 0 | الوقت: 0:00 | النجاح: 0",
        size=13,
        color="#ffcc40"
    )
    
    count = Text("كودات: 0 / 0", size=14, color="#ffff40")
    percent = Text("التقدم: 0.00%", size=14, color="#80ffff")
    
    speed = Text("🚀 السرعة: 0 كود/ثانية", size=16, color="#40ffff")
    avg_speed = Text("📈 متوسط: 0 كود/ثانية", size=15, color="#ffcc40")
    
    # نسخ الباسورد
    def copy_password():
        if not successful_passwords:
            result.text = "❌ لا يوجد باسورد لنسخه!"
            page.update()
            return
        result.text = f"✅ تم نسخ الباسورد: {successful_passwords[-1]}"
        result.color = "#40ff40"
        page.update()
    
    copy_btn = Button(
        text="📋 نسخ الباسورد",
        on_click=copy_password,
        background_color="#4080ff",
        disabled=True
    )
    
    # نتيجة
    result = Text("", size=15, color="#ff4040")
    
    # ترتيب العناصر
    page.add(
        Container(title, height=60),
        file_btn,
        file_label,
        scan_btn,
        wifi_list,
        search_btn,
        save_btn,
        clear_btn,
        speed_settings_btn,
        test_btn,
        progress,
        stats,
        count,
        percent,
        speed,
        avg_speed,
        copy_btn,
        result
    )

# تشغيل التطبيق
if __name__ == "__main__":
    print("📡 تطبيق واي فاي - Flet 🚀")
    flet.app(target=main)