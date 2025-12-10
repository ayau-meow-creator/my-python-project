import requests
import json


def check_fda_api(drug_name="Acetaminophen"):
    """
    FDA Drug Label API арқылы дәрі туралы ақпаратты іздеуге арналған шағын функция.
    Параметр ретінде дәрінің жалпы немесе брендтік атауын қабылдайды.
    """
    print(f"--- API тексеруді бастау: {drug_name} ---")

    # Жалпы атау бойынша іздеу үшін FDA API URL
    # Бренд атауы: openfda.brand_name:{drug_name}
    # Жалпы атау: openfda.generic_name:{drug_name}

    # Біз Paracetamol-дың АҚШ-тағы жалпы атауын (Acetaminophen) қолданамыз.
    url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{drug_name}&limit=1"

    print(f"Сұрау URL: {url}")

    try:
        # API-ге сұрау жіберу
        response = requests.get(url, timeout=10)

        # 1. HTTP Статус Кодын тексеру
        print(f"HTTP Статус Коды: {response.status_code}")

        if response.status_code != 200:
            print("❌ Қате: API сұрауы сәтсіз аяқталды. Жүйе немесе желі қатесі болуы мүмкін.")
            return

        # 2. JSON жауабын өңдеу
        data = response.json()

        results = data.get("results")

        if results and len(results) > 0:
            # 3. Дәрінің қолданылу мақсатын (purpose) алу
            purpose = results[0].get("purpose", ["Мақсаты көрсетілмеген."])[0]

            print("✅ Ақпарат сәтті алынды!")
            print(f"Дәрі атауы: {drug_name}")
            print(f"Қолданылу мақсаты (Purpose): {purpose}")

            # Егер қосымша ақпарат көргіңіз келсе, төмендегі жолды іске қосыңыз:
            # print("\n--- Толық API жауабының үзіндісі ---")
            # print(json.dumps(results[0], indent=2, ensure_ascii=False))

        else:
            print(f"❌ Ақпарат табылмады: '{drug_name}' атауы бойынша ешқандай нәтиже жоқ.")

    except requests.exceptions.Timeout:
        print("❌ Қате: API уақыты бітті (Timeout). Желі баяу немесе сервер жауап бермеді.")
    except requests.exceptions.RequestException as e:
        print(
            f"❌ Қате: Желілік қосылым қатесі (Connection Error). Интернетіңізді тексеріңіз. Қате: {e.__class__.__name__}")
    except Exception as e:
        print(f"❌ Белгісіз қате: {e}")


# Функционалдылықты тексеру
check_fda_api()

# Басқа атаумен тексеру (Мысалы, "Ibuprofen")
# check_fda_api("Ibuprofen")