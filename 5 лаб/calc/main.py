
# Мұнда барлық модульдер біріктіріліп жұмыс істейді.
from database import connect_db
from utils import log_message

# . if __name__ == "__main__": дегеніміз не?
# Бұл шарт файл тікелей орындалғанда ғана код жұмыс істесін деген белгі.
if __name__ == "__main__":
    log_message("Бағдарлама басталды")
    connect_db()
    log_message("Бағдарлама аяқталды")


