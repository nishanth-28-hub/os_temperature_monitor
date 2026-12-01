
import machine
import onewire
import ds18x20
import time

# --------------------------------
# 1. Initialize temperature sensor
# --------------------------------

sensor_pin = machine.Pin(2)
ds = ds18x20.DS18X20(onewire.OneWire(sensor_pin))

# --------------------------------
# 2. Initialize LED
# --------------------------------

led = machine.Pin(15, machine.Pin.OUT)
led.value(0)  # Initially LED is OFF

# --------------------------------
# 3. Set temperature threshold
# --------------------------------

TEMP_LIMIT = 40.0

# --------------------------------
# 4. Detect DS18B20 sensor
# --------------------------------

roms = ds.scan()

print("====================================")
print(" RASPBERRY PI TEMPERATURE MONITOR")
print("====================================")

if not roms:
    print("ERROR: Temperature sensor not detected!")
    led.value(0)

else:
    print("Temperature sensor detected!")
    print("Temperature limit:", TEMP_LIMIT, "°C")

    # --------------------------------
    # 5. Continuous temperature monitoring
    # --------------------------------

    while True:
        try:
            # Request temperature conversion
            ds.convert_temp()

            # Wait for conversion
            time.sleep_ms(750)

            # Read temperature
            temperature = ds.read_temp(roms[0])

            print("------------------------------------")
            print("Temperature: {:.2f} °C".format(temperature))

            # --------------------------------
            # 6. Check temperature threshold
            # --------------------------------

            if temperature >= TEMP_LIMIT:

                led.value(1)

                print("Status: HIGH TEMPERATURE!")
                print("ALERT: LED IS ON")

            else:

                led.value(0)

                print("Status: NORMAL")
                print("LED: OFF")

            time.sleep(2)

        except Exception as e:

            led.value(0)

            print("Sensor reading error:", e)

            time.sleep(2)
