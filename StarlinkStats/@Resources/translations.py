"""Translations for StarlinkStats (single source of truth).

- SKIN strings are written to Languages/<code>.inc (UTF-16, as Rainmeter needs
  for non-Latin text) as Txt<Key> variables, used by the skins.
- POLLER strings are used by starlink_poller.py for the values it generates.

After editing this file run:  python translations.py
(the poller also regenerates the generated files every time it starts).
Generated: Languages/<code>.inc, ContextMenu.inc (right-click menu) and the
language picker skin ../Language/Language.ini.
To add a language: add an entry to LANGS with every key (build() checks them)
and add its code to MENU_ORDER, then run the script.
"""

import os

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT = "en"

# Order of the languages in the language picker (filled column by column)
MENU_ORDER = ["en", "it", "fr", "de", "es", "pt", "nl", "sv", "pl", "cs", "ro", "el",
              "tr", "ru", "uk", "ar", "hi", "id", "fil", "vi", "zh", "ja", "ko"]

# Skins (folder\file.ini): choosing a language writes Language=<code> into each,
# since Rainmeter only resolves #Language# in @Include from the skin file itself.
MODULES = ["Download", "Upload", "Latency", "Power", "Status"]
PICKER = "Language"  # generated language picker skin

# Alert field number -> key (DishAlerts, community-documented protobuf)
ALERT_KEYS = {
    1: "motors_stuck", 2: "thermal_shutdown", 3: "thermal_throttle",
    4: "unexpected_location", 5: "mast_not_vertical", 6: "slow_ethernet",
    7: "roaming", 8: "install_pending", 9: "heating", 10: "psu_hot",
    11: "power_save", 12: "moving", 13: "too_fast", 17: "eth_100",
    19: "water_dish", 20: "water_router",
}

LANGS = {
    "it": {
        "name": "Italiano",
        "skin": {
            "Download": "Download", "Upload": "Upload", "Latency": "Latenza",
            "Power": "Consumo", "Status": "Stato", "Online": "Online",
            "Offline": "Non raggiungibile", "Connecting": "Connessione...",
            "Obstructions": "Ostruzioni", "ObstructedNow": "ostruita ora",
            "Signal": "Segnale", "Gps": "GPS", "Ethernet": "Ethernet",
            "LastOutage": "Ultima interruzione", "Alerts": "Avvisi",
            "PingLoss": "Perdita ping", "DishUptime": "Uptime antenna",
            "Language": "Lingua",
        },
        "decimal": ",", "date": "%d/%m",
        "up_dh": "{d}g {h}h", "up_hm": "{h}h {m}m", "up_m": "{m}m",
        "dur_s": "{s} s", "dur_ms": "{m}m {s:02d}s",
        "none": "Nessuno", "no_outage": "Nessuna recente",
        "sig_ok": "OK", "sig_low": "Basso", "sig_noise": "Sotto il rumore",
        "gps_sats": "{n} satelliti", "gps_invalid": "Non valido",
        "alert_n": "Avviso {n}", "cause_n": "Causa {n}",
        "causes": ["Sconosciuta", "Avvio", "In posizione di riposo",
                   "Spegnimento termico", "Nessuna pianificazione",
                   "Nessun satellite", "Ostruzione", "Nessun downlink",
                   "Nessun ping", "Movimento motori", "Test cavo", "Sospensione"],
        "alerts": {
            "motors_stuck": "Motori bloccati", "thermal_shutdown": "Spegnimento termico",
            "thermal_throttle": "Riduzione termica", "unexpected_location": "Posizione inattesa",
            "mast_not_vertical": "Antenna non verticale", "slow_ethernet": "Ethernet lento",
            "roaming": "Roaming", "install_pending": "Installazione in attesa",
            "heating": "Riscaldamento neve", "psu_hot": "Alimentatore caldo",
            "power_save": "Risparmio energetico", "moving": "In movimento",
            "too_fast": "Troppo veloce", "eth_100": "Ethernet a 100 Mbps",
            "water_dish": "Acqua nell'antenna", "water_router": "Acqua nel router",
        },
    },
    "en": {
        "name": "English",
        "skin": {
            "Download": "Download", "Upload": "Upload", "Latency": "Latency",
            "Power": "Power", "Status": "Status", "Online": "Online",
            "Offline": "Unreachable", "Connecting": "Connecting...",
            "Obstructions": "Obstructions", "ObstructedNow": "obstructed now",
            "Signal": "Signal", "Gps": "GPS", "Ethernet": "Ethernet",
            "LastOutage": "Last outage", "Alerts": "Alerts",
            "PingLoss": "Ping drop", "DishUptime": "Dish uptime",
            "Language": "Language",
        },
        "decimal": ".", "date": "%d %b",
        "up_dh": "{d}d {h}h", "up_hm": "{h}h {m}m", "up_m": "{m}m",
        "dur_s": "{s} s", "dur_ms": "{m}m {s:02d}s",
        "none": "None", "no_outage": "None recently",
        "sig_ok": "OK", "sig_low": "Low", "sig_noise": "Below noise floor",
        "gps_sats": "{n} satellites", "gps_invalid": "Invalid",
        "alert_n": "Alert {n}", "cause_n": "Cause {n}",
        "causes": ["Unknown", "Booting", "Stowed", "Thermal shutdown",
                   "No schedule", "No satellites", "Obstructed", "No downlink",
                   "No pings", "Actuator activity", "Cable test", "Sleeping"],
        "alerts": {
            "motors_stuck": "Motors stuck", "thermal_shutdown": "Thermal shutdown",
            "thermal_throttle": "Thermal throttling", "unexpected_location": "Unexpected location",
            "mast_not_vertical": "Mast not vertical", "slow_ethernet": "Slow Ethernet",
            "roaming": "Roaming", "install_pending": "Install pending",
            "heating": "Snow melt heating", "psu_hot": "Power supply hot",
            "power_save": "Power save", "moving": "Moving",
            "too_fast": "Moving too fast", "eth_100": "Ethernet at 100 Mbps",
            "water_dish": "Water in dish", "water_router": "Water in router",
        },
    },
    "fr": {
        "name": "Français",
        "skin": {
            "Download": "Téléchargement", "Upload": "Envoi", "Latency": "Latence",
            "Power": "Consommation", "Status": "État", "Online": "En ligne",
            "Offline": "Injoignable", "Connecting": "Connexion...",
            "Obstructions": "Obstructions", "ObstructedNow": "obstruée en ce moment",
            "Signal": "Signal", "Gps": "GPS", "Ethernet": "Ethernet",
            "LastOutage": "Dernière coupure", "Alerts": "Alertes",
            "PingLoss": "Perte de ping", "DishUptime": "Antenne active depuis",
            "Language": "Langue",
        },
        "decimal": ",", "date": "%d/%m",
        "up_dh": "{d}j {h}h", "up_hm": "{h}h {m}min", "up_m": "{m}min",
        "dur_s": "{s} s", "dur_ms": "{m}min {s:02d}s",
        "none": "Aucune", "no_outage": "Aucune récente",
        "sig_ok": "OK", "sig_low": "Faible", "sig_noise": "Sous le bruit",
        "gps_sats": "{n} satellites", "gps_invalid": "Invalide",
        "alert_n": "Alerte {n}", "cause_n": "Cause {n}",
        "causes": ["Inconnue", "Démarrage", "Position de rangement",
                   "Arrêt thermique", "Aucune planification", "Aucun satellite",
                   "Obstruction", "Aucune liaison descendante", "Aucun ping",
                   "Mouvement des moteurs", "Test du câble", "Veille"],
        "alerts": {
            "motors_stuck": "Moteurs bloqués", "thermal_shutdown": "Arrêt thermique",
            "thermal_throttle": "Bridage thermique", "unexpected_location": "Position inattendue",
            "mast_not_vertical": "Mât non vertical", "slow_ethernet": "Ethernet lent",
            "roaming": "Itinérance", "install_pending": "Installation en attente",
            "heating": "Chauffage anti-neige", "psu_hot": "Alimentation chaude",
            "power_save": "Économie d'énergie", "moving": "En mouvement",
            "too_fast": "Trop rapide", "eth_100": "Ethernet à 100 Mbps",
            "water_dish": "Eau dans l'antenne", "water_router": "Eau dans le routeur",
        },
    },
    "de": {
        "name": "Deutsch",
        "skin": {
            "Download": "Download", "Upload": "Upload", "Latency": "Latenz",
            "Power": "Verbrauch", "Status": "Status", "Online": "Online",
            "Offline": "Nicht erreichbar", "Connecting": "Verbinde...",
            "Obstructions": "Hindernisse", "ObstructedNow": "derzeit verdeckt",
            "Signal": "Signal", "Gps": "GPS", "Ethernet": "Ethernet",
            "LastOutage": "Letzter Ausfall", "Alerts": "Warnungen",
            "PingLoss": "Ping-Verlust", "DishUptime": "Laufzeit Antenne",
            "Language": "Sprache",
        },
        "decimal": ",", "date": "%d.%m.",
        "up_dh": "{d}T {h}Std", "up_hm": "{h}Std {m}Min", "up_m": "{m}Min",
        "dur_s": "{s} s", "dur_ms": "{m}Min {s:02d}s",
        "none": "Keine", "no_outage": "Keiner in letzter Zeit",
        "sig_ok": "OK", "sig_low": "Schwach", "sig_noise": "Unter Rauschpegel",
        "gps_sats": "{n} Satelliten", "gps_invalid": "Ungültig",
        "alert_n": "Warnung {n}", "cause_n": "Ursache {n}",
        "causes": ["Unbekannt", "Startvorgang", "Verstaut",
                   "Thermische Abschaltung", "Kein Zeitplan", "Keine Satelliten",
                   "Verdeckt", "Kein Downlink", "Keine Pings", "Motorbewegung",
                   "Kabeltest", "Ruhemodus"],
        "alerts": {
            "motors_stuck": "Motoren blockiert", "thermal_shutdown": "Thermische Abschaltung",
            "thermal_throttle": "Thermische Drosselung", "unexpected_location": "Unerwarteter Standort",
            "mast_not_vertical": "Mast nicht senkrecht", "slow_ethernet": "Langsames Ethernet",
            "roaming": "Roaming", "install_pending": "Installation ausstehend",
            "heating": "Schneeschmelz-Heizung", "psu_hot": "Netzteil heiß",
            "power_save": "Energiesparmodus", "moving": "In Bewegung",
            "too_fast": "Zu schnell", "eth_100": "Ethernet mit 100 Mbit/s",
            "water_dish": "Wasser in der Antenne", "water_router": "Wasser im Router",
        },
    },
    "es": {
        "name": "Español",
        "skin": {
            "Download": "Descarga", "Upload": "Subida", "Latency": "Latencia",
            "Power": "Consumo", "Status": "Estado", "Online": "En línea",
            "Offline": "No disponible", "Connecting": "Conectando...",
            "Obstructions": "Obstrucciones", "ObstructedNow": "obstruida ahora",
            "Signal": "Señal", "Gps": "GPS", "Ethernet": "Ethernet",
            "LastOutage": "Última interrupción", "Alerts": "Alertas",
            "PingLoss": "Pérdida de ping", "DishUptime": "Antena activa desde hace",
            "Language": "Idioma",
        },
        "decimal": ",", "date": "%d/%m",
        "up_dh": "{d}d {h}h", "up_hm": "{h}h {m}m", "up_m": "{m}m",
        "dur_s": "{s} s", "dur_ms": "{m}m {s:02d}s",
        "none": "Ninguna", "no_outage": "Ninguna reciente",
        "sig_ok": "OK", "sig_low": "Débil", "sig_noise": "Bajo el ruido",
        "gps_sats": "{n} satélites", "gps_invalid": "No válido",
        "alert_n": "Alerta {n}", "cause_n": "Causa {n}",
        "causes": ["Desconocida", "Arranque", "Plegada", "Apagado térmico",
                   "Sin programación", "Sin satélites", "Obstrucción",
                   "Sin enlace descendente", "Sin pings",
                   "Movimiento de motores", "Prueba de cable", "En reposo"],
        "alerts": {
            "motors_stuck": "Motores bloqueados", "thermal_shutdown": "Apagado térmico",
            "thermal_throttle": "Limitación térmica", "unexpected_location": "Ubicación inesperada",
            "mast_not_vertical": "Mástil no vertical", "slow_ethernet": "Ethernet lento",
            "roaming": "Itinerancia", "install_pending": "Instalación pendiente",
            "heating": "Calefacción antinieve", "psu_hot": "Fuente de alimentación caliente",
            "power_save": "Ahorro de energía", "moving": "En movimiento",
            "too_fast": "Demasiado rápido", "eth_100": "Ethernet a 100 Mbps",
            "water_dish": "Agua en la antena", "water_router": "Agua en el router",
        },
    },
    "pt": {
        "name": "Português",
        "skin": {
            "Download": "Download", "Upload": "Upload", "Latency": "Latência",
            "Power": "Consumo", "Status": "Status", "Online": "Online",
            "Offline": "Inacessível", "Connecting": "Conectando...",
            "Obstructions": "Obstruções", "ObstructedNow": "obstruída agora",
            "Signal": "Sinal", "Gps": "GPS", "Ethernet": "Ethernet",
            "LastOutage": "Última interrupção", "Alerts": "Alertas",
            "PingLoss": "Perda de ping", "DishUptime": "Antena ativa há",
            "Language": "Idioma",
        },
        "decimal": ",", "date": "%d/%m",
        "up_dh": "{d}d {h}h", "up_hm": "{h}h {m}m", "up_m": "{m}m",
        "dur_s": "{s} s", "dur_ms": "{m}m {s:02d}s",
        "none": "Nenhum", "no_outage": "Nenhuma recente",
        "sig_ok": "OK", "sig_low": "Fraco", "sig_noise": "Abaixo do ruído",
        "gps_sats": "{n} satélites", "gps_invalid": "Inválido",
        "alert_n": "Alerta {n}", "cause_n": "Causa {n}",
        "causes": ["Desconhecida", "Inicialização", "Recolhida",
                   "Desligamento térmico", "Sem agendamento", "Sem satélites",
                   "Obstrução", "Sem downlink", "Sem pings",
                   "Movimento dos motores", "Teste de cabo", "Em repouso"],
        "alerts": {
            "motors_stuck": "Motores travados", "thermal_shutdown": "Desligamento térmico",
            "thermal_throttle": "Limitação térmica", "unexpected_location": "Localização inesperada",
            "mast_not_vertical": "Mastro fora da vertical", "slow_ethernet": "Ethernet lenta",
            "roaming": "Roaming", "install_pending": "Instalação pendente",
            "heating": "Aquecimento antineve", "psu_hot": "Fonte de alimentação quente",
            "power_save": "Economia de energia", "moving": "Em movimento",
            "too_fast": "Rápido demais", "eth_100": "Ethernet a 100 Mbps",
            "water_dish": "Água na antena", "water_router": "Água no roteador",
        },
    },
    "zh": {
        "name": "中文 (简体)",
        "skin": {
            "Download": "下载", "Upload": "上传", "Latency": "延迟",
            "Power": "功耗", "Status": "状态", "Online": "在线",
            "Offline": "无法连接", "Connecting": "正在连接...",
            "Obstructions": "遮挡", "ObstructedNow": "当前被遮挡",
            "Signal": "信号", "Gps": "GPS", "Ethernet": "以太网",
            "LastOutage": "最近一次中断", "Alerts": "警报",
            "PingLoss": "Ping 丢包率", "DishUptime": "天线运行时间",
            "Language": "语言",
        },
        "decimal": ".", "date": "%m/%d",
        "up_dh": "{d}天{h}小时", "up_hm": "{h}小时{m}分", "up_m": "{m}分",
        "dur_s": "{s}秒", "dur_ms": "{m}分{s:02d}秒",
        "none": "无", "no_outage": "近期无",
        "sig_ok": "正常", "sig_low": "弱", "sig_noise": "低于噪声",
        "gps_sats": "{n} 颗卫星", "gps_invalid": "无效",
        "alert_n": "警报 {n}", "cause_n": "原因 {n}",
        "causes": ["未知", "启动中", "已收起", "过热关机", "无调度", "无卫星",
                   "遮挡", "无下行链路", "无 Ping 响应", "电机动作", "线缆测试", "休眠"],
        "alerts": {
            "motors_stuck": "电机卡住", "thermal_shutdown": "过热关机",
            "thermal_throttle": "过热降速", "unexpected_location": "位置异常",
            "mast_not_vertical": "支架未垂直", "slow_ethernet": "以太网速度慢",
            "roaming": "漫游", "install_pending": "等待安装",
            "heating": "融雪加热中", "psu_hot": "电源过热",
            "power_save": "节能模式", "moving": "正在移动",
            "too_fast": "移动过快", "eth_100": "以太网仅 100 Mbps",
            "water_dish": "天线进水", "water_router": "路由器进水",
        },
    },
    "ja": {
        "name": "日本語",
        "skin": {
            "Download": "ダウンロード", "Upload": "アップロード", "Latency": "レイテンシ",
            "Power": "消費電力", "Status": "ステータス", "Online": "オンライン",
            "Offline": "接続できません", "Connecting": "接続中...",
            "Obstructions": "障害物", "ObstructedNow": "現在遮られています",
            "Signal": "信号", "Gps": "GPS", "Ethernet": "イーサネット",
            "LastOutage": "最後の切断", "Alerts": "アラート",
            "PingLoss": "Ping ロス", "DishUptime": "アンテナ稼働時間",
            "Language": "言語",
        },
        "decimal": ".", "date": "%m/%d",
        "up_dh": "{d}日{h}時間", "up_hm": "{h}時間{m}分", "up_m": "{m}分",
        "dur_s": "{s}秒", "dur_ms": "{m}分{s:02d}秒",
        "none": "なし", "no_outage": "最近はなし",
        "sig_ok": "良好", "sig_low": "弱い", "sig_noise": "ノイズ以下",
        "gps_sats": "衛星 {n} 基", "gps_invalid": "無効",
        "alert_n": "アラート {n}", "cause_n": "原因 {n}",
        "causes": ["不明", "起動中", "収納状態", "過熱による停止",
                   "スケジュールなし", "衛星なし", "障害物", "ダウンリンクなし",
                   "Ping 応答なし", "モーター動作", "ケーブルテスト", "スリープ"],
        "alerts": {
            "motors_stuck": "モーター固着", "thermal_shutdown": "過熱による停止",
            "thermal_throttle": "過熱による速度制限", "unexpected_location": "予期しない位置",
            "mast_not_vertical": "マストが垂直でない", "slow_ethernet": "イーサネットが低速",
            "roaming": "ローミング", "install_pending": "インストール待ち",
            "heating": "融雪ヒーター作動中", "psu_hot": "電源の過熱",
            "power_save": "省電力", "moving": "移動中",
            "too_fast": "移動速度超過", "eth_100": "イーサネット 100 Mbps",
            "water_dish": "アンテナ内に水", "water_router": "ルーター内に水",
        },
    },
    "ko": {
        "name": "한국어",
        "skin": {
            "Download": "다운로드", "Upload": "업로드", "Latency": "지연 시간",
            "Power": "소비 전력", "Status": "상태", "Online": "온라인",
            "Offline": "연결 불가", "Connecting": "연결 중...",
            "Obstructions": "장애물", "ObstructedNow": "현재 가려짐",
            "Signal": "신호", "Gps": "GPS", "Ethernet": "이더넷",
            "LastOutage": "마지막 끊김", "Alerts": "알림",
            "PingLoss": "핑 손실", "DishUptime": "안테나 가동 시간",
            "Language": "언어",
        },
        "decimal": ".", "date": "%m/%d",
        "up_dh": "{d}일 {h}시간", "up_hm": "{h}시간 {m}분", "up_m": "{m}분",
        "dur_s": "{s}초", "dur_ms": "{m}분 {s:02d}초",
        "none": "없음", "no_outage": "최근 없음",
        "sig_ok": "양호", "sig_low": "약함", "sig_noise": "잡음 이하",
        "gps_sats": "위성 {n}개", "gps_invalid": "유효하지 않음",
        "alert_n": "알림 {n}", "cause_n": "원인 {n}",
        "causes": ["알 수 없음", "부팅 중", "접힘 상태", "과열로 인한 종료",
                   "스케줄 없음", "위성 없음", "장애물", "다운링크 없음",
                   "핑 응답 없음", "모터 작동", "케이블 테스트", "절전"],
        "alerts": {
            "motors_stuck": "모터 고착", "thermal_shutdown": "과열로 인한 종료",
            "thermal_throttle": "과열로 인한 성능 제한", "unexpected_location": "예상치 못한 위치",
            "mast_not_vertical": "마스트가 수직이 아님", "slow_ethernet": "이더넷 속도 저하",
            "roaming": "로밍", "install_pending": "설치 대기 중",
            "heating": "눈 녹임 히터 작동", "psu_hot": "전원 공급 장치 과열",
            "power_save": "절전 모드", "moving": "이동 중",
            "too_fast": "이동 속도 초과", "eth_100": "이더넷 100 Mbps",
            "water_dish": "안테나 침수", "water_router": "라우터 침수",
        },
    },
    "ar": {
        "name": "العربية",
        "skin": {
            "Download": "التنزيل", "Upload": "الرفع", "Latency": "زمن الاستجابة",
            "Power": "الاستهلاك", "Status": "الحالة", "Online": "متصل",
            "Offline": "تعذر الوصول", "Connecting": "جارٍ الاتصال...",
            "Obstructions": "العوائق", "ObstructedNow": "محجوب الآن",
            "Signal": "الإشارة", "Gps": "GPS", "Ethernet": "إيثرنت",
            "LastOutage": "آخر انقطاع", "Alerts": "التنبيهات",
            "PingLoss": "فقدان ping", "DishUptime": "مدة تشغيل الهوائي",
            "Language": "اللغة",
        },
        "decimal": ".", "date": "%d/%m",
        "up_dh": "{d} يوم {h} ساعة", "up_hm": "{h} ساعة {m} دقيقة", "up_m": "{m} دقيقة",
        "dur_s": "{s} ث", "dur_ms": "{m} د {s:02d} ث",
        "none": "لا يوجد", "no_outage": "لا يوجد مؤخرًا",
        "sig_ok": "جيدة", "sig_low": "ضعيفة", "sig_noise": "أقل من الضوضاء",
        "gps_sats": "{n} أقمار", "gps_invalid": "غير صالح",
        "alert_n": "تنبيه {n}", "cause_n": "سبب {n}",
        "causes": ["غير معروف", "بدء التشغيل", "وضع التخزين", "إيقاف حراري",
                   "لا توجد جدولة", "لا توجد أقمار صناعية", "عائق",
                   "لا يوجد اتصال هابط", "لا توجد استجابة ping", "حركة المحركات",
                   "اختبار الكابل", "سكون"],
        "alerts": {
            "motors_stuck": "المحركات عالقة", "thermal_shutdown": "إيقاف حراري",
            "thermal_throttle": "خفض حراري للأداء", "unexpected_location": "موقع غير متوقع",
            "mast_not_vertical": "السارية غير عمودية", "slow_ethernet": "إيثرنت بطيء",
            "roaming": "تجوال", "install_pending": "تثبيت معلق",
            "heating": "تسخين لإذابة الثلج", "psu_hot": "مزود الطاقة ساخن",
            "power_save": "توفير الطاقة", "moving": "قيد الحركة",
            "too_fast": "سرعة مفرطة", "eth_100": "إيثرنت بسرعة 100 Mbps",
            "water_dish": "ماء في الهوائي", "water_router": "ماء في الموجّه",
        },
    },
    "ru": {
        "name": "Русский",
        "skin": {
            "Download": "Скачивание", "Upload": "Отдача", "Latency": "Задержка",
            "Power": "Потребление", "Status": "Состояние", "Online": "В сети",
            "Offline": "Недоступно", "Connecting": "Подключение...",
            "Obstructions": "Препятствия", "ObstructedNow": "сейчас перекрыто",
            "Signal": "Сигнал", "Gps": "GPS", "Ethernet": "Ethernet",
            "LastOutage": "Последний сбой", "Alerts": "Предупреждения",
            "PingLoss": "Потеря пингов", "DishUptime": "Время работы антенны",
            "Language": "Язык",
        },
        "decimal": ",", "date": "%d.%m",
        "up_dh": "{d} д {h} ч", "up_hm": "{h} ч {m} мин", "up_m": "{m} мин",
        "dur_s": "{s} с", "dur_ms": "{m} мин {s:02d} с",
        "none": "Нет", "no_outage": "Недавно не было",
        "sig_ok": "Норма", "sig_low": "Слабый", "sig_noise": "Ниже шума",
        "gps_sats": "Спутников: {n}", "gps_invalid": "Недействителен",
        "alert_n": "Предупреждение {n}", "cause_n": "Причина {n}",
        "causes": ["Неизвестно", "Запуск", "В сложенном положении", "Перегрев",
                   "Нет расписания", "Нет спутников", "Препятствие",
                   "Нет нисходящего канала", "Нет пингов", "Работа приводов",
                   "Проверка кабеля", "Сон"],
        "alerts": {
            "motors_stuck": "Моторы заклинило", "thermal_shutdown": "Отключение от перегрева",
            "thermal_throttle": "Снижение мощности от перегрева", "unexpected_location": "Неожиданное местоположение",
            "mast_not_vertical": "Мачта не вертикальна", "slow_ethernet": "Медленный Ethernet",
            "roaming": "Роуминг", "install_pending": "Ожидается установка",
            "heating": "Подогрев от снега", "psu_hot": "Перегрев блока питания",
            "power_save": "Энергосбережение", "moving": "В движении",
            "too_fast": "Слишком быстрое движение", "eth_100": "Ethernet 100 Мбит/с",
            "water_dish": "Вода в антенне", "water_router": "Вода в роутере",
        },
    },
    "uk": {
        "name": "Українська",
        "skin": {
            "Download": "Завантаження", "Upload": "Вивантаження", "Latency": "Затримка",
            "Power": "Споживання", "Status": "Стан", "Online": "У мережі",
            "Offline": "Недоступно", "Connecting": "Підключення...",
            "Obstructions": "Перешкоди", "ObstructedNow": "зараз перекрито",
            "Signal": "Сигнал", "Gps": "GPS", "Ethernet": "Ethernet",
            "LastOutage": "Останній збій", "Alerts": "Попередження",
            "PingLoss": "Втрата пінгів", "DishUptime": "Час роботи антени",
            "Language": "Мова",
        },
        "decimal": ",", "date": "%d.%m",
        "up_dh": "{d} д {h} год", "up_hm": "{h} год {m} хв", "up_m": "{m} хв",
        "dur_s": "{s} с", "dur_ms": "{m} хв {s:02d} с",
        "none": "Немає", "no_outage": "Нещодавно не було",
        "sig_ok": "Норма", "sig_low": "Слабкий", "sig_noise": "Нижче шуму",
        "gps_sats": "Супутників: {n}", "gps_invalid": "Недійсний",
        "alert_n": "Попередження {n}", "cause_n": "Причина {n}",
        "causes": ["Невідомо", "Запуск", "У складеному положенні", "Перегрів",
                   "Немає розкладу", "Немає супутників", "Перешкода",
                   "Немає низхідного каналу", "Немає пінгів", "Робота приводів",
                   "Перевірка кабелю", "Сон"],
        "alerts": {
            "motors_stuck": "Мотори заклинило", "thermal_shutdown": "Вимкнення від перегріву",
            "thermal_throttle": "Зниження потужності від перегріву", "unexpected_location": "Неочікуване місцезнаходження",
            "mast_not_vertical": "Щогла не вертикальна", "slow_ethernet": "Повільний Ethernet",
            "roaming": "Роумінг", "install_pending": "Очікується встановлення",
            "heating": "Підігрів від снігу", "psu_hot": "Перегрів блока живлення",
            "power_save": "Енергозбереження", "moving": "У русі",
            "too_fast": "Занадто швидкий рух", "eth_100": "Ethernet 100 Мбіт/с",
            "water_dish": "Вода в антені", "water_router": "Вода в роутері",
        },
    },
    "nl": {
        "name": "Nederlands",
        "skin": {
            "Download": "Download", "Upload": "Upload", "Latency": "Latentie",
            "Power": "Verbruik", "Status": "Status", "Online": "Online",
            "Offline": "Onbereikbaar", "Connecting": "Verbinden...",
            "Obstructions": "Obstructies", "ObstructedNow": "nu geblokkeerd",
            "Signal": "Signaal", "Gps": "GPS", "Ethernet": "Ethernet",
            "LastOutage": "Laatste storing", "Alerts": "Waarschuwingen",
            "PingLoss": "Pingverlies", "DishUptime": "Uptime schotel",
            "Language": "Taal",
        },
        "decimal": ",", "date": "%d-%m",
        "up_dh": "{d}d {h}u", "up_hm": "{h}u {m}m", "up_m": "{m}m",
        "dur_s": "{s} s", "dur_ms": "{m}m {s:02d}s",
        "none": "Geen", "no_outage": "Geen recente",
        "sig_ok": "OK", "sig_low": "Zwak", "sig_noise": "Onder ruisvloer",
        "gps_sats": "{n} satellieten", "gps_invalid": "Ongeldig",
        "alert_n": "Waarschuwing {n}", "cause_n": "Oorzaak {n}",
        "causes": ["Onbekend", "Opstarten", "Opgeborgen", "Thermische uitschakeling",
                   "Geen planning", "Geen satellieten", "Geblokkeerd", "Geen downlink",
                   "Geen pings", "Motoractiviteit", "Kabeltest", "Slaapstand"],
        "alerts": {
            "motors_stuck": "Motoren vast", "thermal_shutdown": "Thermische uitschakeling",
            "thermal_throttle": "Thermische beperking", "unexpected_location": "Onverwachte locatie",
            "mast_not_vertical": "Mast niet verticaal", "slow_ethernet": "Trage ethernet",
            "roaming": "Roaming", "install_pending": "Installatie in afwachting",
            "heating": "Sneeuwsmeltverwarming", "psu_hot": "Voeding te warm",
            "power_save": "Energiebesparing", "moving": "In beweging",
            "too_fast": "Te snel", "eth_100": "Ethernet op 100 Mbps",
            "water_dish": "Water in schotel", "water_router": "Water in router",
        },
    },
    "pl": {
        "name": "Polski",
        "skin": {
            "Download": "Pobieranie", "Upload": "Wysyłanie", "Latency": "Opóźnienie",
            "Power": "Pobór mocy", "Status": "Stan", "Online": "Online",
            "Offline": "Niedostępna", "Connecting": "Łączenie...",
            "Obstructions": "Przeszkody", "ObstructedNow": "teraz zasłonięta",
            "Signal": "Sygnał", "Gps": "GPS", "Ethernet": "Ethernet",
            "LastOutage": "Ostatnia przerwa", "Alerts": "Alerty",
            "PingLoss": "Utrata pingów", "DishUptime": "Czas pracy anteny",
            "Language": "Język",
        },
        "decimal": ",", "date": "%d.%m",
        "up_dh": "{d} d {h} h", "up_hm": "{h} h {m} min", "up_m": "{m} min",
        "dur_s": "{s} s", "dur_ms": "{m} min {s:02d} s",
        "none": "Brak", "no_outage": "Brak w ostatnim czasie",
        "sig_ok": "OK", "sig_low": "Słaby", "sig_noise": "Poniżej szumu",
        "gps_sats": "Satelity: {n}", "gps_invalid": "Nieprawidłowy",
        "alert_n": "Alert {n}", "cause_n": "Przyczyna {n}",
        "causes": ["Nieznana", "Uruchamianie", "Złożona", "Wyłączenie termiczne",
                   "Brak harmonogramu", "Brak satelitów", "Przeszkoda",
                   "Brak łącza w dół", "Brak pingów", "Ruch silników", "Test kabla",
                   "Uśpienie"],
        "alerts": {
            "motors_stuck": "Zablokowane silniki", "thermal_shutdown": "Wyłączenie termiczne",
            "thermal_throttle": "Ograniczenie termiczne", "unexpected_location": "Nieoczekiwana lokalizacja",
            "mast_not_vertical": "Maszt nie jest pionowy", "slow_ethernet": "Wolny Ethernet",
            "roaming": "Roaming", "install_pending": "Oczekuje na instalację",
            "heating": "Podgrzewanie (śnieg)", "psu_hot": "Przegrzany zasilacz",
            "power_save": "Oszczędzanie energii", "moving": "W ruchu",
            "too_fast": "Zbyt szybki ruch", "eth_100": "Ethernet 100 Mb/s",
            "water_dish": "Woda w antenie", "water_router": "Woda w routerze",
        },
    },
    "tr": {
        "name": "Türkçe",
        "skin": {
            "Download": "İndirme", "Upload": "Yükleme", "Latency": "Gecikme",
            "Power": "Güç tüketimi", "Status": "Durum", "Online": "Çevrimiçi",
            "Offline": "Ulaşılamıyor", "Connecting": "Bağlanıyor...",
            "Obstructions": "Engeller", "ObstructedNow": "şu an engelli",
            "Signal": "Sinyal", "Gps": "GPS", "Ethernet": "Ethernet",
            "LastOutage": "Son kesinti", "Alerts": "Uyarılar",
            "PingLoss": "Ping kaybı", "DishUptime": "Anten çalışma süresi",
            "Language": "Dil",
        },
        "decimal": ",", "date": "%d.%m",
        "up_dh": "{d}g {h}sa", "up_hm": "{h}sa {m}dk", "up_m": "{m}dk",
        "dur_s": "{s} sn", "dur_ms": "{m}dk {s:02d}sn",
        "none": "Yok", "no_outage": "Yakın zamanda yok",
        "sig_ok": "İyi", "sig_low": "Zayıf", "sig_noise": "Gürültü altında",
        "gps_sats": "{n} uydu", "gps_invalid": "Geçersiz",
        "alert_n": "Uyarı {n}", "cause_n": "Neden {n}",
        "causes": ["Bilinmiyor", "Başlatılıyor", "Katlanmış", "Termal kapanma",
                   "Zamanlama yok", "Uydu yok", "Engel", "Downlink yok", "Ping yok",
                   "Motor hareketi", "Kablo testi", "Uyku"],
        "alerts": {
            "motors_stuck": "Motorlar sıkıştı", "thermal_shutdown": "Termal kapanma",
            "thermal_throttle": "Termal kısıtlama", "unexpected_location": "Beklenmeyen konum",
            "mast_not_vertical": "Direk dikey değil", "slow_ethernet": "Yavaş Ethernet",
            "roaming": "Dolaşım", "install_pending": "Kurulum bekliyor",
            "heating": "Kar eritme ısıtması", "psu_hot": "Güç kaynağı sıcak",
            "power_save": "Güç tasarrufu", "moving": "Hareket halinde",
            "too_fast": "Çok hızlı", "eth_100": "Ethernet 100 Mbps",
            "water_dish": "Antende su", "water_router": "Yönlendiricide su",
        },
    },
    "id": {
        "name": "Bahasa Indonesia",
        "skin": {
            "Download": "Unduh", "Upload": "Unggah", "Latency": "Latensi",
            "Power": "Konsumsi daya", "Status": "Status", "Online": "Online",
            "Offline": "Tidak terjangkau", "Connecting": "Menghubungkan...",
            "Obstructions": "Halangan", "ObstructedNow": "terhalang sekarang",
            "Signal": "Sinyal", "Gps": "GPS", "Ethernet": "Ethernet",
            "LastOutage": "Gangguan terakhir", "Alerts": "Peringatan",
            "PingLoss": "Kehilangan ping", "DishUptime": "Waktu aktif antena",
            "Language": "Bahasa",
        },
        "decimal": ",", "date": "%d/%m",
        "up_dh": "{d} hari {h} jam", "up_hm": "{h} jam {m} mnt", "up_m": "{m} mnt",
        "dur_s": "{s} dtk", "dur_ms": "{m} mnt {s:02d} dtk",
        "none": "Tidak ada", "no_outage": "Tidak ada baru-baru ini",
        "sig_ok": "Baik", "sig_low": "Lemah", "sig_noise": "Di bawah derau",
        "gps_sats": "{n} satelit", "gps_invalid": "Tidak valid",
        "alert_n": "Peringatan {n}", "cause_n": "Penyebab {n}",
        "causes": ["Tidak diketahui", "Memulai", "Terlipat", "Mati karena panas",
                   "Tidak ada jadwal", "Tidak ada satelit", "Terhalang",
                   "Tidak ada downlink", "Tidak ada ping", "Aktivitas motor",
                   "Uji kabel", "Tidur"],
        "alerts": {
            "motors_stuck": "Motor macet", "thermal_shutdown": "Mati karena panas",
            "thermal_throttle": "Pembatasan karena panas", "unexpected_location": "Lokasi tak terduga",
            "mast_not_vertical": "Tiang tidak tegak", "slow_ethernet": "Ethernet lambat",
            "roaming": "Roaming", "install_pending": "Menunggu instalasi",
            "heating": "Pemanas pencair salju", "psu_hot": "Catu daya panas",
            "power_save": "Hemat daya", "moving": "Sedang bergerak",
            "too_fast": "Terlalu cepat", "eth_100": "Ethernet 100 Mbps",
            "water_dish": "Air di antena", "water_router": "Air di router",
        },
    },
    "fil": {
        "name": "Filipino",
        "skin": {
            "Download": "Download", "Upload": "Upload", "Latency": "Latency",
            "Power": "Konsumo ng kuryente", "Status": "Status", "Online": "Online",
            "Offline": "Hindi maabot", "Connecting": "Kumokonekta...",
            "Obstructions": "Mga sagabal", "ObstructedNow": "may sagabal ngayon",
            "Signal": "Signal", "Gps": "GPS", "Ethernet": "Ethernet",
            "LastOutage": "Huling pagkawala", "Alerts": "Mga alerto",
            "PingLoss": "Nawalang ping", "DishUptime": "Uptime ng dish",
            "Language": "Wika",
        },
        "decimal": ".", "date": "%m/%d",
        "up_dh": "{d}d {h}h", "up_hm": "{h}h {m}m", "up_m": "{m}m",
        "dur_s": "{s} s", "dur_ms": "{m}m {s:02d}s",
        "none": "Wala", "no_outage": "Walang kamakailan",
        "sig_ok": "OK", "sig_low": "Mahina", "sig_noise": "Mas mababa sa ingay",
        "gps_sats": "{n} satellite", "gps_invalid": "Hindi wasto",
        "alert_n": "Alerto {n}", "cause_n": "Sanhi {n}",
        "causes": ["Hindi alam", "Nagbu-boot", "Nakatiklop", "Thermal shutdown",
                   "Walang iskedyul", "Walang satellite", "May sagabal",
                   "Walang downlink", "Walang ping", "Paggalaw ng motor",
                   "Pagsubok sa kable", "Natutulog"],
        "alerts": {
            "motors_stuck": "Naipit ang mga motor", "thermal_shutdown": "Thermal shutdown",
            "thermal_throttle": "Thermal throttling", "unexpected_location": "Hindi inaasahang lokasyon",
            "mast_not_vertical": "Hindi patayo ang mast", "slow_ethernet": "Mabagal na Ethernet",
            "roaming": "Roaming", "install_pending": "Nakabinbing pag-install",
            "heating": "Pampainit laban sa niyebe", "psu_hot": "Mainit ang power supply",
            "power_save": "Pagtitipid ng kuryente", "moving": "Gumagalaw",
            "too_fast": "Masyadong mabilis", "eth_100": "Ethernet sa 100 Mbps",
            "water_dish": "May tubig sa dish", "water_router": "May tubig sa router",
        },
    },
    "vi": {
        "name": "Tiếng Việt",
        "skin": {
            "Download": "Tải xuống", "Upload": "Tải lên", "Latency": "Độ trễ",
            "Power": "Công suất tiêu thụ", "Status": "Trạng thái", "Online": "Trực tuyến",
            "Offline": "Không thể kết nối", "Connecting": "Đang kết nối...",
            "Obstructions": "Vật cản", "ObstructedNow": "đang bị che khuất",
            "Signal": "Tín hiệu", "Gps": "GPS", "Ethernet": "Ethernet",
            "LastOutage": "Gián đoạn gần nhất", "Alerts": "Cảnh báo",
            "PingLoss": "Mất gói ping", "DishUptime": "Thời gian hoạt động ăng-ten",
            "Language": "Ngôn ngữ",
        },
        "decimal": ",", "date": "%d/%m",
        "up_dh": "{d} ngày {h} giờ", "up_hm": "{h} giờ {m} phút", "up_m": "{m} phút",
        "dur_s": "{s} giây", "dur_ms": "{m} phút {s:02d} giây",
        "none": "Không có", "no_outage": "Gần đây không có",
        "sig_ok": "Tốt", "sig_low": "Yếu", "sig_noise": "Dưới mức nhiễu",
        "gps_sats": "{n} vệ tinh", "gps_invalid": "Không hợp lệ",
        "alert_n": "Cảnh báo {n}", "cause_n": "Nguyên nhân {n}",
        "causes": ["Không rõ", "Đang khởi động", "Đã thu gọn", "Tắt do quá nhiệt",
                   "Không có lịch", "Không có vệ tinh", "Bị che khuất",
                   "Không có đường xuống", "Không có ping", "Động cơ hoạt động",
                   "Kiểm tra cáp", "Ngủ"],
        "alerts": {
            "motors_stuck": "Động cơ bị kẹt", "thermal_shutdown": "Tắt do quá nhiệt",
            "thermal_throttle": "Giảm hiệu suất do nhiệt", "unexpected_location": "Vị trí bất thường",
            "mast_not_vertical": "Cột không thẳng đứng", "slow_ethernet": "Ethernet chậm",
            "roaming": "Chuyển vùng", "install_pending": "Chờ cài đặt",
            "heating": "Đang sưởi tan tuyết", "psu_hot": "Bộ nguồn quá nóng",
            "power_save": "Tiết kiệm điện", "moving": "Đang di chuyển",
            "too_fast": "Di chuyển quá nhanh", "eth_100": "Ethernet 100 Mbps",
            "water_dish": "Nước trong ăng-ten", "water_router": "Nước trong bộ định tuyến",
        },
    },
    "hi": {
        "name": "हिन्दी",
        "skin": {
            "Download": "डाउनलोड", "Upload": "अपलोड", "Latency": "लेटेंसी",
            "Power": "बिजली खपत", "Status": "स्थिति", "Online": "ऑनलाइन",
            "Offline": "पहुँच से बाहर", "Connecting": "कनेक्ट हो रहा है...",
            "Obstructions": "रुकावटें", "ObstructedNow": "अभी अवरुद्ध",
            "Signal": "सिग्नल", "Gps": "GPS", "Ethernet": "ईथरनेट",
            "LastOutage": "अंतिम आउटेज", "Alerts": "चेतावनियाँ",
            "PingLoss": "पिंग हानि", "DishUptime": "डिश अपटाइम",
            "Language": "भाषा",
        },
        "decimal": ".", "date": "%d/%m",
        "up_dh": "{d} दिन {h} घं", "up_hm": "{h} घं {m} मि", "up_m": "{m} मि",
        "dur_s": "{s} से", "dur_ms": "{m} मि {s:02d} से",
        "none": "कोई नहीं", "no_outage": "हाल में कोई नहीं",
        "sig_ok": "अच्छा", "sig_low": "कमज़ोर", "sig_noise": "शोर स्तर से नीचे",
        "gps_sats": "{n} उपग्रह", "gps_invalid": "अमान्य",
        "alert_n": "चेतावनी {n}", "cause_n": "कारण {n}",
        "causes": ["अज्ञात", "शुरू हो रहा है", "मुड़ा हुआ", "अधिक गर्मी से बंद",
                   "कोई शेड्यूल नहीं", "कोई उपग्रह नहीं", "रुकावट", "कोई डाउनलिंक नहीं",
                   "कोई पिंग नहीं", "मोटर गतिविधि", "केबल परीक्षण", "स्लीप"],
        "alerts": {
            "motors_stuck": "मोटर अटकी", "thermal_shutdown": "अधिक गर्मी से बंद",
            "thermal_throttle": "गर्मी के कारण धीमा", "unexpected_location": "अप्रत्याशित स्थान",
            "mast_not_vertical": "मस्तूल सीधा नहीं", "slow_ethernet": "धीमा ईथरनेट",
            "roaming": "रोमिंग", "install_pending": "इंस्टॉल लंबित",
            "heating": "बर्फ पिघलाने का हीटर", "psu_hot": "पावर सप्लाई गर्म",
            "power_save": "पावर सेव", "moving": "गतिमान",
            "too_fast": "बहुत तेज़", "eth_100": "ईथरनेट 100 Mbps",
            "water_dish": "डिश में पानी", "water_router": "राउटर में पानी",
        },
    },
    "sv": {
        "name": "Svenska",
        "skin": {
            "Download": "Nedladdning", "Upload": "Uppladdning", "Latency": "Latens",
            "Power": "Förbrukning", "Status": "Status", "Online": "Online",
            "Offline": "Ej nåbar", "Connecting": "Ansluter...",
            "Obstructions": "Hinder", "ObstructedNow": "skymd just nu",
            "Signal": "Signal", "Gps": "GPS", "Ethernet": "Ethernet",
            "LastOutage": "Senaste avbrott", "Alerts": "Varningar",
            "PingLoss": "Pingförlust", "DishUptime": "Antennens drifttid",
            "Language": "Språk",
        },
        "decimal": ",", "date": "%d/%m",
        "up_dh": "{d} d {h} h", "up_hm": "{h} h {m} min", "up_m": "{m} min",
        "dur_s": "{s} s", "dur_ms": "{m} min {s:02d} s",
        "none": "Inga", "no_outage": "Inga nyligen",
        "sig_ok": "OK", "sig_low": "Svag", "sig_noise": "Under brusnivån",
        "gps_sats": "{n} satelliter", "gps_invalid": "Ogiltig",
        "alert_n": "Varning {n}", "cause_n": "Orsak {n}",
        "causes": ["Okänd", "Startar", "Hopfälld", "Termisk avstängning",
                   "Inget schema", "Inga satelliter", "Skymd", "Ingen nedlänk",
                   "Inga ping", "Motoraktivitet", "Kabeltest", "Viloläge"],
        "alerts": {
            "motors_stuck": "Motorer har fastnat", "thermal_shutdown": "Termisk avstängning",
            "thermal_throttle": "Termisk strypning", "unexpected_location": "Oväntad plats",
            "mast_not_vertical": "Masten inte lodrät", "slow_ethernet": "Långsamt Ethernet",
            "roaming": "Roaming", "install_pending": "Installation väntar",
            "heating": "Snösmältningsvärme", "psu_hot": "Nätaggregat varmt",
            "power_save": "Energisparläge", "moving": "I rörelse",
            "too_fast": "För snabb rörelse", "eth_100": "Ethernet på 100 Mbit/s",
            "water_dish": "Vatten i antennen", "water_router": "Vatten i routern",
        },
    },
    "cs": {
        "name": "Čeština",
        "skin": {
            "Download": "Stahování", "Upload": "Odesílání", "Latency": "Latence",
            "Power": "Spotřeba", "Status": "Stav", "Online": "Online",
            "Offline": "Nedostupné", "Connecting": "Připojování...",
            "Obstructions": "Překážky", "ObstructedNow": "nyní zakryto",
            "Signal": "Signál", "Gps": "GPS", "Ethernet": "Ethernet",
            "LastOutage": "Poslední výpadek", "Alerts": "Upozornění",
            "PingLoss": "Ztráta pingů", "DishUptime": "Doba běhu antény",
            "Language": "Jazyk",
        },
        "decimal": ",", "date": "%d.%m.",
        "up_dh": "{d} d {h} h", "up_hm": "{h} h {m} min", "up_m": "{m} min",
        "dur_s": "{s} s", "dur_ms": "{m} min {s:02d} s",
        "none": "Žádná", "no_outage": "Nedávno žádný",
        "sig_ok": "OK", "sig_low": "Slabý", "sig_noise": "Pod úrovní šumu",
        "gps_sats": "Satelity: {n}", "gps_invalid": "Neplatné",
        "alert_n": "Upozornění {n}", "cause_n": "Příčina {n}",
        "causes": ["Neznámá", "Spouštění", "Složeno", "Tepelné vypnutí",
                   "Žádný plán", "Žádné satelity", "Překážka", "Žádný downlink",
                   "Žádné pingy", "Činnost motorů", "Test kabelu", "Spánek"],
        "alerts": {
            "motors_stuck": "Zaseknuté motory", "thermal_shutdown": "Tepelné vypnutí",
            "thermal_throttle": "Tepelné omezení výkonu", "unexpected_location": "Neočekávaná poloha",
            "mast_not_vertical": "Stožár není svislý", "slow_ethernet": "Pomalý Ethernet",
            "roaming": "Roaming", "install_pending": "Čeká na instalaci",
            "heating": "Ohřev proti sněhu", "psu_hot": "Přehřátý zdroj",
            "power_save": "Úspora energie", "moving": "V pohybu",
            "too_fast": "Příliš rychlý pohyb", "eth_100": "Ethernet 100 Mb/s",
            "water_dish": "Voda v anténě", "water_router": "Voda v routeru",
        },
    },
    "el": {
        "name": "Ελληνικά",
        "skin": {
            "Download": "Λήψη", "Upload": "Αποστολή", "Latency": "Καθυστέρηση",
            "Power": "Κατανάλωση", "Status": "Κατάσταση", "Online": "Συνδεδεμένο",
            "Offline": "Μη προσβάσιμο", "Connecting": "Σύνδεση...",
            "Obstructions": "Εμπόδια", "ObstructedNow": "εμποδίζεται τώρα",
            "Signal": "Σήμα", "Gps": "GPS", "Ethernet": "Ethernet",
            "LastOutage": "Τελευταία διακοπή", "Alerts": "Ειδοποιήσεις",
            "PingLoss": "Απώλεια ping", "DishUptime": "Χρόνος λειτουργίας κεραίας",
            "Language": "Γλώσσα",
        },
        "decimal": ",", "date": "%d/%m",
        "up_dh": "{d} ημ. {h} ώρ.", "up_hm": "{h} ώρ. {m} λεπ.", "up_m": "{m} λεπ.",
        "dur_s": "{s} δευτ.", "dur_ms": "{m} λεπ. {s:02d} δευτ.",
        "none": "Καμία", "no_outage": "Καμία πρόσφατα",
        "sig_ok": "OK", "sig_low": "Αδύναμο", "sig_noise": "Κάτω από τον θόρυβο",
        "gps_sats": "{n} δορυφόροι", "gps_invalid": "Μη έγκυρο",
        "alert_n": "Ειδοποίηση {n}", "cause_n": "Αιτία {n}",
        "causes": ["Άγνωστη", "Εκκίνηση", "Σε θέση αποθήκευσης", "Θερμική διακοπή",
                   "Χωρίς χρονοπρογραμματισμό", "Χωρίς δορυφόρους", "Εμπόδιο",
                   "Χωρίς downlink", "Χωρίς ping", "Κίνηση μοτέρ",
                   "Έλεγχος καλωδίου", "Αδράνεια"],
        "alerts": {
            "motors_stuck": "Κολλημένα μοτέρ", "thermal_shutdown": "Θερμική διακοπή",
            "thermal_throttle": "Θερμικός περιορισμός", "unexpected_location": "Απρόσμενη τοποθεσία",
            "mast_not_vertical": "Ο ιστός δεν είναι κατακόρυφος", "slow_ethernet": "Αργό Ethernet",
            "roaming": "Περιαγωγή", "install_pending": "Εκκρεμεί εγκατάσταση",
            "heating": "Θέρμανση για χιόνι", "psu_hot": "Υπερθέρμανση τροφοδοτικού",
            "power_save": "Εξοικονόμηση ενέργειας", "moving": "Σε κίνηση",
            "too_fast": "Πολύ γρήγορη κίνηση", "eth_100": "Ethernet 100 Mbps",
            "water_dish": "Νερό στην κεραία", "water_router": "Νερό στον δρομολογητή",
        },
    },
    "ro": {
        "name": "Română",
        "skin": {
            "Download": "Descărcare", "Upload": "Încărcare", "Latency": "Latență",
            "Power": "Consum", "Status": "Stare", "Online": "Online",
            "Offline": "Inaccesibil", "Connecting": "Se conectează...",
            "Obstructions": "Obstrucții", "ObstructedNow": "obstrucționată acum",
            "Signal": "Semnal", "Gps": "GPS", "Ethernet": "Ethernet",
            "LastOutage": "Ultima întrerupere", "Alerts": "Alerte",
            "PingLoss": "Pierdere ping", "DishUptime": "Timp funcționare antenă",
            "Language": "Limbă",
        },
        "decimal": ",", "date": "%d.%m",
        "up_dh": "{d}z {h}h", "up_hm": "{h}h {m}m", "up_m": "{m}m",
        "dur_s": "{s} s", "dur_ms": "{m}m {s:02d}s",
        "none": "Niciuna", "no_outage": "Niciuna recent",
        "sig_ok": "OK", "sig_low": "Slab", "sig_noise": "Sub nivelul de zgomot",
        "gps_sats": "{n} sateliți", "gps_invalid": "Invalid",
        "alert_n": "Alertă {n}", "cause_n": "Cauză {n}",
        "causes": ["Necunoscută", "Pornire", "Pliată", "Oprire termică",
                   "Fără planificare", "Fără sateliți", "Obstrucție", "Fără downlink",
                   "Fără ping", "Activitate motoare", "Test cablu", "Repaus"],
        "alerts": {
            "motors_stuck": "Motoare blocate", "thermal_shutdown": "Oprire termică",
            "thermal_throttle": "Limitare termică", "unexpected_location": "Locație neașteptată",
            "mast_not_vertical": "Catargul nu este vertical", "slow_ethernet": "Ethernet lent",
            "roaming": "Roaming", "install_pending": "Instalare în așteptare",
            "heating": "Încălzire pentru zăpadă", "psu_hot": "Sursă de alimentare fierbinte",
            "power_save": "Economisire energie", "moving": "În mișcare",
            "too_fast": "Prea rapid", "eth_100": "Ethernet la 100 Mbps",
            "water_dish": "Apă în antenă", "water_router": "Apă în router",
        },
    },
}


def get(code):
    """Translation table for a language code, falling back to the default."""
    return LANGS.get(code) or LANGS[DEFAULT]


def _write_utf16(path, lines):
    content = "\r\n".join(lines) + "\r\n"
    # Rainmeter reads non-ASCII .inc files only as UTF-16 LE with BOM
    old = None
    if os.path.exists(path):
        with open(path, "rb") as f:
            old = f.read()
    new = b"\xff\xfe" + content.encode("utf-16-le")
    if new != old:
        with open(path, "wb") as f:
            f.write(new)


def check():
    """Every language must have exactly the keys of the default language."""
    base = LANGS[DEFAULT]
    for code, t in LANGS.items():
        problems = []
        if set(t) != set(base):
            problems.append("keys %s" % sorted(set(t) ^ set(base)))
        elif set(t["skin"]) != set(base["skin"]):
            problems.append("skin %s" % sorted(set(t["skin"]) ^ set(base["skin"])))
        elif set(t["alerts"]) != set(base["alerts"]):
            problems.append("alerts %s" % sorted(set(t["alerts"]) ^ set(base["alerts"])))
        elif len(t["causes"]) != len(base["causes"]):
            problems.append("causes: %d instead of %d" % (len(t["causes"]), len(base["causes"])))
        if problems:
            raise KeyError("%s: %s" % (code, "; ".join(problems)))
    if set(MENU_ORDER) != set(LANGS):
        raise KeyError("MENU_ORDER and LANGS differ: %s"
                       % sorted(set(MENU_ORDER) ^ set(LANGS)))


def _stored_language(path):
    """Language=<code> already stored in a generated skin (kept on rebuild)."""
    try:
        with open(path, "rb") as f:
            text = f.read()[2:].decode("utf-16-le")
    except (OSError, UnicodeDecodeError):
        return DEFAULT
    for line in text.splitlines():
        if line.startswith("Language="):
            return line.split("=", 1)[1].strip() or DEFAULT
    return DEFAULT


def _select_action(code):
    """Bangs that switch every skin (and the poller) to `code`."""
    writes = ['[!WriteKeyValue Variables Language %s "#@#Settings.inc"]' % code]
    writes += ['[!WriteKeyValue Variables Language %s "#ROOTCONFIGPATH#%s\\%s.ini"]'
               % (code, m, m) for m in MODULES + [PICKER]]
    return "".join(writes) + "[!RefreshGroup StarlinkStats]"


def _build_picker(path):
    """Small skin listing every language; clicking one applies it."""
    cols, row_h, col_w, top = 2, 26, 172, 52
    rows = (len(MENU_ORDER) + cols - 1) // cols
    width = 20 + col_w * cols
    height = top + rows * row_h + 12
    hover = ('[!SetOption #CURRENTSECTION# SolidColor "%s"]'
             '[!UpdateMeter #CURRENTSECTION#][!Redraw]')
    lines = [
        "; Generated by translations.py - edit that file, not this one.",
        "; Language picker for StarlinkStats, opened from the right-click menu.",
        "",
        "[Rainmeter]",
        "Update=-1",
        "AccurateText=1",
        "OnRefreshAction=[!ZPos 1]",
        "",
        "[Metadata]",
        "Name=StarlinkStats - Language",
        "Information=Language picker for the StarlinkStats modules.",
        "",
        "[Variables]",
        "Language=%s" % _stored_language(path),
        "@IncludeLanguage=#@#Languages\\#Language#.inc",
        "FontFace=Segoe UI",
        "ColorText=255,255,255,255",
        "ColorDim=150,150,150,255",
        "ColorCurrent=80,200,120,255",
        "ColorHover=255,255,255,30",
        "ColorNoHover=0,0,0,1",
        "",
        "; Highlight the language in use",
        "[mCurrent]",
        "Measure=String",
        "String=#Language#",
    ]
    for i, code in enumerate(MENU_ORDER):
        n = "" if i == 0 else str(i + 1)
        lines.append("IfMatch%s=^%s$" % (n, code))
        lines.append('IfMatchAction%s=[!SetOption Lang_%s FontColor "#ColorCurrent#"]'
                     "[!SetOption Lang_%s FontWeight 700][!UpdateMeter Lang_%s][!Redraw]"
                     % (n, code, code, code))
    lines += [
        "",
        "[sLang]",
        "FontFace=#FontFace#",
        "FontSize=11",
        "FontColor=#ColorText#",
        "AntiAlias=1",
        "W=%d" % (col_w - 12),
        "H=20",
        "Padding=8,2,4,2",
        "ClipString=1",
        "SolidColor=#ColorNoHover#",
        "MouseOverAction=" + hover % "#ColorHover#",
        "MouseLeaveAction=" + hover % "#ColorNoHover#",
        "",
        "[MeterBg]",
        "Meter=Shape",
        "Shape=Rectangle 0,0,%d,%d,14 | Fill Color 0,0,0,235 | StrokeWidth 1"
        " | Stroke Color 255,255,255,40" % (width, height),
        "",
        "[MeterTitle]",
        "Meter=String",
        "FontFace=#FontFace#",
        "FontSize=13",
        "FontWeight=700",
        "FontColor=#ColorText#",
        "AntiAlias=1",
        "X=18",
        "Y=14",
        "Text=#TxtLanguage#",
        "",
        "[MeterClose]",
        "Meter=String",
        "FontFace=#FontFace#",
        "FontSize=12",
        "FontColor=#ColorDim#",
        "AntiAlias=1",
        "StringAlign=Right",
        "X=%d" % (width - 16),
        "Y=14",
        "Text=✕",
        "SolidColor=0,0,0,1",
        "LeftMouseUpAction=[!DeactivateConfig]",
    ]
    for i, code in enumerate(MENU_ORDER):
        col, row = i // rows, i % rows
        lines += [
            "",
            "[Lang_%s]" % code,
            "Meter=String",
            "MeterStyle=sLang",
            "X=%d" % (10 + col * col_w),
            "Y=%d" % (top + row * row_h),
            "Text=%s" % LANGS[code]["name"],
            "LeftMouseUpAction=%s[!DeactivateConfig]" % _select_action(code),
        ]
    _write_utf16(path, lines)


def build():
    """Generate the language files, the right-click menu and the picker skin."""
    check()
    lang_dir = os.path.join(HERE, "Languages")
    os.makedirs(lang_dir, exist_ok=True)
    keys = list(LANGS[DEFAULT]["skin"])
    for code, t in LANGS.items():
        lines = ["; Generated by translations.py - edit that file, not this one.",
                 "[Variables]"]
        lines += ["Txt%s=%s" % (k, t["skin"][k]) for k in keys]
        _write_utf16(os.path.join(lang_dir, code + ".inc"), lines)

    # Right-click menu + group (merged into each skin's [Rainmeter] section)
    lines = ["; Generated by translations.py - edit that file, not this one.",
             "[Rainmeter]",
             "Group=StarlinkStats",
             "ContextTitle=#TxtLanguage#...",
             'ContextAction=[!ActivateConfig "StarlinkStats\\%s" "%s.ini"]'
             '[!Move "#CURRENTCONFIGX#" "#CURRENTCONFIGY#" "StarlinkStats\\%s"]'
             % (PICKER, PICKER, PICKER)]
    _write_utf16(os.path.join(HERE, "ContextMenu.inc"), lines)

    picker_dir = os.path.join(os.path.dirname(HERE), PICKER)
    os.makedirs(picker_dir, exist_ok=True)
    _build_picker(os.path.join(picker_dir, PICKER + ".ini"))


if __name__ == "__main__":
    build()
    print("Generated %d languages." % len(LANGS))
