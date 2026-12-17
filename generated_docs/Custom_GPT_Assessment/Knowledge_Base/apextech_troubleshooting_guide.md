# ApexTech Electronics — Hardware Troubleshooting & Diagnostic Guide (v2026.1)
**Document ID:** TSG-DIAG-2026-01  
**Target Hardware:** ApexSound Elite, ApexCharge Pro, ApexView 4K  

---

## 1. ApexSound Elite ANC Headphones

### Issue 1.1: Headphones Will Not Power On / Unresponsive
1. **Check Charge Status:** Connect the original USB-C cable to a 5V/2A wall charger. Verify if the LED status light turns solid amber (charging) or solid green (fully charged). Allow at least 20 minutes of charging before re-testing.
2. **Hardware Hard Reset Procedure:**
   * Ensure the USB-C charging cable is **disconnected**.
   * Press and hold both the **Power Button** and **ANC Button** simultaneously for **12 seconds**.
   * The LED indicator will flash purple three times, signaling that the Bluetooth cache and microprocessor have reset to factory state.
   * Power on normally.

### Issue 1.2: One Earbud / Earcup No Sound or Audio Imbalance
1. Clean the earbud acoustic mesh gently with a dry microfiber cloth and soft bristle brush.
2. Turn off Bluetooth on all paired devices within 30 feet.
3. Perform a factory reset (hold Volume Up + Volume Down for 7 seconds until dual-tone chime).
4. Re-pair with a single host device.

### Issue 1.3: Active Noise Cancellation (ANC) Whistling or Crackling
* Usually caused by blocked feedback microphones on the outer acoustic housing. Inspect and clean the pinhole mic grills.
* If crackling persists after firmware update via ApexSound App, hardware mic diaphragm is compromised $\rightarrow$ proceed to RMA eligibility check.

---

## 2. ApexCharge Pro 100W GaN Charging Station

### Issue 2.1: Ports Not Delivering Full Wattage / Rapid Disconnects
1. **Total Power Budget:** Note that maximum 100W is shared dynamically across all 4 ports (C1: 65W max, C2: 30W max, A1/A2: 18W max combined).
2. **Thermal Throttle Reset:** GaN circuitry automatically cuts power if ambient temperature exceeds 65°C. Disconnect all cables, wait 10 minutes for cooldown in a ventilated area, and reconnect.
3. **Cable Verification:** Verify customer is using an **E-Marker rated 100W USB-C cable**. Standard USB-C cables throttle charging at 60W (20V/3A).

---

## 3. ApexView 4K Ultra Webcam

### Issue 3.1: Black Screen / Device Not Recognized in Windows or macOS
1. Disconnect USB-C cable from hub/dock and connect **directly** to a host USB 3.1 Gen 2 port. Docks without external power frequently drop 4K video feeds.
2. Check OS Privacy Settings:
   * *Windows:* Settings $\rightarrow$ Privacy & Security $\rightarrow$ Camera $\rightarrow$ Toggle "Let apps access your camera" to **ON**.
   * *macOS:* System Settings $\rightarrow$ Privacy & Security $\rightarrow$ Camera $\rightarrow$ Grant access to browser/video conferencing client.
3. Test with the native OS camera application (Windows Camera app or macOS Photo Booth) before checking third-party apps (Zoom/Teams).
