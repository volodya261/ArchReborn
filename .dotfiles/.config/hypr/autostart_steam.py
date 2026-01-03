# запуск стим при подключении геймпада
# sudo pacman -S python-gobject python-pydbus bluez-utils
#
# exec-once = python ~/.config/hypr/scripts/steam_gamepad.py
# yay -S xpadneo-dkms

import os
import subprocess
from pydbus import SystemBus
from gi.repository import GLib

# Данные твоего геймпада
DEVICE_MAC = "28_EA_0B_FB_1F_52"  # BlueZ использует подчеркивания в путях
STEAM_CMD = "steam steam://open/bigpicture"

bus = SystemBus()
# Путь к объекту устройства в BlueZ
device_path = f"/org/bluez/hci0/dev_{DEVICE_MAC}"

def on_properties_changed(interface, changed, invalidated):
    # Проверяем, изменилось ли состояние подключения (Connected)
    if "Connected" in changed:
        if changed["Connected"]:
            print("Геймпад подключен! Запускаю Steam Big Picture...")
            # Запускаем Steam в фоне
            subprocess.Popen(STEAM_CMD.split(), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        else:
            print("Геймпад отключен.")

try:
    device = bus.get("org.bluez", device_path)
    # Подписываемся на изменение свойств устройства
    device.PropertiesChanged.connect(on_properties_changed)
    
    print(f"Мониторинг геймпада {DEVICE_MAC} запущен...")
    loop = GLib.MainLoop()
    loop.run()
except Exception as e:
    print(f"Ошибка: {e}. Проверь, включен ли Bluetooth и сопряжен ли геймпад.")
