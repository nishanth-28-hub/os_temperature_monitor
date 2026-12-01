# 🌡️ Raspberry Pi Pico Temperature Monitoring System

### Real-Time Temperature Monitoring and High-Temperature Alert Using DS18B20 Sensor and MicroPython

<p align="center">
  <b>An Embedded Systems and IoT Simulation Project using Raspberry Pi Pico and Wokwi</b>
</p>

---

## 📌 1. Project Overview

The **Raspberry Pi Pico Temperature Monitoring System** is an embedded systems project designed to continuously monitor temperature using a DS18B20 digital temperature sensor and generate an alert whenever the measured temperature reaches or exceeds a predefined threshold.

The system uses a Raspberry Pi Pico microcontroller programmed with MicroPython. The DS18B20 sensor collects temperature readings and transmits the data to the microcontroller through the 1-Wire communication protocol.

Based on the measured temperature, the Raspberry Pi Pico controls an LED to indicate whether the temperature is within the normal operating range or has reached a high-temperature condition.

The project is simulated using the **Wokwi online electronics simulator**, allowing the complete circuit and program functionality to be tested without requiring physical hardware.

### 🎯 Main Objective

The primary objective of this project is to develop a simple, reliable, and cost-effective temperature monitoring system that:

- Continuously measures environmental temperature.
- Reads digital temperature data from the DS18B20 sensor.
- Processes temperature readings using MicroPython.
- Compares the measured temperature against a predefined threshold.
- Activates an LED when the temperature reaches or exceeds the threshold.
- Displays temperature readings and system status through the serial output.
- Handles sensor detection failures and reading errors.

---

## ✨ 2. Key Features

| Feature | Description |
|---|---|
| Real-Time Monitoring | Continuously reads temperature from the DS18B20 sensor. |
| Digital Temperature Measurement | Uses a digital temperature sensor for temperature acquisition. |
| 1-Wire Communication | Communicates with the DS18B20 using the OneWire protocol. |
| Threshold-Based Detection | Compares the temperature against a predefined limit of 40°C. |
| LED Alert System | Turns ON the red LED when high temperature is detected. |
| Normal Temperature Indication | Keeps the LED OFF when the temperature is below the threshold. |
| Serial Monitoring | Displays temperature readings and system status. |
| Error Handling | Handles sensor reading errors and prevents the LED from remaining ON after an exception. |
| Virtual Simulation | Supports testing through the Wokwi online simulator. |

---

## 🛠️ 3. Hardware Components

The project uses the following components in its simulated circuit.

| S.No. | Component | Quantity | Purpose |
|---|---|---|---|
| 1 | Raspberry Pi Pico | 1 | Main microcontroller |
| 2 | DS18B20 Temperature Sensor | 1 | Measures temperature |
| 3 | Red LED | 1 | Indicates high-temperature conditions |
| 4 | 4.7kΩ Resistor | 1 | Pull-up resistor for the 1-Wire data line |
| 5 | 220Ω Resistor | 1 | Limits current through the LED |
| 6 | Connecting Wires | As required | Establishes electrical connections |

### Component Description

**1. Raspberry Pi Pico**

The Raspberry Pi Pico is the main controller responsible for processing temperature readings, executing the monitoring program, and controlling the LED.

**2. DS18B20 Temperature Sensor**

The DS18B20 is a digital temperature sensor that communicates using the 1-Wire protocol.

It provides temperature measurements digitally, reducing the need for an external analog-to-digital conversion circuit.

**3. Red LED**

The red LED serves as a visual alert indicator. It turns ON when the measured temperature is greater than or equal to 40°C.

**4. 4.7kΩ Pull-Up Resistor**

The resistor connects the DS18B20 data line to the 3.3V supply. It helps maintain the proper logic level on the 1-Wire communication bus.

**5. 220Ω Resistor**

The resistor is connected in series with the LED to limit current and protect the LED and microcontroller output.

---

## 🔌 4. Circuit Connections

The DS18B20 temperature sensor and red LED are connected to the Raspberry Pi Pico as follows.

### Pin Connection Table

| Component | Component Pin | Raspberry Pi Pico Connection |
|---|---|---|
| DS18B20 | VCC | 3V3 |
| DS18B20 | GND | GND |
| DS18B20 | DQ (Data) | GP2 |
| 4.7kΩ Resistor | Terminal 1 | DS18B20 DQ |
| 4.7kΩ Resistor | Terminal 2 | 3V3 |
| Red LED | Anode (A) | Through 220Ω resistor to GP15 |
| Red LED | Cathode (C) | GND |

### Circuit Explanation

**Temperature Sensor Connection:**

- The VCC pin of the DS18B20 is connected to the 3.3V supply.
- The GND pin is connected to the Raspberry Pi Pico ground.
- The DQ pin is connected to GPIO GP2.
- A 4.7kΩ pull-up resistor is connected between the DQ line and 3.3V.

**LED Connection:**

- GPIO GP15 controls the red LED.
- A 220Ω resistor is connected in series with the LED.
- The LED cathode is connected to ground.

The GP2 pin is used for temperature sensor communication, while GP15 is used for LED control.

---

## 💻 5. Software Requirements

The project uses the following software technologies and development tools.

| Software / Technology | Purpose |
|---|---|
| MicroPython | Programming language for the Raspberry Pi Pico |
| Wokwi | Online electronics simulation platform |
| Python | Programming language foundation |
| Raspberry Pi Pico | Target microcontroller |
| DS18X20 Driver | Handles DS18B20 sensor operations |
| OneWire Driver | Implements 1-Wire communication |
| Serial Monitor | Displays temperature readings and status messages |

### Development Environment

The Wokwi circuit is configured with the MicroPython environment:

`micropython-20231005-v1.21.0`

---

## 📂 6. Project Structure

The project contains the following files:

```text
Raspberry_Pi_Temperature_Monitoring_Project/
│
├── main.py
│
├── ds18x20.py
│
├── onewire.py
│
├── diagram.json
│
└── wokwi-project.txt
```

### File Descriptions

| File | Description |
|---|---|
| `main.py` | Main application responsible for temperature monitoring and LED control. |
| `ds18x20.py` | MicroPython driver for communicating with the DS18B20 temperature sensor. |
| `onewire.py` | Implements the 1-Wire communication protocol. |
| `diagram.json` | Contains the Wokwi circuit components and their electrical connections. |
| `wokwi-project.txt` | Contains the original Wokwi simulation project reference. |

---

## ⚙️ 7. Working Principle

The project operates through a continuous temperature monitoring process.

### Step 1: Initialization

The Raspberry Pi Pico initializes the required MicroPython modules:

- `machine`
- `onewire`
- `ds18x20`
- `time`

The temperature sensor is initialized on GPIO GP2.

The LED is configured as an output on GPIO GP15 and is initially switched OFF.

### Step 2: Sensor Detection

The program scans the 1-Wire communication bus to identify connected temperature sensors.

The DS18X20 driver filters supported device families and returns their ROM identifiers.

If no supported sensor is detected, the program displays an error message and keeps the LED OFF.

### Step 3: Temperature Conversion

When the sensor is detected, the program requests a temperature conversion using:

`ds.convert_temp()`

The program waits for 750 milliseconds to allow the sensor to complete the conversion.

### Step 4: Temperature Reading

The temperature is retrieved using:

`ds.read_temp(roms[0])`

The measured temperature is displayed with two decimal places.

### Step 5: Threshold Comparison

The program uses the following temperature threshold:

```python
TEMP_LIMIT = 40.0
```

The measured temperature is compared against this value.

**Condition 1: High Temperature**

If:

```python
temperature >= TEMP_LIMIT
```

The following actions are performed:

- The red LED turns ON.
- The system displays `HIGH TEMPERATURE!`.
- An alert message is displayed in the serial output.

**Condition 2: Normal Temperature**

If:

```python
temperature < TEMP_LIMIT
```

The following actions are performed:

- The red LED turns OFF.
- The system displays `NORMAL`.
- The serial output indicates that the LED is OFF.

### Step 6: Continuous Monitoring

After processing a temperature reading, the program waits for two seconds before repeating the monitoring process.

This continues as long as the application is running and the sensor remains available.

---

## 🔄 8. Program Flow

The program follows this sequence:

```text
             START
               |
               |
      Initialize MicroPython
             Modules
               |
               |
      Initialize DS18B20
       Sensor on GP2
               |
               |
       Initialize LED
        on GP15 (OFF)
               |
               |
       Set Threshold
           40°C
               |
               |
       Scan 1-Wire Bus
               |
               |
       Sensor Detected?
          /       \
        NO         YES
        |           |
        |           |
   Display Error   Display
   Keep LED OFF    Sensor Detected
        |           |
       END          |
                    |
             Request Temperature
                Conversion
                    |
                    |
              Wait 750 ms
                    |
                    |
              Read Temperature
                    |
                    |
           Compare with 40°C
                    |
              /           \
          >= 40°C          < 40°C
             |                |
             |                |
          LED ON            LED OFF
             |                |
       HIGH TEMPERATURE     NORMAL
             |                |
             |                |
          Display Status and Temperature
                    |
                    |
              Wait 2 Seconds
                    |
                    |
             Repeat Monitoring
```

---

## 📄 9. Detailed Explanation of Source Files

### 9.1 main.py – Main Application

The `main.py` file contains the primary application logic.

It is responsible for:

1. Importing the necessary modules.
2. Initializing the DS18B20 sensor.
3. Configuring the LED output.
4. Setting the temperature threshold.
5. Detecting the connected sensor.
6. Requesting temperature conversions.
7. Reading temperature measurements.
8. Comparing measurements with the threshold.
9. Controlling the LED.
10. Displaying system status and handling exceptions.

**Important configuration:**

```python
sensor_pin = machine.Pin(2)

led = machine.Pin(15, machine.Pin.OUT)

TEMP_LIMIT = 40.0
```

These settings define the sensor pin, LED pin, and temperature threshold.

### 9.2 ds18x20.py – Temperature Sensor Driver

This file implements the DS18X20 class used to communicate with compatible 1-Wire temperature sensors.

Important methods include:

| Method | Function |
|---|---|
| `__init__()` | Initializes the sensor driver. |
| `scan()` | Detects supported temperature sensors. |
| `convert_temp()` | Requests a temperature conversion. |
| `read_scratch()` | Reads sensor scratchpad data and checks CRC. |
| `write_scratch()` | Writes data to the sensor scratchpad. |
| `read_temp()` | Converts sensor data into a temperature value. |

The driver supports sensor family identifiers `0x10`, `0x22`, and `0x28`.

The `read_temp()` method handles temperature conversion, including negative temperature values.

### 9.3 onewire.py – Communication Driver

The `onewire.py` file implements the 1-Wire communication interface.

The DS18B20 uses this protocol to exchange information with the Raspberry Pi Pico.

Important constants:

```python
SEARCH_ROM = 0xF0
MATCH_ROM = 0x55
SKIP_ROM = 0xCC
```

Important methods:

| Method | Function |
|---|---|
| `reset()` | Resets the 1-Wire communication bus. |
| `readbit()` | Reads a single bit. |
| `readbyte()` | Reads a byte. |
| `readinto()` | Reads data into a buffer. |
| `writebit()` | Writes a single bit. |
| `writebyte()` | Writes a byte. |
| `write()` | Writes a sequence of bytes. |
| `select_rom()` | Selects a particular sensor. |
| `scan()` | Searches for connected 1-Wire devices. |
| `crc8()` | Performs CRC-8 error checking. |

### 9.4 diagram.json – Circuit Configuration

The `diagram.json` file defines the hardware arrangement in Wokwi.

It specifies:

- Raspberry Pi Pico.
- DS18B20 temperature sensor.
- 4.7kΩ pull-up resistor.
- Red LED.
- 220Ω current-limiting resistor.
- Electrical connections between components.

It also defines the initial simulated DS18B20 temperature as:

`76.3`

This is the configured starting temperature value in the Wokwi circuit.

### 9.5 wokwi-project.txt – Simulation Reference

This file contains the original Wokwi project reference:

https://wokwi.com/projects/481461333068779521

It provides access to the online circuit simulation.

---

## 🧪 10. Testing and Expected Output

The system can be tested by changing the simulated temperature of the DS18B20 sensor in Wokwi.

The temperature threshold is configured as:

`40.0°C`

### Test Case 1: Normal Temperature

**Input:** 25°C

**Expected Result:**

- Temperature is displayed as 25.00°C.
- Status is displayed as NORMAL.
- LED remains OFF.

### Test Case 2: Temperature at Threshold

**Input:** 40°C

**Expected Result:**

- Temperature is displayed as 40.00°C.
- Status is displayed as HIGH TEMPERATURE!
- LED turns ON.

### Test Case 3: High Temperature

**Input:** 76.3°C

**Expected Result:**

- Temperature is displayed as 76.30°C.
- Status is displayed as HIGH TEMPERATURE!
- LED turns ON.

### Test Case 4: Sensor Not Detected

**Input:** No supported sensor detected on the 1-Wire bus.

**Expected Result:**

- Error message is displayed.
- LED remains OFF.
- The continuous monitoring loop does not start.

### Test Case 5: Sensor Reading Error

**Input:** An exception occurs during temperature conversion or reading.

**Expected Result:**

- LED is switched OFF.
- Sensor reading error is displayed.
- Program waits for two seconds before continuing the loop.

### Expected Serial Monitor Output

For normal temperature:

```text
====================================
 RASPBERRY PI TEMPERATURE MONITOR
====================================
Temperature sensor detected!
Temperature limit: 40.0 °C
------------------------------------
Temperature: 25.00 °C
Status: NORMAL
LED: OFF
```

For high temperature:

```text
====================================
 RASPBERRY PI TEMPERATURE MONITOR
====================================
Temperature sensor detected!
Temperature limit: 40.0 °C
------------------------------------
Temperature: 76.30 °C
Status: HIGH TEMPERATURE!
ALERT: LED IS ON
```

---

## 🚀 11. How to Run the Project

The project can be simulated online using Wokwi.

### Method 1: Open the Existing Simulation

1. Open the Wokwi project using the following link:

   https://wokwi.com/projects/481461333068779521

2. Open the simulation workspace.

3. Verify the circuit connections.

4. Ensure that the MicroPython source files are available in the project.

5. Start the simulation by clicking the Play button.

6. Open the Serial Monitor to view temperature readings.

7. Change the DS18B20 simulated temperature to test different conditions.

8. Observe the red LED response.

### Method 2: Create the Project Manually

1. Visit https://wokwi.com.
2. Create a new Raspberry Pi Pico MicroPython project.
3. Add the DS18B20 temperature sensor.
4. Add a red LED.
5. Add a 4.7kΩ resistor and a 220Ω resistor.
6. Configure the circuit according to the connection table.
7. Upload the following files:
   - `main.py`
   - `ds18x20.py`
   - `onewire.py`
8. Add the circuit configuration using `diagram.json`.
9. Start the simulation.
10. Observe the serial output and LED status.

---

## 📊 12. Applications

The temperature monitoring concept implemented in this project can be adapted for several practical applications.

- **Room Temperature Monitoring:** Monitoring indoor environmental temperature.
- **Server Room Monitoring:** Detecting temperature conditions that may affect electronic equipment.
- **Industrial Monitoring:** Monitoring temperature in equipment and machinery.
- **Smart Home Systems:** Developing automated temperature monitoring solutions.
- **Electronics Protection:** Providing a visual warning when temperatures exceed a predefined limit.
- **IoT Systems:** Using temperature data as an input for larger connected monitoring applications.

These are potential applications of the project concept, rather than additional features currently implemented in the simulation.

---

## 🔮 13. Future Enhancements

The existing implementation provides basic temperature monitoring and LED-based alerts.

The following features can be considered for future development:

1. **LCD Display Integration:** Display temperature readings on an LCD screen.
2. **Buzzer Alert:** Add an audible warning when high temperature is detected.
3. **Wi-Fi Connectivity:** Send temperature information to a remote monitoring platform.
4. **Cloud Data Storage:** Store historical temperature readings in a database.
5. **Web Dashboard:** Develop a dashboard to visualize real-time temperature values.
6. **Mobile Notifications:** Send alerts when the temperature exceeds the configured threshold.
7. **Temperature History:** Maintain a record of previous temperature measurements.
8. **Multiple Sensors:** Extend the system to monitor multiple temperature sensors.
9. **Configurable Threshold:** Allow users to change the temperature limit dynamically.
10. **Advanced Monitoring:** Introduce graphical temperature analysis and reporting.

---

## 📚 14. Concepts Learned

This project demonstrates several important embedded systems and programming concepts.

### Embedded Systems
- Microcontroller programming.
- GPIO configuration.
- Digital input and output.
- Hardware interfacing.

### Communication Protocols
- 1-Wire communication.
- Sensor identification.
- ROM selection.
- Data transmission.
- CRC error checking.

### Programming Concepts
- Python modules and imports.
- Classes and objects.
- Conditional statements.
- Loops.
- Exception handling.
- Functions and methods.
- Time delays.

### Sensor Interfacing
- Digital temperature acquisition.
- Sensor initialization.
- Temperature conversion.
- Data processing.

### Simulation
- Virtual hardware configuration.
- Circuit connections.
- MicroPython simulation.
- Serial monitoring.
- Hardware behavior testing.

---

## 🏁 15. Conclusion

The Raspberry Pi Pico Temperature Monitoring System successfully demonstrates the integration of a digital temperature sensor with a microcontroller using the 1-Wire communication protocol.

By combining the DS18B20 temperature sensor, Raspberry Pi Pico, MicroPython programming, and an LED alert mechanism, the project provides a simple approach to continuous temperature monitoring.

The system reads temperature values, compares them against a predefined threshold of 40°C, and provides a visual indication whenever the temperature reaches or exceeds the configured limit.

The use of Wokwi makes it possible to develop and test the complete system in a virtual environment without requiring physical components.

Overall, this project provides practical exposure to embedded systems, sensor interfacing, communication protocols, GPIO control, and real-time monitoring concepts.

---

## 🔗 16. Project Resources

| Resource | Link |
|---|---|
| Wokwi Online Simulator | https://wokwi.com |
| Original Wokwi Project | https://wokwi.com/projects/481461333068779521 |
| Raspberry Pi Pico Documentation | https://www.raspberrypi.com/documentation/microcontrollers/ |
| MicroPython Documentation | https://docs.micropython.org/ |
| DS18B20 Datasheet | https://www.analog.com/media/en/technical-documentation/data-sheets/ds18b20.pdf |

---

<p align="center">
  <b>🌡️ Raspberry Pi Pico Temperature Monitoring System</b>
  <br>
  Built using Raspberry Pi Pico, DS18B20, MicroPython and Wokwi.
  <br><br>
  <i>Monitoring Temperature. Detecting High Conditions. Providing Visual Alerts.</i>
</p>
