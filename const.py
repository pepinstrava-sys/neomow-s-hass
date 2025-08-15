"""Constants for the Neomow integration."""

DOMAIN = "HOOKII"

# Configuration
CONF_DEVICE_ID = "device_id"
DEFAULT_SCAN_INTERVAL = 10

# MQTT
MQTT_BROKER = "hikoo.ctirobot.com"
MQTT_PORT = 2883
MQTT_USERNAME = "ctirobot"
MQTT_PASSWORD = "101e7df3b885c6a301d9a87c5c66663b7491cab90251b4b5dd3dca3d09c190f8"

BETA_MQTT_BROKER = "neomowx.pre.hookii.com"
BETA_MQTT_USERNAME = "preHookii"
BETA_MQTT_PASSWORD = "uN6vK2yR7wM9sY1z"

# Reconnection
MAX_RECONNECT_ATTEMPTS = 5
RECONNECT_DELAY = 5  # seconds