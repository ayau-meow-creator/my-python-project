# Бұл модуль config модуліндегі деректерді қолданады.
import config

def connect_db():

    print(f"Connecting to DB at {config.DB_HOST} as {config.DB_USER}")